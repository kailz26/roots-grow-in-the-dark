"""Add Police Assistance Line (131 444) to the crisis strip in every HTML page.
Replaces the current 3-link strip with a 4-link strip. Idempotent — won't double-add."""
import os, re

SKIP_DIRS = {'.git', 'node_modules', 'tools', 'supabase', '__pycache__', 'MIND MAPS'}

OLD_STRIP_PATTERNS = [
    # Two known variants — with and without &middot; encoding
    re.compile(
        r'<div class="crisis-strip" role="region" aria-label="Crisis support contacts">\s*'
        r'<a href="tel:000" class="crisis-link"><span class="crisis-label">In danger</span>000</a>\s*'
        r'<span class="crisis-sep">&middot;</span>\s*'
        r'<a href="tel:131114" class="crisis-link"><span class="crisis-label">Mental health</span>Lifeline 13 11 14</a>\s*'
        r'<span class="crisis-sep">&middot;</span>\s*'
        r'<a href="tel:1800737732" class="crisis-link"><span class="crisis-label">Family violence</span>1800RESPECT 1800 737 732</a>\s*'
        r'</div>',
        re.MULTILINE
    ),
]

NEW_STRIP = '''<div class="crisis-strip" role="region" aria-label="Crisis support contacts">
  <a href="tel:000" class="crisis-link"><span class="crisis-label">In danger</span>000</a>
  <span class="crisis-sep">&middot;</span>
  <a href="tel:131444" class="crisis-link"><span class="crisis-label">Police (non-urgent)</span>131 444</a>
  <span class="crisis-sep">&middot;</span>
  <a href="tel:131114" class="crisis-link"><span class="crisis-label">Mental health</span>Lifeline 13 11 14</a>
  <span class="crisis-sep">&middot;</span>
  <a href="tel:1800737732" class="crisis-link"><span class="crisis-label">Family violence</span>1800RESPECT 1800 737 732</a>
</div>'''

count_updated = 0
count_already_done = 0
count_no_match = 0

for root, dirs, files in os.walk('.'):
    dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
    for f in files:
        if not f.endswith('.html'): continue
        if f.endswith('-OLD-backup.html'): continue
        path = os.path.join(root, f)
        with open(path, 'r', encoding='utf-8') as fh:
            html = fh.read()
        if 'tel:131444' in html:
            count_already_done += 1
            continue
        replaced = False
        for pat in OLD_STRIP_PATTERNS:
            new_html, n = pat.subn(NEW_STRIP, html, count=1)
            if n > 0:
                html = new_html
                replaced = True
                break
        if replaced:
            with open(path, 'w', encoding='utf-8') as fh:
                fh.write(html)
            count_updated += 1
        elif 'crisis-strip' in html:
            count_no_match += 1

print(f'Updated: {count_updated}')
print(f'Already had police line: {count_already_done}')
print(f'Crisis strip present but pattern didn\'t match: {count_no_match}')
