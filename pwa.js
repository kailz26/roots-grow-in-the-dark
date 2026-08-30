// PWA setup: offer install via a small pill in the topbar (next to Sign In
// / A+). Kayla 2026-06-30: the centered banner blocked content, moved to
// topbar. 2026-06-30 evening: the service worker was breaking the live
// site for visitors who had installed v48; SW registration removed here
// and a kill-switch SW shipped at /service-worker.js to clean up any
// browser that already installed the broken one. Install still works
// because PWA installability is driven by manifest.json, not the SW.

(function(){
  // Trigger the kill-switch service worker for any browser that already
  // registered the broken v48 SW. This activates the new SW which clears
  // caches and unregisters itself.
  if ('serviceWorker' in navigator) {
    window.addEventListener('load', function(){
      navigator.serviceWorker.getRegistrations().then(function(regs){
        if (!regs.length) return;
        // Force the kill-switch to install
        navigator.serviceWorker.register('/service-worker.js')
          .catch(function(){});
      });
    });
  }

  // 2) Install pill UI.
  var DISMISS_KEY = 'rgitd-pwa-install-dismissed';
  function isDismissed() {
    try { return localStorage.getItem(DISMISS_KEY) === '1'; }
    catch (e) { return false; }
  }
  function dismiss() {
    try { localStorage.setItem(DISMISS_KEY, '1'); }
    catch (e) {}
  }

  // Don't show if already running as an installed app
  var isStandalone = (window.matchMedia && window.matchMedia('(display-mode: standalone)').matches) ||
                     window.navigator.standalone === true;
  if (isStandalone) return;
  if (isDismissed()) return;

  var deferredPrompt = null;
  var ua = navigator.userAgent || '';
  var isIOS = /iPad|iPhone|iPod/.test(ua) && !window.MSStream;

  function findTopbarActions() {
    // The topbar's right-hand action row — where Sign In / Or Join / A+
    // are inserted. The second child of .topbar (the action row) is the
    // canonical insertion point.
    return document.querySelector('.topbar > div:last-child');
  }

  function buildPill() {
    var btn = document.createElement('button');
    btn.type = 'button';
    btn.className = 'install-pill';
    btn.setAttribute('aria-label', 'Install Roots as an app');
    btn.innerHTML =
      '<svg viewBox="0 0 24 24" aria-hidden="true">' +
        '<path d="M12 3 V15 M6 11 L12 17 L18 11 M5 21 H19" stroke-linecap="round" stroke-linejoin="round"/>' +
      '</svg>' +
      '<span>Install</span>';
    return btn;
  }

  function injectPillForBrowser() {
    if (document.querySelector('.install-pill')) return;
    var row = findTopbarActions();
    if (!row) return;
    var btn = buildPill();
    btn.addEventListener('click', function(){
      if (!deferredPrompt) return;
      deferredPrompt.prompt();
      deferredPrompt.userChoice.then(function(choice){
        if (choice.outcome === 'accepted') dismiss();
        deferredPrompt = null;
        btn.remove();
      });
    });
    // Insert at the start so install sits BEFORE Sign In, since installing
    // is a one-time-ever action and shouldn't compete with auth.
    row.insertBefore(btn, row.firstChild);
  }

  function injectPillForIOS() {
    if (document.querySelector('.install-pill')) return;
    var row = findTopbarActions();
    if (!row) return;
    var btn = buildPill();
    btn.setAttribute('data-ios-tip',
      "Tap the Share button in Safari, then choose Add to Home Screen.");
    var tipTimer = null;
    function showTip() {
      btn.classList.add('show-tip');
      clearTimeout(tipTimer);
      tipTimer = setTimeout(function(){ btn.classList.remove('show-tip'); }, 6000);
    }
    btn.addEventListener('click', showTip);
    btn.addEventListener('mouseenter', showTip);
    btn.addEventListener('focus', showTip);
    row.insertBefore(btn, row.firstChild);
  }

  // beforeinstallprompt fires on Chrome / Edge / Samsung Internet / Android
  // when the site meets PWA criteria. We capture the event and only show
  // the pill when we know install is actually available.
  window.addEventListener('beforeinstallprompt', function(e){
    e.preventDefault();
    deferredPrompt = e;
    // Wait for the topbar to exist; member-layer.js builds it on DOM ready
    if (document.readyState === 'loading') {
      document.addEventListener('DOMContentLoaded', injectPillForBrowser);
    } else {
      injectPillForBrowser();
    }
  });

  // iOS Safari: never fires beforeinstallprompt. Show the tip-style pill.
  if (isIOS) {
    if (document.readyState === 'loading') {
      document.addEventListener('DOMContentLoaded', injectPillForIOS);
    } else {
      injectPillForIOS();
    }
  }

  // Once installed, hide the pill forever
  window.addEventListener('appinstalled', function(){
    dismiss();
    var existing = document.querySelector('.install-pill');
    if (existing) existing.remove();
  });
})();
