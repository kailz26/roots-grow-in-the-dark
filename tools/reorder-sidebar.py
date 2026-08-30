"""Reorder the sidebar nav across every public page.

New order, per Kayla:
  1. Business Directory  (moved up — sits under COMMUNITY TRADE logo)
  2. Home
  3. Library
  4. System Maps
  5. Merch
  6. About  (moved to the bottom)

Preserves the `active` class on whichever item the page currently marks active.
"""
import re
from pathlib import Path

WEBSITE = Path(__file__).resolve().parent.parent

PAGES = [
    'about.html', 'action.html', 'cluster.html', 'community-guidelines.html',
    'companion.html', 'doc.html', 'forms.html', 'free-pathways.html',
    'index.html', 'join.html', 'library.html', 'merch.html', 'search.html',
    'signup.html', 'support.html', 'system-maps.html', 'terms-trade.html',
    'trade-join.html',
]

# Build the new nav lines in the desired order. The {act_<key>} placeholders
# will be replaced with ' active' or '' depending on which page the file is for.
NEW_TEMPLATES = {
    'directory':  '<a href="directory.html" class="nav-item{act_directory}"><img src="images/community/australian-business-directory.webp" class="nav-img" alt="" loading="lazy">Business Directory</a>',
    'home':       '<a href="index.html" class="nav-item{act_home}"><img src="images/community/home.webp" class="nav-img" alt="" loading="lazy">Home</a>',
    'library':    '<a href="library.html" class="nav-item{act_library}"><img src="images/community/library.webp" class="nav-img" alt="" loading="lazy">Library</a>',
    'system-maps':'<a href="system-maps.html" class="nav-item{act_system-maps}"><img src="images/community/system-map.webp" class="nav-img" alt="" loading="lazy">System Maps</a>',
    'merch':      '<a href="merch.html" class="nav-item{act_merch}"><img src="images/community/merch.webp" class="nav-img" alt="" loading="lazy">Merch</a>',
    'about':      '<a href="about.html" class="nav-item{act_about}"><img src="images/community/about.webp" class="nav-img" alt="" loading="lazy">About</a>',
}
NEW_ORDER = ['home', 'directory', 'library', 'system-maps', 'merch', 'about']

# Match the whole existing nav block. Current state after the first reorder
# is directory → home → library → system-maps → merch → about. Capture the
# leading indent so the replacement matches it.
BLOCK_RE = re.compile(
    r'(?P<indent>[ \t]*)<a href="directory\.html"[^>]*class="nav-item[^"]*"[^>]*>.*?Business Directory</a>\s*'
    r'[ \t]*<a href="index\.html"[^>]*>.*?Home</a>\s*'
    r'[ \t]*<a href="library\.html"[^>]*>.*?Library</a>\s*'
    r'[ \t]*<a href="system-maps\.html"[^>]*>.*?System Maps</a>\s*'
    r'[ \t]*<a href="merch\.html"[^>]*>.*?Merch</a>\s*'
    r'[ \t]*<a href="about\.html"[^>]*>.*?About</a>',
    re.DOTALL
)

# Detect which page is currently marked active in a file.
ACTIVE_RE = re.compile(r'<a href="([^"]+)\.html"[^>]*class="nav-item active"')

def reorder(file_path: Path) -> tuple[bool, str]:
    text = file_path.read_text(encoding='utf-8')
    m = BLOCK_RE.search(text)
    if not m:
        return False, 'no nav block matched'
    indent = m.group('indent')

    # Figure out which page is active in THIS file (could be any of them, or none).
    active_match = ACTIVE_RE.search(m.group(0))
    active_slug = None
    if active_match:
        href = active_match.group(1)
        # Map href stem → our key
        href_to_key = {
            'index': 'home', 'about': 'about', 'library': 'library',
            'directory': 'directory', 'system-maps': 'system-maps',
            'merch': 'merch',
        }
        active_slug = href_to_key.get(href)

    # Format each line with the right active marker and indent.
    fmt_args = {f'act_{k}': (' active' if k == active_slug else '') for k in NEW_TEMPLATES}
    new_lines = []
    for key in NEW_ORDER:
        new_lines.append(indent + NEW_TEMPLATES[key].format(**fmt_args))
    new_block = '\n'.join(new_lines)

    new_text = text[:m.start()] + new_block + text[m.end():]
    file_path.write_text(new_text, encoding='utf-8')
    return True, f'active={active_slug}'

if __name__ == '__main__':
    for name in PAGES:
        p = WEBSITE / name
        if not p.exists():
            print(f'SKIP {name}: not found')
            continue
        ok, info = reorder(p)
        status = 'OK ' if ok else 'FAIL'
        print(f'{status} {name}  ({info})')
