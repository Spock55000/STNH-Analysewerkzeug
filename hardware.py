"""
Grafikkarten, Treiber und Arbeitsspeicher für den Bericht, z. B. „NVIDIA GeForce RTX 4070, 12 GB, driver 610.88 (32.0.16.1088)“ und „64 GB“.

Gelesen werden nur Name, Speicher und Treiberversion. Keine Rechnernamen, Seriennummern oder Benutzernamen.
Was sich nicht sicher lesen lässt, bleibt leer.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

DISPLAY = r"SYSTEM\CurrentControlSet\Control\Class\{4d36e968-e325-11ce-bfc1-08002be10318}"
GB = 1024 ** 3


def driver(name: str, version: str) -> str:
    """NVIDIA nennt seine Treiber nach den letzten fünf Ziffern der Windows-Nummer: 32.0.16.1088 ist 610.88."""
    digits = re.sub(r"\D", "", version)
    if "nvidia" in name.lower() and re.fullmatch(r"\d+(?:\.\d+){3}", version) and len(digits) >= 6:
        return f"{digits[-5:-2]}.{digits[-2:]} ({version})"
    return version


def card(name: str, memory: int, version: str) -> str:
    size = memory / GB
    parts = (name.strip(), f"{size:.0f} GB" if size >= 0.95 else f"{memory // 1024 ** 2} MB" if memory else "", f"driver {driver(name, version)}" if version else "")
    return ", ".join(p for p in parts if p)


def pick(cards: list[dict], present: set[str]) -> list[str]:
    """Nur echte Karten (am PCI-Bus), die gerade da sind: Windows behält auch Einträge ausgebauter."""
    real = [c for c in cards if c["name"] and c["id"].lower().startswith("pci\\") and (not present or c["name"] in present)]
    return list(dict.fromkeys(card(c["name"], c["memory"], c["version"]) for c in real))


def _registry() -> list[dict]:
    import winreg
    out = []
    with winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, DISPLAY) as root:
        for n in range(winreg.QueryInfoKey(root)[0]):
            sub = winreg.EnumKey(root, n)
            if not sub.isdigit():
                continue
            try:
                with winreg.OpenKey(root, sub) as k:
                    def get(name, k=k):
                        try:
                            return winreg.QueryValueEx(k, name)[0]
                        except OSError:
                            return ""
                    size = get("HardwareInformation.qwMemorySize")       # „AdapterRAM“ von Windows endet bei 4 GB
                    out.append({"name": str(get("DriverDesc")), "version": str(get("DriverVersion")), "id": str(get("MatchingDeviceId")),
                                "memory": size if isinstance(size, int) else 0})
            except OSError:
                continue
    return out


def _present() -> set[str]:
    """Namen der Karten, die Windows gerade benutzt."""
    import ctypes
    from ctypes import wintypes as w

    class Device(ctypes.Structure):
        _fields_ = [("size", w.DWORD), ("name", w.WCHAR * 32), ("text", w.WCHAR * 128), ("flags", w.DWORD), ("id", w.WCHAR * 128), ("key", w.WCHAR * 128)]
    u, out, n = ctypes.WinDLL("user32"), set(), 0
    d = Device(size=ctypes.sizeof(Device))
    while u.EnumDisplayDevicesW(None, n, ctypes.byref(d), 0):
        out.add(d.text)
        n += 1
    return out


def cards() -> list[str]:
    if sys.platform != "win32":                                          # Linux nennt ohne Zusatzprogramme keinen lesbaren Namen
        return []
    try:
        return pick(_registry(), _present())
    except (OSError, ValueError, AttributeError):
        return []


def cpu() -> str:
    """Name des Prozessors, z. B. „AMD Ryzen 9 7950X“."""
    try:
        if sys.platform == "win32":
            import winreg
            with winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, r"HARDWARE\DESCRIPTION\System\CentralProcessor\0") as k:
                return " ".join(str(winreg.QueryValueEx(k, "ProcessorNameString")[0]).split())
        m = re.search(r"^model name\s*:\s*(.+)$", Path("/proc/cpuinfo").read_text(encoding="utf-8", errors="replace"), re.M)
        return " ".join(m.group(1).split()) if m else ""
    except (OSError, ValueError):
        return ""


def memory() -> str:
    """Eingebauter Arbeitsspeicher."""
    try:
        if sys.platform == "win32":
            import ctypes
            kb = ctypes.c_ulonglong()
            return f"{kb.value / 1024 ** 2:.0f} GB" if ctypes.WinDLL("kernel32").GetPhysicallyInstalledSystemMemory(ctypes.byref(kb)) and kb.value else ""
        m = re.search(r"^MemTotal:\s*(\d+) kB", Path("/proc/meminfo").read_text(encoding="ascii"), re.M)
        return f"{int(m.group(1)) / 1024 ** 2:.0f} GB" if m else ""
    except (OSError, ValueError, AttributeError):
        return ""


# --------------------------------------------------------------------------
# Gehört das in den Bericht?
# --------------------------------------------------------------------------

CRASH = re.compile(r"\b(?:ab(?:sturz|stürz|gestürzt)\w*|stürzt\w*\b[^.\n]{0,60}\bab\b|crash(?:ed|es|ing)?|ctd|freez(?:e|es|ing)|froze|frozen|(?:ein)?gefroren|friert|"
                   r"hängt sich auf|kaatu\w*|jumittu\w*)\b", re.I)
GRAPHICS = re.compile(r"\b(?:\w*grafik(?!karte)\w*|graphics?|graphical|\w*textur\w*|texture\w*|shader\w*|flacker\w*|flicker\w*|\w*artefakt\w*|artifacts?|artefacts?|"
                      r"schwarze[rsn]? (?:bildschirm|fläche|flächen|bild)|black screen|render(?:ing|fehler)|z-fighting|grafiik\w*|välkky\w*)\b", re.I)
NOT = re.compile(r"\b(?:keine?n?|ohne|nicht|no|without|not|never|ei)\s+(?:\w+\s+)?(?:" + CRASH.pattern + "|" + GRAPHICS.pattern + ")", re.I)
EXPECTED = re.compile(r"^(?:Richtig|Fehler) wäre:.*?(?=^Im Spiel:|\Z)", re.S | re.M)      # Vorgaben aus dem Testplan, keine Beobachtung


def matters(text: str) -> bool:
    """Geht es um einen Absturz oder einen Grafikfehler?"""
    text = NOT.sub(" ", EXPECTED.sub("", text.split("— Aus Screenshot gelesen —")[0]))
    return bool(CRASH.search(text) or GRAPHICS.search(text))
