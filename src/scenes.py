"""Wide drawn scenes (240x90) for the story panels. Flat vector shapes, no text."""


def _svg(body):
    return ('<svg viewBox="0 0 240 90" preserveAspectRatio="xMidYMid slice" xmlns="http://www.w3.org/2000/svg">'
            + body + '</svg>')


def _bg(top, bottom, ground=None, gy=70):
    g = f'<rect y="{gy}" width="240" height="{90 - gy}" fill="{ground}"/>' if ground else ''
    return (f'<defs><linearGradient id="g{top[1:]}{bottom[1:]}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{top}"/>'
            f'<stop offset="1" stop-color="{bottom}"/></linearGradient></defs>'
            f'<rect width="240" height="90" fill="url(#g{top[1:]}{bottom[1:]})"/>{g}')


def _court(x, w, base, wall="#f1ece0", roof="#7b8794", col="#c3cbd3"):
    n = 6
    cols = "".join(f'<rect x="{x + 8 + i * (w - 22) / (n - 1):.1f}" y="{base - 40}" width="6" height="34" fill="{col}"/>'
                   for i in range(n))
    return (f'<polygon points="{x - 6},{base - 44} {x + w / 2},{base - 64} {x + w + 6},{base - 44}" fill="{roof}"/>'
            f'<rect x="{x}" y="{base - 44}" width="{w}" height="44" fill="{wall}"/>{cols}'
            f'<rect x="{x - 8}" y="{base - 6}" width="{w + 16}" height="6" fill="{roof}"/>')


def _gavel(cx, cy, s=1.0):
    return (f'<g transform="translate({cx} {cy}) scale({s}) rotate(-30)"><rect x="-22" y="-10" width="44" height="18" rx="4" fill="#8a4b2a"/>'
            f'<rect x="-3" y="8" width="6" height="40" fill="#b0703f"/></g>'
            f'<rect x="{cx - 26 * s}" y="{cy + 40 * s}" width="{56 * s}" height="{9 * s}" rx="3" fill="#6b3d22"/>')


def court_kr():  # Seoul High Court, gavel, the sentence counter dropping
    return _svg(_bg("#cfe0ec", "#eef3f6", "#9aa6ae", 80) + _court(20, 120, 80)
                + '<circle cx="80" cy="30" r="5" fill="#cd2e3a"/><path d="M75 30a5 5 0 0 0 10 0z" fill="#0047a0"/>'
                + _gavel(190, 34, .9))


def bank_in():  # RBI-style columned bank, rupee coin, arrow climbing
    return _svg(_bg("#fbe3bf", "#fff4e2", "#d7c19a", 80) + _court(16, 110, 80, "#f4e6c6", "#b07a2a", "#d9c08e")
                + '<path d="M140 74l22-18 14 10 30-34" fill="none" stroke="#1f8a4c" stroke-width="6" stroke-linejoin="round"/>'
                '<path d="M196 26l16-4-2 16z" fill="#1f8a4c"/>'
                '<circle cx="210" cy="66" r="15" fill="#f2b632" stroke="#b07a2a" stroke-width="2.5"/>'
                '<path d="M203 59h14M203 64h14M207 59q8 0 8 5t-8 5l9 8" fill="none" stroke="#8a5a10" stroke-width="2.2"/>')


def payrolls():  # monthly payroll bars; November dips below zero; a hard hat
    hs = [30, 26, 28, 22, 18, 14, 12, 9, 7, 5]
    bars = "".join(f'<rect x="{14 + i * 17}" y="{60 - h}" width="12" height="{h}" rx="1.5" fill="#5aa0c8"/>' for i, h in enumerate(hs))
    return _svg('<rect width="240" height="90" fill="#13262f"/><path d="M8 60h224" stroke="#9fb3bf" stroke-width="1.5"/>' + bars
                + '<rect x="184" y="60" width="12" height="14" rx="1.5" fill="#ff4b3a"/>'
                '<path d="M206 52a16 14 0 0 1 32 0z" fill="#f2b632"/><rect x="202" y="51" width="40" height="5" rx="2" fill="#d99a1e"/>')


def heat():  # blazing sun over a harbour skyline, thermometer
    return _svg(_bg("#f59a3c", "#fbd98a", "#3d7ea6", 72)
                + '<circle cx="54" cy="30" r="20" fill="#fff3b0"/><circle cx="54" cy="30" r="27" fill="none" stroke="#fff3b0" stroke-width="2" stroke-dasharray="4 5"/>'
                '<path d="M92 72q26-34 52 0" fill="#f4efe2"/><path d="M100 72q18-24 36 0" fill="#e7dcc6"/>'
                '<path d="M8 72V52h12v20M24 72V44h12v28M156 72V48h10v24M170 72V56h14v16M188 72V40h10v32" fill="#8a4b2a"/>'
                '<path d="M60 76q8-3 16 0t16 0M120 80q8-3 16 0t16 0" fill="none" stroke="#9cc6de" stroke-width="1.5"/>'
                '<rect x="214" y="10" width="10" height="54" rx="5" fill="#fff"/><rect x="216.5" y="20" width="5" height="44" fill="#d1361b"/>'
                '<circle cx="219" cy="68" r="9" fill="#d1361b"/>')


def riot():  # burning barricade and smoke in a street; a line of riot shields
    shields = "".join(f'<circle cx="{150 + i * 20}" cy="40" r="6" fill="#2b3550"/>'
                      f'<rect x="{141 + i * 20}" y="46" width="18" height="30" rx="3" fill="#a9c4d8" stroke="#46617a"/>' for i in range(4))
    return _svg(_bg("#d79b66", "#f0d0a8", "#6f5f50", 74)
                + '<circle cx="50" cy="26" r="16" fill="#4a4650" opacity=".75"/><circle cx="68" cy="14" r="12" fill="#5d5964" opacity=".6"/>'
                '<circle cx="36" cy="38" r="12" fill="#55505c" opacity=".7"/>'
                '<path d="M24 76l12-30 8 12 8-20 10 38z" fill="#f26b1d"/><path d="M32 76l6-14 6 8 4-10 6 16z" fill="#ffd34d"/>'
                '<rect x="16" y="72" width="56" height="8" rx="3" fill="#2b2b2b"/>' + shields)


def crash():  # trading screen, red index line plunging, chip
    return _svg('<rect width="240" height="90" fill="#101c24"/>'
                + "".join(f'<path d="M0 {y}h240" stroke="#1d2f3b"/>' for y in (20, 40, 60))
                + '<path d="M10 30l22 6 18-10 22 8 20-6 18 10 14 30 24 14 22 6" fill="none" stroke="#ff4b3a" stroke-width="4" stroke-linejoin="round"/>'
                '<path d="M182 78l18 2-6-14z" fill="#ff4b3a"/>'
                + "".join(f'<rect x="{12 + i * 14}" y="{70 - (i % 4) * 3}" width="8" height="{10 + (i % 4) * 3}" fill="#2f5f7d"/>' for i in range(8))
                + '<rect x="196" y="10" width="34" height="34" rx="4" fill="#3a4d5a" stroke="#9fb3bf"/>'
                '<rect x="204" y="18" width="18" height="18" fill="#6b8495"/>'
                + "".join(f'<path d="M{200 + i * 8} 10v-4M{200 + i * 8} 44v4" stroke="#9fb3bf" stroke-width="2"/>' for i in range(4)))


def witness():  # Senate chamber, a woman at the witness table with a microphone
    return _svg(_bg("#7a3b2e", "#a8604c", "#5a3a2a", 74)
                + "".join(f'<rect x="{6 + i * 40}" y="8" width="22" height="58" rx="11" fill="#c9a77a" opacity=".55"/>' for i in range(6))
                + '<rect x="30" y="18" width="180" height="14" fill="#5a2a20"/><path d="M114 12h12v6h-12z" fill="#0038a8"/>'
                '<circle cx="120" cy="44" r="10" fill="#7a4a32"/><path d="M108 44q12-18 24 0v-6q-12-12-24 0z" fill="#1d1d24"/>'
                '<path d="M100 76q20-28 40 0z" fill="#3d5a80"/><rect x="70" y="66" width="100" height="16" rx="2" fill="#8a5a36"/>'
                '<path d="M146 66l8-16" stroke="#222" stroke-width="2.5"/><circle cx="155" cy="48" r="4" fill="#222"/>')


def jet():  # fighter jet trailing smoke over the strait, a small rescue boat below
    return _svg(_bg("#9fc2dc", "#d8e7f0", "#2f6b8f", 66)
                + '<path d="M20 20q40 14 80 10" fill="none" stroke="#555" stroke-width="9" stroke-linecap="round" opacity=".5"/>'
                '<g transform="translate(130 36) rotate(22)"><path d="M-30 0l52-6 12 6-12 6z" fill="#5c6670"/>'
                '<path d="M-2-3l-14-18h8l18 18zM-2 3l-14 18h8l18-18z" fill="#47515a"/><path d="M-30-1l-8-8v18z" fill="#47515a"/></g>'
                '<path d="M96 32l-8-6 3 12z" fill="#f26b1d"/>'
                '<path d="M176 78h40l-6 7h-28z" fill="#e9e4d8"/><rect x="190" y="70" width="10" height="8" fill="#e9e4d8"/>'
                '<path d="M10 76q8-4 16 0t16 0 16 0M120 84q8-4 16 0t16 0" fill="none" stroke="#9cc3dc" stroke-width="1.6"/>'
                '<path d="M0 66l30-8 40 8z" fill="#c9b48e"/>')


def rally():  # Beirut street: a crowd with raised fists and yellow flags, tyre smoke behind
    crowd = "".join(f'<circle cx="{14 + i * 19}" cy="{56 + (i % 2) * 4}" r="6" fill="#2b2b33"/>'
                    f'<rect x="{7 + i * 19}" y="{62 + (i % 2) * 4}" width="14" height="24" rx="5" fill="#3a3a44"/>' for i in range(13))
    fists = "".join(f'<path d="M{18 + i * 38} 58l4-18" stroke="#3a3a44" stroke-width="4" stroke-linecap="round"/>'
                    f'<circle cx="{22 + i * 38}" cy="38" r="4" fill="#c98f6b"/>' for i in range(6))
    flags = "".join(f'<path d="M{40 + i * 70} 60v-36" stroke="#5a4a3a" stroke-width="2"/>'
                    f'<path d="M{40 + i * 70} 24h24l-4 7 4 7h-24z" fill="#f2c230"/>' for i in range(3))
    return _svg(_bg("#c9a27a", "#ead2b0", "#7a6a58", 84)
                + '<rect x="150" y="10" width="40" height="50" fill="#b89c80"/><rect x="196" y="20" width="36" height="40" fill="#a88c70"/>'
                '<circle cx="120" cy="22" r="14" fill="#4a4650" opacity=".55"/><circle cx="138" cy="12" r="10" fill="#5d5964" opacity=".45"/>'
                + flags + fists + crowd)


def storm():  # rain over flooded tent camp
    tents = "".join(f'<path d="M{8 + i * 40} 70l17-26 17 26z" fill="#ece6d6" stroke="#8a826f"/>' for i in range(6))
    rain = "".join(f'<path d="M{6 + i * 12} 26l-5 12" stroke="#d6e4ee" stroke-width="1.6"/>' for i in range(20))
    return _svg('<rect width="240" height="90" fill="#6d7d8c"/>'
                '<ellipse cx="50" cy="12" rx="50" ry="14" fill="#47525f"/><ellipse cx="150" cy="10" rx="60" ry="14" fill="#525d6b"/>'
                '<ellipse cx="220" cy="14" rx="40" ry="12" fill="#47525f"/>' + rain + tents
                + '<rect y="68" width="240" height="22" fill="#5b7a8c"/>'
                '<path d="M0 74q10-4 20 0t20 0 20 0 20 0 20 0 20 0 20 0 20 0 20 0 20 0 20 0 20 0" fill="none" stroke="#a7c3d3" stroke-width="1.6"/>')


def hunger():  # dry land, empty bowls, a nearly empty grain sack
    return _svg(_bg("#f2c27a", "#f7dfb2", "#c99a5b", 62)
                + '<circle cx="200" cy="22" r="13" fill="#fff1c4"/>'
                '<path d="M20 70l12-6 8 8M60 76l14-6 6 6M150 72l10-5 8 6" stroke="#8a6234" stroke-width="1.4" fill="none"/>'
                + "".join(f'<path d="M{40 + i * 46} 60h30a15 10 0 0 1-30 0z" fill="#7a5a3a"/><ellipse cx="{55 + i * 46}" cy="60" rx="15" ry="3" fill="#4a3522"/>'
                          for i in range(3))
                + '<path d="M184 82q-6-26 8-30h14q14 4 8 30z" fill="#e8dcc0" stroke="#a8946c"/><path d="M190 52l8 6 8-6" fill="none" stroke="#a8946c"/>'
                '<rect x="186" y="66" width="26" height="6" fill="#4b6cb7"/>')


def mourn():  # dusk skyline, flag at half-mast, a row of candles and flowers
    bldg = "".join(f'<rect x="{x}" y="{90 - h - 18}" width="{w}" height="{h}" fill="#3b4560"/>'
                   for x, w, h in ((6, 24, 34), (34, 18, 48), (56, 26, 28), (170, 22, 44), (196, 30, 30), (228, 14, 40)))
    candles = "".join(f'<rect x="{70 + i * 16}" y="76" width="5" height="10" fill="#f4efe2"/>'
                      f'<path d="M{72.5 + i * 16} 69q-3 4 0 7q3-3 0-7z" fill="#ffb52e"/>' for i in range(6))
    return _svg(_bg("#2b3550", "#6b5a7a", "#1a2033", 72) + bldg
                + '<path d="M112 40q8-16 16 0z" fill="#c9b48e"/><rect x="104" y="40" width="32" height="32" fill="#4a5470"/>'
                '<rect x="148" y="8" width="3" height="64" fill="#cfd5df"/>'
                '<rect x="151" y="30" width="30" height="10" fill="#2f6ad0"/><rect x="151" y="40" width="30" height="10" fill="#f5d000"/>'
                + candles + '<circle cx="66" cy="82" r="3" fill="#d1361b"/><circle cx="170" cy="82" r="3" fill="#d1361b"/>')


def empty_chair():  # round conference table, one chair left empty
    seats = [(40, 46, "#3d5a80"), (80, 34, "#7a3b2e"), (160, 34, "#2a7a46"), (200, 46, "#8a6a2a")]
    return _svg(_bg("#e4e9f0", "#f6f8fb", "#c9d1db", 76)
                + "".join(f'<circle cx="{x}" cy="{y}" r="9" fill="{c}"/><path d="M{x - 12} {y + 26}q12-18 24 0z" fill="{c}"/>' for x, y, c in seats)
                + '<path d="M108 22h24v26h-24z" fill="none" stroke="#d1361b" stroke-width="2.5" stroke-dasharray="5 3"/>'
                '<path d="M104 18l32 34" stroke="#d1361b" stroke-width="3"/>'
                '<ellipse cx="120" cy="66" rx="96" ry="16" fill="#6b4c35"/><ellipse cx="120" cy="63" rx="96" ry="14" fill="#80603f"/>')


def rift():  # Argentine and Brazilian flags pulled apart across a crack
    return _svg(_bg("#dbe8f1", "#f3f7fa", "#b7c6a3", 74)
                + '<path d="M120 4l-8 16 10 14-8 16 10 14-8 16 6 10" fill="none" stroke="#7a3b2e" stroke-width="3.5"/>'
                '<rect x="20" y="10" width="3" height="66" fill="#555"/><rect x="23" y="12" width="60" height="12" fill="#74acdf"/>'
                '<rect x="23" y="24" width="60" height="12" fill="#fff"/><rect x="23" y="36" width="60" height="12" fill="#74acdf"/>'
                '<circle cx="53" cy="30" r="4" fill="#f6b40e"/>'
                '<rect x="217" y="10" width="3" height="66" fill="#555"/><rect x="157" y="12" width="60" height="36" fill="#009c3b"/>'
                '<path d="M187 15l26 15-26 15-26-15z" fill="#ffdf00"/><circle cx="187" cy="30" r="8" fill="#002776"/>'
                '<path d="M36 62h40M164 62h40" stroke="#7a3b2e" stroke-width="3"/><path d="M36 62l8-6v12zM204 62l-8-6v12z" fill="#7a3b2e"/>')


def sentence():  # federal courthouse and a cell door, a calendar of six months
    bars = "".join(f'<rect x="{148 + i * 11}" y="14" width="4" height="62" fill="#2b3550"/>' for i in range(6))
    cal = "".join(f'<rect x="{201 + (i % 3) * 11}" y="{40 + (i // 3) * 12}" width="8" height="8" fill="#7a3b2e"/>' for i in range(6))
    return _svg(_bg("#d4dce4", "#eef2f5", "#8f877a", 80) + _court(14, 100, 80)
                + '<rect x="140" y="12" width="64" height="66" fill="#6b7a88"/>' + bars
                + '<rect x="196" y="24" width="40" height="46" rx="3" fill="#fff" stroke="#888"/><rect x="196" y="24" width="40" height="10" fill="#d1361b"/>' + cal)


SCENES = {f.__name__: f for f in (court_kr, bank_in, payrolls, heat, riot, crash, witness, jet, rally, storm, hunger,
                                  mourn, empty_chair, rift, sentence)}
