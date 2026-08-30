"""Inject <script src='safety.js'> into every HTML page that doesn't already
have it. Idempotent. Run from website root."""
import os, re

INSERT = '<script src="safety.js"></script>'
SKIP_DIRS = {'.git', 'node_modules', 'tools', 'supabase', '__pycache__', 'MIND MAPS', 'docs'}

def relpath_depth(path):
    """How deep is this file relative to root? Used for /assets/... vs ../assets/..."""
    # not needed - safety.js sits at root; any deeper file uses ../safety.js
    parts = os.path.relpath(path, '.').replace(os.sep, '/').split('/')
    return len(parts) - 1  # depth 0 = root

def file_insert(path):
    with open(path, 'r', encoding='utf-8') as f:
        html = f.read()

    if 'safety.js' in html:
        return False  # already present

    # Build the script tag with correct relative path
    depth = relpath_depth(path)
    src = ('../' * depth) + 'safety.js' if depth else 'safety.js'
    tag = f'<script src="{src}"></script>'

    # Insert just before </body>. Fall back to end of file.
    new_html, n = re.subn(r'</body>', tag + '\n</body>', html, count=1, flags=re.IGNORECASE)
    if n == 0:
        new_html = html + '\n' + tag + '\n'

    with open(path, 'w', encoding='utf-8') as f:
        f.write(new_html)
    return True

count_updated = 0
count_skipped = 0
for root, dirs, files in os.walk('.'):
    dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
    for f in files:
        if not f.endswith('.html'): continue
        if f.endswith('-OLD-backup.html'): continue
        if file_insert(os.path.join(root, f)):
            count_updated += 1
        else:
            count_skipped += 1

print(f'Injected safety.js into {count_updated} HTML files')
print(f'Skipped (already present): {count_skipped}')
