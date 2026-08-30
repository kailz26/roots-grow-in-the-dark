# -*- coding: utf-8 -*-
"""Turn bare-domain and state-health-department mentions in the health-doc
generators into real, verified markdown hyperlinks. Only wraps a curated,
VERIFIED allow-list of domains/names, and skips anything already inside a
link (preceded by / . [ or followed by ]). Idempotent."""
import io, os, re

TOOLS = os.path.dirname(__file__)
FILES = ['write-longcovid-doc.py', 'write-womenshealth-docs.py',
         'write-bii-doc.py', 'write-health-batch2.py']

# Verified bare domains -> canonical https URL (checked live, July 2026).
DOMAINS = {
    'tga.gov.au': 'https://www.tga.gov.au',
    'health.gov.au': 'https://www.health.gov.au',
    'aihw.gov.au': 'https://www.aihw.gov.au',
    'abs.gov.au': 'https://www.abs.gov.au',
    'servicesaustralia.gov.au': 'https://www.servicesaustralia.gov.au',
    'ndis.gov.au': 'https://www.ndis.gov.au',
    'mbsonline.gov.au': 'https://www.mbsonline.gov.au',
    'racgp.org.au': 'https://www.racgp.org.au',
    'ranzcog.edu.au': 'https://ranzcog.edu.au',
    'emerge.org.au': 'https://emerge.org.au',
    'nice.org.uk': 'https://www.nice.org.uk',
    'rarevoices.org.au': 'https://rarevoices.org.au',
    'swanaus.org.au': 'https://swanaus.org.au',
    'australiangenomics.org.au': 'https://www.australiangenomics.org.au',
    'monash.edu': 'https://www.monash.edu',
    'endometriosisaustralia.org': 'https://endometriosisaustralia.org',
    'jeanhailes.org.au': 'https://www.jeanhailes.org.au',
    'menopause.org.au': 'https://www.menopause.org.au',
    'mensline.org.au': 'https://mensline.org.au',
    'mensshed.org': 'https://mensshed.org',
    'prostate.org.au': 'https://www.prostate.org.au',
    'continence.org.au': 'https://www.continence.org.au',
    'pelvicpain.org.au': 'https://www.pelvicpain.org.au',
    'ada.org.au': 'https://ada.org.au',
    'aph.gov.au': 'https://www.aph.gov.au',
    'cancer.org.au': 'https://www.cancer.org.au',
    'ahpra.gov.au': 'https://www.ahpra.gov.au',
    'abdr.org.au': 'https://abdr.org.au',
}

# State / territory health departments, linked wherever the plain name appears
# (used in the State-by-State tables). Verified gov URLs.
STATE_NAMES = {
    'NSW Health': 'https://www.health.nsw.gov.au',
    'Queensland Health': 'https://www.health.qld.gov.au',
    'WA Health': 'https://www.health.wa.gov.au',
    'SA Health': 'https://www.sahealth.sa.gov.au',
    'NT Health': 'https://health.nt.gov.au',
    'Tasmanian Health Service': 'https://www.health.tas.gov.au',
    'Canberra Health Services': 'https://www.health.act.gov.au',
    'Health Victoria': 'https://www.health.vic.gov.au',
}

def linkify(text):
    n = 0
    # Domains: all occurrences not already part of a URL or link.
    for dom in sorted(DOMAINS, key=len, reverse=True):
        url = DOMAINS[dom]
        pat = re.compile(r'(?<![\w./\[])' + re.escape(dom) + r'(?![\w/])')
        def repl(m):
            return '[' + dom + '](' + url + ')'
        text, c = pat.subn(repl, text)
        n += c
    # State names: not already bracketed as link text.
    for name in sorted(STATE_NAMES, key=len, reverse=True):
        url = STATE_NAMES[name]
        pat = re.compile(r'(?<!\[)' + re.escape(name) + r'(?!\])')
        text, c = pat.subn('[' + name + '](' + url + ')', text)
        n += c
    return text, n

total = 0
for f in FILES:
    p = os.path.join(TOOLS, f)
    t = io.open(p, encoding='utf-8').read()
    t2, n = linkify(t)
    if n:
        io.open(p, 'w', encoding='utf-8', newline='').write(t2)
    print('%-32s %3d links added' % (f, n))
    total += n
print('total: %d' % total)
