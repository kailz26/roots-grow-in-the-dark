"""Tighten the crisis strip labels sitewide:
- 'Police (non-urgent)' -> 'Police'
- '1800RESPECT 1800 737 732' -> '1800 737 732' (label says 'Family violence', the brand is redundant)
"""
import os

SKIP_DIRS = {'.git', 'node_modules', 'tools', 'supabase', '__pycache__', 'MIND MAPS'}

REPLACEMENTS = [
    ('<span class="crisis-label">Police (non-urgent)</span>131 444',
     '<span class="crisis-label">Police</span>131 444'),
    ('<span class="crisis-label">Family violence</span>1800RESPECT 1800 737 732',
     '<span class="crisis-label">Family violence</span>1800 737 732'),
]

updated = 0
for root, dirs, files in os.walk('.'):
    dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
    for f in files:
        if not f.endswith('.html'): continue
        if f.endswith('-OLD-backup.html'): continue
        path = os.path.join(root, f)
        with open(path, 'r', encoding='utf-8') as fh:
            html = fh.read()
        new_html = html
        for old, new in REPLACEMENTS:
            new_html = new_html.replace(old, new)
        if new_html != html:
            with open(path, 'w', encoding='utf-8') as fh:
                fh.write(new_html)
            updated += 1

print(f'Tightened crisis strip labels in {updated} files')
