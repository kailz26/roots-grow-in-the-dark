// ============================================================
// ROOTS GROW IN THE DARK - Site search
//
// Loads search-index.json + MiniSearch from CDN.
// Powers two surfaces:
//   1. A global Ctrl+K (or Cmd+K) command-palette overlay on every page
//   2. The existing search input on library.html (auto-detected)
// ============================================================

(function () {
  let mini = null;        // MiniSearch instance
  let docsMap = null;     // slug -> doc metadata for lookup
  let loadPromise = null; // de-dupes index loading

  // Lazy-load MiniSearch + index. Returns a Promise that resolves to mini.
  function loadIndex() {
    if (loadPromise) return loadPromise;
    loadPromise = (async () => {
      // Load MiniSearch from CDN
      if (!window.MiniSearch) {
        await new Promise((resolve, reject) => {
          const s = document.createElement('script');
          s.src = 'https://cdn.jsdelivr.net/npm/minisearch@6/dist/umd/index.min.js';
          s.async = true;
          s.onload = resolve;
          s.onerror = () => reject(new Error('Failed to load MiniSearch'));
          document.head.appendChild(s);
        });
      }
      const res = await fetch('search-index.json');
      if (!res.ok) throw new Error('search-index.json failed to load: ' + res.status);
      const data = await res.json();

      mini = new window.MiniSearch({
        fields: ['title', 'cluster', 'sections', 'content'],
        storeFields: ['title', 'cluster', 'slug', 'excerpt', 'sections'],
        searchOptions: {
          boost: { title: 4, sections: 2, cluster: 2 },
          prefix: true,
          fuzzy: 0.15,
          combineWith: 'AND'
        },
        extractField: (doc, fieldName) =>
          Array.isArray(doc[fieldName]) ? doc[fieldName].join(' ') : (doc[fieldName] || '')
      });
      mini.addAll(data.docs);
      docsMap = Object.create(null);
      for (const d of data.docs) docsMap[d.slug] = d;
      return mini;
    })().catch(err => {
      console.warn('Search index load failed:', err);
      loadPromise = null;
      throw err;
    });
    return loadPromise;
  }

  function makeSnippet(slug, query) {
    const doc = docsMap && docsMap[slug];
    if (!doc) return '';
    const content = doc.excerpt || '';
    if (!query || !content) return content;
    // Highlight first match if found
    const terms = query.split(/\s+/).filter(Boolean);
    let out = content;
    terms.forEach(t => {
      const re = new RegExp('(' + t.replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + ')', 'ig');
      out = out.replace(re, '<mark>$1</mark>');
    });
    return out;
  }

  function runSearch(query, max = 12) {
    if (!mini || !query.trim()) return [];
    return mini.search(query, { limit: max });
  }

  // ============================================================
  // GLOBAL Ctrl+K SEARCH OVERLAY
  // ============================================================
  function injectGlobalSearch() {
    if (document.getElementById('search-overlay')) return;
    const overlay = document.createElement('div');
    overlay.id = 'search-overlay';
    overlay.className = 'search-overlay';
    overlay.setAttribute('aria-hidden', 'true');
    overlay.innerHTML = `
      <div class="search-modal" role="dialog" aria-labelledby="search-modal-input">
        <div class="search-modal-input-wrap">
          <svg class="search-modal-icon" viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="1.6">
            <circle cx="11" cy="11" r="7"/><path d="M16 16 L21 21"/>
          </svg>
          <input id="search-modal-input" type="text" placeholder="Search docs, sections, ideas..." autocomplete="off" spellcheck="false">
          <kbd class="search-modal-esc">Esc</kbd>
        </div>
        <div id="search-modal-results" class="search-modal-results" aria-live="polite"></div>
        <div class="search-modal-footer">
          <span><kbd>↑</kbd><kbd>↓</kbd> navigate</span>
          <span><kbd>↵</kbd> open</span>
          <span><kbd>Esc</kbd> close</span>
        </div>
      </div>
    `;
    document.body.appendChild(overlay);

    const input = overlay.querySelector('#search-modal-input');
    const resultsEl = overlay.querySelector('#search-modal-results');
    let currentResults = [];
    let activeIndex = -1;

    function renderResults() {
      if (!input.value.trim()) {
        resultsEl.innerHTML = '<div class="search-modal-empty">Type to search across every doc on the site.</div>';
        activeIndex = -1;
        return;
      }
      if (!currentResults.length) {
        resultsEl.innerHTML = `<div class="search-modal-empty">No matches for <em>${escHTML(input.value)}</em>. Try a different word.</div>`;
        activeIndex = -1;
        return;
      }
      activeIndex = 0;
      resultsEl.innerHTML = currentResults.map((r, i) => `
        <a href="doc.html?d=${encodeURIComponent(r.slug)}" class="search-result ${i === 0 ? 'is-active' : ''}" data-i="${i}">
          <div class="search-result-cluster">${escHTML(r.cluster)}</div>
          <div class="search-result-title">${escHTML(r.title)}</div>
          <div class="search-result-snippet">${makeSnippet(r.slug, input.value)}</div>
        </a>
      `).join('');
    }

    function moveActive(delta) {
      if (!currentResults.length) return;
      activeIndex = (activeIndex + delta + currentResults.length) % currentResults.length;
      const items = resultsEl.querySelectorAll('.search-result');
      items.forEach((el, i) => el.classList.toggle('is-active', i === activeIndex));
      const el = items[activeIndex];
      if (el) el.scrollIntoView({ block: 'nearest' });
    }

    function openOverlay() {
      overlay.classList.add('is-open');
      overlay.setAttribute('aria-hidden', 'false');
      // Load index lazily on first open
      loadIndex().then(() => {
        if (input.value.trim()) {
          currentResults = runSearch(input.value);
          renderResults();
        }
      }).catch(() => {
        resultsEl.innerHTML = '<div class="search-modal-empty">Search index failed to load. Try refreshing the page.</div>';
      });
      setTimeout(() => input.focus(), 30);
      renderResults();
    }

    function closeOverlay() {
      overlay.classList.remove('is-open');
      overlay.setAttribute('aria-hidden', 'true');
      input.value = '';
      currentResults = [];
    }

    input.addEventListener('input', () => {
      currentResults = runSearch(input.value);
      renderResults();
    });

    overlay.addEventListener('click', (e) => {
      if (e.target === overlay) closeOverlay();
    });

    overlay.addEventListener('keydown', (e) => {
      if (e.key === 'Escape') { closeOverlay(); e.preventDefault(); }
      else if (e.key === 'ArrowDown') { moveActive(1); e.preventDefault(); }
      else if (e.key === 'ArrowUp') { moveActive(-1); e.preventDefault(); }
      else if (e.key === 'Enter') {
        if (currentResults[activeIndex]) {
          window.location.href = 'doc.html?d=' + encodeURIComponent(currentResults[activeIndex].slug);
        }
      }
    });

    // Global keyboard shortcut Ctrl+K / Cmd+K
    document.addEventListener('keydown', (e) => {
      const isMac = navigator.platform.toLowerCase().includes('mac');
      if ((isMac ? e.metaKey : e.ctrlKey) && e.key.toLowerCase() === 'k') {
        e.preventDefault();
        if (overlay.classList.contains('is-open')) closeOverlay();
        else openOverlay();
      }
    });

    // Click hint button if it exists somewhere
    document.querySelectorAll('[data-action="open-search"]').forEach(btn => {
      btn.addEventListener('click', (e) => { e.preventDefault(); openOverlay(); });
    });
  }

  function escHTML(s) {
    return String(s || '')
      .replace(/&/g, '&amp;')
      .replace(/</g, '&lt;')
      .replace(/>/g, '&gt;')
      .replace(/"/g, '&quot;');
  }

  // ============================================================
  // LIBRARY PAGE search box wiring
  // ============================================================
  function wireLibrarySearch() {
    // Only if we're on library.html (or any page that has the search-input class)
    const input = document.querySelector('.search-input');
    if (!input) return;
    input.setAttribute('autocomplete', 'off');

    let debounce;
    input.addEventListener('input', () => {
      clearTimeout(debounce);
      debounce = setTimeout(() => filterLibrary(input.value), 120);
    });

    // Pressing Enter focuses the first matching doc
    input.addEventListener('keydown', (e) => {
      if (e.key === 'Enter') {
        e.preventDefault();
        const first = document.querySelector('.doc-item:not(.is-hidden-by-search)');
        if (first) first.click();
      }
    });
  }

  function filterLibrary(query) {
    const q = (query || '').trim().toLowerCase();
    const allItems = document.querySelectorAll('.doc-item');
    const allBlocks = document.querySelectorAll('.cluster-block');
    if (!q) {
      allItems.forEach(el => el.classList.remove('is-hidden-by-search'));
      allBlocks.forEach(el => el.classList.remove('is-hidden-by-search'));
      return;
    }
    loadIndex().then(() => {
      const results = runSearch(q, 60);
      const matchedSlugs = new Set(results.map(r => r.slug));
      let visibleCount = 0;
      allItems.forEach(el => {
        const href = el.getAttribute('href') || '';
        const m = href.match(/[?&]d=([^&]+)/);
        const slug = m ? decodeURIComponent(m[1]) : '';
        const match = matchedSlugs.has(slug);
        el.classList.toggle('is-hidden-by-search', !match);
        if (match) visibleCount++;
      });
      allBlocks.forEach(block => {
        const anyVisible = block.querySelectorAll('.doc-item:not(.is-hidden-by-search)').length > 0;
        block.classList.toggle('is-hidden-by-search', !anyVisible);
      });
    });
  }

  // ============================================================
  // BOOT
  // ============================================================
  function init() {
    injectGlobalSearch();
    wireLibrarySearch();
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', init);
  } else {
    init();
  }
})();
