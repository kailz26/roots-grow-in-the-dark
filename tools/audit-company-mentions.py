"""Scan content/*.js docs for mentions of companies on our Exclusion List
or other named companies we should know about. Generates a report so we
can review each mention and edit (or contextualize) where needed.

Run from website root:
  python tools/audit-company-mentions.py
"""
import os, re, json

CONTENT_DIR = 'content'
EXCLUSION_FILE = os.path.join(CONTENT_DIR, 'exclusion-list.json')
OUT_FILE = 'company-mentions-audit.md'

# Companies to flag. Built from exclusion list + other big names that often
# appear and merit a once-over for tone (are we treating them neutrally? are
# we accidentally endorsing them? are we missing a relevant regulator finding?)
SEED_COMPANIES = [
    # From our Exclusion List
    'Crown Resorts', 'Crown Melbourne', 'Crown Sydney', 'Crown Perth',
    'Star Entertainment', 'The Star', 'Star Sydney',
    'Westpac',
    'Commonwealth Bank', 'CommBank', 'CBA',
    'AMP', 'AMP Limited',
    # Big four banks (for tone audit, not exclusion)
    'NAB', 'National Australia Bank',
    'ANZ',
    # Big four supermarkets / retail
    'Coles', 'Woolworths', 'Aldi', 'IGA',
    # Tech / surveillance
    'Palantir', 'Salesforce', 'Oracle', 'Microsoft', 'Google',
    # Insurance
    'IAG', 'Suncorp', 'QBE', 'Allianz', 'Bupa', 'Medibank',
    # Telcos
    'Telstra', 'Optus', 'TPG',
    # Energy
    'AGL', 'Origin Energy', 'EnergyAustralia', 'Alinta',
    # Mining / resources
    'BHP', 'Rio Tinto', 'Fortescue', 'Santos', 'Woodside',
    # Other notables for tone audit
    'Qantas', 'Virgin', 'Toll', 'Linfox',
    'McDonald’s', "McDonald's", 'KFC',
    'Lendlease',
]

def extract_text_from_js(path):
    """Pull human-readable text out of a content/*.js wrapper.
    Replace HTML entities so '&amp;' doesn't match 'AMP'."""
    try:
        with open(path, 'r', encoding='utf-8') as f:
            raw = f.read()
    except (UnicodeDecodeError, IOError):
        return ''
    # Decode common entities so 'AMP' doesn't catch '&amp;'
    import html
    raw = html.unescape(raw)
    # Also strip JS-escape entity forms that survive (& etc.)
    raw = raw.replace('\\u0026', '&')
    return raw

def find_mentions(text, companies):
    """Return dict {company: [snippet, snippet, ...]} for each match.
    Snippet = +/- 80 chars around the match for context."""
    hits = {}
    for c in companies:
        # Case-insensitive, word-boundary-ish
        pattern = re.compile(r'\b' + re.escape(c) + r'\b', re.IGNORECASE)
        for m in pattern.finditer(text):
            start = max(0, m.start() - 80)
            end = min(len(text), m.end() + 80)
            snippet = text[start:end].replace('\n', ' ').replace('\\n', ' ')
            snippet = re.sub(r'\s+', ' ', snippet).strip()
            hits.setdefault(c, []).append(snippet)
    return hits

# Load exclusion list and add any company names to flag (already in SEED but
# this is robust to updates).
excluded_names = set()
try:
    with open(EXCLUSION_FILE, 'r', encoding='utf-8') as f:
        ex_data = json.load(f)
        for e in ex_data.get('excluded', []):
            # Pull out first significant phrase from name
            name = e['name'].split('(')[0].split(' Limited')[0].split(' Pty')[0].strip()
            excluded_names.add(name)
except Exception as e:
    print(f'Warning: could not load exclusion list: {e}')

# Walk content folder
results = []  # list of (file, company, count, snippets[:3])
files_scanned = 0
total_mentions = 0

for fname in sorted(os.listdir(CONTENT_DIR)):
    if not fname.endswith('.js'): continue
    path = os.path.join(CONTENT_DIR, fname)
    text = extract_text_from_js(path)
    if not text: continue
    files_scanned += 1
    hits = find_mentions(text, SEED_COMPANIES)
    for company, snippets in hits.items():
        results.append({
            'file': fname,
            'company': company,
            'count': len(snippets),
            'is_excluded': company.lower() in {n.lower() for n in excluded_names},
            'snippets': snippets[:3]
        })
        total_mentions += len(snippets)

# Write markdown report
results.sort(key=lambda r: (not r['is_excluded'], -r['count'], r['file']))

with open(OUT_FILE, 'w', encoding='utf-8') as f:
    f.write('# Company-Mentions Audit\n\n')
    f.write(f'Scanned: **{files_scanned} files** in `content/`\n')
    f.write(f'Total mentions across seed list: **{total_mentions}**\n')
    f.write(f'Unique file/company pairs: **{len(results)}**\n\n')
    f.write('## Excluded-list companies (REVIEW PRIORITY)\n\n')
    f.write('These mentions need human review to ensure tone is informational, not endorsing, and that the exclusion-list page is linked where appropriate.\n\n')
    has_excluded = False
    for r in results:
        if not r['is_excluded']: continue
        has_excluded = True
        f.write(f'### `{r["file"]}` — **{r["company"]}** ({r["count"]} mention{"s" if r["count"] != 1 else ""})\n\n')
        for s in r['snippets']:
            f.write(f'> {s}\n\n')
    if not has_excluded:
        f.write('_None found._\n\n')

    f.write('\n## Other named companies (tone audit)\n\n')
    f.write('Not excluded. Listed so a human can confirm the tone is neutral / informational rather than endorsing.\n\n')
    for r in results:
        if r['is_excluded']: continue
        f.write(f'### `{r["file"]}` — **{r["company"]}** ({r["count"]} mention{"s" if r["count"] != 1 else ""})\n\n')
        for s in r['snippets']:
            f.write(f'> {s}\n\n')

print(f'Wrote {OUT_FILE}')
print(f'  Files scanned: {files_scanned}')
print(f'  File/company pairs found: {len(results)}')
print(f'  Excluded-list mentions: {sum(1 for r in results if r["is_excluded"])}')
print(f'  Other mentions: {sum(1 for r in results if not r["is_excluded"])}')
