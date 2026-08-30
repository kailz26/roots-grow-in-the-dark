import re, os, json
from collections import Counter
urls = Counter()
file_index = {}
for root, dirs, files in os.walk('.'):
    if 'node_modules' in root or '.git' in root: continue
    for f in files:
        if not f.endswith(('.html', '.js', '.md', '.json')): continue
        if f in ('link-audit.json', 'link-health-results.json', 'link-health-report.md'): continue
        p = os.path.join(root, f).replace(os.sep, '/')
        try:
            with open(p, encoding='utf-8') as fh:
                text = fh.read()
        except Exception:
            continue
        for m in re.findall(r'https?://[^\s"<>)\\]+', text):
            m = m.rstrip('.,;:\'")>]')
            urls[m] += 1
            file_index.setdefault(m, set()).add(p)
out = {}
for u, c in urls.most_common():
    host = re.sub(r'^https?://(www\.)?', '', u).split('/')[0].lower()
    if host.endswith('.gov.au') or host.endswith('.gov'): tier = 'gov-safe'
    elif host.endswith('.edu.au') or host.endswith('.edu'): tier = 'edu-safe'
    elif host.endswith('.org.au'): tier = 'ngo-verify'
    elif host.endswith('.com.au') or host.endswith('.com') or host.endswith('.net.au') or host.endswith('.net'): tier = 'commercial-verify'
    else: tier = 'other-verify'
    out.setdefault(tier, []).append({'url': u, 'host': host, 'count': c, 'files': sorted(file_index[u])})
with open('link-audit.json', 'w', encoding='utf-8') as f:
    json.dump(out, f, indent=2)
print('Wrote link-audit.json')
for t in ['gov-safe', 'edu-safe', 'ngo-verify', 'commercial-verify', 'other-verify']:
    print(f'  {t}: {len(out.get(t, []))} urls')
