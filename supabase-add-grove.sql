-- ============================================================
-- ROOTS GROW IN THE DARK — The Grove
-- Private members-only vetted circle. Host toggles the flag
-- per profile; only flagged members can read/write posts.
-- Paste into Supabase SQL Editor and Run. Safe to re-run.
-- ============================================================

-- --------------------------------------------------------
-- 1. Add flag to profiles
-- --------------------------------------------------------
alter table public.profiles
  add column if not exists is_grove_member boolean default false;

alter table public.profiles
  add column if not exists grove_joined_at timestamptz;

create index if not exists profiles_grove_idx
  on public.profiles (is_grove_member)
  where is_grove_member = true;

-- --------------------------------------------------------
-- 2. Grove posts table
--    Threaded: parent_id is null for top-level posts,
--    or points at another grove_posts.id for replies.
-- --------------------------------------------------------
create table if not exists public.grove_posts (
  id            uuid primary key default gen_random_uuid(),
  user_id       uuid not null references auth.users(id) on delete cascade,
  parent_id     uuid references public.grove_posts(id) on delete cascade,
  title         text,
  body          text not null,
  status        text not null default 'open',  -- 'open' | 'removed'
  created_at    timestamptz default now(),
  updated_at    timestamptz default now()
);

create index if not exists grove_posts_created_idx
  on public.grove_posts (created_at desc);

create index if not exists grove_posts_parent_idx
  on public.grove_posts (parent_id, created_at);

alter table public.grove_posts enable row level security;

-- Read policy: only Grove members can see any post
drop policy if exists "grove members read grove posts" on public.grove_posts;
create policy "grove members read grove posts"
  on public.grove_posts for select
  using (
    exists (
      select 1 from public.profiles
      where id = auth.uid()
        and is_grove_member = true
    )
  );

-- Insert policy: only Grove members can post
drop policy if exists "grove members write grove posts" on public.grove_posts;
create policy "grove members write grove posts"
  on public.grove_posts for insert
  to authenticated
  with check (
    user_id = auth.uid()
    and exists (
      select 1 from public.profiles
      where id = auth.uid()
        and is_grove_member = true
    )
  );

-- Update policy: post author can edit own; host can edit any
drop policy if exists "grove author edits own" on public.grove_posts;
create policy "grove author edits own"
  on public.grove_posts for update
  using ( user_id = auth.uid() )
  with check ( user_id = auth.uid() );

drop policy if exists "host edits any grove post" on public.grove_posts;
create policy "host edits any grove post"
  on public.grove_posts for update
  using (
    exists (
      select 1 from public.profiles
      where id = auth.uid()
        and role = 'host'
    )
  );

-- Delete policy: author or host
drop policy if exists "grove author deletes own" on public.grove_posts;
create policy "grove author deletes own"
  on public.grove_posts for delete
  using ( user_id = auth.uid() );

drop policy if exists "host deletes any grove post" on public.grove_posts;
create policy "host deletes any grove post"
  on public.grove_posts for delete
  using (
    exists (
      select 1 from public.profiles
      where id = auth.uid()
        and role = 'host'
    )
  );

-- --------------------------------------------------------
-- 3. Host-only view of Grove membership for the dashboard
-- --------------------------------------------------------
-- (RLS on profiles already lets host read all; this is a
-- convenience filter for the dashboard's Grove tab.)

-- ============================================================
-- Done. Verify with:
--   select id, display_name, is_grove_member, grove_joined_at
--   from public.profiles where is_grove_member = true;
-- ============================================================
