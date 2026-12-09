# FamBam Wrapped 2026

Each family member's Wrapped 2026 page, served with GitHub Pages at `/<name>/`.

Pages: `jake/`, `dad/`, `mum/`, `brooke/`, `skye/`, `flynn/`, `kyra/`.

To update after a rebuild, put the latest `<name>.html` files in one folder and run
`python3 tools/sync_pages.py <that folder> .` — it copies each to `<name>/index.html`
and points the "Everyone's Wrapped" links at the pages on this site.
