"""
Extract title + first-line description from every content/*.js file.
Outputs docs-manifest-raw.json — slug, title, lead-line per doc.

Each content file is shaped:
  window.DOCS=window.DOCS||{};window.DOCS["<slug>"]="<markdown body with newlines as \\n>";

We pull the slug from the filename and the first heading + first prose line from the
escaped markdown body.
"""
import os
import re
import json

CONTENT = 'content'
out = []

for f in sorted(os.listdir(CONTENT)):
    if not f.endswith('.js'):
        continue
    slug = f[:-3]
    path = os.path.join(CONTENT, f)
    try:
        with open(path, encoding='utf-8') as fh:
            text = fh.read()
    except Exception as e:
        print(f'  read fail {slug}: {e}')
        continue

    # Strip JS wrapper: window.DOCS["slug"]=" ... ";
    m_wrap = re.search(r'window\.DOCS\[[^\]]+\]\s*=\s*"(.*)"\s*;?\s*$', text, re.S)
    if m_wrap:
        raw = m_wrap.group(1)
    else:
        raw = text
    # Decode embedded \n into real newlines for parsing
    body = raw.replace('\\n', '\n')

    # First H1 title
    m_title = re.search(r'^# (.+?)$', body, re.M)
    title = m_title.group(1).strip() if m_title else slug.replace('-', ' ').title()
    # Strip surrounding quotes/escapes
    title = title.replace('\\"', '"').replace("\\'", "'").rstrip('";').strip()

    # First substantive prose line after the H1 — skip blank, h2/h3, html tags
    lead = ''
    if m_title:
        post = body[m_title.end():]
        for line in post.split('\n'):
            line = line.strip()
            if not line: continue
            if line.startswith('#'): continue
            if line.startswith('<'): continue
            if line.startswith('|'): continue
            if line.startswith('-') or line.startswith('*'): continue
            if line.startswith('```'): continue
            # Found the lead paragraph
            lead = line
            break

    # Trim lead to first sentence-ish (200 chars)
    lead = lead.replace('\\"', '"').replace("\\'", "'")
    # If the lead has multiple sentences, keep first 1-2 (max 200 chars)
    if len(lead) > 220:
        # Try to cut at sentence boundary
        cut = lead[:220]
        last_dot = cut.rfind('.')
        if last_dot > 100:
            lead = cut[:last_dot + 1]
        else:
            lead = cut.rstrip() + '…'

    out.append({'slug': slug, 'title': title, 'lead': lead})

with open('docs-manifest-raw.json', 'w', encoding='utf-8') as f:
    json.dump(out, f, indent=2, ensure_ascii=False)
print(f'Extracted {len(out)} docs to docs-manifest-raw.json')
