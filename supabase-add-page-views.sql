-- ============================================================
-- T1.1 - Page view tracking
-- Paste into Supabase SQL Editor and Run.
-- Idempotent - safe to re-run.
-- ============================================================

-- The table itself - one row per page view, anonymous
create table if not exists public.page_views (
  id          uuid        primary key default gen_random_uuid(),
  page_path   text        not null,   -- /doc.html?d=centrelink
  page_title  text,                   -- "Centrelink - Roots Grow in the Dark"
  doc_slug    text,                   -- "centrelink" - extracted from path for easier grouping
  referrer    text,                   -- where they came from (truncated to host)
  session_id  text,                   -- random per-browser-session ID (NOT a user ID)
  is_mobile   boolean,                -- quick mobile vs desktop split
  country     text,                   -- optional, from Cloudflare header if available
  viewed_at   timestamptz default now()
);

-- Indexes for fast queries
create index if not exists page_views_path_idx       on public.page_views (page_path);
create index if not exists page_views_slug_idx       on public.page_views (doc_slug);
create index if not exists page_views_viewed_idx     on public.page_views (viewed_at desc);
create index if not exists page_views_session_idx    on public.page_views (session_id);

-- Row Level Security
alter table public.page_views enable row level security;

-- Anyone can insert (anonymous page views from the browser)
drop policy if exists "anyone can record page view" on public.page_views;
create policy "anyone can record page view"
  on public.page_views for insert
  to anon, authenticated
  with check (true);

-- Only host can read
drop policy if exists "host can read page views" on public.page_views;
create policy "host can read page views"
  on public.page_views for select
  using ( exists (select 1 from public.profiles where profiles.id = auth.uid() and profiles.role = 'host') );

-- Only host can delete (for cleanup of test rows)
drop policy if exists "host can delete page views" on public.page_views;
create policy "host can delete page views"
  on public.page_views for delete
  using ( exists (select 1 from public.profiles where profiles.id = auth.uid() and profiles.role = 'host') );

-- ============================================================
-- USEFUL QUERIES - save these as snippets in SQL Editor for later
-- (you can run these any time to see what's being read)
-- ============================================================

-- Top 20 most-viewed pages, all time
-- select doc_slug, page_title, count(*) as views
-- from public.page_views
-- where doc_slug is not null
-- group by doc_slug, page_title
-- order by views desc
-- limit 20;

-- Top 20 most-viewed pages this week
-- select doc_slug, page_title, count(*) as views
-- from public.page_views
-- where doc_slug is not null and viewed_at >= now() - interval '7 days'
-- group by doc_slug, page_title
-- order by views desc
-- limit 20;

-- Daily traffic for the last 30 days
-- select date_trunc('day', viewed_at) as day, count(*) as views, count(distinct session_id) as visitors
-- from public.page_views
-- where viewed_at >= now() - interval '30 days'
-- group by day
-- order by day desc;

-- Where people come from (top referrers)
-- select referrer, count(*) as visits
-- from public.page_views
-- where referrer is not null and referrer != ''
-- group by referrer
-- order by visits desc
-- limit 20;

-- Mobile vs desktop split
-- select is_mobile, count(*) from public.page_views group by is_mobile;

-- Approximate unique visitors per day (by session_id)
-- select date_trunc('day', viewed_at) as day, count(distinct session_id) as visitors
-- from public.page_views
-- group by day
-- order by day desc
-- limit 30;
