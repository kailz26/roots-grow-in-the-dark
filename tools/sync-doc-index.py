#!/usr/bin/env python3
"""Regenerate the DOCS index inside doc.html from docs-manifest.json so every
content/*.js file is reachable. Run after build-manifest + assign-clusters."""

import json
import re
import sys
from pathlib import Path

WEBSITE = Path(__file__).resolve().parent.parent
MANIFEST = WEBSITE / 'docs-manifest.json'
DOC_HTML = WEBSITE / 'doc.html'

with open(MANIFEST, encoding='utf-8') as f:
    m = json.load(f)

cluster_label = {slug: info.get('label', slug) for slug, info in m['clusters'].items()}

# Build the new DOCS object as JavaScript source.
lines = ['const DOCS = {']
for entry in sorted(m['docs'], key=lambda d: d['slug']):
    slug = entry['slug']
    # Escape backslashes FIRST, then quotes. Reversing the order
    # double-escapes the apostrophes (\' -> \\') and breaks the JS.
    title = entry['title'].replace('\\', '\\\\').replace("'", "\\'")
    cluster_slug = entry.get('cluster') or 'other'
    cluster = cluster_label.get(cluster_slug, cluster_slug).replace('\\', '\\\\').replace("'", "\\'")
    lines.append(f"  '{slug}': {{ cluster: '{cluster}', title: '{title}' }},")
lines.append('};')
new_block = '\n'.join(lines)

# Replace the existing DOCS object in doc.html.
text = DOC_HTML.read_text(encoding='utf-8')
pattern = re.compile(r'const DOCS = \{[\s\S]*?^\};', re.MULTILINE)
match = pattern.search(text)
if not match:
    print('ERROR: could not find existing DOCS object in doc.html', file=sys.stderr)
    sys.exit(1)

new_text = text[:match.start()] + new_block + text[match.end():]
DOC_HTML.write_text(new_text, encoding='utf-8')
print(f'Synced DOCS index in doc.html: {len(m["docs"])} entries')
