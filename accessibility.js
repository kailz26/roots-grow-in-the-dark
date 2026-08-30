// Roots Grow in the Dark - accessibility helpers
// Adds a "Larger text" toggle (bottom-right) that bumps body font for older
// readers. Remembers the preference across pages via localStorage.

(function(){
  function applyLargeText(on) {
    if (on) document.body.classList.add('text-large');
    else document.body.classList.remove('text-large');
  }

  function getPref() {
    try { return localStorage.getItem('rgitd-text-large') === '1'; }
    catch (e) { return false; }
  }

  function setPref(on) {
    try { localStorage.setItem('rgitd-text-large', on ? '1' : '0'); }
    catch (e) {}
  }

  // Apply preference as early as possible
  document.addEventListener('DOMContentLoaded', function(){
    var pref = getPref();
    applyLargeText(pref);

    // Build the toggle button. Kayla 2026-06-28: was a floating button
    // bottom-right, now lives in the topbar next to Sign In so the
    // bottom-right corner stops being a cluttered stack of widgets.
    var btn = document.createElement('button');
    btn.className = 'text-toggle' + (pref ? ' active' : '');
    btn.setAttribute('aria-label', 'Toggle larger text');
    btn.setAttribute('title', 'Larger text');
    btn.innerHTML = pref ? 'A−' : 'A+';
    btn.addEventListener('click', function(){
      var newPref = !document.body.classList.contains('text-large');
      applyLargeText(newPref);
      setPref(newPref);
      btn.classList.toggle('active', newPref);
      btn.innerHTML = newPref ? 'A−' : 'A+';
    });

    // ---- High-contrast toggle (Kayla 2026-07-06, launch-prep) ----
    // Many older and vision-impaired readers need maximum contrast. This
    // adds body.high-contrast (pure black, bright text, no atmospheric
    // overlays) and remembers it across pages, same as Larger Text.
    function applyContrast(on) {
      if (on) document.body.classList.add('high-contrast');
      else document.body.classList.remove('high-contrast');
    }
    function getContrast() {
      try { return localStorage.getItem('rgitd-high-contrast') === '1'; }
      catch (e) { return false; }
    }
    var cpref = getContrast();
    applyContrast(cpref);

    var cbtn = document.createElement('button');
    cbtn.className = 'text-toggle contrast-toggle' + (cpref ? ' active' : '');
    cbtn.setAttribute('aria-label', 'Toggle high contrast mode');
    cbtn.setAttribute('title', 'High contrast');
    cbtn.textContent = '◐';
    cbtn.addEventListener('click', function(){
      var np = !document.body.classList.contains('high-contrast');
      applyContrast(np);
      try { localStorage.setItem('rgitd-high-contrast', np ? '1' : '0'); } catch (e) {}
      cbtn.classList.toggle('active', np);
    });

    // Prefer the topbar's action row; fall back to appending to body if
    // a page doesn't have a topbar (e.g. some standalone pages).
    var topbarRow = document.querySelector('.topbar > div:last-child') ||
                    document.querySelector('.topbar');
    if (topbarRow && topbarRow !== document.querySelector('.topbar')) {
      topbarRow.appendChild(btn);
      topbarRow.appendChild(cbtn);
    } else if (topbarRow) {
      // .topbar exists but has no action row — create one
      var row = document.createElement('div');
      row.style.cssText = 'display:flex; gap:10px; align-items:center;';
      row.appendChild(btn);
      row.appendChild(cbtn);
      topbarRow.appendChild(row);
    } else {
      // No topbar at all — keep the old floating fallback for those pages
      btn.style.cssText = 'position:fixed; bottom:18px; right:64px; z-index:1000;';
      cbtn.style.cssText = 'position:fixed; bottom:18px; right:18px; z-index:1000;';
      document.body.appendChild(btn);
      document.body.appendChild(cbtn);
    }
  });
})();
