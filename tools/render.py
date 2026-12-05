"""Build src/page.html and screenshot it at 1024x1024. Usage: python3 tools/render.py [out.png]

Also prints any element whose text overflows and the footer's bottom edge (must stay <= 1016 px)."""
import subprocess
import sys
from pathlib import Path
from playwright.sync_api import sync_playwright

root = Path(__file__).resolve().parent.parent
page_html = root / "src" / "page.html"
out = Path(sys.argv[1]) if len(sys.argv) > 1 else root / "entry.png"
subprocess.run([sys.executable, str(root / "src" / "build.py"), str(page_html)], check=True)

with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width": 1024, "height": 1024})
    pg.goto(page_html.as_uri())
    pg.wait_for_timeout(300)
    pg.screenshot(path=str(out))
    print("overflow:", pg.evaluate("""[...document.querySelectorAll('.p, .p p, .p h2, .why, .tag, .src, .also li, .check, .dek, .num span, .box, .tl')]
        .filter(el => el.scrollHeight > el.clientHeight + 1 || el.scrollWidth > el.clientWidth + 1)
        .map(el => el.className + ': ' + el.innerText.slice(0, 40))"""))
    bottom = pg.evaluate("document.querySelector('footer').getBoundingClientRect().bottom")
    print("footer bottom:", bottom, "OK" if bottom <= 1016 else "TOO LOW")
    b.close()
print("wrote", out)
