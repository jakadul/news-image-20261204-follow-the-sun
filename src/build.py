"""Assemble the page: masthead, sun-path map, 14 illustrated panels in east-to-west order, also-list, date check.
Usage: python3 src/build.py <out.html>"""
import html
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from stories import DATE, KICKER, DEK, STORIES, ALSO, NOT_TODAY  # noqa: E402
from scenes import SCENES  # noqa: E402
from worldmap import world_map  # noqa: E402

e = html.escape
MAP_W, MAP_H = 499, 175


def panel(n, s):
    return (f'<div class="card"><div class="banner"><span class="n">{n}</span><span class="big">{e(s["big"])}</span>'
            f'<span class="pict">{SCENES[s["scene"]]()}</span></div><div class="txt">'
            f'<div class="place">{e(s["place"])}</div><h2>{e(s["head"])}</h2><p>{e(s["line"])}</p>'
            f'<div class="why"><b>WHY IT MATTERS</b> {e(s["why"])}</div><div class="foot"><span class="src">{e(s["src"])}</span>'
            f'<span class="badge {s["badge"]}">{s["badge"]}</span></div></div></div>')


def page():
    total = len(STORIES) + len(ALSO)
    pts = [(i + 1, s["lon"], s["lat"]) for i, s in enumerate(STORIES)]
    cells = [f'<div class="map">{world_map(pts, MAP_W, MAP_H)}</div>'] + [panel(i + 1, s) for i, s in enumerate(STORIES)]
    third = (len(ALSO) + 2) // 3
    cols = [ALSO[i * third:(i + 1) * third] for i in range(3)]
    ul = lambda items: '<ul>' + "".join(f'<li><b>{e(t)}</b> {e(x)} <i>{e(src)}</i></li>' for t, x, src in items) + '</ul>'
    return "".join([
        '<!doctype html><html><head><meta charset="utf-8"><link rel="stylesheet" href="style.css"></head><body>',
        f'<header><div class="left"><div class="kick">{e(KICKER)}</div><h1>{e(DATE)}</h1>'
        f'<div class="dek">{e(DEK)}</div></div>'
        f'<div class="count"><b>{total}</b><span>STORIES</span><b>6</b><span>CONTINENTS</span></div></header>',
        '<main>' + "".join(cells) + '</main>',
        f'<section class="also"><h3>ALSO ON FRIDAY 4 DECEMBER <span>{len(ALSO)} MORE</span></h3>'
        + "".join(ul(c) for c in cols) + '</section>',
        f'<div class="check"><b>DATE CHECK · NOT 4 DECEMBER, SO LEFT OUT:</b> {e(NOT_TODAY)}</div>',
        '<footer><span>Every story happened or was first reported on Friday 4 December 2026 (any time zone). '
        'Pictures are drawn, not photographs.</span><span>OFFICIAL = the authority · CONFIRMED = 2+ outlets · '
        'REPORTED = 1 outlet, a claim</span></footer>',
        '</body></html>'])


if __name__ == "__main__":
    Path(sys.argv[1]).write_text(page())
