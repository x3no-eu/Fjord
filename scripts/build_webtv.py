"""Synchronise the channel rows while preserving the skin's custom layout."""
import argparse
from pathlib import Path
import re
import xml.etree.ElementTree as ET

parser = argparse.ArgumentParser()
parser.add_argument("--check", action="store_true")
args = parser.parse_args()
root = Path(__file__).resolve().parents[1] / "skin.x3no.fjord"
lines = (root / "playlists/WebTV.m3u").read_text().splitlines()
panel = root / "xml/Custom_1161_Fjord.xml"
tree = ET.parse(panel)
rows = tree.findall(".//item")
if not rows or len(lines) != 2 * len(rows) + 1 or lines[0] != "#EXTM3U":
    raise ValueError("Check playlist size and panel rows")
for row, info, url in zip(rows, lines[1::2], lines[2::2]):
    attrs = dict(re.findall(r'(\S+)="([^"]*)"', info))
    logo = attrs.get("fjord-logo", "special://skin/media/fjord/tv.png")
    if not url.startswith("https://") or not logo.startswith("special://skin/") or not (root / logo[15:]).is_file():
        raise ValueError((url, logo))
    for key, value in {"label": attrs["tvg-name"], "icon": logo,
                       "onclick": f"PlayMedia({url})"}.items():
        if args.check and row.findtext(key) != value:
            raise ValueError((row.get("id"), key, value, row.findtext(key)))
        row.find(key).text = value
if not args.check:
    tree.write(panel, encoding="utf-8", xml_declaration=True)
print(len(rows), "Web TV channels")
