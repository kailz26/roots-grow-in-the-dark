"""
Take docs-manifest-raw.json (slug + title + lead) and add:
  - cluster: one primary topic cluster per doc
  - life_events: list of life-event ids this doc is relevant to

Output: docs-manifest.json (canonical doc index for the site)

Clusters (the rooms):
  health, money, work, law, housing, family, government, civic,
  environment, technology, safety, community

Life events (the doors):
  parent, loss, sick, caring, work-change, home, separating, money-trouble,
  mental-health, online, mistreated, aging

Curation is mostly pattern-matched on slug, with explicit overrides at the top.
"""
import json
import re

# ---- explicit per-slug overrides (highest precedence) ----
# slug -> (cluster, [life_events])
OVERRIDES = {
    'mental-health':              ('health', ['mental-health', 'sick', 'caring']),
    'trauma-and-recovery':        ('health', ['mental-health', 'sick']),
    'neurodivergence':            ('health', ['mental-health', 'sick', 'caring']),
    'suicide-support':            ('safety', ['mental-health', 'loss', 'caring']),
    'burnout':                    ('health', ['mental-health', 'work-change']),
    'grief':                      ('health', ['loss']),
    'fertility-postnatal':        ('health', ['parent', 'sick']),
    'family-trusts':              ('money', ['aging', 'loss']),
    'food-system':                ('environment', ['sick']),
    'body-literacy':              ('health', ['sick']),
    'foundations':                ('health', ['sick', 'mental-health']),
    'reproductive-hormonal':      ('health', ['sick', 'parent']),
    'hypermobility-eds':          ('health', ['sick', 'caring']),
    'lymphatic-health':           ('health', ['sick', 'caring']),
    'chronic-pain-fibro':         ('health', ['sick', 'mental-health']),
    'long-covid-mecfs':           ('health', ['sick', 'caring']),
    'endometriosis-pcos':         ('health', ['sick', 'parent']),
    'menopause':                  ('health', ['sick']),
    'womens-gynae-health':        ('health', ['sick']),
    'medicines-from-plants':      ('health', ['sick']),

    # --- v59 launch-prep re-file (6 Jul 2026): move 40 docs out of the
    #     Government catch-all into their correct clusters. URLs unchanged. ---
    # -> Health & Body
    'breast-implant-illness':     ('health', ['sick']),
    'cancer-patient-navigator':   ('health', ['sick', 'caring']),
    'cancer-research-funding':    ('health', ['sick']),
    'carer-payment':              ('health', ['caring']),
    'chronic-diseases':           ('health', ['sick', 'caring']),
    'covid-australia-timeline':   ('health', ['sick']),
    'dental-health':              ('health', ['sick']),
    'giving-birth':               ('health', ['parent']),
    'medical-specialist-navigator': ('health', ['sick']),
    'mens-health-issues':         ('health', ['sick']),
    'pandemics':                  ('health', ['sick']),
    'rare-genetics':              ('health', ['sick', 'parent']),
    'womens-gyno-issues-deep':    ('health', ['sick']),
    # -> Money & Tax
    'bankruptcy':                 ('money', ['work-change']),
    'first-guardian-shield':      ('money', ['work-change']),
    'firb':                       ('money', []),
    'home-loans-australian':      ('money', ['home']),
    'interest-rates':             ('money', ['home']),
    'nugan-hand':                 ('money', []),
    'financial-counselling':      ('money', ['work-change']),
    # -> Environment, Food & Climate
    'gas-industries':             ('environment', []),
    'electricity-gentailers':     ('environment', []),
    'fluoridation-policy':        ('environment', ['sick']),
    'geoengineering-contrails':   ('environment', []),
    'glyphosate-apvma-iarc':      ('environment', ['sick']),
    'growing-vegetables-properly':('environment', []),
    'mining':                     ('environment', []),
    'pesticides-umbrella':        ('environment', ['sick']),
    'pfas-forever-chemicals':     ('environment', ['sick']),
    # -> Work & Workplace
    'coding-tech-pathways':       ('work', ['work-change']),
    'equal-pay':                  ('work', ['work-change']),
    'leadership-board-service':   ('work', ['work-change']),
    # -> Family & Education
    'homeschooling':              ('family', ['parent']),
    # -> Civic Life & Rights (First Nations / contested history)
    'aboriginal-self-determination': ('civic', []),
    'closing-the-gap':            ('civic', []),
    'native-title':               ('civic', []),
    'stolen-generations-deep-supports': ('civic', ['caring']),
    'stolen-generations-services':('civic', ['caring']),
    'frontier-wars':              ('civic', []),
    'voice-referendum-2023':      ('civic', []),
    'food-growing':               ('environment', []),
    'grocery-cheat-sheet':        ('environment', ['sick']),
    'manipulation-and-gaslighting': ('safety', ['mistreated', 'separating', 'mental-health']),
    'narcissistic-abuse-recovery':  ('safety', ['mistreated', 'separating', 'mental-health']),
    'citizens-companion':         ('civic', ['mistreated']),
    'legal-framework':            ('civic', ['mistreated']),
    'housing-and-rental':         ('housing', ['home', 'separating']),
    'consumer-rights':            ('law', ['mistreated', 'money-trouble']),
    'travel-rights':              ('law', []),
    'austlii-guide':              ('civic', ['mistreated']),
    'political-mechanics':        ('civic', []),
    'centrelink':                 ('government', ['money-trouble', 'work-change', 'caring']),
    'system-navigation':          ('government', ['money-trouble']),
    'cash-and-payment-privacy':   ('money', []),
    'before-you-die':             ('government', ['aging', 'loss']),
    'data-centres':               ('technology', []),
    'energy-grid-telemetry':      ('environment', ['home']),
    'surveillance-cameras':       ('technology', []),
    'netzero-surveillance':       ('environment', []),
    'identity':                   ('technology', ['online']),
    'workplace-surveillance':     ('technology', ['work-change']),
    'cyber-security':             ('technology', ['online']),
    'information-hygiene':        ('technology', ['online']),
    'community-action':           ('community', []),
    'mutual-aid':                 ('community', []),
    'emergency-preparedness':     ('safety', ['home']),
    'aec-voting':                 ('civic', []),
    'adoption':                   ('family', ['parent']),
    'childcare-sector':           ('family', ['parent']),
    'tertiary-education':         ('family', ['work-change']),
    'apprenticeships':            ('work', ['work-change']),
    'school-education':           ('family', ['parent']),
    'medicare':                   ('health', ['sick']),
    'pbs':                        ('health', ['sick', 'aging']),
    'ndis':                       ('health', ['sick', 'caring']),
    'ndis-commission':            ('health', ['sick', 'caring']),
    'ndia':                       ('health', ['sick', 'caring']),
    'aged-care':                  ('health', ['aging', 'caring']),
    'disability-support-pension': ('government', ['sick', 'money-trouble']),
    'carer-payment':              ('government', ['caring', 'money-trouble']),
    'child-support':              ('family', ['separating', 'parent']),
    'family-law':                 ('law', ['separating', 'parent']),
    'voluntary-assisted-dying':   ('health', ['aging', 'sick', 'loss']),
    'advance-care-planning':      ('health', ['aging', 'loss']),
    'wills-poa':                  ('law', ['aging', 'loss']),
    'public-trustees':            ('government', ['aging', 'loss']),
    'mygov':                      ('government', []),
    'centrelink-payments':        ('government', ['money-trouble', 'work-change']),
    'jobseeker':                  ('government', ['work-change', 'money-trouble']),
    'workforce-australia':        ('work', ['work-change']),
    'super':                      ('money', ['work-change', 'aging']),
    'superannuation':             ('money', ['work-change', 'aging']),
    'age-pension':                ('government', ['aging']),
    'tax-returns':                ('money', ['work-change']),
    'ato':                        ('government', ['money-trouble']),
    'hecs-help':                  ('money', ['work-change']),
    'mortgages-credit-ratings':   ('money', ['home', 'money-trouble']),
    'mortgages':                  ('money', ['home', 'money-trouble']),
    'insurance':                  ('money', ['home', 'money-trouble']),
    'abn-business':               ('work', ['work-change']),
    'fair-work':                  ('work', ['work-change', 'mistreated']),
    'fwc':                        ('work', ['work-change', 'mistreated']),
    'actu-trade-unions':          ('work', ['work-change']),
    'discrimination-law':         ('law', ['mistreated']),
    'whistleblower':              ('law', ['work-change', 'mistreated']),
    'courts-and-tribunals':       ('law', ['mistreated', 'separating']),
    'legal-aid':                  ('law', ['mistreated', 'separating', 'money-trouble']),
    'family-violence':            ('safety', ['separating', 'mental-health']),
    '1800respect':                ('safety', ['separating', 'mental-health']),
    'esafety':                    ('technology', ['online']),
    'acsc-cyber-security':        ('technology', ['online']),
    'scams':                      ('safety', ['online', 'money-trouble']),
    'ahpra':                      ('health', ['sick', 'mistreated']),
    'tga-full':                   ('health', ['sick']),
    'tga-pharmacovigilance':      ('health', ['sick']),
    'tga':                        ('health', ['sick']),
    'ombudsmen':                  ('government', ['mistreated']),
    'ahrc':                       ('civic', ['mistreated']),
    'fair-work-commission':       ('work', ['work-change', 'mistreated']),
    'veterans-affairs':           ('government', ['caring', 'aging', 'mental-health']),
    'adf-defence-force':          ('government', []),
    'afp-federal-policing':       ('government', ['mistreated']),
    'asio-security-intelligence': ('government', []),
    'border-force':               ('government', []),
    'public-housing-homelessness': ('housing', ['home', 'money-trouble']),
    'strata-body-corporate':      ('housing', ['home']),
    'nbn-telco':                  ('technology', ['home']),
    'land-titles':                ('housing', ['home']),
    'local-council':              ('government', ['home']),
    'state-public-transport':     ('government', ['home']),
    'vehicle-rego':               ('government', ['home']),
    'passport-dfat':              ('government', []),
    'dfat':                       ('government', []),
    'visa-basics':                ('government', []),
    'migration':                  ('government', []),
    'working-holiday':            ('work', ['work-change']),
    'marriage-celebrants':        ('family', []),
    'stat-decs-jps':              ('government', []),
    'wwcc':                       ('government', ['caring', 'parent']),
    # Chemistry / EDC cluster
    'endocrine-disruptors':       ('health', ['sick', 'parent']),
    'phthalates':                 ('health', ['sick', 'parent']),
    'bpa-bisphenols':             ('health', ['sick', 'parent']),
    'microplastics':              ('health', ['sick']),
    'clothing-chemistry':         ('health', ['sick', 'parent']),
    'cosmetics-chemistry':        ('health', ['sick']),
    'period-products-chemistry':  ('health', ['sick']),
    'household-chemistry':        ('health', ['sick', 'home']),
    # Health (June 2026 additions)
    'adhd-australia':             ('health', ['sick', 'mental-health', 'caring']),
    'autism-australia':           ('health', ['sick', 'caring']),
    'sleep-health':               ('health', ['sick', 'mental-health']),
    'gut-health':                 ('health', ['sick']),
    'supplements-vitamins':       ('health', ['sick']),
    'seed-oils':                  ('health', ['sick']),
    'artificial-food-colours':    ('health', ['sick', 'parent']),
    'water-quality':              ('health', ['home', 'sick']),
    # Money (June 2026 additions)
    'shares-investing':           ('money', []),
    'budgeting-basics':           ('money', ['money-trouble']),
    'cryptocurrency':             ('money', ['money-trouble', 'online']),
    # Technology (June 2026 additions)
    'artificial-intelligence':    ('technology', ['online']),
    'emf-5g-wireless':            ('technology', []),
    'clearing-digital-history':   ('technology', ['online', 'separating']),
    'phone-privacy-controls':     ('technology', ['online', 'separating']),
    'stalkerware-detection':      ('technology', ['online', 'separating', 'mistreated']),
    'personal-security-lockdown': ('technology', ['online']),
    'ai-data-centres-environment':('technology', []),
    # Law (June 2026 additions)
    'civil-lawsuits':             ('law', ['mistreated', 'money-trouble']),
    'police-powers-arrest':       ('law', ['mistreated']),
    # Civic (June 2026 additions)
    'foi-requests':               ('civic', ['mistreated']),
    'petitions-parliament':       ('civic', []),
    # Thinking Skills (new cluster, June 2026)
    'critical-thinking':          ('thinking', []),
    'confirmation-bias':          ('thinking', []),
    'logical-fallacies':          ('thinking', []),
    'statistics-literacy':        ('thinking', []),
    'scientific-method':          ('thinking', []),
    'peer-review':                ('thinking', []),
    'risk-probability':           ('thinking', []),
    'propaganda':                 ('thinking', []),
    'manufactured-division':      ('thinking', []),
    'capitalism-communism-fascism': ('thinking', []),
    'information-hygiene':        ('thinking', ['online']),
    # v50 batch (June 2026)
    'wealth-inequality-australia': ('money', []),
    'mainstream-media-literacy':   ('thinking', ['online']),
    'ivf-australia':               ('health', []),
    'maternal-mortality-comparison': ('health', []),
    'apps-safe-food-products':     ('thinking', []),
    'housing-affordability-younger': ('housing', ['renting']),
    'navigating-ai-practical':     ('technology', ['online']),
    'scams-deep-dive':             ('money', ['scammed']),
    'medical-education-critique':  ('health', []),
    'acupuncture-functional-medicine': ('health', []),
    'jobs-ai-cannot-replace':      ('work', ['work-change']),
    'big-words-plain-english':     ('civic', []),
    'sightseeing-australia':       ('community', []),
    'fitness-australia':           ('health', []),
    'follow-the-money-au':         ('money', []),
    # Energy and environment
    'nuclear-power-australia':    ('environment', []),
    # Community & Mutual Aid (June 2026 additions)
    'community-gardens':          ('community', []),
    'buy-nothing-groups':         ('community', []),
    'neighbourhood-groups':       ('community', []),
    'tool-libraries-au':          ('community', []),
    'time-banks':                 ('community', []),
    # Practical how-tos (June 2026)
    'how-to-get-a-police-check':  ('law', ['mistreated', 'work-change']),
    'how-to-find-bulk-billing-gp':('health', ['sick', 'money-trouble']),
    'how-to-compare-energy-plans':('money', ['home', 'money-trouble']),
    'how-to-check-credit-score':  ('money', ['money-trouble']),
    # How X actually works (June 2026)
    'how-a-bill-becomes-law':                ('civic', []),
    'how-electricity-reaches-your-house':    ('environment', ['home']),
    'where-does-your-rubbish-go':            ('environment', ['home']),
    'where-does-your-water-come-from':       ('environment', ['home']),
    'how-petrol-prices-are-set':             ('money', ['money-trouble']),
    'how-the-internet-reaches-you':          ('technology', ['home', 'online']),
    'how-food-gets-to-the-supermarket':      ('environment', []),
    # Practical skills (June 2026)
    'how-to-read-a-contract':                ('law', ['home', 'work-change']),
    'how-to-negotiate':                      ('thinking', ['work-change', 'money-trouble']),
    'basic-first-aid':                       ('safety', []),
}

# ---- pattern fallback: substring -> cluster ----
PATTERNS = [
    (r'^(ato|asic|austrac|apra|rba|treasury|abn|gst|hecs|super|tax|cdr|mortgages|insurance|banking|credit|debt|consumer-rights|cash|moneysmart)', 'money'),
    (r'^(fair-work|fwc|actu|union|workforce|jobseeker|employment|abn|apprentice|working-holiday|workplace|right-to-disconnect|workforce)', 'work'),
    (r'^(ahpra|tga|medicare|pbs|ndis|ndia|aihw|aged-care|mental|body|foundations|fertility|grief|burnout|suicide|reproductive|nutrition|food-system|alcohol|tobacco)', 'health'),
    (r'^(housing|rental|tenancy|mortgages|strata|nbn|public-housing|homeless|land-titles)', 'housing'),
    (r'^(family-law|child-support|adoption|childcare|education|school|tertiary|apprentice|marriage|wwcc)', 'family'),
    (r'^(citizens|legal-framework|legal-aid|courts|tribunals|austlii|discrimination|whistleblower|wills|trade-marks|criminal|civil|stat-decs)', 'law'),
    (r'^(centrelink|services-australia|mygov|public-housing|disability-support|carer-payment|age-pension|niaa|stolen|veterans|dva|afp|asio|border|adf|defence|dfat|passport|visa|immigration|public-trustees|vehicle-rego|state-governments|state-public|state-epas|cabinet|aps|nacc|naa|anao|igto|tax-ombudsman|ombudsmen|royal-commissions|cultural-institutions|sport-integrity|esafety|acma|abc-sbs)', 'government'),
    (r'^(aec|aukus|constitutional|political|democracy|foi|right-to-know)', 'civic'),
    (r'^(food|climate|energy|environment|epa|water|murray|csiro|bom|biodiversity|net-zero|net-?zero|climate-active|renewables)', 'environment'),
    (r'^(cyber|esafety|surveillance|workplace-surveillance|identity|information-hygiene|data-centres|ai|acsc|telco-surveillance)', 'technology'),
    (r'^(emergency|disaster|preparedness|first-aid|scam|fraud|domestic|family-violence|1800respect|crisis|safety|anti-slavery)', 'safety'),
    (r'^(community-action|mutual-aid|volunteer|tradies|community-garden|neighbourhood|buy-nothing|time-bank|community-resilience)', 'community'),
    (r'^(critical-thinking|confirmation-bias|logical-fallacies|statistics-literacy|scientific-method|peer-review|risk-probability|propaganda|manufactured-division|information-hygiene|fact-check|misinformation)', 'thinking'),
]

DEFAULT_CLUSTER = 'government'


def assign_cluster(slug):
    if slug in OVERRIDES:
        return OVERRIDES[slug][0]
    for pat, cluster in PATTERNS:
        if re.match(pat, slug):
            return cluster
    return DEFAULT_CLUSTER


def assign_life_events(slug, cluster):
    if slug in OVERRIDES:
        return OVERRIDES[slug][1]
    # Cluster-driven defaults
    defaults = {
        'health': ['sick'],
        'money': ['money-trouble'],
        'work': ['work-change'],
        'housing': ['home'],
        'family': [],
        'law': ['mistreated'],
        'safety': ['mental-health'],
        'technology': ['online'],
        'environment': [],
        'civic': [],
        'community': [],
        'government': [],
        'thinking': [],
    }
    return defaults.get(cluster, [])


with open('docs-manifest-raw.json', encoding='utf-8') as f:
    docs = json.load(f)

CLUSTER_META = {
    'health':      {'label': 'Health & Body',                'order': 1},
    'money':       {'label': 'Money & Tax',                  'order': 2},
    'work':        {'label': 'Work & Workplace',             'order': 3},
    'law':         {'label': 'Law & Justice',                'order': 4},
    'housing':     {'label': 'Housing',                      'order': 5},
    'family':      {'label': 'Family & Education',           'order': 6},
    'government':  {'label': 'Government & Agencies',        'order': 7},
    'civic':       {'label': 'Civic Life & Rights',          'order': 8},
    'environment': {'label': 'Environment, Food & Climate',  'order': 9},
    'technology':  {'label': 'Technology, Privacy & Surveillance', 'order': 10},
    'safety':      {'label': 'Safety & Crisis Support',      'order': 11},
    'community':   {'label': 'Community & Mutual Aid',       'order': 12},
    'thinking':    {'label': 'Thinking Skills',              'order': 13},
}

LIFE_EVENT_META = {
    'parent':         {'label': 'Becoming a parent',
                       'sub': 'Fertility, pregnancy, birth, the postnatal year, adoption, childcare.'},
    'loss':           {'label': 'Losing someone',
                       'sub': 'Grief, funerals, the estate, leave, the practical layer.'},
    'sick':           {'label': 'Getting sick or diagnosed',
                       'sub': 'Medicare, PBS, specialists, second opinions, hospital, NDIS.'},
    'caring':         {'label': 'Caring for someone',
                       'sub': 'Carer payment, aged care, dementia, NDIS, respite.'},
    'work-change':    {'label': 'Starting or losing work',
                       'sub': 'Super, contracts, Fair Work, JobSeeker, redundancy, return to work.'},
    'home':           {'label': 'Renting, moving, or buying a home',
                       'sub': 'Tenancy, bonds, mortgages, neighbours, utilities, transport.'},
    'separating':     {'label': 'Separating or divorcing',
                       'sub': 'Family law, kids, property, safety, child support.'},
    'money-trouble':  {'label': 'Money trouble',
                       'sub': 'Debt, hardship, financial counselling, bankruptcy, Centrelink.'},
    'mental-health':  {'label': 'Mental health struggles',
                       'sub': 'Crisis lines, GP plan, burnout, peer support, services.'},
    'online':         {'label': 'Something happened online',
                       'sub': 'Scams, image-based abuse, eSafety, cyber, identity theft.'},
    'mistreated':     {'label': 'Treated unfairly or discriminated against',
                       'sub': 'Rights, complaints, ombudsmen, workplace, discrimination law.'},
    'aging':          {'label': 'Aging, retiring, or end-of-life',
                       'sub': 'Super, age pension, advance care, VAD, wills, public trustees.'},
}
LIFE_EVENT_ORDER = ['parent','loss','sick','caring','work-change','home',
                    'separating','money-trouble','mental-health','online',
                    'mistreated','aging']

for d in docs:
    d['cluster'] = assign_cluster(d['slug'])
    d['life_events'] = assign_life_events(d['slug'], d['cluster'])

# Sort docs alphabetically by title for the A-Z view
docs.sort(key=lambda x: x['title'].lower())

manifest = {
    'docs': docs,
    'clusters': CLUSTER_META,
    'life_events': LIFE_EVENT_META,
    'life_event_order': LIFE_EVENT_ORDER,
}

with open('docs-manifest.json', 'w', encoding='utf-8') as f:
    json.dump(manifest, f, indent=2, ensure_ascii=False)

# Stats
from collections import Counter
cluster_counts = Counter(d['cluster'] for d in docs)
life_event_counts = Counter()
for d in docs:
    for le in d['life_events']:
        life_event_counts[le] += 1
print(f'Wrote docs-manifest.json with {len(docs)} docs.')
print('\nCluster distribution:')
for k, meta in sorted(CLUSTER_META.items(), key=lambda x: x[1]['order']):
    print(f'  {meta["label"]:<40s} {cluster_counts.get(k, 0)}')
print('\nLife event coverage:')
for k in LIFE_EVENT_ORDER:
    print(f'  {LIFE_EVENT_META[k]["label"]:<40s} {life_event_counts.get(k, 0)}')
