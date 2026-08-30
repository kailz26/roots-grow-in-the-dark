"""Apply the community-style fixed-background pattern to the listed pages.

For each page:
  1. Add class="page-bg" to <body>.
  2. Insert <div class="page-bg-layer">...<img>...</div><div class="page-bg-overlay">
     right after the closing tag of <div class="crisis-strip">.
  3. Remove any standalone <img class="page-hero-img" ...> element so the
     hero image isn't doubled (fixed background + inline copy).

All the actual styling lives in styles.css under .page-bg / .page-bg-layer /
.page-bg-overlay — this script just does the per-page wiring.
"""
import re
from pathlib import Path

WEBSITE = Path(__file__).resolve().parent.parent

PAGES = {
    'about.html':     'images/community/about.webp',
    'library.html':   'images/community/library.webp',
    'directory.html': 'images/community/australian-business-directory.webp',
    'merch.html':     'images/community/merch.webp',
    'support.html':   'images/community/grow-roots.webp',
}

CRISIS_END_RE = re.compile(r'(<div class="crisis-strip"[\s\S]*?</div>)\s*', re.MULTILINE)
BODY_TAG_RE = re.compile(r'<body(\s+class="([^"]*)")?\s*>')
# Match a self-closing-ish <img class="page-hero-img" ...> across multiple
# lines until the >. Drops the entire tag.
HERO_IMG_RE = re.compile(r'<img\s+class="page-hero-img"[^>]*?>\s*', re.DOTALL)
# directory.html has the hero img nested in a .dir-hero wrapper; drop that
# wrapper too if it becomes empty after we remove the img.
DIR_HERO_WRAP_RE = re.compile(
    r'<div class="dir-hero"[^>]*>\s*</div>\s*', re.DOTALL
)

def bg_block(img_src: str) -> str:
    return (
        '\n<!-- Fixed full-viewport hero background. CSS in styles.css. -->\n'
        '<div class="page-bg-layer" aria-hidden="true">\n'
        f'  <img src="{img_src}" alt="">\n'
        '</div>\n'
        '<div class="page-bg-overlay" aria-hidden="true"></div>\n'
    )

def wire(path: Path, img_src: str) -> tuple[bool, str]:
    text = path.read_text(encoding='utf-8')
    notes = []

    # 1) Add class="page-bg" to <body>.
    m = BODY_TAG_RE.search(text)
    if not m:
        return False, 'no <body> tag'
    existing_classes = m.group(2) or ''
    if 'page-bg' in existing_classes.split():
        notes.append('body already has page-bg')
    else:
        new_classes = (existing_classes + ' page-bg').strip()
        text = text[:m.start()] + f'<body class="{new_classes}">' + text[m.end():]
        notes.append('added body.page-bg')

    # 2) Insert the bg-layer + bg-overlay right after </div> closing the crisis-strip.
    # If the page has no crisis-strip (e.g. library.html), fall back to inserting
    # right after the opening <body> tag instead. Skip if already there.
    if 'page-bg-layer' in text:
        notes.append('bg layers already present')
    else:
        m = CRISIS_END_RE.search(text)
        if m:
            text = text[:m.end()] + bg_block(img_src) + text[m.end():]
            notes.append('inserted bg layers (after crisis-strip)')
        else:
            mb = BODY_TAG_RE.search(text)
            if not mb:
                return False, 'no <body> and no crisis-strip'
            text = text[:mb.end()] + bg_block(img_src) + text[mb.end():]
            notes.append('inserted bg layers (after <body>)')

    # 3) Strip the standalone page-hero-img.
    new_text, n = HERO_IMG_RE.subn('', text)
    if n:
        text = new_text
        notes.append(f'removed {n} hero img')
    # If we removed the img from inside <div class="dir-hero">, drop the now-empty wrapper.
    text, dn = DIR_HERO_WRAP_RE.subn('', text)
    if dn:
        notes.append(f'removed {dn} empty dir-hero wrapper')

    path.write_text(text, encoding='utf-8')
    return True, '; '.join(notes)

if __name__ == '__main__':
    for name, img in PAGES.items():
        p = WEBSITE / name
        if not p.exists():
            print(f'SKIP {name}: not found')
            continue
        ok, info = wire(p, img)
        status = 'OK ' if ok else 'FAIL'
        print(f'{status} {name}  ({info})')
