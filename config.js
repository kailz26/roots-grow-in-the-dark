// ============================================================
// ROOTS GROW IN THE DARK - site configuration
// Edit this file once when you set up Supabase.
// See SUPABASE_SETUP.md for the step-by-step.
// ============================================================

window.RGITD_CONFIG = {
  // From Supabase dashboard > Settings > API / Data API
  // Both values are safe to expose - the publishable key is designed for browser use
  // and is protected by the Row Level Security policies in supabase-schema.sql
  SUPABASE_URL: 'https://kfekuqycpfttfocjfsnj.supabase.co',
  SUPABASE_ANON_KEY: 'sb_publishable_jo58ekNZM8T0LpbrhaDfRA_P7lsOQbx',

  // Your host email - the one you signed up with. Used to gate the host dashboard.
  HOST_EMAIL: 'kayla.a.m@pm.me',

  // Where to send people who want to financially contribute.
  CONTRIBUTION_URL: 'https://ko-fi.com/rootsgrowinthedark',

  // Feature flags - flip to true once Supabase is wired up
  FEATURES: {
    signup_form: true,    // signup.html signup
    flag_widget: true,    // floating "Flag this" button on every page
    page_views: true,     // anonymous page view tracking for "most read docs"
    trade_offs: false,    // Layer 3 - off until Supabase is configured
    host_dashboard: false // Layer 2 - off until Supabase is configured
  }
};

// If Supabase URL is empty, the member layer falls back to "coming soon" mode
// so the rest of the site keeps working while you set up the backend.
window.RGITD_CONFIG.IS_LIVE = !!(window.RGITD_CONFIG.SUPABASE_URL && window.RGITD_CONFIG.SUPABASE_ANON_KEY);
