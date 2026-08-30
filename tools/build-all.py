"""Run the full library/search rebuild pipeline in one command."""
import subprocess
import sys

steps = [
    ('Extract titles + leads from content/',  'tools/build-manifest.py'),
    ('Assign clusters + life events',         'tools/assign-clusters.py'),
    ('Merge with existing library.html',      'tools/merge-existing.py'),
    ('Generate new library.html',             'tools/build-library.py'),
    ('Generate new search.html',              'tools/build-search.py'),
    ('Generate new cluster.html',             'tools/build-cluster.py'),
    ('Sync doc.html DOCS index (all slugs)',  'tools/sync-doc-index.py'),
]

for label, script in steps:
    print(f'\n=== {label} ===')
    r = subprocess.run([sys.executable, script])
    if r.returncode != 0:
        print(f'  FAILED: {script}')
        sys.exit(1)

print('\nDone. library.html and search.html rebuilt.')
print('Open library.html in a browser to verify.')
