#!/usr/bin/env python3
"""Draw profile/assets/banner.svg from the cologne-public-transport-stations dataset.

Usage: python3 scripts/banner.py [stations.csv]
Without an argument the CSV is downloaded from GitHub. Standard library only.

The dataset has no stop order, so each tram line is drawn as the shortest network
connecting its stops (minimum spanning tree). That is a sketch, not the real track.
"""
import csv
import io
import math
import sys
import urllib.request
from pathlib import Path

URL = "https://raw.githubusercontent.com/mobil-koeln/cologne-public-transport-stations/main/stations.csv"
OUT = Path(__file__).resolve().parent.parent / "profile" / "assets" / "banner.svg"
WIDTH, HEIGHT = 1280, 480
MAP_CENTER_X, MAP_MARGIN = 960, 22
LON_SCALE = math.cos(math.radians(50.94))
FONT = "'Helvetica Neue', Helvetica, Arial, sans-serif"


def load():
    if len(sys.argv) > 1:
        text = Path(sys.argv[1]).read_text(encoding="utf-8")
    else:
        with urllib.request.urlopen(URL, timeout=30) as response:
            text = response.read().decode("utf-8")
    return list(csv.DictReader(io.StringIO(text)))


def spanning_tree(points):
    """Edges of the minimum spanning tree (Prim)."""
    best = {i: (math.dist(points[0], points[i]), 0) for i in range(1, len(points))}
    while best:
        i = min(best, key=lambda k: best[k][0])
        yield points[best.pop(i)[1]], points[i]
        for k in best:
            d = math.dist(points[i], points[k])
            if d < best[k][0]:
                best[k] = (d, i)


def main():
    rows = load()
    raw = [(float(r["longitude"]) * LON_SCALE, -float(r["latitude"])) for r in rows]
    xs, ys = zip(*raw)
    scale = (HEIGHT - 2 * MAP_MARGIN) / (max(ys) - min(ys))
    mid_x = (min(xs) + max(xs)) / 2
    pts = [(round(MAP_CENTER_X + (x - mid_x) * scale, 1), round(MAP_MARGIN + (y - min(ys)) * scale, 1)) for x, y in raw]

    lines = {}
    for row, point in zip(rows, pts):
        for line in filter(None, row["tram"].split(";")):
            lines.setdefault(line, []).append(point)
    edges = {tuple(sorted(edge)) for stops in lines.values() for edge in spanning_tree(stops)}
    tracks = "".join(f"M{a[0]} {a[1]}L{b[0]} {b[1]}" for a, b in sorted(edges))
    other = "".join(f"M{x} {y}h0" for (x, y), r in zip(pts, rows) if not r["tram"])
    tram = "".join(f"M{x} {y}h0" for (x, y), r in zip(pts, rows) if r["tram"])

    OUT.write_text(f"""<svg xmlns="http://www.w3.org/2000/svg" width="{WIDTH}" height="{HEIGHT}" viewBox="0 0 {WIDTH} {HEIGHT}" role="img" aria-label="mobil.koeln: Offene Daten und Werkzeuge für Mobilität in Köln">
<rect width="{WIDTH}" height="{HEIGHT}" rx="16" fill="#161B22"/>
<g fill="none" stroke-linecap="round" stroke-linejoin="round">
<path d="{other}" stroke="#596270" stroke-width="3.4"/>
<path d="{tracks}" stroke="#E2001A" stroke-width="2.6"/>
<path d="{tram}" stroke="#E2001A" stroke-width="6.4"/>
<path d="{tram}" stroke="#FFFFFF" stroke-width="3"/>
</g>
<g transform="translate(62 58) scale(.36)">
<path d="M177 349H73L154 99Q160 83 173 83T193 99L225 208L242 279M225 208L271 99Q278 83 291 83T311 99L360 299" fill="none" stroke="#E2001A" stroke-width="42" stroke-linejoin="round"/>
<g fill="#FFFFFF" stroke="#E2001A" stroke-width="16"><circle cx="73" cy="349" r="28"/><circle cx="177" cy="349" r="28"/><circle cx="115" cy="215" r="28"/><circle cx="225" cy="208" r="28"/><circle cx="242" cy="279" r="28"/><circle cx="360" cy="299" r="28"/></g>
</g>
<g font-family="{FONT}">
<text x="74" y="298" font-size="88" font-weight="700" letter-spacing="-2" fill="#FFFFFF">mobil.koeln</text>
<text x="78" y="356" font-size="31" fill="#C9D1D9">Offene Daten und Werkzeuge</text>
<text x="78" y="396" font-size="31" fill="#C9D1D9">für Mobilität in Köln</text>
</g>
</svg>
""", encoding="utf-8")
    print(f"{OUT}: {len(rows)} stations, {len(lines)} tram lines: {sorted(lines)}")


if __name__ == "__main__":
    main()
