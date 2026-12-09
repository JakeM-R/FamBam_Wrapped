#!/usr/bin/env python3
"""Copy built Wrapped pages into the site: SRC/<name>.html -> <name>/index.html.

Links between pages that point at the old claude.ai artifacts are rewritten
to the matching page on this site.
Usage: sync_pages.py SRC_DIR [SITE_DIR]
"""
import sys
from pathlib import Path

ARTIFACTS = {
    'jake': 'WCddX3Mawp4nvccbw5VYFS', 'dad': '9RbXJnio2ZRcdR2UBHZWZN',
    'mum': 'NRjbf7T7FvxvzXWTuQEB3L', 'brooke': 'UwpfAxP4zRZvgijgDi8ehK',
    'skye': 'PieBoYKhBuqSX2d82n1Ft2', 'flynn': 'N8K9oA28z26CwTQVpnaYfr',
    'kyra': 'RTJN1AWyqFBcv9pcYY2gj9',
}
NOINDEX = '<meta name="robots" content="noindex,nofollow">'

def main(src, site='.'):
    src, site = Path(src), Path(site)
    for page in sorted(src.glob('*.html')):
        name = page.stem.lower()
        html = page.read_text()
        for other, aid in ARTIFACTS.items():
            html = html.replace(f'https://claude.ai/artifact/{aid}', f'../{other}/')
        html = html.replace(' target="_blank" rel="noopener"', '')
        # Jake's hand-made page lists the others as "soon": link them on the site.
        html = html.replace(
            "${n}${n==='Jake'?'':' · soon'}</span>`)",
            "${n}${n==='Jake'?'':' →'}</span>`).map((h,i)=>i?`<a href=\"../${['jake','dad','mum','brooke','skye','flynn','kyra'][i]}/\" style=\"color:inherit;text-decoration:none\">${h}</a>`:h)")
        # The wrap slide holds the Everyone's Wrapped links: keep it above the tap zones.
        import re
        m = re.search(r'<section class="slide([^"]*)"([^>]*)>(?:(?!<section).)*?id="ppl"', html, re.S)
        if m and 'interactive' not in m.group(1):
            html = html[:m.start()] + html[m.start():m.end()].replace(f'class="slide{m.group(1)}"', f'class="slide{m.group(1)} interactive"', 1) + html[m.end():]
        if NOINDEX not in html:
            html = html.replace('<meta charset="utf-8">', '<meta charset="utf-8">\n' + NOINDEX, 1)
        out = site / name / 'index.html'
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(html)
        print(f'{name}/index.html', 'leftover artifact links:', html.count('claude.ai/artifact'))

if __name__ == '__main__':
    main(*sys.argv[1:3])
