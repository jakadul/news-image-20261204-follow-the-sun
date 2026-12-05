"""Compact world map (Natural Earth 1:110m land, public domain) with numbered pins and the sun's westward path."""
import json
from pathlib import Path

LON0, LON1 = -125.0, 165.0
LAT0, LAT1 = 62.0, -42.0
LAND = Path(__file__).resolve().parent.parent / "data" / "ne_110m_land.json"
FONT = "Inter, DejaVu Sans, sans-serif"


def _rings():
    for f in json.loads(LAND.read_text())["features"]:
        g = f["geometry"]
        for poly in ([g["coordinates"]] if g["type"] == "Polygon" else g["coordinates"]):
            ring = poly[0]
            lats = [p[1] for p in ring]
            if max(lats) >= LAT1 and min(lats) <= LAT0:
                yield ring


def _spread(pts, r, w, h, rounds=200):
    """Nudge marker centres apart so no two overlap; returns new positions."""
    pos = [list(p) for p in pts]
    for _ in range(rounds):
        moved = False
        for i in range(len(pos)):
            for j in range(i + 1, len(pos)):
                dx, dy = pos[j][0] - pos[i][0], pos[j][1] - pos[i][1]
                d = (dx * dx + dy * dy) ** 0.5 or 0.01
                if d < 2 * r + 1:
                    push = (2 * r + 1 - d) / 2
                    ux, uy = (dx / d, dy / d) if d > 0.01 else (1, 0)
                    pos[i][0] -= ux * push; pos[i][1] -= uy * push
                    pos[j][0] += ux * push; pos[j][1] += uy * push
                    moved = True
        for p in pos:
            p[0] = min(max(p[0], r + 2), w - r - 2); p[1] = min(max(p[1], r + 2), h - r - 2)
        if not moved:
            break
    return pos


def world_map(points, w, h):
    """points: (number, lon, lat) in east-to-west order. Returns an <svg> of size w x h."""
    xy = lambda lon, lat: ((lon - LON0) / (LON1 - LON0) * w, (LAT0 - lat) / (LAT0 - LAT1) * h)
    out = [f'<svg viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg"><defs>'
           '<linearGradient id="sky" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#26405f"/>'
           '<stop offset=".5" stop-color="#a5c6d6"/><stop offset="1" stop-color="#f3d9a4"/></linearGradient>'
           f'<clipPath id="fr"><rect width="{w}" height="{h}" rx="5"/></clipPath></defs><g clip-path="url(#fr)">'
           f'<rect width="{w}" height="{h}" fill="url(#sky)"/>']
    for ring in _rings():
        out.append('<polygon points="' + " ".join("%.1f,%.1f" % xy(lon, lat) for lon, lat in ring)
                   + '" fill="#f4efe2" fill-opacity=".93" stroke="#7d8a8f" stroke-width=".5"/>')
    exact = [xy(lon, lat) for _, lon, lat in points]
    route = sorted(exact, key=lambda p: -p[0])  # the sun's path: east to west, whatever the panel order
    out.append('<polyline points="' + " ".join("%.1f,%.1f" % p for p in route)
               + '" fill="none" stroke="#e0662c" stroke-width="2" stroke-dasharray="6 4" opacity=".9"/>')
    out.append(f'<circle cx="{w - 22}" cy="22" r="12" fill="#ffb52e"/>'
               f'<circle cx="{w - 22}" cy="22" r="17" fill="none" stroke="#ffb52e" stroke-width="2" stroke-dasharray="3 3"/>'
               '<circle cx="22" cy="22" r="11" fill="#f1eedc"/><circle cx="27" cy="18" r="9.5" fill="#26405f"/>')
    out.append(f'<text x="{w * 0.6:.0f}" y="{h - 8}" text-anchor="middle" font-family="{FONT}" font-size="9.5" font-weight="800" '
               f'letter-spacing="1.5" fill="#1d2b36">◀ THE DAY MOVES WEST ◀</text>')
    r = 8.5
    placed = _spread(exact, r, w, h)
    for (x0, y0), (x, y) in zip(exact, placed):
        out.append(f'<circle cx="{x0:.1f}" cy="{y0:.1f}" r="2.2" fill="#b8331d"/>')
        if abs(x - x0) + abs(y - y0) > 1:
            out.append(f'<line x1="{x0:.1f}" y1="{y0:.1f}" x2="{x:.1f}" y2="{y:.1f}" stroke="#b8331d" stroke-width="1.2"/>')
    for (n, _, _), (x, y) in zip(points, placed):
        out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="#b8331d" stroke="#fff" stroke-width="1.6"/>'
                   f'<text x="{x:.1f}" y="{y + 3.6:.1f}" text-anchor="middle" font-family="{FONT}" font-size="10" '
                   f'font-weight="800" fill="#fff">{n}</text>')
    out.append('</g></svg>')
    return "".join(out)
