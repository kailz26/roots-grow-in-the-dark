"""Audit every doc.html?d=<slug> reference across the site and report
which slugs have no matching content/<slug>.js file."""
import os
import re

CONTENT_DIR = 'content'
EXCLUDE_DIRS = {'.git', 'node_modules', 'tools', 'supabase', 'MIND MAPS', '__pycache__'}

existing = {f[:-3] for f in os.listdir(CONTENT_DIR) if f.endswith('.js')}
print(f'Existing docs on disk: {len(existing)}')

ref_re = re.compile(r'doc\.html\?d=([a-z0-9_-]+)', re.IGNORECASE)
refs = {}
for root, dirs, files in os.walk('.'):
    dirs[:] = [d for d in dirs if d not in EXCLUDE_DIRS]
    for f in files:
        if not f.endswith(('.html', '.js')):
            continue
        if f.endswith('-OLD-backup.html'):
            continue
        p = os.path.join(root, f)
        try:
            with open(p, encoding='utf-8') as fh:
                text = fh.read()
        except Exception:
            continue
        for slug in set(ref_re.findall(text)):
            refs.setdefault(slug.lower(), []).append(p.replace(os.sep, '/'))

broken = {s: srcs for s, srcs in refs.items() if s not in existing}
print(f'Total unique slugs referenced: {len(refs)}')
print(f'Broken (no matching .js):     {len(broken)}')
if broken:
    print()
    for slug, srcs in sorted(broken.items()):
        print(f'  {slug:40s}  refs: {len(srcs)}  first: {srcs[0]}')
