#!/usr/bin/env python3
"""Extract verified Tier X/XI compatible upgrade names from World of Warships Wiki.

No remote images, page text, code, or rich HTML are stored: only the six per-slot
upgrade name lists and page URLs. Treat missing/partial pages as unverified.
"""
from __future__ import annotations
import argparse
import datetime
import html
import json
import pathlib
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import unicodedata

ROOT = pathlib.Path(__file__).resolve().parents[1]
UPGRADES = ROOT / "ship-upgrade-compatibility.json"
SHIPS = ROOT / "ship-public-data.json"
INDEX = ROOT / "index.html"
HEADERS = {"User-Agent": "VKNGSClanBattleTool/1.0 (fan community compatible upgrade index)"}
SECTION = re.compile(
    r'<h2\b[^>]*id=["\']Compatible_Upgrades["\'][^>]*>.*?</h2>(.*?)'
    r'<h2\b[^>]*id=["\']Consumables["\'][^>]*>',
    re.I | re.S
)
ROWS = re.compile(r"<tr\b[^>]*>(.*?)</tr>", re.I | re.S)
TITLE = re.compile(
    r'<a\b(?=[^>]*\bhref=["\'][^"\']*/Ship:Upgrades#[^"\']+["\'])'
    r'[^>]*\btitle=["\']([^"\']+)["\']', re.I | re.S
)
CLEAN = re.compile(r"<[^>]*>")
WS = re.compile(r"\s+")


def normal(value: str) -> str:
    return "".join(c for c in unicodedata.normalize("NFD", value.casefold()) if c.isascii() and c.isalnum())


def parse_slots(doc: str) -> list[list[str]] | None:
    match = SECTION.search(doc)
    if not match:
        return None
    result: list[list[str] | None] = [None] * 6
    for rawrow in ROWS.findall(match.group(1)):
        heading = re.search(r"<th\b[^>]*>(.*?)</th>", rawrow, re.I | re.S)
        if not heading:
            continue
        label = WS.sub(" ", html.unescape(CLEAN.sub(" ", heading.group(1))))
        slot_match = re.search(r"\bSlot\s*([1-6])\b", label, re.I)
        if not slot_match:
            continue
        idx = int(slot_match.group(1)) - 1
        names = []
        for rawname in TITLE.findall(rawrow):
            name = WS.sub(" ", html.unescape(rawname)).strip()
            if name and name not in names:
                names.append(name)
        if result[idx] is not None or not names or len(names) > 24:
            return None
        result[idx] = names
    if any(s is None for s in result):
        return None
    return result  # type: ignore[return-value]


def candidates() -> list[tuple[str, str]]:
    seen = {}
    public = json.loads(SHIPS.read_text("utf-8"))
    for ship in public["ships"]:
        if ship["tier"] in (10, 11):
            name, tier = ship["name"], ship["tier"]
            seen[f"{tier}:{normal(name)}"] = (name, tier)
    m = re.search(r"const shipCatalogue=(\[[^\n]+\]);", INDEX.read_text("utf-8"))
    if not m:
        raise ValueError("Ship catalogue not found")
    for ship in json.loads(m.group(1)):
        name, tier = ship["name"], ship["tier"]
        if tier in (10, 11):
            seen.setdefault(f"{tier}:{normal(name)}", (name, tier))
    return sorted(((key, name) for key, (name, _) in seen.items()),
                  key=lambda x: x[1].casefold())


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--limit", type=int, default=0)
    parser.add_argument("--names", nargs="*", default=[])
    parser.add_argument("--delay", type=float, default=0.75)
    args = parser.parse_args()
    data = json.loads(UPGRADES.read_text("utf-8"))
    available = candidates()
    if args.names:
        chosen = {normal(name) for name in args.names}
        available = [(key, name) for key, name in available if normal(name) in chosen]
    if args.limit:
        available = available[:args.limit]
    stats = {"total": len(available), "verified": 0, "no_page_or_slots": 0, "errors": 0, "changed": 0}
    date = datetime.date.today().isoformat()
    for i, (key, name) in enumerate(available):
        page = "https://wiki.worldofwarships.com/Ship:" + urllib.parse.quote(name.replace(" ", "_"), safe="")
        try:
            req = urllib.request.Request(page, headers=HEADERS)
            with urllib.request.urlopen(req, timeout=15) as response:
                if response.status != 200:
                    raise ValueError(f"HTTP {response.status}")
                doc = response.read(1_800_000).decode("utf-8", "replace")
            slots = parse_slots(doc)
            if not slots:
                stats["no_page_or_slots"] += 1
                print(f"MISS {key} {page}", flush=True)
                continue
            record = {
                "source": page,
                "checked": date,
                "method": "World of Warships Wiki Compatible Upgrades 6-slot HTML table",
                "slots": slots
            }
            old = data["ships"].get(key)
            if old is None or old.get("slots") != slots:
                stats["changed"] += 1
            data["ships"][key] = record
            stats["verified"] += 1
            print(f"OK {key} " + "/".join(str(len(s)) for s in slots), flush=True)
        except (urllib.error.URLError, TimeoutError, ValueError) as exc:
            stats["errors"] += 1
            print(f"ERROR {key}: {str(exc)[:150]}", flush=True)
        if i + 1 < len(available):
            time.sleep(max(0, args.delay))
    UPGRADES.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", "utf-8")
    print("SUMMARY", json.dumps(stats), flush=True)
    # Missing ship pages are expected; never replace existing records with guesses.
    return 0


if __name__ == "__main__":
    sys.exit(main())
