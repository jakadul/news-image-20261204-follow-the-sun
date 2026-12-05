"""Assemble the page: masthead, Friday in numbers, 3 lead and 10 smaller illustrated panels (east to west),
the sun-path map, the also-list and the date check. Usage: python3 src/build.py <out.html>"""
import html
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from stories import DATE, KICKER, DEK, NUMBERS, LEAD, PANELS, ALSO, NOT_TODAY, TIMELINE  # noqa: E402
from scenes import SCENES  # noqa: E402
from worldmap import world_map  # noqa: E402

e = html.escape
MAP_W, MAP_H = 282, 138


def panel(n, s, lead):
    why = f'<div class="why"><b>WHY IT MATTERS</b> {e(s["why"])}</div>' if lead else ''
    return (f'<div class="p"><div class="pic">{SCENES[s["scene"]]()}<span class="n">{n}</span>'
            f'<span class="tag">{e(s["tag"])}</span></div><div class="body">'
            f'<div class="reg">{e(s["region"])}</div><h2>{e(s["head"])}</h2><p>{e(s["line"])}</p>{why}'
            f'<div class="foot"><span class="src">{"FRI 4 DEC · " if lead else ""}{e(s["src"])}</span>'
            f'<span class="badge {s["badge"]}">{s["badge"]}</span></div></div></div>')


def page():
    stories = LEAD + PANELS
    total = len(stories) + len(ALSO)
    pts = [(i + 1, s["lon"], s["lat"]) for i, s in enumerate(stories)]
    third = (len(ALSO) + 2) // 3
    fields = {s['region'].split(' · ')[1].lower() for s in stories} | {a[3] for a in ALSO}
    col = lambda items: '<ul>' + "".join(f'<li><b>{e(t)}</b> {e(x)} <i>{e(src)}</i></li>' for t, x, src, _ in items) + '</ul>'
    first, second = PANELS[:5], PANELS[5:]
    return "".join([
        '<!doctype html><html><head><meta charset="utf-8"><link rel="stylesheet" href="style.css"></head><body>',
        f'<header><div class="kick"><span>{e(KICKER)}</span><span class="meta">EVERY STORY DATED FRI 4 DEC AND SOURCED</span></div>'
        f'<div class="top"><h1>{e(DATE)}</h1><div class="stats"><div><b>{total}</b>STORIES</div>'
        f'<div><b>13</b>REGIONS</div><div><b>{len(fields)}</b>FIELDS</div></div></div><div class="dek">{e(DEK)}</div></header>',
        '<div class="nums"><div class="lbl">FRIDAY<br>IN NUMBERS</div>'
        + "".join(f'<div class="num"><b>{e(v)}</b><span>{e(t)}</span></div>' for v, t in NUMBERS) + '</div>',
        '<div class="tl"><b>FRIDAY BY THE CLOCK · UTC</b>' + "".join(f'<span><i>{e(h)}</i> {e(x)}</span>' for h, x in TIMELINE) + '</div>',
        '<div class="row lead">' + "".join(panel(i + 1, s, True) for i, s in enumerate(LEAD)) + '</div>',
        '<div class="row small">' + "".join(panel(i + 4, s, False) for i, s in enumerate(first)) + '</div>',
        '<div class="row small">' + "".join(panel(i + 9, s, False) for i, s in enumerate(second)) + '</div>',
        f'<div class="bottom"><div class="box map"><h3>WHERE IT HAPPENED<span>PINS 1–{len(stories)}</span></h3>'
        f'{world_map(pts, MAP_W, MAP_H)}<div class="note">The dashed line is the sun\'s path, east to west. Leads 1–3 and '
        f'panels 4–13 each run in the order Friday reached them.</div></div>'
        f'<div class="box also"><h3>ALSO ON FRIDAY 4 DECEMBER<span>+{len(ALSO)} BRIEFS, EACH WITH ITS SOURCE</span></h3>'
        f'<div class="cols">{col(ALSO[:third])}{col(ALSO[third:2*third])}{col(ALSO[2*third:])}</div></div></div>',
        f'<div class="check"><b>DATE CHECK · NOT FRIDAY\'S NEWS, SO LEFT OUT:</b> {e(NOT_TODAY)}</div>',
        '<footer><span>All stories happened or were first reported on Friday 4 December 2026 (any time zone). '
        'Scenes are drawn, not photographs.</span><span><b class="o">OFFICIAL</b> the authority · '
        '<b class="c">CONFIRMED</b> 2+ outlets · <b class="r">REPORTED</b> 1 outlet, unconfirmed</span></footer>',
        '</body></html>'])


if __name__ == "__main__":
    Path(sys.argv[1]).write_text(page())
