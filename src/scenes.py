"""Small drawn scenes (72x60) for the story cards. Flat shapes only, no text."""


def _wrap(bg, body):
    return (f'<svg viewBox="0 0 72 60" xmlns="http://www.w3.org/2000/svg"><rect width="72" height="60" rx="7" fill="{bg}"/>'
            f'{body}</svg>')


def heat():  # blazing sun over a harbour skyline, thermometer
    return _wrap("#f7c873", '<circle cx="22" cy="20" r="11" fill="#f26b1d"/>'
                 '<path d="M0 48h72v12H0z" fill="#3d7ea6"/><path d="M8 48V38h6v10M16 48V32h7v16M44 48V34h6v14M52 48V40h8v8" fill="#8a4b2a"/>'
                 '<path d="M27 48q9-14 18 0" fill="#f4efe2"/><rect x="61" y="10" width="5" height="30" rx="2.5" fill="#fff"/>'
                 '<rect x="62" y="16" width="3" height="24" fill="#d1361b"/><circle cx="63.5" cy="42" r="4.5" fill="#d1361b"/>')


def court():  # columned court building with a gavel
    return _wrap("#dfe6ec", '<path d="M8 24l22-12 22 12z" fill="#6b7a88"/><rect x="10" y="24" width="40" height="22" fill="#f4efe2"/>'
                 + "".join(f'<rect x="{13 + i * 9}" y="27" width="4" height="17" fill="#b6bfc8"/>' for i in range(4))
                 + '<rect x="6" y="46" width="48" height="5" fill="#6b7a88"/>'
                 '<g transform="rotate(-35 60 30)"><rect x="52" y="20" width="16" height="8" rx="2" fill="#8a4b2a"/>'
                 '<rect x="58" y="28" width="4" height="18" fill="#b0703f"/></g><rect x="52" y="50" width="18" height="4" rx="2" fill="#8a4b2a"/>')


def crash():  # trading screen with a red line plunging
    return _wrap("#15222c", '<path d="M6 46h60M6 12v34" stroke="#2f4452" stroke-width="1.5"/>'
                 '<path d="M8 22l10 4 8-6 10 3 8 4 10 16 8 6" fill="none" stroke="#ff4b3a" stroke-width="3" stroke-linejoin="round"/>'
                 '<path d="M58 48l8 1-3-7" fill="#ff4b3a"/>'
                 + "".join(f'<rect x="{9 + i * 8}" y="{36 + (i % 3) * 2}" width="4" height="{8 - (i % 3) * 2}" fill="#3a6f8f"/>'
                           for i in range(7)))


def witness():  # woman at a witness stand with a microphone
    return _wrap("#e8dcc8", '<rect x="0" y="0" width="72" height="14" fill="#7a3b2e"/>'
                 '<circle cx="36" cy="22" r="7" fill="#7a4a32"/><path d="M28 21q8-12 16 0v-4q-8-8-16 0z" fill="#1d1d24"/>'
                 '<path d="M24 44q12-16 24 0z" fill="#3d5a80"/><rect x="14" y="40" width="44" height="16" rx="2" fill="#8a5a36"/>'
                 '<path d="M48 40l6-12" stroke="#222" stroke-width="2"/><circle cx="55" cy="27" r="3" fill="#222"/>'
                 '<rect x="2" y="16" width="6" height="40" fill="#c9b48e"/><rect x="64" y="16" width="6" height="40" fill="#c9b48e"/>')


def rates():  # central-bank pillar with an arrow climbing and a coin
    return _wrap("#fbe7c9", '<path d="M6 50h40v6H6zM10 26h32v24H10z" fill="#e9d9b8"/><path d="M6 26l20-12 20 12z" fill="#b07a2a"/>'
                 + "".join(f'<rect x="{13 + i * 8}" y="28" width="4" height="20" fill="#c8b48a"/>' for i in range(4))
                 + '<path d="M38 46l10-10 6 5 12-18" fill="none" stroke="#1f8a4c" stroke-width="3.5" stroke-linejoin="round"/>'
                 '<path d="M60 20l8-2-1 8z" fill="#1f8a4c"/><circle cx="58" cy="48" r="7" fill="#f2b632" stroke="#b07a2a" stroke-width="1.5"/>')


def oxygen():  # hospital block with oxygen cylinders, gauge at zero
    return _wrap("#d9e6e4", '<rect x="6" y="14" width="34" height="38" fill="#f4efe2"/><path d="M19 22h8v6h6v8h-6v6h-8v-6h-6v-8h6z" fill="#d1361b"/>'
                 + "".join(f'<rect x="{44 + i * 8}" y="28" width="6" height="24" rx="3" fill="#2a7a46"/><rect x="{45 + i * 8}" y="24" width="4" height="5" fill="#6b7a88"/>'
                           for i in range(3))
                 + '<circle cx="56" cy="13" r="8" fill="#fff" stroke="#333" stroke-width="1.5"/><path d="M56 13l-6 3" stroke="#d1361b" stroke-width="2"/>'
                 '<rect x="0" y="52" width="72" height="8" fill="#9aa8a6"/>')


def mourning():  # flag at half-mast before a night skyline with candles
    return _wrap("#2b3550", '<path d="M0 46h72v14H0z" fill="#1a2033"/>'
                 '<path d="M4 46V30h8v16M14 46V24h9v22M50 46V28h8v18M60 46V34h9v12" fill="#3b4560"/>'
                 '<rect x="33" y="8" width="2.5" height="40" fill="#cfd5df"/><rect x="35.5" y="24" width="18" height="6" fill="#2f6ad0"/>'
                 '<rect x="35.5" y="30" width="18" height="6" fill="#f5d000"/>'
                 + "".join(f'<rect x="{20 + i * 7}" y="50" width="3" height="6" fill="#f4efe2"/><circle cx="{21.5 + i * 7}" cy="48" r="1.6" fill="#ffb52e"/>'
                           for i in range(5)))


def empty_chair():  # round table with one empty, tipped-back chair
    return _wrap("#e4e8ef", '<ellipse cx="36" cy="38" rx="26" ry="9" fill="#6b4c35"/><rect x="33" y="40" width="6" height="14" fill="#4e3726"/>'
                 '<circle cx="14" cy="24" r="5" fill="#3d5a80"/><circle cx="36" cy="20" r="5" fill="#7a3b2e"/><circle cx="58" cy="24" r="5" fill="#2a7a46"/>'
                 '<path d="M30 8h12v10H30z" fill="none" stroke="#d1361b" stroke-width="2" stroke-dasharray="3 2"/>'
                 '<path d="M24 14l24-6" stroke="#d1361b" stroke-width="2.5"/>')


def ballot():  # three painted drums with marble holes
    cols = ["#2a7a46", "#e0a21d", "#3166a8"]
    return _wrap("#f1e3c6", "".join(
        f'<rect x="{6 + i * 22}" y="24" width="16" height="26" rx="4" fill="{c}"/><ellipse cx="{14 + i * 22}" cy="24" rx="8" ry="3" fill="#d8c9a6"/>'
        f'<circle cx="{14 + i * 22}" cy="24" r="1.6" fill="#333"/><circle cx="{14 + i * 22}" cy="12" r="3" fill="#cfd5df" stroke="#888"/>'
        for i, c in enumerate(cols)) + '<rect x="0" y="50" width="72" height="10" fill="#c4a57a"/>')


def rift():  # two flags pulling apart across a crack
    return _wrap("#dfeaf2", '<path d="M36 6l-4 10 5 8-4 10 5 8-4 10 2 8" fill="none" stroke="#7a3b2e" stroke-width="2.5"/>'
                 '<rect x="6" y="10" width="2" height="40" fill="#555"/><rect x="8" y="10" width="20" height="5" fill="#74acdf"/>'
                 '<rect x="8" y="15" width="20" height="5" fill="#fff"/><rect x="8" y="20" width="20" height="5" fill="#74acdf"/>'
                 '<rect x="64" y="10" width="2" height="40" fill="#555"/><rect x="44" y="10" width="20" height="15" fill="#009c3b"/>'
                 '<path d="M54 12l8 5.5-8 5.5-8-5.5z" fill="#ffdf00"/><circle cx="54" cy="17.5" r="3" fill="#002776"/>'
                 '<path d="M10 40l12 0M50 40l12 0" stroke="#7a3b2e" stroke-width="2"/><path d="M10 40l4-3v6zM62 40l-4-3v6z" fill="#7a3b2e"/>')


def payrolls():  # monthly bars, the last below the zero line
    hs = [18, 14, 16, 10, 8, 6, 4]
    return _wrap("#13262f", '<path d="M4 40h64" stroke="#9fb3bf" stroke-width="1.5"/>'
                 + "".join(f'<rect x="{7 + i * 8}" y="{40 - h}" width="6" height="{h}" fill="#5aa0c8"/>' for i, h in enumerate(hs))
                 + '<rect x="63" y="40" width="6" height="9" fill="#ff4b3a"/>'
                 '<path d="M10 52h40" stroke="#ffb52e" stroke-width="3" stroke-dasharray="4 3"/>')


def cell():  # prison bars with a calendar of six months
    return _wrap("#d9d4cc", '<rect x="6" y="8" width="32" height="44" fill="#6b7a88"/>'
                 + "".join(f'<rect x="{9 + i * 7}" y="8" width="2.5" height="44" fill="#2b3550"/>' for i in range(5))
                 + '<rect x="42" y="12" width="26" height="30" rx="2" fill="#fff" stroke="#888"/><rect x="42" y="12" width="26" height="7" fill="#d1361b"/>'
                 + "".join(f'<rect x="{45 + (i % 3) * 7.5}" y="{23 + (i // 3) * 8}" width="5" height="5" fill="#7a3b2e"/>' for i in range(6))
                 + '<rect x="0" y="52" width="72" height="8" fill="#8f877a"/>')


def riot():  # burning barricade, smoke, a line of riot shields
    return _wrap("#e9c9a8", '<path d="M0 46h72v14H0z" fill="#7d6a58"/>'
                 '<circle cx="20" cy="18" r="9" fill="#5a5560" opacity=".8"/><circle cx="28" cy="10" r="7" fill="#6e6a74" opacity=".7"/>'
                 '<path d="M10 46l6-14 4 6 4-10 5 18z" fill="#f26b1d"/><path d="M14 46l3-7 3 4 2-5 3 8z" fill="#ffd34d"/>'
                 '<rect x="6" y="44" width="26" height="5" rx="2" fill="#2b2b2b"/>'
                 + "".join(f'<rect x="{40 + i * 9}" y="28" width="8" height="20" rx="2" fill="#a9c4d8" stroke="#46617a"/>'
                           f'<circle cx="{44 + i * 9}" cy="24" r="3.5" fill="#2b3550"/>' for i in range(3)))


def jet():  # fighter jet trailing smoke over the sea, a small boat below
    return _wrap("#b9d3e6", '<path d="M0 44h72v16H0z" fill="#2f6b8f"/>'
                 '<path d="M8 12q14 6 26 4" fill="none" stroke="#555" stroke-width="5" stroke-linecap="round" opacity=".6"/>'
                 '<g transform="rotate(24 46 22)"><path d="M32 22l26-3 6 3-6 3z" fill="#5c6670"/>'
                 '<path d="M44 21l-6-9h4l8 9zM44 23l-6 9h4l8-9z" fill="#47515a"/></g>'
                 '<path d="M30 20l-4-3 2 6z" fill="#f26b1d"/>'
                 '<path d="M46 50h16l-3 4H49z" fill="#e9e4d8"/><rect x="52" y="45" width="4" height="5" fill="#e9e4d8"/>'
                 '<path d="M2 50q5-3 10 0t10 0" fill="none" stroke="#9cc3dc" stroke-width="1.5"/>')


def storm():  # rain over flooded tents
    return _wrap("#6f7f8f", '<ellipse cx="22" cy="10" rx="18" ry="7" fill="#4a5563"/><ellipse cx="50" cy="8" rx="20" ry="7" fill="#56616f"/>'
                 + "".join(f'<path d="M{6 + i * 7} 18l-3 8" stroke="#cfe0ee" stroke-width="1.4"/>' for i in range(10))
                 + "".join(f'<path d="M{6 + i * 22} 46l10-14 10 14z" fill="#e8e2d2" stroke="#8a826f"/>' for i in range(3))
                 + '<path d="M0 46h72v14H0z" fill="#5f7d8f"/><path d="M0 50q6-3 12 0t12 0 12 0 12 0 12 0 12 0" fill="none" stroke="#a7c3d3" stroke-width="1.5"/>')


SCENES = {"riot": riot, "jet": jet, "storm": storm, "sun": heat, "gavel": court, "down": crash, "stand": witness, "up": rates, "drop": oxygen,
          "flag": mourning, "chair": empty_chair, "ballot": ballot, "split": rift, "bars": payrolls, "cell": cell}
