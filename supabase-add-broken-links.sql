-- ============================================================
-- T1.2 - Dead-link monitoring
-- Paste into Supabase SQL Editor and Run.
-- Idempotent - safe to re-run.
-- ============================================================

create table if not exists public.broken_links (
  id          uuid        primary key default gen_random_uuid(),
  url         text        not null,
  status_code int,                    -- HTTP status (404, 500, 0 if network error)
  error_msg   text,                   -- human-readable error
  found_in    text[],                 -- list of doc slugs/files where this URL appears
  first_seen  timestamptz default now(),
  last_seen   timestamptz default now(),
  resolved    boolean     default false,
  host_notes  text
);

create unique index if not exists broken_links_url_unique on public.broken_links (url);
create index if not exists broken_links_resolved_idx on public.broken_links (resolved);

alter table public.broken_links enable row level security;

-- Only host can do anything with broken_links
drop policy if exists "host can read broken_links" on public.broken_links;
create policy "host can read broken_links"
  on public.broken_links for select
  using ( exists (select 1 from public.profiles where profiles.id = auth.uid() and profiles.role = 'host') );

drop policy if exists "host can insert broken_links" on public.broken_links;
create policy "host can insert broken_links"
  on public.broken_links for insert
  to authenticated
  with check ( exists (select 1 from public.profiles where profiles.id = auth.uid() and profiles.role = 'host') );

drop policy if exists "host can update broken_links" on public.broken_links;
create policy "host can update broken_links"
  on public.broken_links for update
  using ( exists (select 1 from public.profiles where profiles.id = auth.uid() and profiles.role = 'host') );

drop policy if exists "host can delete broken_links" on public.broken_links;
create policy "host can delete broken_links"
  on public.broken_links for delete
  using ( exists (select 1 from public.profiles where profiles.id = auth.uid() and profiles.role = 'host') );

-- ============================================================
-- USEFUL QUERIES
-- ============================================================

-- Current open broken links
-- select url, status_code, error_msg, found_in, first_seen
-- from public.broken_links
-- where resolved = false
-- order by first_seen desc;

-- Mark a link as resolved (after you've fixed it in the source docs)
-- update public.broken_links set resolved = true where url = 'https://example.com/broken';
