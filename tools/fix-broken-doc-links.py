"""Fix broken doc.html?d=SLUG links that reference docs by the wrong slug.
Each ALIASES entry maps a broken slug -> the canonical slug that actually exists.
Also handles free-pathways which is a page, not a doc."""
import os, re

SKIP_DIRS = {'.git', 'node_modules', 'tools', 'supabase', '__pycache__', 'MIND MAPS'}

ALIASES = {
    'legal-aid-clc': 'legal-aid',
    'ombudsmen-navigator': 'ombudsmen',
    'dva-veterans': 'veterans-affairs',
    'dva': 'veterans-affairs',
    'tga': 'tga-pharmacovigilance',
    'pbs-pharmaceuticals': 'pbs',
    'migration': 'migration-system',
    'murray-darling': 'murray-darling-water',
}

# Page (not doc) — needs different replacement
PAGE_REDIRECTS = {
    'free-pathways': 'free-pathways.html',
}

count_alias = 0
count_page = 0
files_changed = set()

for root, dirs, files in os.walk('.'):
    dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
    for f in files:
        if not (f.endswith('.html') or f.endswith('.js')): continue
        if 'OLD-backup' in f: continue
        path = os.path.join(root, f)
        try:
            with open(path, encoding='utf-8') as fh: t = fh.read()
        except: continue
        original = t

        # Alias fixes: doc.html?d=BAD -> doc.html?d=GOOD
        for bad, good in ALIASES.items():
            pattern = r'doc\.html\?d=' + re.escape(bad) + r'(?![a-z0-9-])'
            new_t, n = re.subn(pattern, f'doc.html?d={good}', t)
            if n > 0:
                t = new_t
                count_alias += n
                files_changed.add(path)

        # Page redirects: doc.html?d=PAGE -> PAGE.html
        for bad, page in PAGE_REDIRECTS.items():
            pattern = r'doc\.html\?d=' + re.escape(bad) + r'(?![a-z0-9-])'
            new_t, n = re.subn(pattern, page, t)
            if n > 0:
                t = new_t
                count_page += n
                files_changed.add(path)

        if t != original:
            with open(path, 'w', encoding='utf-8') as fh: fh.write(t)

print(f'Alias fixes applied: {count_alias}')
print(f'Page redirects applied: {count_page}')
print(f'Files updated: {len(files_changed)}')
