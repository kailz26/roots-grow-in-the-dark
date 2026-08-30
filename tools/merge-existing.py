"""
Extract the existing hand-written titles + descriptions from library.html,
then merge into docs-manifest.json — preferring the hand-written copy where it exists.

Also flags:
 - docs referenced in library.html but missing from content/
 - docs in content/ but missing from library.html
"""
import json
import re
from html import unescape


with open('library.html', encoding='utf-8') as f:
    html = f.read()

# Each doc card looks like:
#  <a href="doc.html?d=SLUG" class="doc-item">
#    <div class="doc-title">TITLE</div>
#    <div class="doc-desc">DESC</div>
#    <div class="doc-meta">META</div>
#  </a>
pattern = re.compile(
    r'<a\s+href="doc\.html\?d=([^"]+)"[^>]*class="doc-item"[^>]*>\s*'
    r'<div\s+class="doc-title">(.*?)</div>\s*'
    r'<div\s+class="doc-desc">(.*?)</div>\s*'
    r'(?:<div\s+class="doc-meta">(.*?)</div>)?',
    re.S
)
# Strip any inline HTML so accumulated <span class="doc-badge">...</span> tags
# don't get re-saved into the manifest and double up on the next render.
TAG_RE = re.compile(r'<[^>]+>')

def clean(s):
    return TAG_RE.sub('', s).strip()

existing = {}
for m in pattern.finditer(html):
    slug = m.group(1)
    title = unescape(clean(m.group(2)))
    desc = unescape(clean(m.group(3)))
    meta = unescape(clean(m.group(4) or ''))
    existing[slug] = {'title': title, 'desc': desc, 'meta': meta}

print(f'Found {len(existing)} doc cards in library.html')

with open('docs-manifest.json', encoding='utf-8') as f:
    manifest = json.load(f)

manifest_slugs = {d['slug'] for d in manifest['docs']}
existing_slugs = set(existing.keys())

only_in_library = existing_slugs - manifest_slugs
only_in_content = manifest_slugs - existing_slugs

print(f'\n  In library.html but no content/<slug>.js file ({len(only_in_library)}):')
for s in sorted(only_in_library):
    print(f'    {s}')
print(f'\n  In content/ but not yet in library.html ({len(only_in_content)}):')
for s in sorted(only_in_content):
    print(f'    {s}')

# Merge: ALWAYS keep the title that came from the source .js file (canonical
# H1). Only pull desc + meta from library.html, because library.html may have
# accumulated rendered HTML (badges, etc.) in titles across rebuilds.
for d in manifest['docs']:
    e = existing.get(d['slug'])
    if e:
        d['desc'] = e['desc']
        d['meta'] = e['meta']
    else:
        d['desc'] = d.get('lead', '')[:200]
        d['meta'] = 'Auto-extracted lead - review desc'
    d.pop('lead', None)

# Also add docs that are referenced in library.html but missing from content/
# (so they don't disappear from the index entirely)
for slug in only_in_library:
    e = existing[slug]
    manifest['docs'].append({
        'slug': slug,
        'title': e['title'],
        'desc': e['desc'],
        'meta': e['meta'] + ' (NO CONTENT FILE - broken link?)',
        'cluster': 'government',
        'life_events': [],
    })

manifest['docs'].sort(key=lambda x: x['title'].lower())

with open('docs-manifest.json', 'w', encoding='utf-8') as f:
    json.dump(manifest, f, indent=2, ensure_ascii=False)

print(f'\nMerged manifest: {len(manifest["docs"])} total docs')
print('Wrote docs-manifest.json')
