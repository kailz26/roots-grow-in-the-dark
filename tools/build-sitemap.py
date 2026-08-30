"""Generate sitemap.xml from the docs manifest + top-level public pages.
Run from the WEBSITE root after build-manifest.py. Private/utility pages
(grove, dashboards, login, pay) are deliberately excluded."""
import json
import sys

BASE = 'https://rootsgrowinthedark.org'

# lastmod for the whole build — pass as arg (no reliable per-file dates in a flat deploy)
lastmod = sys.argv[1] if len(sys.argv) > 1 else None

# Public top-level pages worth indexing. Excludes: grove*, host-dashboard,
# member-dashboard, admin, login, signup, pay, saved, digest-unsubscribe, 404.
PAGES = [
    ('', 'weekly', '1.0'),                      # homepage
    ('library.html', 'weekly', '0.9'),
    ('community.html', 'weekly', '0.8'),
    ('trade.html', 'daily', '0.8'),
    ('directory.html', 'weekly', '0.8'),
    ('producers.html', 'weekly', '0.7'),
    ('events.html', 'weekly', '0.6'),
    ('system-maps.html', 'monthly', '0.7'),
    ('about.html', 'monthly', '0.6'),
    ('join.html', 'monthly', '0.6'),
    ('support.html', 'monthly', '0.5'),
    ('merch.html', 'monthly', '0.4'),
    ('action.html', 'monthly', '0.8'),
    ('companion.html', 'monthly', '0.7'),
    ('forms.html', 'monthly', '0.7'),
    ('free-pathways.html', 'monthly', '0.6'),
    ('questions.html', 'monthly', '0.6'),
    ('calculators.html', 'monthly', '0.5'),
    ('search.html', 'monthly', '0.5'),
    ('vetting-framework.html', 'monthly', '0.5'),
    ('community-guidelines.html', 'yearly', '0.3'),
    ('terms-trade.html', 'yearly', '0.3'),
]

with open('docs-manifest.json', encoding='utf-8') as f:
    M = json.load(f)

lines = ['<?xml version="1.0" encoding="UTF-8"?>',
         '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']

def url(loc, changefreq, priority):
    lines.append('  <url>')
    lines.append(f'    <loc>{loc}</loc>')
    if lastmod:
        lines.append(f'    <lastmod>{lastmod}</lastmod>')
    lines.append(f'    <changefreq>{changefreq}</changefreq>')
    lines.append(f'    <priority>{priority}</priority>')
    lines.append('  </url>')

for page, freq, pri in PAGES:
    url(f'{BASE}/{page}', freq, pri)

for d in M['docs']:
    url(f'{BASE}/doc.html?d={d["slug"]}', 'monthly', '0.6')

for slug in M['clusters'].keys():
    url(f'{BASE}/cluster.html?c={slug}', 'monthly', '0.5')

lines.append('</urlset>')

with open('sitemap.xml', 'w', encoding='utf-8') as f:
    f.write('\n'.join(lines) + '\n')

print(f'sitemap.xml written: {len(PAGES)} pages + {len(M["docs"])} docs + {len(M["clusters"])} clusters')
