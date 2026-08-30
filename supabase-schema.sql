-- ============================================================
-- ROOTS GROW IN THE DARK - Supabase schema (idempotent)
-- Paste this into the Supabase SQL Editor (SQL > New query) and Run.
-- Safe to re-run any number of times - drops and re-creates policies cleanly.
-- ============================================================

-- --------------------------------------------------------
-- mailing_list: anonymous signups for "stay in touch"
-- --------------------------------------------------------
create table if not exists public.mailing_list (
  id         uuid        primary key default gen_random_uuid(),
  email      text        not null,
  name       text,
  state      text,
  reason     text,
  source     text        default 'signup-page',
  created_at timestamptz default now()
);
create unique index if not exists mailing_list_email_unique
  on public.mailing_list (lower(email));

-- --------------------------------------------------------
-- flags: any visitor can flag a page issue
-- --------------------------------------------------------
create table if not exists public.flags (
  id              uuid        primary key default gen_random_uuid(),
  page_url        text        not null,
  page_title      text,
  flag_type       text        not null,   -- broken-link | factual-error | missing-context | typo | suggestion
  description     text        not null,
  reporter_email  text,
  reporter_name   text,
  status          text        default 'open',
  host_notes      text,
  created_at      timestamptz default now(),
  resolved_at     timestamptz
);
create index if not exists flags_status_idx on public.flags (status);
create index if not exists flags_created_idx on public.flags (created_at desc);

-- --------------------------------------------------------
-- profiles: extra metadata for authenticated users
-- --------------------------------------------------------
create table if not exists public.profiles (
  id           uuid        primary key references auth.users(id) on delete cascade,
  display_name text,
  state        text,
  role         text        default 'member',  -- member | host
  phone_verified boolean   default false,
  paid_member  boolean     default false,
  created_at   timestamptz default now()
);

-- --------------------------------------------------------
-- trade_offers: barter listings (Layer 3)
-- --------------------------------------------------------
create table if not exists public.trade_offers (
  id            uuid        primary key default gen_random_uuid(),
  user_id       uuid        references auth.users(id) on delete cascade,
  title         text        not null,
  i_offer       text        not null,
  i_want        text        not null,
  state         text,
  suburb        text,
  contact_method text       not null,
  status        text        default 'pending',
  approved_by   uuid,
  approved_at   timestamptz,
  created_at    timestamptz default now(),
  updated_at    timestamptz default now()
);
create index if not exists trade_offers_status_idx on public.trade_offers (status);

-- --------------------------------------------------------
-- Row Level Security
-- --------------------------------------------------------
alter table public.mailing_list enable row level security;
alter table public.flags        enable row level security;
alter table public.profiles     enable row level security;
alter table public.trade_offers enable row level security;

-- POLICIES (drop-then-create so re-runs work cleanly)

drop policy if exists "anon can insert mailing_list" on public.mailing_list;
create policy "anon can insert mailing_list"
  on public.mailing_list for insert
  to anon, authenticated
  with check (true);

drop policy if exists "host can read mailing_list" on public.mailing_list;
create policy "host can read mailing_list"
  on public.mailing_list for select
  using ( exists (select 1 from public.profiles where profiles.id = auth.uid() and profiles.role = 'host') );

drop policy if exists "anon can insert flags" on public.flags;
create policy "anon can insert flags"
  on public.flags for insert
  to anon, authenticated
  with check (true);

drop policy if exists "host can read all flags" on public.flags;
create policy "host can read all flags"
  on public.flags for select
  using ( exists (select 1 from public.profiles where profiles.id = auth.uid() and profiles.role = 'host') );

drop policy if exists "host can update flags" on public.flags;
create policy "host can update flags"
  on public.flags for update
  using ( exists (select 1 from public.profiles where profiles.id = auth.uid() and profiles.role = 'host') );

drop policy if exists "users read own profile" on public.profiles;
create policy "users read own profile"
  on public.profiles for select
  using ( id = auth.uid() );

drop policy if exists "users update own profile" on public.profiles;
create policy "users update own profile"
  on public.profiles for update
  using ( id = auth.uid() );

drop policy if exists "host reads all profiles" on public.profiles;
create policy "host reads all profiles"
  on public.profiles for select
  using ( exists (select 1 from public.profiles p2 where p2.id = auth.uid() and p2.role = 'host') );

drop policy if exists "anyone can read active trade_offers" on public.trade_offers;
create policy "anyone can read active trade_offers"
  on public.trade_offers for select
  using ( status in ('active','paused') );

drop policy if exists "paid members can insert trade_offers" on public.trade_offers;
create policy "paid members can insert trade_offers"
  on public.trade_offers for insert
  to authenticated
  with check ( exists (select 1 from public.profiles where profiles.id = auth.uid() and profiles.paid_member = true) );

drop policy if exists "owner can update own trade_offer" on public.trade_offers;
create policy "owner can update own trade_offer"
  on public.trade_offers for update
  using ( user_id = auth.uid() );

drop policy if exists "host can read all trade_offers" on public.trade_offers;
create policy "host can read all trade_offers"
  on public.trade_offers for select
  using ( exists (select 1 from public.profiles where profiles.id = auth.uid() and profiles.role = 'host') );

drop policy if exists "host can update all trade_offers" on public.trade_offers;
create policy "host can update all trade_offers"
  on public.trade_offers for update
  using ( exists (select 1 from public.profiles where profiles.id = auth.uid() and profiles.role = 'host') );

-- --------------------------------------------------------
-- Helper: auto-create profile when a user signs up
-- --------------------------------------------------------
create or replace function public.handle_new_user()
returns trigger
language plpgsql
security definer
as $$
begin
  insert into public.profiles (id, display_name)
  values (new.id, new.raw_user_meta_data->>'name');
  return new;
end;
$$;

drop trigger if exists on_auth_user_created on auth.users;
create trigger on_auth_user_created
  after insert on auth.users
  for each row execute function public.handle_new_user();

-- ============================================================
-- After running this script:
-- 1. Sign up yourself via the site to create your auth user (Layer 2 task)
-- 2. In SQL Editor, run:
--    update public.profiles set role = 'host' where id = 'YOUR-AUTH-USER-ID';
--    (Find your ID under Authentication > Users in the Supabase dashboard)
-- 3. You can now read everything as host.
-- ============================================================
