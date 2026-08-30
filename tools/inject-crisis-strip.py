"""
Inject the crisis strip HTML right after the opening <body> tag on every page.
Idempotent — won't double-inject if the strip is already there.
"""
import os
import re

STRIP = (
    '\n<div class="crisis-strip" role="region" aria-label="Crisis support contacts">'
    '\n  <a href="tel:000" class="crisis-link"><span class="crisis-label">In danger</span>000</a>'
    '\n  <span class="crisis-sep">&middot;</span>'
    '\n  <a href="tel:131444" class="crisis-link"><span class="crisis-label">Police</span>131 444</a>'
    '\n  <span class="crisis-sep">&middot;</span>'
    '\n  <a href="tel:131114" class="crisis-link"><span class="crisis-label">Mental health</span>Lifeline 13 11 14</a>'
    '\n  <span class="crisis-sep">&middot;</span>'
    '\n  <a href="tel:1800737732" class="crisis-link"><span class="crisis-label">Family violence</span>1800 737 732</a>'
    '\n</div>\n'
)

BODY_RE = re.compile(r'(<body[^>]*>)', re.I)
SKIP_DIRS = {'node_modules', '.git', 'tools', '__pycache__'}
SKIP_NAMES = {'OLD-backup'}

changed = []
skipped = []
for root, dirs, files in os.walk('.'):
    dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
    for f in files:
        if not f.endswith('.html'):
            continue
        if 'OLD-backup' in f:
            continue
        path = os.path.join(root, f).replace(os.sep, '/')
        try:
            with open(path, encoding='utf-8') as fh:
                t = fh.read()
        except Exception:
            continue
        if 'class="crisis-strip"' in t:
            skipped.append((path, 'already has strip'))
            continue
        m = BODY_RE.search(t)
        if not m:
            skipped.append((path, 'no <body> tag'))
            continue
        new = t[:m.end()] + STRIP + t[m.end():]
        with open(path, 'w', encoding='utf-8') as fh:
            fh.write(new)
        changed.append(path)

print(f'Injected crisis strip into {len(changed)} files:')
for p in changed:
    print(f'  {p}')
if skipped:
    print(f'\nSkipped {len(skipped)} files:')
    for p, why in skipped:
        print(f'  {p} -- {why}')
