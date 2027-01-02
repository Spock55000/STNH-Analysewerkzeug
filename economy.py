"""
Wirtschaft je Reich über mehrere Spielstände einer Partie: Einkommen, Flotten, Handel und Untertanen der Spieler-Reiche. Nur lesen, ohne KI.

  read      ein Spielstand -> Point. Gelesen werden nur die Reiche der Spieler und ihre Untertanen, der Rest der Galaxie nicht
  branch    was zusammengehört. Wer einen alten Spielstand lädt, spielt einen neuen Zweig: Das Spieldatum springt zurück, die Uhr läuft weiter
  prices    Marktpreise aus den Dateien der Mod, für den Vergleich der beiden Seiten eines Handels
  hints     was auffällt, mit Zahlen. Nie ein Urteil: Zu jedem Hinweis steht da, wie er harmlos zustande kommt
  plays     alle Partien, von denen es Spielstände gibt, aus „save games“ und aus den eigenen Kopien (savekeeper.py)

Namen von Spielern stehen im Spielstand, werden hier aber nirgends gelesen: Es geht nur um Reiche. Das Fenster dazu ist economywin.py.
"""
from __future__ import annotations

import contextlib
import re
import zipfile
from dataclasses import dataclass, field
from pathlib import Path

import guard
import savediff as sd
import savekeeper
import timeline
from lang import tr

NAMES = {"energy": "Energie", "minerals": "Mineralien", "food": "Nahrung", "alloys": "Legierungen", "consumer_goods": "Konsumgüter", "sr_latinum": "Latinum", "sr_dilithium": "Dilithium", "trade": "Handelswert", "influence": "Einfluss",
         "unity": "Einigkeit", "physics_research": "Physikforschung", "society_research": "Gesellschaftsforschung", "engineering_research": "Ingenieursforschung"}
GOODS = ("energy", "minerals", "food", "alloys", "consumer_goods")      # daran messen wir, wie viel ein Untertan abgibt
TAX = re.compile(r"subject_tax|planet_overlord_\w+")
JUMP, JUMP_RARE, TIMES = 500, 200, 1.5           # ab so viel Zuwachs zählt ein Sprung, bei seltenen Rohstoffen früher, und zwar ab dem 1,5-Fachen der Einnahmen
GROWS, SHIPS, SOON = 2, 60, 24                   # Flotte verdoppelt, mindestens um 60, in höchstens 24 Monaten
UNFAIR, WORTH = 3, 50                            # dreimal so viel wert, und überhaupt etwas wert
SHARE, ANGRY = .2, -50                           # ein Fünftel der Einnahmen bei dieser Loyalität
STOCK, FLEET, DEAL, TAXED = "Vorrat springt", "Flotte wächst schnell", "Einseitiger Handel", "Hohe Abgaben trotz Unzufriedenheit"
HARMLESS = {STOCK: "Harmlos wäre: Sofortkauf am Markt, Geschenk, Ereignis, Kriegsbeute oder übernommene Reiche.",
            FLEET: "Harmlos wäre: lange gespart, Schiffe aus Ereignissen, übernommene Reiche oder Flotten von Untertanen.",
            DEAL: "Harmlos wäre: ein Gegenwert, der nicht jeden Monat fließt, ein Freundschaftsdienst, oder ein Rohstoff, der gerade dringend fehlt.",
            TAXED: "Das kann so gewollt sein: Wie sich ein Untertan wehren darf, legt die Mod fest."}


def called(res: str) -> str:
    return NAMES.get(res) or res.removeprefix("sr_").replace("_", " ").title()


@dataclass
class Realm:
    name: str
    player: bool = False
    military: float = 0
    fleet: float = 0                             # genutzte Flottenkapazität
    budget: dict[str, tuple] = field(default_factory=dict)     # Rohstoff -> (Einnahmen, Ausgaben, Markt und Verträge zusammen), je Monat
    stock: dict[str, float] = field(default_factory=dict)
    gets: dict[str, float] = field(default_factory=dict)       # von Untertanen, je Monat
    pays: dict[str, float] = field(default_factory=dict)       # an den Lehnsherrn, je Monat
    loyalty: float | None = None

    def income(self, res: str) -> float:
        got = self.budget.get(res, (0, 0, 0))
        return got[0] + max(0, got[2])

    @property
    def share(self) -> tuple[float, str]:
        """Größter Anteil der Einnahmen, den es abgibt, und wovon."""
        return max(((self.pays[r] / self.income(r), r) for r in GOODS if self.pays.get(r) and self.income(r) > 0), default=(0, ""))


@dataclass(frozen=True)
class Bond:
    """Ein Vertrag zwischen Lehnsherr und Untertan."""
    lord: str
    subject: str
    kind: str
    since: str


@dataclass(frozen=True)
class Deal:
    a: str
    b: str
    gives: tuple                                 # ((Rohstoff, Menge), …), was a jeden Monat an b gibt
    takes: tuple
    since: str
    years: str


@dataclass
class Point:
    path: Path
    date: str
    at: float                                    # wann das Spiel ihn geschrieben hat
    stars: dict[str, tuple] = field(default_factory=dict)
    realms: dict[str, Realm] = field(default_factory=dict)
    bonds: list[Bond] = field(default_factory=list)
    deals: list[Deal] = field(default_factory=list)

    @property
    def when(self) -> tuple:
        return tuple(int(x) for x in self.date.split("."))

    @property
    def year(self) -> float:
        y, m, d = self.when
        return y + (m - 1) / 12 + (d - 1) / 360


@dataclass(frozen=True)
class Hint:
    kind: str
    realm: str
    since: str
    until: str
    text: str


def stamp(path: Path) -> float:
    """Wann das Spiel ihn geschrieben hat. Bei einer Kopie steht es im Namen."""
    return at if (at := savekeeper.written(path.name)) is not None else path.stat().st_mtime


def _amounts(node) -> dict[str, float]:
    return {k: float(v) for k, v in sd._pairs(node) if sd._num(v) is not None}


def _taxes(month, side: str) -> dict[str, float]:
    out: dict[str, float] = {}
    for post, entry in sd._pairs(sd._get(month, side)):
        if TAX.fullmatch(post):
            for res, v in _amounts(entry).items():
                out[res] = out.get(res, 0) + v
    return out


def _name(block: str) -> str:
    """Vorgegebene Reiche nennt der Spielstand nur mit ihrem Schlüssel, zum Beispiel EMPIRE_DESIGN_CardassianUnion."""
    name = sd._shown_name(block[:6000], 2)
    return re.sub(r"(?<=[a-z])(?=[A-Z])", " ", name.removeprefix("EMPIRE_DESIGN_")).replace("_", " ") if name.startswith("EMPIRE_DESIGN_") else name


def _realm(block: str, number: str, player: bool) -> Realm:
    part = {k: block[a:b] for k, a, b in timeline._parts(block)}
    one = lambda key: float(m[1]) if (m := re.search(rf"\b{key}=(-?[\d.]+)", part.get(key, ""))) else None
    budget = sd._get(sd.parse(part.get("budget", "")), "budget")
    month = sd._get(budget, "last_month") or sd._get(budget, "current_month")
    stock = sd._get(sd.parse(part.get("modules", "")), "modules", "standard_economy_module", "resources")
    fleet = one("used_naval_capacity")
    return Realm(_name(block) or f"Reich {number}", player, one("military_power") or 0, (one("fleet_size") if fleet is None else fleet) or 0, sd._load_budget(budget), _amounts(stock),
                 _taxes(month, "income"), _taxes(month, "expenses"), one("loyalty"))


def _side(node) -> tuple:
    return tuple(_amounts(sd._get(node, "monthly_resources")).items())


def read(path: Path) -> Point:
    """ValueError, wenn sich nichts lesen lässt."""
    path = Path(path)
    try:
        at = stamp(path)
        with zipfile.ZipFile(path) as z:
            g = guard.member(z, "gamestate").decode("utf-8", "replace")
    except (OSError, KeyError, zipfile.BadZipFile):
        raise ValueError("Der Spielstand lässt sich nicht lesen.") from None
    date = re.search(r'^date="(\d+\.\d+\.\d+)"', g[:4000], re.M)
    if not date:
        raise ValueError("Der Spielstand nennt kein Datum.")
    p = Point(path, date[1], at, timeline._stars(g))
    players = list(dict.fromkeys(re.findall(r"\bcountry=(\d+)", sd._top(g, "player"))))
    for _, x in sd._pairs(sd._get(sd.parse(sd._top(g, "agreements")), "agreements")):
        lord, subject = sd._get(x, "owner"), sd._get(x, "target")
        if lord in players or subject in players:
            p.bonds.append(Bond(lord, subject, str(sd._get(x, "term_data", "agreement_preset") or "").removeprefix("preset_"), str(sd._get(x, "date_added") or "")))
    for _, x in sd._pairs(sd.parse(sd._top(g, "trade_deal"))):
        a, b = sd._get(x, "first", "country"), sd._get(x, "second", "country")
        if a in players or b in players:
            p.deals.append(Deal(a, b, _side(sd._get(x, "first")), _side(sd._get(x, "second")), str(sd._get(x, "date") or ""), str(sd._get(x, "length") or "")))
    text = sd._top(g, "country")
    at_ = [(m[1], m.start()) for m in re.finditer(r"\n\t(\d+)=\n\t\{", text)]
    found = {i: text[a:at_[n + 1][1] if n + 1 < len(at_) else len(text)] for n, (i, a) in enumerate(at_)}
    for i in dict.fromkeys([*players, *(x for b in p.bonds for x in (b.lord, b.subject)), *(x for d in p.deals for x in (d.a, d.b))]):
        if i in found:
            p.realms[i] = _realm(found[i], i, i in players)
    if not any(r.player for r in p.realms.values()):
        raise ValueError("In diesem Spielstand steht kein Reich eines Spielers.")
    return p


def same_game(a: Point, b: Point) -> bool:
    both = a.stars.keys() & b.stars.keys()
    return 10 * sum(a.stars[i] == b.stars[i] for i in both) >= 9 * max(1, len(both))


def branch(points: list[Point]) -> tuple[list[Point], int, int]:
    """Die längste Reihe, in der Uhrzeit und Spieldatum zusammen vorwärts laufen, bei Gleichstand die neuere. Dazu: wie viele aus einem anderen Zweig sind, und wie viele aus einer anderen Partie."""
    points = sorted(points, key=lambda p: p.at)
    if not points:
        return [], 0, 0
    mine = [p for p in points if same_game(points[-1], p)]
    best: list[list[Point]] = []
    for n, p in enumerate(mine):
        before = max((best[k] for k in range(n) if mine[k].when <= p.when), key=lambda c: (len(c), c[-1].at), default=[])
        best.append([*before, p])
    line = max(best, key=lambda c: (len(c), c[-1].at))
    return line, len(mine) - len(line), len(points) - len(mine)


def months(a: Point, b: Point) -> int:
    return max(0, round((b.year - a.year) * 12))


def prices(*roots) -> dict[str, float]:
    """Rohstoff -> Preis für ein Stück. Spätere Ordner gewinnen, so wie die Mod über dem Spiel liegt. Ein Rohstoff, den es am Markt nicht gibt, fehlt."""
    out: dict[str, float] = {}
    for root in roots:
        folder = Path(root) / "common" / "strategic_resources" if root else None
        for f in sorted(folder.glob("*.txt")) if folder and folder.is_dir() else ():
            with contextlib.suppress(OSError):
                for res, x in sd._pairs(sd.parse(re.sub(r"#[^\n]*", "", f.read_text(encoding="utf-8-sig", errors="replace")))):
                    n, price = sd._num(sd._get(x, "market_amount")), sd._num(sd._get(x, "market_price"))
                    if n and price:
                        out[res] = float(price) / float(n)
    return out


def worth(side: tuple, cost: dict[str, float]) -> float | None:
    """Wert einer Seite nach Marktpreisen. None: Zu einem Rohstoff gibt es keinen Preis."""
    return None if any(r not in cost for r, _ in side) else sum(n * cost[r] for r, n in side)


def told(side) -> str:
    return ", ".join(f"{n:.0f} {tr(called(r))}" for r, n in side) or "nichts"


def hints(points: list[Point], cost: dict[str, float]) -> list[Hint]:
    out: list[Hint] = []
    for a, b in zip(points, points[1:]):
        gone = months(a, b)
        for i, new in b.realms.items():
            old = a.realms.get(i)
            if not old or not new.player:
                continue
            for res, now in new.stock.items() if gone <= SOON else ():      # über viele Jahre sagen zwei Momentaufnahmen des Einkommens nichts
                if res.endswith("_research"):                # kein echter Vorrat
                    continue
                gain, most = now - old.stock.get(res, 0), max(old.income(res), new.income(res)) * gone
                if gain >= (JUMP_RARE if res.startswith("sr_") else JUMP) and gain > TIMES * most:
                    out.append(Hint(STOCK, i, a.date, b.date, f"{tr(called(res))}: von {old.stock.get(res, 0):.0f} auf {now:.0f}. Die Einnahmen in dieser Zeit reichen für höchstens {most:.0f}."))
            if gone <= SOON and old.fleet and new.fleet >= GROWS * old.fleet and new.fleet - old.fleet >= SHIPS:
                out.append(Hint(FLEET, i, a.date, b.date, f"Flotte: von {old.fleet:.0f} auf {new.fleet:.0f} in {gone} Monaten. Legierungen: {max(old.income('alloys'), new.income('alloys')):.0f} im Monat, {old.stock.get('alloys', 0):.0f} waren im Vorrat."))
    kept: dict[tuple, Hint] = {}                             # was länger dauert, steht einmal da, mit Anfang und Ende
    for p in points:
        for d in p.deals:
            x, y = worth(d.gives, cost), worth(d.takes, cost)
            if x is None or y is None or max(x, y) < WORTH or max(x, y) < UNFAIR * min(x, y):
                continue
            who, low, high = (d.a, x, y) if y > x else (d.b, y, x)
            if who not in p.realms:
                continue
            gives, takes = (d.gives, d.takes) if who == d.a else (d.takes, d.gives)
            first = kept.get((DEAL, d.a, d.b, d.since))
            kept[DEAL, d.a, d.b, d.since] = Hint(DEAL, who, first.since if first else p.date, p.date, f"Bekommt im Monat {told(takes)} und gibt {told(gives)}. Nach Marktpreisen {high:.0f} gegen {low:.0f}.")
        for b in p.bonds:
            r = p.realms.get(b.subject)
            if not r or b.lord not in p.realms or r.loyalty is None or r.loyalty > ANGRY or r.share[0] < SHARE:
                continue
            first, (part, res) = kept.get((TAXED, b.lord, b.subject)), r.share
            kept[TAXED, b.lord, b.subject] = Hint(TAXED, b.lord, first.since if first else p.date, p.date, f"{r.name} gibt {100 * part:.0f} % seiner Einnahmen an {tr(called(res))} ab, Loyalität {r.loyalty:.0f}.")
    return out + list(kept.values())


# ---------- Was sich zeigen lässt ----------
CURVES = {"Flottengröße": lambda r: r.fleet, "Militärstärke": lambda r: r.military, "Legierungen im Monat": lambda r: r.income("alloys"), "Legierungen im Vorrat": lambda r: r.stock.get("alloys"),
          "Energie im Monat": lambda r: r.income("energy"), "Mineralien im Monat": lambda r: r.income("minerals"), "Dilithium im Vorrat": lambda r: r.stock.get("sr_dilithium"), "Latinum im Vorrat": lambda r: r.stock.get("sr_latinum"),
          "Legierungen von Untertanen im Monat": lambda r: r.gets.get("alloys", 0), "Energie von Untertanen im Monat": lambda r: r.gets.get("energy", 0)}


def holes(points: list[Point]) -> list[str]:
    """Wo so viel Zeit dazwischen liegt, dass sich Vorrat und Flotte nicht beurteilen lassen."""
    return [f"{a.date} – {b.date}" for a, b in zip(points, points[1:]) if months(a, b) > SOON]


def players(points: list[Point]) -> dict[str, str]:
    """Nummer -> Name, wie er zuletzt war."""
    return {i: r.name for p in points for i, r in p.realms.items() if r.player}


def curve(points: list[Point], i: str, what: str) -> list[tuple[float, float]]:
    return [(p.year, v) for p in points if i in p.realms and (v := CURVES[what](p.realms[i])) is not None]


def plays(source: Path, store: savekeeper.Store) -> dict[str, list[Path]]:
    """Ordner der Partie -> Spielstände, neueste Partie zuerst. Was als Kopie und im Original da ist, steht nur einmal da."""
    out: dict[str, dict[tuple, tuple]] = {}
    for f in [*(Path(source).glob("*/*.sav")), *(c.file for c in store.copies())]:
        with contextlib.suppress(OSError):
            m = savekeeper.NAME.fullmatch(f.name)
            at = stamp(f)
            out.setdefault(savekeeper.safe(f.parent.name), {}).setdefault((m[7] if m else f.name, int(at), f.stat().st_size), (at, f))
    rows = {name: [f for _, f in sorted(x.values(), key=lambda t: t[0])] for name, x in sorted(out.items(), key=lambda t: -max(at for at, _ in t[1].values()))}
    return rows
