// Roots Grow in the Dark - safety helpers
// Quick-exit button for anyone in an unsafe environment. One press leaves the
// site and replaces the page in history so back-button doesn't return here.
// Keyboard shortcut: press Esc twice within 1.5 seconds.

(function(){
  // Neutral landing page. Bureau of Meteorology - innocuous, never blocked,
  // looks like a weather check on browser history.
  var EXIT_URL = 'https://www.bom.gov.au/';

  function quickExit() {
    try {
      // Replace current entry so back-button does not bring user back here.
      window.location.replace(EXIT_URL);
      // Belt-and-braces - if replace is blocked, force a new tab close.
      setTimeout(function(){ try { window.open('','_self').close(); } catch(_){} }, 200);
    } catch (e) {
      window.location.href = EXIT_URL;
    }
  }

  function buildButton() {
    if (document.getElementById('rgitd-panic-btn')) return;
    var btn = document.createElement('button');
    btn.id = 'rgitd-panic-btn';
    btn.type = 'button';
    btn.setAttribute('aria-label', 'Quick exit - leave this site immediately');
    btn.setAttribute('title', 'Quick exit (or press Esc twice)');
    btn.innerHTML = '<svg viewBox="0 0 24 24" width="11" height="11" aria-hidden="true" style="vertical-align:-1px;margin-right:5px;"><path d="M14 3 L21 3 L21 10 M21 3 L11 13 M9 5 H5 A2 2 0 0 0 3 7 V19 A2 2 0 0 0 5 21 H17 A2 2 0 0 0 19 19 V15" stroke="currentColor" stroke-width="1.6" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>EXIT';
    btn.style.cssText = [
      'position:fixed',
      'right:14px',
      'bottom:14px',
      'z-index:9999',
      'background:rgba(92,26,26,0.9)',
      'color:#f5e9c8',
      'border:1px solid #c9a961',
      'border-radius:2px',
      'padding:5px 9px',
      "font-family:'Cinzel',serif",
      'font-size:9px',
      'letter-spacing:2px',
      'cursor:pointer',
      'box-shadow:0 2px 6px rgba(0,0,0,0.35)',
      'backdrop-filter:blur(4px)',
      '-webkit-backdrop-filter:blur(4px)',
      'transition:background 0.15s'
    ].join(';');
    btn.addEventListener('mouseover', function(){ btn.style.background = 'rgba(122,36,36,0.95)'; });
    btn.addEventListener('mouseout',  function(){ btn.style.background = 'rgba(92,26,26,0.9)'; });
    btn.addEventListener('click', quickExit);
    document.body.appendChild(btn);
  }

  // Keyboard shortcut: two Esc presses within 1.5s
  var lastEsc = 0;
  document.addEventListener('keydown', function(e){
    if (e.key !== 'Escape') return;
    var now = Date.now();
    if (now - lastEsc < 1500) { quickExit(); return; }
    lastEsc = now;
  });

  // Print-safe: never show in print
  var style = document.createElement('style');
  style.textContent = '@media print { #rgitd-panic-btn { display:none !important; } }';
  document.head.appendChild(style);

  // Crisis strip numbers: on a phone, tapping "000" or "1800 737 732" should
  // dial. On a laptop with a mouse, clicking a tel: link just launches
  // whatever telephony app is installed (Skype, Teams) for no reason - the
  // number is only there to be read and typed on another phone. Detect a
  // coarse (touch) pointer at load time and disable navigation everywhere
  // else, leaving the numbers visible and selectable either way.
  function deactivateCrisisLinksOnDesktop() {
    var isTouch = window.matchMedia && window.matchMedia('(pointer: coarse)').matches;
    if (isTouch) return;
    document.querySelectorAll('.crisis-strip .crisis-link').forEach(function (a) {
      a.classList.add('crisis-link-inert');
      a.addEventListener('click', function (e) { e.preventDefault(); });
    });
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', buildButton);
    document.addEventListener('DOMContentLoaded', deactivateCrisisLinksOnDesktop);
  } else {
    buildButton();
    deactivateCrisisLinksOnDesktop();
  }
})();
