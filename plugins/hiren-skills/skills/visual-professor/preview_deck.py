#!/usr/bin/env python3
"""Contact sheets of a Slides deck's local files, for a layout check before hand-over.

    python3 preview_deck.py <deck folder holding project/> <output folder> [path to Chrome]

Writes sheet1.png, sheet2.png, ... (four slides an image, half size). Connectors,
diamonds and icons are drawn by a small stand-in script; animations are frozen at
their end state. Needs only the Python standard library and a Chrome or Chromium.
"""
import json
import pathlib
import shutil
import subprocess
import sys

BASE = """* { margin: 0 } body { font: 32px/1.2 sans-serif; background: #888 }
section { width: 1920px !important; height: 1080px !important; overflow: hidden !important; box-sizing: border-box !important; position: relative; isolation: isolate }
aside { display: none !important }
h1 { font-size: 96px; font-weight: 600 } h2 { font-size: 64px; font-weight: 600 } h3 { font-size: 44px; font-weight: 600 }
p, li, h1, h2, h3, td, th { overflow-wrap: break-word; text-wrap: pretty }
table { width: 100%; border-collapse: separate; border-spacing: 0; border: solid #0003; border-width: 2px 0 0 2px }
th, td { padding: .35em .6em; text-align: left; border: solid #0003; border-width: 0 2px 2px 0 }
x-shape, x-icon, x-embed { display: block }
x-connector { border: 0 !important }
* { animation: none !important }
.cell { width: 960px; height: 540px; overflow: hidden; float: left } .cell > section { transform: scale(.5); transform-origin: 0 0 }
"""

STAND_INS = """
for (const c of document.querySelectorAll('x-connector')) {
  const g = n => parseFloat(c.getAttribute(n)); const x1 = g('x1'), y1 = g('y1'), x2 = g('x2'), y2 = g('y2'); if (isNaN(x1)) continue;
  const cs = getComputedStyle(c); const col = cs.color; const w = parseFloat(c.style.borderWidth || cs.getPropertyValue('border-top-width')) || 2;
  const dashed = (c.className + ' ' + (c.getAttribute('style') || '')).match(/dash|reply|life|optional/) ? '10 8' : '';
  const r = c.getAttribute('route'); let pts = [[x1, y1], [x2, y2]];
  if (r === 'vh') pts = [[x1, y1], [x1, y2], [x2, y2]]; if (r === 'hv') pts = [[x1, y1], [x2, y1], [x2, y2]];
  const s = document.createElementNS('http://www.w3.org/2000/svg', 'svg');
  s.setAttribute('style', 'position:absolute;left:0;top:0;overflow:visible;pointer-events:none'); s.setAttribute('width', 1); s.setAttribute('height', 1);
  const head = c.getAttribute('head') !== 'none';
  const [ax, ay] = pts[pts.length - 2], [bx, by] = pts[pts.length - 1]; const a = Math.atan2(by - ay, bx - ax); const h = 4 * Math.max(w, 2);
  s.innerHTML = `<polyline points="${pts.map(p => p.join(',')).join(' ')}" fill="none" stroke="${col}" stroke-width="${Math.max(w, 2)}" stroke-dasharray="${dashed}"/>` +
    (head ? `<polygon points="${bx},${by} ${bx - h * Math.cos(a - 0.45)},${by - h * Math.sin(a - 0.45)} ${bx - h * Math.cos(a + 0.45)},${by - h * Math.sin(a + 0.45)}" fill="${col}"/>` : '');
  c.parentElement.insertBefore(s, c);
}
for (const x of document.querySelectorAll('x-shape[kind=diamond]')) { x.style.clipPath = 'polygon(50% 0,100% 50%,50% 100%,0 50%)'; x.style.background = '#e9e4d6'; }
for (const x of document.querySelectorAll('x-icon')) x.style.background = 'currentColor';
"""

CHROMES = [
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "/Applications/Chromium.app/Contents/MacOS/Chromium",
    "/Applications/Brave Browser.app/Contents/MacOS/Brave Browser",
]


def main() -> None:
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    deck = pathlib.Path(sys.argv[1]).resolve() / "project"
    out = pathlib.Path(sys.argv[2]).resolve()
    out.mkdir(parents=True, exist_ok=True)
    chrome = sys.argv[3] if len(sys.argv) > 3 else next(
        (c for c in CHROMES if pathlib.Path(c).exists()), shutil.which("chromium") or shutil.which("google-chrome"))
    if not chrome:
        sys.exit("No Chrome or Chromium found; pass its path as the third argument.")
    index = json.loads((deck / "deck.json").read_text())
    fonts = "".join(f'<link rel="stylesheet" href="{f["href"]}">' for f in index.get("faces", {}).values() if f.get("href"))
    shutil.copyfile(deck / "deck.css", out / "deck.css")
    order = [i for i in index["order"] if (deck / "slides" / f"{i}.html").exists()]
    for n in range(0, len(order), 4):
        cells = "".join(f'<div class="cell">{(deck / "slides" / f"{i}.html").read_text()}</div>' for i in order[n:n + 4])
        page = out / f"sheet{n // 4 + 1}.html"
        page.write_text(f'<!doctype html><meta charset="utf-8">{fonts}<style>{BASE}</style>'
                        f'<link rel="stylesheet" href="deck.css">{cells}<script>{STAND_INS}</script>')
        png = page.with_suffix(".png")
        subprocess.run([chrome, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--virtual-time-budget=6000",
                        "--window-size=1920,1080", f"--screenshot={png}", page.as_uri()],
                       check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        print(png)


if __name__ == "__main__":
    main()
