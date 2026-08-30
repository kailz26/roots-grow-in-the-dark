"""Build a clean Cloudflare Pages upload zip of the website.
Run from the website root. Output goes to ../rgitd-deploy-YYYYMMDD.zip"""
import os
import sys
import zipfile

# Output: caller passes a timestamp string (we can't use Date.now in this harness)
if len(sys.argv) < 2:
    print('Usage: python tools/build-zip.py <stamp>   e.g. 2026-06-19')
    sys.exit(1)
stamp = sys.argv[1]

OUT = f'../rgitd-deploy-{stamp}.zip'

# Write version.json so the site can show visitors when it was last updated.
# member-layer.js reads this and puts a quiet "Site updated <date>" line in
# every footer. Refreshes automatically on every build - no manual upkeep.
import re as _re
import json as _json
_m = _re.search(r'(\d{4})-(\d{2})-(\d{2})', stamp)
if _m:
    _months = ['January', 'February', 'March', 'April', 'May', 'June', 'July',
               'August', 'September', 'October', 'November', 'December']
    _y, _mo, _d = int(_m.group(1)), int(_m.group(2)), int(_m.group(3))
    _display = f'{_d} {_months[_mo - 1]} {_y}'
    with open('version.json', 'w', encoding='utf-8') as _f:
        _json.dump({'version': stamp, 'date': _m.group(0), 'display': _display}, _f)
    print(f'Stamped version.json: {_display} ({stamp})')

EXCLUDE_DIRS = {'.git', 'node_modules', 'tools', 'supabase', '__pycache__', 'MIND MAPS'}
EXCLUDE_SUFFIX = ('.py', '-OLD-backup.html', '.sql')
EXCLUDE_NAMES = {
    'index-NEW.html',   # old draft with dead links; kept on disk, never deployed
    'link-audit.json',
    'link-health-results.json',
    'link-health-report.md',
    'docs-manifest-raw.json',
    'company-mentions-audit.md',
    'README.md',
    'CLUSTERS.md',
    # internal setup docs - never ship these, they'd be publicly readable
    # at rootsgrowinthedark.org/<name> once the site is live
    'YOUR-CHECKLIST.md',
    'STRIPE-SETUP.md',
    'TODO-phase1-and-phase3-setup.md',
    'EMAIL-CODE-SETUP.md',
    'DOC-STYLE-GUIDE.md',
    'ROOTS-DOC-LIST.txt',
    '_debug.py',
    '.DS_Store',
    'Thumbs.db',
}

count = 0
total_bytes = 0
with zipfile.ZipFile(OUT, 'w', zipfile.ZIP_DEFLATED, compresslevel=6) as zf:
    for root, dirs, files in os.walk('.'):
        # prune excluded dirs in-place
        dirs[:] = [d for d in dirs if d not in EXCLUDE_DIRS]
        for f in files:
            if f in EXCLUDE_NAMES: continue
            if any(f.endswith(s) for s in EXCLUDE_SUFFIX): continue
            full = os.path.join(root, f)
            # forward-slash relative arcname (Cloudflare-friendly)
            arc = os.path.relpath(full, '.').replace(os.sep, '/')
            zf.write(full, arc)
            count += 1
            total_bytes += os.path.getsize(full)

zip_bytes = os.path.getsize(OUT)
print(f'Wrote {OUT}')
print(f'  {count} files')
print(f'  source bytes: {total_bytes:,}')
print(f'  zip bytes:    {zip_bytes:,}  ({zip_bytes / 1024 / 1024:.2f} MB)')
