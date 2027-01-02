"""
Spielstände während des Spielens mitsichern. Stellaris überschreibt seine automatischen Spielstände, darum kommt jeder neue oder geänderte in den eigenen Ordner „spielstaende“.

  spielstaende/<Name des Spielstand-Ordners>/2027-01-02_17-40-12__autosave_2166.01.01.sav     Zeit, zu der das Spiel ihn geschrieben hat

  read      liest so, dass das Spiel die Datei dabei schreiben, umbenennen und löschen darf
  Keeper    ein Blick in den Ordner der Spielstände, und die Schleife dazu. Werkzeug und Helfer (logkeeper.py) kopieren nie zugleich
  Store     was schon gesichert ist, und wie viel Platz es braucht

Bei den Spielständen des Spiels wird nur gelesen. Die Kopien bleiben auf diesem PC: Darin stehen Namen von Mitspielern.
"""
from __future__ import annotations

import contextlib
import io
import os
import re
import shutil
import sys
import threading
import time
import zipfile
from dataclasses import dataclass
from pathlib import Path

from gamelogs import safe

FOLDER = "spielstaende"
OPTION, LIMIT = "keep_saves", "keep_saves_gb"    # Einstellungen
EVERY = 5                                        # Sekunden zwischen zwei Blicken
ROOM = 5 << 30                                   # Bytes, die auf der Platte mindestens frei bleiben
NAME = re.compile(r"(\d{4})-(\d\d)-(\d\d)_(\d\d)-(\d\d)-(\d\d)__(.+\.sav)", re.I)


def written(name: str) -> float | None:
    """Wann das Spiel ihn geschrieben hat, aus dem Namen der Kopie. None: Es ist keine Kopie."""
    if m := NAME.fullmatch(name):
        with contextlib.suppress(ValueError, OverflowError):
            return time.mktime((*map(int, m.groups()[:6]), 0, 0, -1))
    return None


class Full(OSError):
    """Die Platte ist fast voll."""


def read(path: Path) -> bytes:
    """Ein gewöhnliches open() würde unter Windows verhindern, dass das Spiel die Datei gerade ersetzt."""
    if sys.platform != "win32":
        return Path(path).read_bytes()
    import ctypes
    import msvcrt
    from ctypes import wintypes as w
    k = ctypes.WinDLL("kernel32", use_last_error=True)
    k.CreateFileW.restype = w.HANDLE
    k.CreateFileW.argtypes = [w.LPCWSTR, w.DWORD, w.DWORD, w.LPVOID, w.DWORD, w.DWORD, w.HANDLE]
    handle = k.CreateFileW(str(path), 0x80000000, 0x7, None, 3, 0x80, None)      # nur lesen. Andere dürfen lesen, schreiben und löschen. Nur eine vorhandene Datei
    if handle in (None, w.HANDLE(-1).value):
        raise ctypes.WinError(ctypes.get_last_error())
    with os.fdopen(msvcrt.open_osfhandle(handle, os.O_RDONLY | os.O_BINARY), "rb") as f:
        return f.read()


def whole(data: bytes) -> bool:
    """Ist er fertig geschrieben? Das Verzeichnis eines Zips steht am Ende. Entpackt wird nichts, das kostet beim Spielen nur Rechenzeit."""
    try:
        with zipfile.ZipFile(io.BytesIO(data)) as z:
            return "gamestate" in z.namelist()
    except (zipfile.BadZipFile, ValueError, OSError):
        return False


@dataclass
class Copy:
    file: Path
    game: str                                    # Ordner der Partie
    at: float                                    # wann das Spiel ihn geschrieben hat
    size: int


class Store:
    def __init__(self, folder: Path):
        self.folder = Path(folder)

    def copies(self) -> list[Copy]:
        """Neueste zuerst."""
        out = []
        for f in self.folder.glob("*/*.sav") if self.folder.is_dir() else ():
            if (at := written(f.name)) is not None:
                with contextlib.suppress(OSError):
                    out.append(Copy(f, f.parent.name, at, f.stat().st_size))
        return sorted(out, key=lambda c: -c.at)

    def size(self) -> int:
        return sum(c.size for c in self.copies())

    def oldest(self, limit: float) -> list[Copy]:
        """Was weg müsste, damit der Rest in limit Bytes passt. Die neueste Kopie bleibt immer."""
        used, out = 0, []
        for n, c in enumerate(self.copies()):
            used += c.size
            if n and used > limit:
                out.append(c)
        return out


class Keeper:
    """since: ältere Spielstände bleiben, wo sie sind."""

    def __init__(self, source: Path, store: Store, since: float):
        self.source, self.store, self.since = Path(source), store, since
        self.seen: dict[Path, tuple] = {}        # Datei -> Stand beim letzten Blick
        self.done: dict[Path, tuple] = {}        # Datei -> Stand, der schon gesichert ist
        self.end = threading.Event()

    def place(self, f: Path, at: float) -> Path:
        return self.store.folder / safe(f.parent.name) / f"{time.strftime('%Y-%m-%d_%H-%M-%S', time.localtime(at))}__{f.name}"

    def ready(self) -> list[tuple[Path, tuple]]:
        """Neue Spielstände, an denen seit dem letzten Blick niemand mehr geschrieben hat."""
        out = []
        for f in self.source.glob("*/*.sav"):
            try:
                st = f.stat()
            except OSError:                                  # das Spiel ersetzt ihn gerade
                continue
            now = st.st_size, st.st_mtime_ns
            if st.st_mtime < self.since or self.done.get(f) == now:
                continue
            if self.seen.get(f) == now:
                out.append((f, now))
            self.seen[f] = now
        return out

    def look(self) -> list[Path]:
        """Ein Blick. Gibt die neuen Kopien zurück. OSError: Es ging nicht, beim nächsten Mal wieder."""
        new = self.ready()
        if not new:
            return []
        with self._alone() as mine:
            return [p for f, now in new if (p := self._copy(f, now))] if mine else []

    def _copy(self, f: Path, now: tuple) -> Path | None:
        out = self.place(f, now[1] / 1e9)
        if out.exists() and out.stat().st_size == now[0]:    # vom anderen oder vor einem Neustart
            self.done[f] = now
            return None
        try:
            data, st = read(f), f.stat()
        except OSError:
            return None
        if (st.st_size, st.st_mtime_ns) != now or not whole(data):
            return None
        if shutil.disk_usage(self.store.folder).free - len(data) < ROOM:
            raise Full("Auf der Platte sind weniger als 5 GB frei.")
        out.parent.mkdir(parents=True, exist_ok=True)
        part = out.with_name(out.name + ".teil")
        part.write_bytes(data)
        part.replace(out)
        self.done[f] = now
        return out

    @contextlib.contextmanager
    def _alone(self):
        """False: Der andere kopiert gerade. Ein liegengebliebenes Zeichen gilt nach zwei Minuten nicht mehr."""
        self.store.folder.mkdir(parents=True, exist_ok=True)
        mark = self.store.folder / "kopie.sperre"
        with contextlib.suppress(OSError):
            if time.time() - mark.stat().st_mtime > 120:
                mark.unlink()
        try:
            os.close(os.open(mark, os.O_CREAT | os.O_EXCL))
        except (FileExistsError, PermissionError):
            yield False
            return
        try:
            yield True
        finally:
            with contextlib.suppress(OSError):
                mark.unlink()

    def run(self, said=lambda copies, why: None, sleep=None) -> None:
        """Bis stop(), danach noch zwei Blicke für den letzten Spielstand. said(neue Kopien, Fehler) nur, wenn es etwas zu sagen gibt."""
        told, last = "", 2
        while last:
            if over := self.end.is_set():
                last -= 1
            try:
                got, why = self.look(), ""
            except OSError as exc:
                got, why = [], str(exc)
            if got or why and why != told:
                said(got, why)
            told = why
            (sleep or (time.sleep if over else self.end.wait))(EVERY)

    def start(self, said=lambda copies, why: None) -> "Keeper":
        threading.Thread(target=self.run, args=(said,), daemon=True).start()
        return self

    def stop(self) -> None:
        self.end.set()
