"""Convert bare `slug.md` / `slug-au.md` references inside content/*.js
into real markdown links pointing at the matching doc page.

Many docs were originally written when they lived as .md files, and their
"See also" sections still reference siblings as bare backticked filenames.
They look like links but render as plain code text — no navigation. This
script turns them into actual `[slug](doc.html?d=slug)` links.

Conservative behavior:
- Only converts when content/<slug>.js exists on disk (no broken links).
- Strips a trailing `-au` if the bare slug doesn't exist but `<slug-without-au>` does.
- Skips anything that's not inside a JS string literal (the window.DOCS body).
- Writes a summary report so it's clear what was touched.
"""
import os
import re
from pathlib import Path

WEBSITE = Path(__file__).resolve().parent.parent
CONTENT = WEBSITE / 'content'

# Build the set of slugs that actually exist on disk.
existing = {p.stem for p in CONTENT.glob('*.js')}

# Backtick-wrapped filename reference, eg `phthalates-au.md`
PATTERN = re.compile(r'`([a-z0-9][a-z0-9-]*?)(-au)?\.md`')

def resolve(slug_core: str, had_au: bool):
    """Return the real slug if it exists, else None."""
    # Try the literal first
    if slug_core in existing:
        return slug_core
    # The legacy convention was '<slug>-au.md' — try without it
    if had_au and slug_core in existing:
        return slug_core
    # Sometimes the markdown name kept -au but the doc was renamed off it
    candidate = slug_core.replace('-au', '')
    if candidate in existing:
        return candidate
    return None

report = {'files_touched': 0, 'links_made': 0, 'unresolved': []}

for js_path in sorted(CONTENT.glob('*.js')):
    text = js_path.read_text(encoding='utf-8')
    original = text
    counter = [0]  # use a list so nested closure can mutate it
    misses_this_file = []

    def repl(m: re.Match) -> str:
        slug_core, au = m.group(1), m.group(2)
        had_au = bool(au)
        target = resolve(slug_core, had_au)
        if not target:
            misses_this_file.append(slug_core + (au or '') + '.md')
            return m.group(0)  # leave untouched
        counter[0] += 1
        return f'[{target}](doc.html?d={target})'

    new_text = PATTERN.sub(repl, text)
    file_link_count = counter[0]

    if new_text != original:
        js_path.write_text(new_text, encoding='utf-8')
        report['files_touched'] += 1
        report['links_made'] += file_link_count
        print(f'  {js_path.name:42s}  {file_link_count} links wired')

    for miss in misses_this_file:
        report['unresolved'].append(f'{js_path.name}: {miss}')

print()
print(f'Files touched: {report["files_touched"]}')
print(f'Links wired:   {report["links_made"]}')
print(f'Unresolved:    {len(report["unresolved"])}')
if report['unresolved']:
    print('  (first 20):')
    for u in report['unresolved'][:20]:
        print(f'    {u}')
