#!/usr/bin/env python3
"""Build one local HTML page from a Slides deck folder and report overflow.

Usage: python3 preview_deck.py <deck-root> <out.html> [--bottom 920] [--right 1792]

<deck-root> holds project/deck.json, project/deck.css and project/slides/*.html.
Open the page in a browser. Its first lines and the tab title say which slides
have content below the safe area, past the right margin, or text wider than its
box. Custom shapes, connectors and uploaded pictures are not drawn here. Animations
are switched off so every slide is measured in its finished state.
"""
import argparse
import json
import pathlib

BASE_CSS = """* { margin: 0 } body { font: 32px/1.2 sans-serif; background: #444 }
*, *::before, *::after { animation: none !important; transition: none !important }
#report { position: sticky; top: 0; background: #111; color: #eee; font: 16px/1.4 monospace; padding: 12px; white-space: pre-wrap; max-height: 40vh; overflow: auto }
body > section { width: %(width)spx !important; height: 1080px !important; overflow: hidden !important; box-sizing: border-box !important; position: relative; isolation: isolate; margin-bottom: 20px }
aside { display: none !important }
h1 { font-size: 96px; font-weight: 600 } h2 { font-size: 64px; font-weight: 600 } h3 { font-size: 44px; font-weight: 600 }
p, li, h1, h2, h3, td, th { overflow-wrap: break-word }
table { width: 100%%; border-collapse: separate; border-spacing: 0; border: solid #0003; border-width: 2px 0 0 2px }
th, td { padding: .35em .6em; text-align: left; border: solid #0003; border-width: 0 2px 2px 0 }
x-shape, x-icon, x-embed { display: block }"""

REPORT_JS = """
window.addEventListener('load', async () => {
  try { await document.fonts.ready } catch (e) {}
  await new Promise(r => setTimeout(r, 1800));
  const BOTTOM = %(bottom)d, RIGHT = %(right)d, rows = [];
  for (const s of document.querySelectorAll('body > section')) {
    const r = s.getBoundingClientRect(); let low = 0, lowWho = '', far = 0; const wide = [];
    for (const el of s.querySelectorAll('*')) {
      if (el.tagName === 'ASIDE') continue;
      const b = el.getBoundingClientRect(); if (!b.width && !b.height) continue;
      const bottom = Math.round(b.bottom - r.top), right = Math.round(b.right - r.left);
      if (bottom > low) { low = bottom; lowWho = (el.textContent || '').trim().slice(0, 40); }
      if (right > far) far = right;
      if (['P', 'H1', 'H2', 'H3', 'TD', 'TH', 'LI'].includes(el.tagName) && el.clientWidth > 0 && el.scrollWidth > el.clientWidth + 2) wide.push((el.textContent || '').trim().slice(0, 30));
    }
    const problems = [];
    if (low > BOTTOM) problems.push('runs to ' + low + ' px down (limit ' + BOTTOM + ') at "' + lowWho + '"');
    if (far > RIGHT) problems.push('runs to ' + far + ' px across (limit ' + RIGHT + ')');
    if (wide.length) problems.push('text wider than its box: ' + wide.join(' | '));
    rows.push({ id: s.id, problems });
  }
  const bad = rows.filter(r => r.problems.length);
  const head = bad.length ? 'OVERFLOW in ' + bad.length + ' of ' + rows.length + ' slides' : 'OK: all ' + rows.length + ' slides fit';
  document.title = head;
  document.getElementById('report').textContent = head + '\\n' + rows.map(r => r.id + ': ' + (r.problems.join('; ') || 'fits')).join('\\n');
});
"""


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument('deck_root')
    parser.add_argument('out')
    parser.add_argument('--bottom', type=int, default=920, help='lowest allowed pixel (952 without a footer line)')
    parser.add_argument('--right', type=int, default=None, help='rightmost allowed pixel (default: slide width minus 128)')
    args = parser.parse_args()

    deck = pathlib.Path(args.deck_root)
    index = json.loads((deck / 'project/deck.json').read_text())
    width = 1440 if index.get('size') == '4:3' else 1920
    right = args.right or width - 128
    shared = ''.join((deck / path).read_text() for path in index.get('format', {}).get('shared', []) if (deck / path).exists())
    fonts = ''.join(f'<link rel="stylesheet" href="{face["href"]}">' for face in index.get('faces', {}).values() if 'href' in face)
    slides = ''.join((deck / f'project/slides/{slide}.html').read_text() for slide in index['order'])

    page = (
        '<!doctype html><meta charset="utf-8"><title>checking…</title>' + fonts
        + '<style>' + BASE_CSS % {'width': width} + '</style><style>' + shared + '</style>'
        + '<body><pre id="report">checking…</pre>' + slides
        + '<script>' + REPORT_JS % {'bottom': args.bottom, 'right': right} + '</script></body>'
    )
    pathlib.Path(args.out).write_text(page)
    print(f'{len(index["order"])} slides written to {args.out}')


if __name__ == '__main__':
    main()
