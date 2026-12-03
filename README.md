# aryan47230.github.io

FPGA & digital design portfolio. Design rules and page inventory live in [DESIGN.md](DESIGN.md).

## Editing

All pages are generated. Don't hand-edit the root `*.html` files.

- Profile, roles, stories metadata and resume bullets: `tools/content.py`
- Story text: `tools/stories.py`
- Media: `media/`
- Layout (head, header, footer, page templates): `tools/build.py`
- Styles: `style.css` · Motion and interaction: `site.js`

Rebuild after any change:

```bash
python tools/build.py
```

The build stamps `style.css?v=<hash>` and `site.js?v=<hash>` into every page so GitHub Pages' 10-minute cache can never pair new HTML with an old stylesheet.
