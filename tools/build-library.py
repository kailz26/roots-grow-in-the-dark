"""
Generate library.html from docs-manifest.json.
Three sections: life events (the door) / topic clusters (the rooms) / A-Z (the archive).
"""
import json
from html import escape

with open('docs-manifest.json', encoding='utf-8') as f:
    M = json.load(f)
DOCS = M['docs']
CLUSTERS = M['clusters']
LIFE_EVENTS = M['life_events']
LE_ORDER = M['life_event_order']
CLUSTER_ORDER = sorted(CLUSTERS.keys(), key=lambda k: CLUSTERS[k]['order'])


def doc_card(d, badge_cluster=False):
    cluster_badge = ''
    if badge_cluster:
        cluster_badge = f'<span class="doc-badge">{escape(CLUSTERS[d["cluster"]]["label"])}</span>'
    return f'''<a href="doc.html?d={escape(d["slug"])}" class="doc-item">
  <div class="doc-title">{escape(d["title"])}{cluster_badge}</div>
  <div class="doc-desc">{escape(d.get("lead", d.get("desc", "")))}</div>
</a>'''


# Sidebar + topbar from existing template
SIDEBAR = '''<aside class="sidebar">
  <a href="community.html" class="logo" aria-label="Community Trade">
    <img src="images/community/call-home.webp" alt="" style="width:100%; height:auto; display:block;">
    <span class="logo-label">COMMUNITY<br>TRADE</span>
  </a>
  <nav class="nav">
    <a href="index.html" class="nav-item"><img src="images/community/home.webp" class="nav-img" alt="" loading="lazy">Home</a>
    <a href="about.html" class="nav-item"><img src="images/community/about.webp" class="nav-img" alt="" loading="lazy">About</a>
    <a href="library.html" class="nav-item active"><img src="images/community/library.webp" class="nav-img" alt="" loading="lazy">Library</a>
    <a href="directory.html" class="nav-item"><img src="images/community/australian-business-directory.webp" class="nav-img" alt="" loading="lazy">Business Directory</a>
    <a href="system-maps.html" class="nav-item"><img src="images/community/system-map.webp" class="nav-img" alt="" loading="lazy">System Maps</a>
    <a href="merch.html" class="nav-item"><img src="images/community/merch.webp" class="nav-img" alt="" loading="lazy">Merch</a>
  </nav>
  <div class="sidebar-quote"><p>Information that is already public should be findable.</p></div>
</aside>'''

TOPBAR = '''<div class="topbar">
  <div class="mantra">Stay soft. Stay informed. Stay here.</div>
</div>'''


# Render life event cards
le_cards_html = []
for le_id in LE_ORDER:
    le = LIFE_EVENTS[le_id]
    docs_for_le = [d for d in DOCS if le_id in d.get('life_events', [])]
    le_cards_html.append(f'''<a href="#life-{le_id}" class="life-card">
  <div class="life-card-title">{escape(le["label"])}</div>
  <div class="life-card-sub">{escape(le["sub"])}</div>
  <div class="life-card-count">{len(docs_for_le)} document{"s" if len(docs_for_le) != 1 else ""} &rarr;</div>
</a>''')

# Render life event sections (anchored, with docs)
le_sections_html = []
for le_id in LE_ORDER:
    le = LIFE_EVENTS[le_id]
    docs_for_le = sorted([d for d in DOCS if le_id in d.get('life_events', [])],
                         key=lambda x: x['title'].lower())
    cards = '\n'.join(doc_card(d, badge_cluster=True) for d in docs_for_le)
    if not cards:
        cards = '<p class="empty-note">More documents coming for this life event.</p>'
    le_sections_html.append(f'''<section class="life-section" id="life-{le_id}">
  <div class="life-section-head">
    <h2 class="life-section-title">{escape(le["label"])}</h2>
    <p class="life-section-sub">{escape(le["sub"])}</p>
  </div>
  <div class="doc-list">{cards}</div>
</section>''')

# Render cluster tiles (jump links)
cluster_tiles_html = []
for c_id in CLUSTER_ORDER:
    label = CLUSTERS[c_id]['label']
    count = sum(1 for d in DOCS if d['cluster'] == c_id)
    cluster_tiles_html.append(f'''<a href="#cluster-{c_id}" class="cluster-tile">
  <div class="tile-tag">{count} document{"s" if count != 1 else ""}</div>
  <h3>{escape(label)}</h3>
  <div class="cta">Jump to cluster &darr;</div>
</a>''')

# Render cluster sections
cluster_sections_html = []
for c_id in CLUSTER_ORDER:
    label = CLUSTERS[c_id]['label']
    cluster_docs = sorted([d for d in DOCS if d['cluster'] == c_id],
                          key=lambda x: x['title'].lower())
    cards = '\n'.join(doc_card(d) for d in cluster_docs)
    cluster_sections_html.append(f'''<section class="cluster-block" id="cluster-{c_id}">
  <div class="cluster-head">
    <div class="cluster-name">{escape(label)}</div>
    <div class="cluster-count">{len(cluster_docs)} document{"s" if len(cluster_docs) != 1 else ""}</div>
    <a href="system-maps.html?cluster={c_id}" style="color: var(--gold); font-family: var(--font-caps); font-size: 10px; letter-spacing: 2px; text-decoration: none; border: 1px solid var(--gold); border-radius: 20px; padding: 5px 12px; white-space: nowrap;">SEE AS ROOT MAP &rarr;</a>
  </div>
  <div class="doc-list">{cards}</div>
</section>''')

# Render A-Z list — all docs alphabetical
az_docs = sorted(DOCS, key=lambda x: x['title'].lower())
az_letters = {}
for d in az_docs:
    letter = d['title'][0].upper()
    if not letter.isalpha():
        letter = '#'
    az_letters.setdefault(letter, []).append(d)
az_sections_html = []
for letter in sorted(az_letters.keys()):
    cards = '\n'.join(doc_card(d, badge_cluster=True) for d in az_letters[letter])
    az_sections_html.append(f'''<div class="az-block" id="az-{letter}">
  <div class="az-letter">{letter}</div>
  <div class="doc-list">{cards}</div>
</div>''')
az_jump = ' &middot; '.join(f'<a href="#az-{l}">{l}</a>' for l in sorted(az_letters.keys()))

# Inline manifest for client-side search
try:
    ALIASES = json.load(open('aliases.json', encoding='utf-8'))
except Exception:
    ALIASES = {}
manifest_json = json.dumps({
    'docs': [{'slug': d['slug'], 'title': d['title'], 'desc': d.get('lead', d.get('desc', '')),
              'cluster': d['cluster'], 'life_events': d.get('life_events', []), 'aka': ALIASES.get(d['slug'], '')} for d in DOCS],
    'clusters': CLUSTERS,
    'life_events': LIFE_EVENTS,
    'life_event_order': LE_ORDER,
}, ensure_ascii=False)

# Assemble the page
total = len(DOCS)
num_clusters = len(CLUSTERS)
HTML = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Library - Roots Grow in the Dark</title>
<meta name="description" content="Every document in the Roots Grow in the Dark knowledge base, organised by life event, topic, and alphabet.">

<link rel="preconnect" href="https://fonts.bunny.net">
<link href="https://fonts.bunny.net/css?family=cormorant-garamond:300,400,500,600|cinzel:400,500,600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="styles.css">
<style>
/* --- Library page additions --- */
.lib-jump {{ position: sticky; top: 0; z-index: 50; background: rgba(10,9,8,0.95); backdrop-filter: blur(8px); border-bottom: 1px solid rgba(138,122,92,0.2); padding: 10px 0 8px; margin: 0 -32px 32px; }}
.lib-jump-inner {{ display: flex; gap: 28px; justify-content: center; flex-wrap: wrap; font-family: var(--font-caps); font-size: 11px; letter-spacing: 2.5px; }}
.lib-jump a {{ color: var(--gold); text-decoration: none; padding: 4px 0; border-bottom: 1px solid transparent; transition: border-color 0.2s; }}
.lib-jump a:hover {{ border-bottom-color: var(--gold); }}
.lib-jump-letters {{ display: flex; gap: 4px; justify-content: center; flex-wrap: wrap; font-family: var(--font-display); font-size: 13px; margin-top: 8px; padding-top: 8px; border-top: 1px dashed rgba(138,122,92,0.18); }}
.lib-jump-letters a {{ display: inline-block; min-width: 22px; text-align: center; padding: 2px 6px; color: var(--gold); text-decoration: none; border-radius: 2px; transition: background 0.15s; }}
.lib-jump-letters a:hover {{ background: rgba(201,169,97,0.10); }}
.lib-jump-letters .lib-jump-sep {{ color: rgba(138,122,92,0.5); padding: 2px 0; }}
.section-label {{ font-family: var(--font-caps); font-size: 10px; letter-spacing: 4px; color: var(--gold); text-align: center; margin-bottom: 12px; }}
.section-title {{ text-align: center; font-family: var(--font-display); font-weight: 300; font-size: clamp(24px, 3vw, 32px); letter-spacing: 2px; margin-bottom: 8px; color: var(--ink); }}
.section-sub {{ text-align: center; color: var(--ink-mute); font-style: italic; margin-bottom: 32px; max-width: 600px; margin-left: auto; margin-right: auto; }}
.life-grid {{ display: grid; grid-template-columns: repeat(auto-fill, minmax(280px, 1fr)); gap: 20px; margin-bottom: 80px; }}
.life-card {{ display: block; padding: 24px 22px; border: 1px solid rgba(138,122,92,0.3); border-radius: 4px; background: rgba(28,24,20,0.4); text-decoration: none; transition: all 0.2s; }}
.life-card:hover {{ border-color: var(--gold); background: rgba(28,24,20,0.7); transform: translateY(-2px); }}
.life-card-title {{ font-family: var(--font-display); font-size: 20px; color: var(--ink); margin-bottom: 8px; font-weight: 400; }}
.life-card-sub {{ font-size: 13px; color: var(--ink-mute); font-style: italic; line-height: 1.5; margin-bottom: 14px; }}
.life-card-count {{ font-family: var(--font-caps); font-size: 10px; letter-spacing: 2.5px; color: var(--gold); }}
.life-section {{ margin: 40px 0 60px; padding-top: 20px; scroll-margin-top: 80px; }}
.life-section-head {{ border-left: 2px solid var(--oxblood); padding-left: 18px; margin-bottom: 24px; }}
.life-section-title {{ font-family: var(--font-display); font-weight: 400; font-size: 24px; color: var(--ink); margin: 0 0 6px; }}
.life-section-sub {{ color: var(--ink-mute); font-style: italic; margin: 0; font-size: 14px; }}
.doc-badge {{ display: inline-block; margin-left: 10px; font-family: var(--font-caps); font-size: 9px; letter-spacing: 1.5px; color: var(--gold); background: rgba(201,169,97,0.08); border: 1px solid rgba(201,169,97,0.3); padding: 2px 8px; border-radius: 2px; vertical-align: middle; }}
.az-block {{ margin-bottom: 40px; scroll-margin-top: 80px; }}
.az-letter {{ font-family: var(--font-display); font-size: 36px; color: var(--gold); border-bottom: 1px solid rgba(138,122,92,0.3); padding-bottom: 8px; margin-bottom: 16px; }}
.az-jump {{ text-align: center; margin-bottom: 30px; font-family: var(--font-caps); font-size: 11px; letter-spacing: 2px; color: var(--ink-mute); }}
.az-jump a {{ color: var(--gold); text-decoration: none; }}
.az-jump a:hover {{ text-decoration: underline; }}
.empty-note {{ color: var(--ink-mute); font-style: italic; }}
.lib-search-result {{ margin-top: 20px; max-height: 60vh; overflow-y: auto; border-top: 1px solid rgba(138,122,92,0.2); padding-top: 16px; display: none; }}
.lib-search-result.active {{ display: block; }}
.lib-search-result.active ~ * {{ display: none; }}
.lib-stat {{ text-align:center; color: var(--ink-mute); font-style: italic; margin-top: 14px; font-size: 13px; }}
@media (max-width: 700px) {{
  .lib-jump {{ margin: 0 -16px 24px; padding: 10px 0; }}
  .lib-jump-inner {{ gap: 16px; font-size: 10px; }}
  .life-grid {{ gap: 14px; }}
  .life-card {{ padding: 18px 16px; }}
}}
</style>
</head>
<body>

<div class="app">

  {SIDEBAR}

  <main>

    {TOPBAR}

    <section style="text-align:center; margin-bottom: 30px;">
      <h1 class="hero-title" style="font-size: clamp(32px, 5vw, 52px); letter-spacing: 5px;">LIBRARY</h1>
      <div class="ornament">
        <svg viewBox="0 0 60 16">
          <path d="M0 8 H22 M38 8 H60" stroke="#8a7a5c" stroke-width="0.6" fill="none"/>
          <circle cx="30" cy="8" r="3" fill="#8a7a5c"/>
          <path d="M30 4 Q33 8 30 12 Q27 8 30 4" fill="#5c1a1a"/>
        </svg>
      </div>
      <p class="hero-subhead" style="margin-top: 18px;">
        {total} plain-language guides to Australian civic systems. Free. Cross-referenced.
      </p>

      <nav class="lib-tabs" aria-label="Library sections" style="display:flex; justify-content:center; gap: 4px; margin: 22px auto 0; max-width: 700px; flex-wrap: wrap; border-bottom: 1px solid var(--rule-mid); padding-bottom: 0;">
        <a href="library.html" style="font-family:'Cinzel',serif; font-size: 11px; letter-spacing: 2.5px; color: var(--gold); text-decoration: none; padding: 10px 22px; border-bottom: 2px solid var(--gold); margin-bottom: -1px;">READ &middot; {total} docs</a>
        <a href="forms.html" style="font-family:'Cinzel',serif; font-size: 11px; letter-spacing: 2.5px; color: var(--ink-mute); text-decoration: none; padding: 10px 22px; border-bottom: 2px solid transparent; margin-bottom: -1px;">DO &middot; form guides</a>
        <a href="free-pathways.html" style="font-family:'Cinzel',serif; font-size: 11px; letter-spacing: 2.5px; color: var(--ink-mute); text-decoration: none; padding: 10px 22px; border-bottom: 2px solid transparent; margin-bottom: -1px;">FREE &middot; pathways</a>
      </nav>

      <div style="max-width:980px; margin: 28px auto 0; border:1px solid var(--gold-soft); border-radius:3px; overflow:hidden;">
        <img src="images/community/library.webp"
             alt="Library — a quiet underground chamber lit by glowing roots, with old books and open journals on a wooden reading table."
             style="display:block; width:100%; height:auto;"
             loading="eager"
             onerror="this.parentElement.style.display='none'">
      </div>

      <div class="search-row" style="margin-top: 26px;">
        <div class="search-wrap" style="flex:1;">
          <div class="search-icon">
            <svg viewBox="0 0 24 24"><circle cx="11" cy="11" r="7"/><path d="M16 16 L21 21"/></svg>
          </div>
          <input class="search-input" id="libSearch" type="text" placeholder="Search titles, descriptions, topics...">
        </div>
        <a href="random.html" class="btn">
          <svg viewBox="0 0 24 24"><path d="M4 4 H20 V20 H4 Z M8 8 H8.01 M16 8 H16.01 M12 12 H12.01 M8 16 H8.01 M16 16 H16.01"/></svg>
          Random
        </a>
      </div>
      <div id="libStat" class="lib-stat"></div>
    </section>

    <!-- Search results inject here when active -->
    <div id="libSearchResults" class="lib-search-result">
      <div class="doc-list" id="libSearchList"></div>
    </div>

    <!-- Sticky jump nav -->
    <nav class="lib-jump">
      <div class="lib-jump-inner">
        <a href="#section-life">What brought you here</a>
        <a href="#section-topics">By topic</a>
        <a href="#section-az">A–Z</a>
      </div>
      <div class="lib-jump-letters">{az_jump}</div>
    </nav>

    <!-- ============ SECTION 1: LIFE EVENTS (the door) ============ -->
    <section id="section-life" style="margin-bottom: 60px; scroll-margin-top: 70px;">
      <div class="section-label">START HERE</div>
      <h2 class="section-title">What brought you here today?</h2>
      <p class="section-sub">Pick what fits — each card opens a small, curated set of guides for that moment.</p>
      <div class="life-grid">
        {chr(10).join(le_cards_html)}
      </div>

      <!-- Expanded life event sections -->
      {chr(10).join(le_sections_html)}
    </section>

    <!-- ============ SECTION 2: TOPIC CLUSTERS (the rooms) ============ -->
    <section id="section-topics" style="margin-bottom: 60px; scroll-margin-top: 70px;">
      <div class="section-label">OR BROWSE BY TOPIC</div>
      <h2 class="section-title">By topic</h2>
      <p class="section-sub">{num_clusters} clusters covering the systems you live inside.</p>
      <div class="cards">
        {chr(10).join(cluster_tiles_html)}
      </div>

      {chr(10).join(cluster_sections_html)}
    </section>

    <!-- ============ SECTION 3: A-Z (the archive) ============ -->
    <section id="section-az" style="margin-bottom: 60px; scroll-margin-top: 70px;">
      <div class="section-label">EVERYTHING</div>
      <h2 class="section-title">A-Z</h2>
      <p class="section-sub">All {total} documents, alphabetical, with cluster tags.</p>
      <p class="az-jump">{az_jump}</p>
      {chr(10).join(az_sections_html)}
    </section>

    <footer>
      <div class="footer-meta">
        <span>{total} documents indexed</span>
        <a href="about.html">About this project</a>
      </div>
      <div class="footer-legal">
        <a href="privacy.html">Privacy</a> &middot; <a href="terms-trade.html">Community Trade Terms</a> &middot; <a href="community-guidelines.html">Community Guidelines</a><br>
        <span class="footer-disclaimer">General information only. Not legal, medical or financial advice.</span>
      </div>
    </footer>

  </main>

</div>

<script>
const MANIFEST = {manifest_json};
const DOCS_INDEX = MANIFEST.docs;
const TOTAL = DOCS_INDEX.length;

// Initial stat
document.getElementById('libStat').textContent = `Showing all ${{TOTAL}} documents.`;

const searchInput = document.getElementById('libSearch');
const resultsBox = document.getElementById('libSearchResults');
const resultsList = document.getElementById('libSearchList');
const stat = document.getElementById('libStat');

function clusterLabel(id) {{
  return (MANIFEST.clusters[id] || {{label: id}}).label;
}}

function renderResults(q) {{
  if (!q) {{
    resultsBox.classList.remove('active');
    stat.textContent = `Showing all ${{TOTAL}} documents.`;
    return;
  }}
  const terms = q.toLowerCase().split(/\\s+/).filter(Boolean);
  const matches = DOCS_INDEX.filter(d => {{
    const hay = (d.title + ' ' + d.desc + ' ' + clusterLabel(d.cluster) + ' ' + d.slug + ' ' + (d.aka||'')).toLowerCase();
    return terms.every(t => hay.includes(t));
  }});
  resultsList.innerHTML = '';
  for (const d of matches) {{
    const a = document.createElement('a');
    a.href = 'doc.html?d=' + d.slug;
    a.className = 'doc-item';
    a.innerHTML = `<div class="doc-title">${{d.title}}<span class="doc-badge">${{clusterLabel(d.cluster)}}</span></div><div class="doc-desc">${{d.desc}}</div>`;
    resultsList.appendChild(a);
  }}
  resultsBox.classList.add('active');
  stat.textContent = matches.length === 0
    ? `No matches for "${{q}}".`
    : `Showing ${{matches.length}} of ${{TOTAL}} documents.`;
}}

searchInput.addEventListener('input', e => renderResults(e.target.value.trim()));

// Honour ?q= in URL
const params = new URLSearchParams(window.location.search);
const initialQ = params.get('q') || '';
if (initialQ) {{
  searchInput.value = initialQ;
  renderResults(initialQ);
}}
</script>

<script src="config.js"></script>
<script src="member-layer.js" defer></script>
<script src="accessibility.js" defer></script>
</body>
</html>
'''

with open('library.html', 'w', encoding='utf-8') as f:
    f.write(HTML)

print(f'Wrote library.html ({len(HTML)} bytes)')
print(f'  Life events: {len(LE_ORDER)} doors')
print(f'  Topic clusters: {len(CLUSTER_ORDER)} rooms')
print(f'  Total docs: {total}')
