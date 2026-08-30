"""
Remove the "Join the Roots" topbar button from non-community pages.
Community pages keep the button — that's where membership actually means something.
"""
import os
import re

# Pages where the Join button STAYS
COMMUNITY_PAGES = {
    'community.html', 'join.html', 'trade-join.html', 'listing.html',
    'pay.html', 'signup.html', 'login.html',
    'member-dashboard.html', 'host-dashboard.html', 'profile.html',
}

# Match the whole <a href="signup.html" class="btn">...Join the Roots...</a> block
# Generous whitespace + handles the SVG inside
BTN_PATTERN = re.compile(
    r'\s*<a\s+href="signup\.html"\s+class="btn">\s*'
    r'<svg[^>]*>.*?</svg>\s*'
    r'Join the Roots\s*'
    r'</a>',
    re.S | re.I
)

# Walk every .html file in the project (excluding OLD-backup files)
files_changed = []
files_kept = []
for root, dirs, files in os.walk('.'):
    if 'node_modules' in root or '.git' in root: continue
    for f in files:
        if not f.endswith('.html'): continue
        if 'OLD-backup' in f: continue
        path = os.path.join(root, f).replace(os.sep, '/')
        # Skip community pages (button stays)
        if f in COMMUNITY_PAGES:
            files_kept.append(path)
            continue
        try:
            with open(path, encoding='utf-8') as fh: t = fh.read()
        except Exception:
            continue
        new = BTN_PATTERN.sub('', t)
        if new != t:
            with open(path, 'w', encoding='utf-8') as fh: fh.write(new)
            files_changed.append(path)

print(f'Removed Join button from {len(files_changed)} files:')
for p in files_changed: print(f'  {p}')
print(f'\nKept Join button on {len(files_kept)} community pages:')
for p in files_kept: print(f'  {p}')
