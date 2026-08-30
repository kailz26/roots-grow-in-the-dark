"""Rewrite search.html so its DOCS array reads from the canonical manifest."""
import json
from html import escape

with open('docs-manifest.json', encoding='utf-8') as f:
    M = json.load(f)
DOCS = M['docs']
CLUSTERS = M['clusters']

try:
    ALIASES = __import__('json').load(open('aliases.json', encoding='utf-8'))
except Exception:
    ALIASES = {}

# Build the DOCS array as JS
docs_js_entries = []
for d in DOCS:
    cluster_label = CLUSTERS[d['cluster']]['label']
    docs_js_entries.append(
        '  { '
        f'slug: {json.dumps(d["slug"])}, '
        f'cluster: {json.dumps(cluster_label)}, '
        f'title: {json.dumps(d["title"])}, '
        f'desc: {json.dumps(d.get("lead", d.get("desc", "")))}, '
        f'aka: {json.dumps(ALIASES.get(d["slug"], ""))} '
        '}'
    )
docs_js = ',\n'.join(docs_js_entries)

total = len(DOCS)

HTML = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Search - Roots Grow in the Dark</title>
<link rel="preconnect" href="https://fonts.bunny.net">
<link href="https://fonts.bunny.net/css?family=cormorant-garamond:300,400,500,600|cinzel:400,500,600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="styles.css">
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
      <a href="about.html" class="nav-item"><img src="images/community/about.webp" class="nav-img" alt="" loading="lazy">About</a>
      <a href="library.html" class="nav-item"><img src="images/community/library.webp" class="nav-img" alt="" loading="lazy">Library</a>
    <a href="directory.html" class="nav-item"><img src="images/community/australian-business-directory.webp" class="nav-img" alt="" loading="lazy">Business Directory</a>
      <a href="system-maps.html" class="nav-item"><img src="images/community/system-map.webp" class="nav-img" alt="" loading="lazy">System Maps</a>
      <a href="merch.html" class="nav-item"><img src="images/community/merch.webp" class="nav-img" alt="" loading="lazy">Merch</a>
    </nav>
    <div class="sidebar-quote"><p>Information that is already public should be findable.</p></div>
  </aside>

  <main>

    <div class="topbar">
      <div class="mantra">Stay soft. Stay informed. Stay here.</div>
    </div>

    <section style="text-align:center; margin-bottom: 40px;">
      <h1 class="hero-title" style="font-size: clamp(32px, 5vw, 52px); letter-spacing: 5px;">SEARCH</h1>
      <div class="ornament">
        <svg viewBox="0 0 60 16"><path d="M0 8 H22 M38 8 H60" stroke="#8a7a5c" stroke-width="0.6" fill="none"/><circle cx="30" cy="8" r="3" fill="#8a7a5c"/><path d="M30 4 Q33 8 30 12 Q27 8 30 4" fill="#5c1a1a"/></svg>
      </div>
      <p class="hero-subhead" style="margin-top: 20px;">Search public information that's already yours.</p>

      <div class="search-row" style="margin-top: 30px;">
        <div class="search-wrap" style="flex:1;">
          <div class="search-icon">
            <svg viewBox="0 0 24 24"><circle cx="11" cy="11" r="7"/><path d="M16 16 L21 21"/></svg>
          </div>
          <input class="search-input" id="searchInput" type="text" placeholder="Type to search titles, descriptions, clusters..." autofocus>
        </div>
      </div>
      <p id="searchHint" style="margin-top: 16px; color: var(--ink-deep); font-size: 13px; font-style: italic;">Showing all {total} documents. Type to filter.</p>
    </section>

    <section>
      <div class="doc-list" id="results"></div>
      <p id="noResults" style="display:none; text-align:center; color: var(--ink-mute); font-style: italic; padding: 40px;">No documents match that search. Try different words, or <a href="library.html" style="color: var(--gold);">browse the full library</a>.</p>
    </section>

    <footer>
      <div class="footer-meta">
        <span>{total} documents indexed</span>
        <a href="about.html">About this project</a>
      </div>
      <div class="footer-icons">
        <a href="mailto:hello@rootsgrowinthedark.org" aria-label="Email"><svg viewBox="0 0 24 24"><rect x="3" y="6" width="18" height="14"/><path d="M3 6 L12 14 L21 6"/></svg></a>
        <a href="support.html" aria-label="Grow the Roots"><svg viewBox="0 0 24 24"><path d="M12 21 C 6 17, 3 13, 3 9 A 4 4 0 0 1 12 7 A 4 4 0 0 1 21 9 C 21 13, 18 17, 12 21 Z"/></svg></a>
      </div>
      <div class="footer-legal">
        <a href="privacy.html">Privacy</a> &middot; <a href="terms-trade.html">Community Trade Terms</a> &middot; <a href="community-guidelines.html">Community Guidelines</a><br>
        <span class="footer-disclaimer">General information only. Not legal, medical or financial advice.</span>
      </div>
    </footer>

  </main>

</div>

<script>
const DOCS = [
{docs_js}
];
const TOTAL = DOCS.length;

const input = document.getElementById('searchInput');
const results = document.getElementById('results');
const noResults = document.getElementById('noResults');
const hint = document.getElementById('searchHint');

function render(list) {{
  results.innerHTML = '';
  if (list.length === 0) {{
    noResults.style.display = 'block';
    hint.textContent = 'No matches.';
    return;
  }}
  noResults.style.display = 'none';
  hint.textContent = 'Showing ' + list.length + ' of ' + TOTAL + ' documents.';
  for (const d of list) {{
    const a = document.createElement('a');
    a.href = 'doc.html?d=' + d.slug;
    a.className = 'doc-item';
    a.innerHTML =
      '<div class="doc-title">' + d.title + '</div>' +
      '<div class="doc-desc">' + d.desc + '</div>' +
      '<div class="doc-meta">' + d.cluster + '</div>';
    results.appendChild(a);
  }}
}}

function doSearch(q) {{
  q = q.trim().toLowerCase();
  if (!q) {{ render(DOCS); return; }}
  const terms = q.split(/\\s+/).filter(Boolean);
  const filtered = DOCS.filter(d => {{
    const hay = (d.title + ' ' + d.desc + ' ' + d.cluster + ' ' + d.slug + ' ' + (d.aka||'')).toLowerCase();
    return terms.every(t => hay.includes(t));
  }});
  render(filtered);
}}

input.addEventListener('input', e => doSearch(e.target.value));

const params = new URLSearchParams(window.location.search);
const initial = params.get('q') || '';
if (initial) input.value = initial;
doSearch(initial);
</script>

<script src="config.js"></script>
<script src="member-layer.js" defer></script>
<script src="search.js" defer></script>
<script src="accessibility.js" defer></script>
</body>
</html>
'''

with open('search.html', 'w', encoding='utf-8') as f:
    f.write(HTML)
print(f'Wrote search.html ({len(HTML)} bytes, {total} docs in index)')
