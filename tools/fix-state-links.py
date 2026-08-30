# -*- coding: utf-8 -*-
"""Guarantee every State-by-State table row is clickable: if a state row has no
link yet, link its first-column abbreviation to that state's health department.
Rows that already got a link (e.g. a "NSW Health" mention) are left alone, so no
row ends up double-linked. Verified gov URLs."""
import io, os, re

TOOLS = os.path.dirname(__file__)
FILES = ['write-bii-doc.py', 'write-womenshealth-docs.py', 'write-health-batch2.py']

STATE_URL = {
    'NSW': 'https://www.health.nsw.gov.au',
    'VIC': 'https://www.health.vic.gov.au',
    'QLD': 'https://www.health.qld.gov.au',
    'WA': 'https://www.health.wa.gov.au',
    'SA': 'https://www.sahealth.sa.gov.au',
    'TAS': 'https://www.health.tas.gov.au',
    'ACT': 'https://www.health.act.gov.au',
    'NT': 'https://health.nt.gov.au',
}
row_re = re.compile(r'^\| ?(NSW|VIC|QLD|WA|SA|TAS|ACT|NT) ?\|(.*)$')

total = 0
for f in FILES:
    p = os.path.join(TOOLS, f)
    lines = io.open(p, encoding='utf-8').read().split('\n')
    changed = 0
    for i, ln in enumerate(lines):
        m = row_re.match(ln)
        if m and '](http' not in ln:
            st = m.group(1)
            lines[i] = '| [%s](%s) |%s' % (st, STATE_URL[st], m.group(2))
            changed += 1
    if changed:
        io.open(p, 'w', encoding='utf-8', newline='').write('\n'.join(lines))
    print('%-30s %2d rows linked' % (f, changed))
    total += changed
print('total rows linked: %d' % total)
