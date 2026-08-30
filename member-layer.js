// ============================================================
// ROOTS GROW IN THE DARK - member layer
// Loads Supabase client (defensively), injects flag widget on every page,
// handles signup form submission on signup.html.
// Falls back to "coming soon" mode if config is not yet set up.
// ============================================================

(function(){
  const cfg = window.RGITD_CONFIG || {};
  const isLive = cfg.IS_LIVE === true;

  // Defensive load of Supabase JS SDK from CDN, only if config is set.
  let supabasePromise = null;
  function getSupabase() {
    if (!isLive) return Promise.resolve(null);
    if (supabasePromise) return supabasePromise;
    supabasePromise = import('https://esm.sh/@supabase/supabase-js@2.45.0').then(mod => {
      // Explicit auth config so login persists reliably across page loads,
      // tab closes, and browser restarts. Shared storageKey means every
      // page on the site sees the same session — no accidental split
      // between separate Supabase client instances.
      return mod.createClient(cfg.SUPABASE_URL, cfg.SUPABASE_ANON_KEY, {
        auth: {
          persistSession: true,
          autoRefreshToken: true,
          detectSessionInUrl: true,
          storage: window.localStorage,
          storageKey: 'rgitd-auth',
          flowType: 'pkce'
        }
      });
    }).catch(err => {
      console.warn('Supabase SDK failed to load:', err);
      return null;
    });
    return supabasePromise;
  }

  // ============================================================
  // PAGE VIEW TRACKING - anonymous, privacy-respecting
  // Records: path, title, doc slug, truncated referrer, session ID,
  // mobile-vs-desktop. No IP, no fingerprinting, no PII.
  // ============================================================
  function getSessionId() {
    // Per-tab session: reset when the tab closes. No cross-site tracking.
    let s = sessionStorage.getItem('rgitd_sess');
    if (!s) {
      // Random 16-char ID, just enough to count unique visits this session
      s = (crypto && crypto.randomUUID)
        ? crypto.randomUUID().slice(0, 16)
        : Math.random().toString(36).slice(2, 18);
      sessionStorage.setItem('rgitd_sess', s);
    }
    return s;
  }

  function getDocSlug() {
    // Pull the ?d= param if we're on doc.html
    if (!location.pathname.endsWith('doc.html')) return null;
    const m = location.search.match(/[?&]d=([^&]+)/);
    return m ? decodeURIComponent(m[1]) : null;
  }

  function getTruncatedReferrer() {
    if (!document.referrer) return null;
    try {
      const u = new URL(document.referrer);
      // Just host - never the full URL (privacy)
      return u.host;
    } catch (_) { return null; }
  }

  function recordPageView() {
    if (!cfg.FEATURES || cfg.FEATURES.page_views === false) return;
    // Don't track if user has DoNotTrack on
    if (navigator.doNotTrack === '1') return;
    // Don't track on signup/thank-you flows (less noise)
    if (location.pathname.endsWith('signup.html')) return;

    getSupabase().then(sb => {
      if (!sb) return;
      sb.from('page_views').insert({
        page_path:  location.pathname + location.search,
        page_title: document.title || null,
        doc_slug:   getDocSlug(),
        referrer:   getTruncatedReferrer(),
        session_id: getSessionId(),
        is_mobile:  /Mobi|Android|iPhone|iPad/i.test(navigator.userAgent)
      }).then(({ error }) => {
        if (error) console.warn('page view track failed:', error.message);
      });
    });
  }

  // ============================================================
  // FLAG WIDGET - floating "Flag this page" button on every page
  // ============================================================
  function injectFlagWidget() {
    if (!cfg.FEATURES || !cfg.FEATURES.flag_widget) return;
    // Don't inject on signup page itself (less clutter)
    if (location.pathname.endsWith('signup.html')) return;

    const btn = document.createElement('button');
    btn.className = 'flag-btn';
    btn.type = 'button';
    btn.setAttribute('aria-label', 'Flag an issue with this page');
    btn.setAttribute('title', 'Flag this page');
    // Kayla 2026-06-28: shrunk to a tiny red flag icon — the label sits
    // in a visually-hidden span (screen reader / keyboard a11y) and
    // surfaces via a CSS ::after tooltip on hover.
    btn.innerHTML = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 21 V4 H17 L14 8 L17 12 H5"/></svg><span class="flag-btn-text">Flag this page</span>';
    btn.addEventListener('click', openFlagModal);
    document.body.appendChild(btn);
  }

  // Saved-docs bookmark icon, injected into the topbar so /saved.html
  // is actually discoverable. Was previously orphaned — users could click
  // Save on a doc but had no way to find their saved list.
  function injectSavedIcon() {
    if (location.pathname.endsWith('saved.html')) return;
    var topbar = document.querySelector('.topbar > div:last-child');
    if (!topbar || topbar === document.querySelector('.topbar')) return;
    if (topbar.querySelector('.saved-icon')) return;

    var link = document.createElement('a');
    link.href = 'saved.html';
    link.className = 'saved-icon';
    link.setAttribute('aria-label', 'Your saved docs');
    link.setAttribute('title', 'Your saved docs');
    link.innerHTML = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 3 H18 V21 L12 17 L6 21 Z"/></svg>';

    // Try to surface a count badge if there's anything in localStorage.
    try {
      var saved = JSON.parse(localStorage.getItem('rgitd-saved-docs') || '[]');
      if (Array.isArray(saved) && saved.length > 0) {
        link.setAttribute('data-count', String(saved.length));
      }
    } catch (e) {}

    // Kayla 2026-06-30: bookmark on the RIGHT side of the topbar row
    // (near A+), not the left. Appending puts it at the end.
    topbar.appendChild(link);
  }

  function openFlagModal() {
    if (document.getElementById('flag-modal-overlay')) return;
    const overlay = document.createElement('div');
    overlay.id = 'flag-modal-overlay';
    overlay.className = 'flag-modal-overlay';
    overlay.innerHTML = `
      <div class="flag-modal" role="dialog" aria-labelledby="flag-modal-title">
        <button class="flag-modal-close" aria-label="Close" type="button">&times;</button>
        <div class="flag-modal-label">Flag this page</div>
        <h2 id="flag-modal-title">Something wrong, missing, or worth adding?</h2>
        <p class="flag-modal-sub">All flags go to the host. Optional email if you want a reply. Anonymous is fine.</p>
        <form id="flag-form">
          <label class="flag-field">
            <span>What kind of issue?</span>
            <select name="flag_type" required>
              <option value="">Choose one</option>
              <option value="broken-link">Broken link or 404</option>
              <option value="out-of-date">Information is out of date</option>
              <option value="factual-error">Factual error</option>
              <option value="missing-context">Missing context or section</option>
              <option value="typo">Typo or formatting</option>
              <option value="suggestion">Suggestion to add</option>
              <option value="other">Other</option>
            </select>
          </label>
          <label class="flag-field">
            <span>Describe it</span>
            <textarea name="description" rows="4" required placeholder="What did you see? What were you looking for?"></textarea>
          </label>
          <label class="flag-field">
            <span>Email (optional, for follow-up)</span>
            <input type="email" name="reporter_email" placeholder="you@example.com">
          </label>
          <label class="flag-field">
            <span>Name (optional)</span>
            <input type="text" name="reporter_name" placeholder="What should we call you?">
          </label>
          <input type="hidden" name="page_url" id="flag-page-url">
          <input type="hidden" name="page_title" id="flag-page-title">
          <div class="flag-submit-row">
            <button type="submit" class="flag-submit">Send flag</button>
            <span class="flag-status" id="flag-status"></span>
          </div>
        </form>
      </div>
    `;
    document.body.appendChild(overlay);
    document.getElementById('flag-page-url').value  = location.href;
    document.getElementById('flag-page-title').value = document.title;

    overlay.querySelector('.flag-modal-close').addEventListener('click', closeFlagModal);
    overlay.addEventListener('click', e => { if (e.target === overlay) closeFlagModal(); });
    document.getElementById('flag-form').addEventListener('submit', submitFlag);
  }

  function closeFlagModal() {
    const overlay = document.getElementById('flag-modal-overlay');
    if (overlay) overlay.remove();
  }

  async function submitFlag(e) {
    e.preventDefault();
    const form = e.target;
    const status = document.getElementById('flag-status');
    const fd = new FormData(form);
    const payload = {
      page_url:       fd.get('page_url'),
      page_title:     fd.get('page_title'),
      flag_type:      fd.get('flag_type'),
      description:    fd.get('description'),
      reporter_email: fd.get('reporter_email') || null,
      reporter_name:  fd.get('reporter_name')  || null
    };

    status.textContent = 'Sending...';
    status.style.color = 'var(--ink-mute)';

    if (!isLive) {
      // Backend not configured yet - acknowledge so the form still feels real
      console.log('[Flag submission - backend not live]', payload);
      status.textContent = 'Got it. Backend will be live soon.';
      status.style.color = 'var(--gold)';
      setTimeout(closeFlagModal, 1800);
      return;
    }

    const sb = await getSupabase();
    if (!sb) {
      status.textContent = 'Could not connect. Please try again later.';
      status.style.color = '#c97a7a';
      return;
    }
    const { error } = await sb.from('flags').insert(payload);
    if (error) {
      console.warn('Flag insert error:', error);
      status.textContent = 'Could not send. Please try again.';
      status.style.color = '#c97a7a';
      return;
    }
    status.textContent = 'Thank you. The host has been notified.';
    status.style.color = 'var(--gold)';
    setTimeout(closeFlagModal, 1800);
  }

  // ============================================================
  // SIGNUP FORM - handler for signup.html
  // ============================================================
  async function handleSignupSubmit(e) {
    e.preventDefault();
    const form = e.target;
    const status = document.getElementById('signup-status');
    const fd = new FormData(form);
    const payload = {
      email:  String(fd.get('email')  || '').trim().toLowerCase(),
      name:   String(fd.get('name')   || '').trim(),
      state:  fd.get('state') || null,
      reason: fd.get('reason') || null,
      source: 'signup-page'
    };
    if (!payload.email || !payload.name) {
      status.textContent = 'Name and email are needed.';
      status.style.color = '#c97a7a';
      return;
    }

    status.textContent = 'Sending...';
    status.style.color = 'var(--ink-mute)';

    if (!isLive) {
      console.log('[Signup - backend not live]', payload);
      status.textContent = 'Thank you. Backend will be live soon - your details have been logged locally for now.';
      status.style.color = 'var(--gold)';
      form.reset();
      return;
    }

    const sb = await getSupabase();
    if (!sb) {
      status.textContent = 'Could not connect. Please try again later.';
      status.style.color = '#c97a7a';
      return;
    }
    const { error } = await sb.from('mailing_list').insert(payload);
    if (error) {
      if ((error.code === '23505') || /duplicate/i.test(error.message || '')) {
        status.textContent = 'You are already signed up. Thank you for staying in touch.';
        status.style.color = 'var(--gold)';
        form.reset();
        return;
      }
      console.warn('Signup insert error:', error);
      status.textContent = 'Could not send. Please try again.';
      status.style.color = '#c97a7a';
      return;
    }
    status.textContent = 'Thank you. You are on the list.';
    status.style.color = 'var(--gold)';
    form.reset();
  }

  // ============================================================
  // AUTH HELPERS (A9 member infrastructure)
  // Exposed on window.RGITD_AUTH for use by login, dashboard, etc.
  // ============================================================
  let cachedProfile = null;

  // Use getSession() instead of getUser() — getSession reads from localStorage
  // and waits for Supabase's own initialisation (URL-fragment processing after
  // magic-link click, token refresh). getUser() makes a network call and races
  // with page load on slow connections, causing logged-in users to be wrongly
  // bounced back to the login screen.
  async function getUser() {
    const sb = await getSupabase();
    if (!sb) return null;
    const { data } = await sb.auth.getSession();
    return data && data.session && data.session.user || null;
  }

  async function getProfile(forceRefresh) {
    if (cachedProfile && !forceRefresh) return cachedProfile;
    const sb = await getSupabase();
    if (!sb) return null;
    const user = await getUser();
    if (!user) return null;
    const { data } = await sb.from('profiles').select('*').eq('id', user.id).maybeSingle();
    cachedProfile = data || null;
    return cachedProfile;
  }

  async function signInWithMagicLink(email, redirectTo) {
    const sb = await getSupabase();
    if (!sb) throw new Error('Auth not configured');
    const { error } = await sb.auth.signInWithOtp({
      email: String(email || '').trim().toLowerCase(),
      options: {
        emailRedirectTo: redirectTo || (location.origin + '/member-dashboard.html'),
        shouldCreateUser: true
      }
    });
    if (error) throw error;
    return true;
  }

  // Verify the 6-digit code from the sign-in email — the alternative to
  // clicking the magic link. Same email, either path works; whichever the
  // person finds easier. Signs them in directly on THIS page/tab, which
  // avoids the "link opened in a new window and the old tab is stuck"
  // problem entirely.
  async function verifyEmailCode(email, code) {
    const sb = await getSupabase();
    if (!sb) throw new Error('Auth not configured');
    const { data, error } = await sb.auth.verifyOtp({
      email: String(email || '').trim().toLowerCase(),
      token: String(code || '').trim(),
      type: 'email'
    });
    if (error) throw error;
    return data;
  }

  async function signOut() {
    const sb = await getSupabase();
    if (!sb) return;
    await sb.auth.signOut();
    cachedProfile = null;
    location.href = 'index.html';
  }

  async function requireAuth(redirectTo) {
    const user = await getUser();
    if (!user) {
      const next = encodeURIComponent(redirectTo || (location.pathname + location.search));
      location.href = 'login.html?next=' + next;
      return null;
    }
    return user;
  }

  async function updateProfile(patch) {
    const sb = await getSupabase();
    if (!sb) throw new Error('Auth not configured');
    const user = await getUser();
    if (!user) throw new Error('Not signed in');
    const { data, error } = await sb.from('profiles').update(patch).eq('id', user.id).select().single();
    if (error) throw error;
    cachedProfile = data;
    return data;
  }

  async function sendPhoneOtp(phone) {
    const sb = await getSupabase();
    if (!sb) throw new Error('Auth not configured');
    const { error } = await sb.auth.updateUser({ phone: phone });
    if (error) throw error;
    return true;
  }

  async function verifyPhoneOtp(phone, token) {
    const sb = await getSupabase();
    if (!sb) throw new Error('Auth not configured');
    const { error } = await sb.auth.verifyOtp({ phone: phone, token: token, type: 'phone_change' });
    if (error) throw error;
    await updateProfile({ phone_verified: true, phone: phone });
    return true;
  }

  function isHost(profile) {
    if (!profile) return false;
    return profile.role === 'host';
  }

  window.RGITD_AUTH = {
    getUser,
    getProfile,
    signInWithMagicLink,
    verifyEmailCode,
    signOut,
    requireAuth,
    updateProfile,
    sendPhoneOtp,
    verifyPhoneOtp,
    isHost
  };

  // ============================================================
  // SHARE — uses native Web Share API where available, else copies URL
  // ============================================================
  window.rgitdShare = async function() {
    const url = location.origin + location.pathname;
    const title = document.title || 'Roots Grow in the Dark';
    const text = 'A plain-language guide to Australian civic systems. Stay soft. Stay informed. Stay here.';
    if (navigator.share) {
      try { await navigator.share({ title, text, url }); return; }
      catch (err) { if (err.name === 'AbortError') return; }
    }
    try {
      await navigator.clipboard.writeText(url);
      showShareToast('LINK COPIED');
    } catch (_) {
      prompt('Copy this link to share:', url);
    }
  };

  function showShareToast(msg) {
    const t = document.createElement('div');
    t.textContent = msg;
    t.style.cssText = 'position:fixed; bottom:24px; left:50%; transform:translateX(-50%); padding:12px 20px; background:rgba(10,9,8,0.95); border:1px solid #c9a961; color:#c9a961; font-family:Cinzel,serif; font-size:11px; letter-spacing:2px; border-radius:3px; z-index:9999;';
    document.body.appendChild(t);
    setTimeout(() => t.remove(), 2400);
  }

  // ============================================================
  // TOP-RIGHT BUTTON SWAP — auth-aware top-bar.
  // Logged out: "Sign in" + "or join" link (unchanged)
  // Logged in: "Welcome back, [name]" + (if host) small "Host" link
  // Targets: any .btn linking to signup.html OR login.html in .topbar
  // ============================================================
  async function swapTopbarForSignedIn() {
    try {
      const user = await getUser();
      if (!user) return; // logged-out: leave the default "Sign in / Join" buttons
      const profile = await getProfile();
      const firstName = (profile && profile.display_name)
        ? profile.display_name.split(/\s+/)[0]
        : (user.email ? user.email.split('@')[0] : 'neighbour');

      // Swap the primary sign-in/join button into a Welcome-back greeting
      const targets = document.querySelectorAll(
        '.topbar a.btn[href="signup.html"], .topbar a.btn[href="login.html"], .topbar a.btn[href^="login.html?"]'
      );
      targets.forEach(a => {
        a.setAttribute('href', 'member-dashboard.html');
        a.setAttribute('aria-label', 'Open your member dashboard');
        a.innerHTML = '<svg viewBox="0 0 24 24"><circle cx="12" cy="8" r="3.5"/><path d="M5 21 Q5 14 12 14 Q19 14 19 21"/></svg>Welcome back, ' + escapeHtml(firstName);
      });

      // Hide the secondary "or join" link once signed in (no longer needed)
      const joinLink = document.getElementById('topbar-join');
      if (joinLink) joinLink.style.display = 'none';

      // Host-only access stays via direct URL (host-dashboard.html, admin.html).
      // Those pages enforce host-only access server-side; no need to advertise the role
      // in the topbar where anyone glancing at the screen could see it.
    } catch (err) { console.warn('Topbar swap failed:', err); }
  }
  function escapeHtml(s) {
    return String(s || '').replace(/[&<>"']/g, m => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[m]));
  }

  // ============================================================
  // BOOT
  // ============================================================
  // Shared back-to-top button for any page that doesn't already have one.
  // doc.html has its own inline implementation as part of its layout markup
  // — early return there so we don't double up.
  function injectBackToTop() {
    if (document.getElementById('backToTop')) return;
    var btn = document.createElement('button');
    btn.id = 'backToTop';
    btn.type = 'button';
    btn.setAttribute('aria-label', 'Back to top');
    btn.setAttribute('title', 'Back to top');
    btn.innerHTML = '<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="M12 19 V6 M5 12 L12 5 L19 12"/></svg>';
    document.body.appendChild(btn);

    var ticking = false;
    window.addEventListener('scroll', function(){
      if (ticking) return;
      ticking = true;
      window.requestAnimationFrame(function(){
        btn.classList.toggle('visible', window.scrollY > 300);
        ticking = false;
      });
    }, { passive: true });

    btn.addEventListener('click', function(){
      window.scrollTo({ top: 0, behavior: 'smooth' });
    });
  }

  // Grove link injection — only appears in the sidebar for members whose
  // profile has is_grove_member=true. Guests, non-vetted paid members,
  // and anyone else never even sees that the Grove page exists.
  async function injectGroveLink() {
    try {
      const profile = await getProfile();
      if (!profile || !profile.is_grove_member) return;
      const nav = document.querySelector('aside.sidebar nav.nav');
      if (!nav) return;
      if (nav.querySelector('a[href="grove.html"]')) return;
      // Skip on the grove page itself
      if (location.pathname.endsWith('grove.html')) return;

      const link = document.createElement('a');
      link.href = 'grove.html';
      link.className = 'nav-item';
      link.innerHTML = '<img src="images/community/grove-tile.webp" class="nav-img" alt="" loading="lazy">The Grove'
        + '<span style="display:block; font-family:\'Cormorant Garamond\',serif; font-style:italic; font-size:9px; letter-spacing:0.5px; text-transform:none; color:var(--ink-mute); opacity:0.75; margin-top:-2px;">private &middot; invited members</span>';
      link.title = 'The Grove: a private space for vetted members. Kayla can read everything posted here.';
      link.style.borderTop = '1px solid var(--gold-soft)';
      link.style.marginTop = '10px';
      link.style.paddingTop = '10px';
      nav.appendChild(link);
    } catch (e) { /* fail silent; the grove page itself gates access */ }
  }

  // Quiet "Site updated <date>" line in every footer, read from
  // version.json which the build script rewrites on every deploy. Visitors
  // can always see how fresh the site is without anyone maintaining a date
  // by hand. Fails silently if the file is missing (e.g. local preview).
  async function injectUpdatedStamp() {
    try {
      const footer = document.querySelector('footer');
      if (!footer || document.getElementById('rgitd-updated-stamp')) return;
      const res = await fetch('version.json', { cache: 'no-store' });
      if (!res.ok) return;
      const v = await res.json();
      if (!v || !v.display) return;
      const p = document.createElement('p');
      p.id = 'rgitd-updated-stamp';
      p.style.cssText = 'text-align:center; margin:12px 0 0; font-family:"Cormorant Garamond",serif; font-style:italic; font-size:12.5px; color:var(--ink-mute); opacity:0.8;';
      p.textContent = 'Site updated ' + v.display;
      footer.appendChild(p);
    } catch (e) { /* silent */ }
  }

  // Host quick access — Kayla asked for a fast way to reach the moderation
  // dashboard from anywhere on the site. Only injected when the signed-in
  // profile is the host; visitors and members never see it. Pages with the
  // standard sidebar get a nav item; pages without one (listing, trade,
  // community) get a small fixed pill bottom-left, mirroring the EXIT
  // button bottom-right.
  async function injectHostLink() {
    try {
      const profile = await getProfile();
      if (!profile || profile.role !== 'host') return;
      if (location.pathname.endsWith('host-dashboard.html')) return;
      if (document.getElementById('rgitd-host-link')) return;

      const nav = document.querySelector('aside.sidebar nav.nav');
      if (nav) {
        const link = document.createElement('a');
        link.id = 'rgitd-host-link';
        link.href = 'host-dashboard.html';
        link.className = 'nav-item';
        link.title = 'Host dashboard - moderation, members, contributions';
        link.innerHTML = '<svg class="nav-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><circle cx="12" cy="12" r="3"/><path d="M12 2 V5 M12 19 V22 M2 12 H5 M19 12 H22 M4.9 4.9 L7 7 M17 17 L19.1 19.1 M19.1 4.9 L17 7 M7 17 L4.9 19.1"/></svg>Host Dashboard';
        link.style.borderTop = '1px solid rgba(122, 36, 36, 0.5)';
        link.style.marginTop = '10px';
        link.style.paddingTop = '10px';
        nav.appendChild(link);
        return;
      }

      const pill = document.createElement('a');
      pill.id = 'rgitd-host-link';
      pill.href = 'host-dashboard.html';
      pill.title = 'Host dashboard - moderation, members, contributions';
      pill.innerHTML = '&#9881; HOST';
      pill.style.cssText = [
        'position:fixed', 'left:14px', 'bottom:14px', 'z-index:9999',
        'background:rgba(15,13,11,0.92)', 'color:#c9a961',
        'border:1px solid rgba(122,36,36,0.7)', 'border-radius:2px',
        'padding:5px 10px', "font-family:'Cinzel',serif", 'font-size:9px',
        'letter-spacing:2px', 'text-decoration:none',
        'box-shadow:0 2px 6px rgba(0,0,0,0.35)'
      ].join(';');
      document.body.appendChild(pill);
    } catch (e) { /* fail silent */ }
  }

  function init() {
    injectFlagWidget();
    injectSavedIcon();
    injectBackToTop();
    injectGroveLink();
    injectHostLink();
    injectUpdatedStamp();
    recordPageView();
    const signupForm = document.getElementById('signup-form');
    if (signupForm) signupForm.addEventListener('submit', handleSignupSubmit);
    swapTopbarForSignedIn();
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', init);
  } else {
    init();
  }
})();
