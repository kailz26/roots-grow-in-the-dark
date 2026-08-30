"""
Generate cluster.html from docs-manifest.json.
Each cluster page shows:
  - A mind map (markmap) of the cluster's docs at the top
  - A list of docs below
The page reads the cluster from URL ?c=<key>. Legacy keys from the homepage
map (finance, infrastructure, society) are translated to the new manifest keys.
"""
import json
from html import escape

with open('docs-manifest.json', encoding='utf-8') as f:
    M = json.load(f)
DOCS = M['docs']
CLUSTERS = M['clusters']

# Old cluster keys (still used by homepage map pins) → new manifest keys.
# Some old clusters split across multiple new ones; we pick the closest match
# and the unmatched docs are still findable via the A-Z library.
LEGACY_CLUSTER_MAP = {
    'law':            'law',
    'government':     'government',
    'finance':        'money',
    'infrastructure': 'technology',  # data centres, NBN, surveillance now sit in tech cluster
    'health':         'health',
    'technology':     'technology',
    'society':        'community',
    # New keys also accept themselves
    'money':          'money',
    'environment':    'environment',
    'civic':          'civic',
    'community':      'community',
    'safety':         'safety',
    'housing':        'housing',
    'family':         'family',
}

# Cluster intros (these are richer than the manifest's label-only fields)
CLUSTER_INTROS = {
    'law':         'Statutes, rights, complaints pathways, tenancy, consumer protection, travel, legal research, and the patterns of manipulation that play out in workplaces, relationships, and institutions.',
    'government':  'How laws are made, Centrelink and the wider social safety net, and the things that bank on you not knowing — Medicare, PBS, banking, insurance, telco.',
    'money':       'Cash and payment privacy, banking and consumer credit, mortgages, super, tax, and what happens to your money when you die.',
    'work':        'Fair Work, unions, contracts, super, workplace rights, burnout, and the legal layer beneath every paycheck.',
    'housing':     'Tenancy, bonds, mortgages, neighbour disputes, public housing, homelessness, the lived layer of where you live.',
    'family':      'Becoming a parent, education, childcare, child support, adoption, family law, the legal and social structures around raising a family.',
    'civic':       'Voting, constitutional framework, human rights, FOI, whistleblower protections, royal commissions, the institutions of public life.',
    'environment': 'The physical systems beneath modern Australian life: food, climate, energy, water, EPAs, biodiversity, environmental health.',
    'health':      'Body literacy, mental health pathways, hormonal and reproductive health, foundations of sleep and movement, food growing, food system navigation.',
    'technology':  'Identity systems, workplace surveillance, cyber security basics, and information hygiene in an age of algorithmic amplification.',
    'safety':      'Domestic violence, suicide support, emergency preparedness, manipulation and gaslighting, scams, anti-slavery. Crisis and harm reduction.',
    'community':   'Community organising, mutual aid networks, neighbourhood building, the cultural and social infrastructure beneath collective life.',
}


def docs_for_cluster(key):
    return sorted([d for d in DOCS if d['cluster'] == key],
                  key=lambda x: x['title'].lower())


# Pre-build the per-cluster data so cluster.html is fully self-contained
cluster_data = {}
for key in CLUSTERS:
    cluster_data[key] = {
        'label': CLUSTERS[key]['label'],
        'intro': CLUSTER_INTROS.get(key, ''),
        'docs': [
            {'slug': d['slug'], 'title': d['title'], 'desc': d['desc']}
            for d in docs_for_cluster(key)
        ],
    }

manifest_json = json.dumps({
    'clusters': cluster_data,
    'legacyMap': LEGACY_CLUSTER_MAP,
}, ensure_ascii=False)

# Render the full HTML
HTML = '''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Cluster - Roots Grow in the Dark</title>
<link rel="preconnect" href="https://fonts.bunny.net">
<link href="https://fonts.bunny.net/css?family=cormorant-garamond:300,400,500,600|cinzel:400,500,600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="styles.css">
<style>
  .cluster-mindmap-wrap { margin: 30px 0 50px; padding: 24px 20px 18px; background: rgba(15, 13, 11, 0.4); border: 1px solid var(--gold-soft); border-radius: 3px; }
  .cluster-mindmap-label { font-family: var(--font-caps); font-size: 10px; letter-spacing: 4px; color: var(--gold); text-align: center; margin-bottom: 12px; }
  #cluster-mindmap { width: 100%; height: 540px; display: block; }
  #cluster-mindmap-wrap.big-cluster #cluster-mindmap { height: 720px; }
  .markmap-foreign a { color: var(--gold); text-decoration: none; border-bottom: 1px solid rgba(201, 169, 97, 0.3); }
  .markmap-foreign a:hover { border-bottom-color: var(--gold); }
  .markmap-foreign .mm-desc { font-style: italic; color: var(--ink-mute); font-size: 12px; margin-top: 2px; }
  .cluster-mindmap-hint { text-align: center; font-style: italic; color: var(--ink-mute); font-size: 13px; margin-top: 10px; }
</style>
</head>
<body>

<div class="app">

  <aside class="sidebar">
    <a href="community.html" class="logo" aria-label="Community Trade">
      <img src="images/community/call-home.webp" alt="" style="width:100%; height:auto; display:block;">
      <span class="logo-label">COMMUNITY<br>TRADE</span>
    </a>
    <nav class="nav">
      <a href="index.html" class="nav-item"><img src="images/community/home.webp" class="nav-img" alt="" loading="lazy">Home</a>
      <a href="directory.html" class="nav-item"><img src="images/community/australian-business-directory.webp" class="nav-img" alt="" loading="lazy">Business Directory</a>
      <a href="library.html" class="nav-item"><img src="images/community/library.webp" class="nav-img" alt="" loading="lazy">Library</a>
      <a href="system-maps.html" class="nav-item"><img src="images/community/system-map.webp" class="nav-img" alt="" loading="lazy">System Maps</a>
      <a href="merch.html" class="nav-item"><img src="images/community/merch.webp" class="nav-img" alt="" loading="lazy">Merch</a>
      <a href="about.html" class="nav-item"><img src="images/community/about.webp" class="nav-img" alt="" loading="lazy">About</a>
    </nav>
    <div class="sidebar-quote"><p>Information that is already public should be findable.</p></div>
  </aside>

  <main>

    <div class="topbar">
      <div class="mantra">Stay soft. Stay informed. Stay here.</div>
    </div>

    <section style="text-align:center; margin-bottom: 30px;">
      <div class="section-label" id="clusterTag">Loading</div>
      <h1 id="clusterTitle" class="hero-title" style="font-size: clamp(32px, 5vw, 52px); letter-spacing: 5px;">CLUSTER</h1>
      <div class="ornament">
        <svg viewBox="0 0 60 16"><path d="M0 8 H22 M38 8 H60" stroke="#8a7a5c" stroke-width="0.6" fill="none"/><circle cx="30" cy="8" r="3" fill="#8a7a5c"/><path d="M30 4 Q33 8 30 12 Q27 8 30 4" fill="#5c1a1a"/></svg>
      </div>
      <p class="hero-subhead" id="clusterIntro" style="margin-top: 20px;"></p>
      <p style="margin-top: 20px;"><a href="library.html" style="color: var(--gold); font-family: var(--font-caps); font-size: 11px; letter-spacing: 3px;">VIEW FULL LIBRARY &rarr;</a> &nbsp;&middot;&nbsp; <a id="rootMapLink" href="system-maps.html" style="color: var(--gold); font-family: var(--font-caps); font-size: 11px; letter-spacing: 3px;">SEE AS ROOT MAP &rarr;</a></p>
    </section>

    <!-- Mind map view -->
    <div class="cluster-mindmap-wrap" id="cluster-mindmap-wrap" style="display: none;">
      <div class="cluster-mindmap-label">MIND MAP</div>
      <svg id="cluster-mindmap"></svg>
      <div class="cluster-mindmap-hint">Click a node to expand. Drag to pan. Scroll to zoom. Click a doc title to read.</div>
    </div>

    <section class="cluster-block">
      <div class="doc-list" id="docList">
        <p style="color: var(--ink-deep); font-style: italic; padding: 30px; text-align: center;">Loading docs...</p>
      </div>
    </section>

    <footer>
      <div class="footer-meta">
        <span>Library updated: June 2026</span>
        <a href="about.html">About this project</a>
      </div>
      <div class="footer-legal">
        <a href="privacy.html">Privacy</a> &middot; <a href="terms-trade.html">Community Trade Terms</a> &middot; <a href="community-guidelines.html">Community Guidelines</a><br>
        <span class="footer-disclaimer">General information only. Not legal, medical or financial advice.</span>
      </div>
    </footer>

  </main>

</div>

<!-- Markmap dependencies (same versions as MIND MAPS folder) -->
<script src="https://cdn.jsdelivr.net/npm/d3@7.9.0/dist/d3.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/markmap-view@0.18.12/dist/browser/index.js"></script>

<script>
const CLUSTER_DATA = __MANIFEST__;

const params = new URLSearchParams(window.location.search);
const rawKey = (params.get('c') || '').toLowerCase();
const key = CLUSTER_DATA.legacyMap[rawKey] || rawKey;
const cluster = CLUSTER_DATA.clusters[key];

if (!cluster) {
  document.getElementById('clusterTag').textContent = 'Not found';
  document.getElementById('clusterTitle').textContent = 'UNKNOWN CLUSTER';
  document.getElementById('clusterIntro').innerHTML = '<a href="library.html" style="color: var(--gold);">Browse the full library &rarr;</a>';
  document.getElementById('docList').innerHTML = '';
} else {
  document.title = cluster.label + ' - Roots Grow in the Dark';
  document.getElementById('clusterTag').textContent = 'Cluster';
  document.getElementById('clusterTitle').textContent = cluster.label.toUpperCase();
  var _rm = document.getElementById('rootMapLink'); if (_rm) _rm.href = 'system-maps.html?cluster=' + key;
  document.getElementById('clusterIntro').textContent = cluster.intro;

  // Render doc list
  const list = document.getElementById('docList');
  list.innerHTML = '';
  for (const d of cluster.docs) {
    const a = document.createElement('a');
    a.href = 'doc.html?d=' + d.slug;
    a.className = 'doc-item';
    a.innerHTML =
      '<div class="doc-title">' + d.title + '</div>' +
      '<div class="doc-desc">' + d.desc + '</div>' +
      '<div class="doc-meta">In ' + cluster.label + '</div>';
    list.appendChild(a);
  }

  // Render markmap
  if (cluster.docs.length > 0 && window.markmap) {
    const root = {
      type: 'heading',
      depth: 1,
      payload: { lines: '0,1', tag: 'h1' },
      content: cluster.label,
      children: cluster.docs.map(function(d) {
        return {
          type: 'heading',
          depth: 2,
          payload: { lines: '0,1', tag: 'h2' },
          content: '<a href="doc.html?d=' + d.slug + '">' + d.title + '</a>' +
                   (d.desc ? '<div class="mm-desc">' + d.desc + '</div>' : ''),
          children: []
        };
      })
    };
    const wrap = document.getElementById('cluster-mindmap-wrap');
    wrap.style.display = 'block';
    // Big clusters (more than 20 docs) get a taller SVG and start collapsed so the
    // root node is visible and users expand it themselves.
    const isBig = cluster.docs.length > 20;
    if (isBig) wrap.classList.add('big-cluster');
    const { Markmap, deriveOptions } = window.markmap;
    const mm = Markmap.create('svg#cluster-mindmap',
      deriveOptions({
        colorFreezeLevel: 2,
        initialExpandLevel: isBig ? 1 : 2,
        spacingHorizontal: 90,
        spacingVertical: isBig ? 4 : 8,
        nodeMinHeight: isBig ? 18 : 24,
        maxWidth: 320,
        // autoFit OFF: with it on, every node-expand re-fits the tree to the
        // viewport, which on a big cluster zooms a single branch up to fill
        // the screen and makes text huge and unreadable. Off = stay at your
        // current zoom; the tree grows around you and you pan to follow it.
        autoFit: false
      }),
      root
    );

    // Cap the zoom range so scroll-zoom can't blow text up off-screen or
    // vanish the whole tree. Same values used on the doc.html mind map.
    try {
      if (mm && mm.zoom && typeof mm.zoom.scaleExtent === 'function') {
        mm.zoom.scaleExtent([0.4, 3]);
        if (window.d3) window.d3.select('svg#cluster-mindmap').call(mm.zoom);
      }
    } catch (err) { console.warn('Cluster mindmap zoom extent could not be applied:', err); }

    // One-time fit on initial render so the whole tree starts visible.
    // Two-stage delay because layout takes a moment to settle.
    setTimeout(() => { if (mm) mm.fit(); }, 100);
    setTimeout(() => { if (mm) mm.fit(); }, 500);
    if (window.matchMedia('(prefers-color-scheme: dark)').matches) {
      document.documentElement.classList.add('markmap-dark');
    }
  }
}
</script>

<script src="config.js"></script>
<script src="member-layer.js" defer></script>
<script src="search.js" defer></script>
<script src="accessibility.js" defer></script>
</body>
</html>
'''

HTML = HTML.replace('__MANIFEST__', manifest_json)

with open('cluster.html', 'w', encoding='utf-8') as f:
    f.write(HTML)

print(f'Wrote cluster.html ({len(HTML)} bytes)')
print(f'  Clusters baked in: {len(cluster_data)}')
for key, data in sorted(cluster_data.items()):
    print(f'    {key:<14} {data["label"]:<40} {len(data["docs"])} docs')
