-- ============================================================
-- ROOTS GROW IN THE DARK - A9 trade system schema extension
-- Paste into Supabase SQL Editor and Run. Safe to re-run.
-- Builds on top of supabase-schema.sql (run that one first).
--
-- Adds:
--   * profile fields (skills, suburb, digest opt-in, helpful count)
--   * extended listing model (6-state lifecycle, categories, expiry, sensitive flag)
--   * listing_comments (public conversation thread)
--   * contact_reveals (private 2-slot contact share via email)
--   * helpful_marks (community reputation)
--   * listing_completions (mutual confirmation)
--   * digest_subscriptions (daily email opt-ins)
--   * helper functions and views
-- ============================================================

-- --------------------------------------------------------
-- 1. Profile extensions
-- --------------------------------------------------------
alter table public.profiles add column if not exists suburb text;
alter table public.profiles add column if not exists skills text[];
alter table public.profiles add column if not exists about text;
alter table public.profiles add column if not exists helpful_count int default 0;
alter table public.profiles add column if not exists phone text;
alter table public.profiles add column if not exists digest_enabled boolean default false;
alter table public.profiles add column if not exists digest_categories text[];
alter table public.profiles add column if not exists digest_states text[];
alter table public.profiles add column if not exists digest_token uuid default gen_random_uuid();
alter table public.profiles add column if not exists contact_reveal_credits int default 2;
alter table public.profiles add column if not exists last_seen_at timestamptz;

create index if not exists profiles_skills_idx on public.profiles using gin (skills);

-- --------------------------------------------------------
-- 2. Categories reference (the six community zones)
-- --------------------------------------------------------
create table if not exists public.listing_categories (
  slug text primary key,
  label text not null,
  description text,
  is_sensitive boolean default false,
  sort_order int default 0
);

insert into public.listing_categories (slug, label, description, is_sensitive, sort_order) values
  ('skill-swaps',        'Skill Swaps',        'Trade hours, lessons, or know-how. A mechanic teaches an electrician. A baker swaps lessons for childcare.', false, 10),
  ('tool-library',       'Tool Library',       'Borrow, lend, or share equipment. Trailers, drop saws, sewing machines, baby gear.', false, 20),
  ('food-growing',       'Food & Growing',     'Garden surplus, seeds, preserves. Help with planting or harvest. Bartered meals.', false, 30),
  ('community-action',   'Community Action',   'Verge cleanups, working bees, projects that need many hands. Civic gatherings.', false, 40),
  ('emergency-support',  'Emergency Support',  'Hardship help when needed urgently. Meal trains, rides to appointments, short-term housing. Sensitive — keep responses kind.', true, 50),
  ('citizens-companion', 'Citizen''s Companion','Help with forms, applications, navigating Centrelink, ATO, AHPRA. People who have been through it walking with people who are new to it.', false, 60)
on conflict (slug) do update set
  label = excluded.label,
  description = excluded.description,
  is_sensitive = excluded.is_sensitive,
  sort_order = excluded.sort_order;

alter table public.listing_categories enable row level security;
drop policy if exists "anyone reads categories" on public.listing_categories;
create policy "anyone reads categories" on public.listing_categories for select using (true);

-- --------------------------------------------------------
-- 3. Extend trade_offers into the full listing model
--    Status states:
--      draft               (not yet visible)
--      open                (visible, accepting interest)
--      in_progress         (host + responder have agreed; arrangement underway)
--      awaiting_confirmation (one side marked complete; waiting for the other)
--      complete            (both sides confirmed; archived)
--      paused              (host paused; not visible to public)
--      closed              (cancelled or expired)
-- --------------------------------------------------------
alter table public.trade_offers add column if not exists category text references public.listing_categories(slug);
alter table public.trade_offers add column if not exists description text;
alter table public.trade_offers add column if not exists sensitive boolean default false;
alter table public.trade_offers add column if not exists expires_at timestamptz;
alter table public.trade_offers add column if not exists in_progress_with uuid references auth.users(id);
alter table public.trade_offers add column if not exists last_activity_at timestamptz default now();
alter table public.trade_offers add column if not exists view_count int default 0;
alter table public.trade_offers add column if not exists comment_count int default 0;
alter table public.trade_offers add column if not exists archived_until timestamptz;
alter table public.trade_offers add column if not exists is_featured boolean default false;

create index if not exists trade_offers_category_idx on public.trade_offers (category);
create index if not exists trade_offers_state_idx    on public.trade_offers (state);
create index if not exists trade_offers_open_recent  on public.trade_offers (last_activity_at desc) where status = 'open';

-- Backfill last_activity_at for any rows that pre-date this migration
update public.trade_offers set last_activity_at = created_at where last_activity_at is null;
update public.trade_offers set expires_at = created_at + interval '10 days' where expires_at is null and status = 'open';

-- --------------------------------------------------------
-- 4. Listing comments (public conversation thread)
-- --------------------------------------------------------
create table if not exists public.listing_comments (
  id              uuid primary key default gen_random_uuid(),
  listing_id      uuid not null references public.trade_offers(id) on delete cascade,
  user_id         uuid not null references auth.users(id) on delete cascade,
  body            text not null,
  is_owner        boolean default false,   -- true when comment is from listing.user_id
  created_at      timestamptz default now()
);
create index if not exists listing_comments_listing_idx on public.listing_comments (listing_id, created_at);
create index if not exists listing_comments_user_idx    on public.listing_comments (user_id);

alter table public.listing_comments enable row level security;

drop policy if exists "anyone reads comments on open listings" on public.listing_comments;
create policy "anyone reads comments on open listings"
  on public.listing_comments for select
  using (
    exists (select 1 from public.trade_offers t where t.id = listing_id
            and t.status in ('open','in_progress','awaiting_confirmation','complete'))
  );

drop policy if exists "paid members can comment" on public.listing_comments;
create policy "paid members can comment"
  on public.listing_comments for insert
  to authenticated
  with check (
    user_id = auth.uid()
    and exists (select 1 from public.profiles where id = auth.uid() and paid_member = true)
  );

drop policy if exists "comment author can delete own" on public.listing_comments;
create policy "comment author can delete own"
  on public.listing_comments for delete
  using ( user_id = auth.uid() );

drop policy if exists "host moderates comments" on public.listing_comments;
create policy "host moderates comments"
  on public.listing_comments for all
  using ( exists (select 1 from public.profiles where id = auth.uid() and role = 'host') )
  with check ( exists (select 1 from public.profiles where id = auth.uid() and role = 'host') );

-- Maintain comment_count + last_activity_at on the listing
create or replace function public.bump_listing_on_comment()
returns trigger language plpgsql security definer as $$
begin
  if TG_OP = 'INSERT' then
    update public.trade_offers
       set comment_count = comment_count + 1,
           last_activity_at = now()
     where id = new.listing_id;
    return new;
  elsif TG_OP = 'DELETE' then
    update public.trade_offers
       set comment_count = greatest(comment_count - 1, 0)
     where id = old.listing_id;
    return old;
  end if;
  return null;
end; $$;

drop trigger if exists trg_listing_comments_count on public.listing_comments;
create trigger trg_listing_comments_count
  after insert or delete on public.listing_comments
  for each row execute function public.bump_listing_on_comment();

-- --------------------------------------------------------
-- 5. Contact reveals (private 2-slot share)
--    A logged-in member can request to share their contact with
--    another commenter on a listing. We don't put email/phone in the
--    comment thread — instead we email the recipient through Resend.
--    Each commenter has 2 reveal credits per listing per relationship.
-- --------------------------------------------------------
create table if not exists public.contact_reveals (
  id            uuid primary key default gen_random_uuid(),
  listing_id    uuid not null references public.trade_offers(id) on delete cascade,
  from_user_id  uuid not null references auth.users(id) on delete cascade,
  to_user_id    uuid not null references auth.users(id) on delete cascade,
  email_sent    text,
  phone_sent    text,
  message       text,
  status        text default 'pending',   -- pending | sent | failed | revoked
  sent_at       timestamptz,
  created_at    timestamptz default now()
);
create index if not exists contact_reveals_listing_idx on public.contact_reveals (listing_id);
create index if not exists contact_reveals_user_idx on public.contact_reveals (from_user_id, listing_id);

alter table public.contact_reveals enable row level security;

drop policy if exists "users see own reveals" on public.contact_reveals;
create policy "users see own reveals"
  on public.contact_reveals for select
  using ( from_user_id = auth.uid() or to_user_id = auth.uid() );

drop policy if exists "users insert own reveals" on public.contact_reveals;
create policy "users insert own reveals"
  on public.contact_reveals for insert
  to authenticated
  with check (
    from_user_id = auth.uid()
    and exists (select 1 from public.profiles where id = auth.uid() and paid_member = true)
    and (
      select count(*) from public.contact_reveals
      where from_user_id = auth.uid()
        and listing_id = contact_reveals.listing_id
        and to_user_id = contact_reveals.to_user_id
    ) < 2
  );

drop policy if exists "host reads all reveals" on public.contact_reveals;
create policy "host reads all reveals"
  on public.contact_reveals for select
  using ( exists (select 1 from public.profiles where id = auth.uid() and role = 'host') );

-- --------------------------------------------------------
-- 6. Helpful marks (community reputation)
--    Anyone who participated in a listing can mark another participant
--    as helpful at most once per listing.
-- --------------------------------------------------------
create table if not exists public.helpful_marks (
  id            uuid primary key default gen_random_uuid(),
  listing_id    uuid not null references public.trade_offers(id) on delete cascade,
  from_user_id  uuid not null references auth.users(id) on delete cascade,
  to_user_id    uuid not null references auth.users(id) on delete cascade,
  note          text,
  created_at    timestamptz default now(),
  unique (listing_id, from_user_id, to_user_id)
);
create index if not exists helpful_marks_to_idx on public.helpful_marks (to_user_id);

alter table public.helpful_marks enable row level security;

drop policy if exists "anyone reads helpful marks" on public.helpful_marks;
create policy "anyone reads helpful marks"
  on public.helpful_marks for select using (true);

drop policy if exists "members mark helpful" on public.helpful_marks;
create policy "members mark helpful"
  on public.helpful_marks for insert
  to authenticated
  with check (
    from_user_id = auth.uid()
    and from_user_id <> to_user_id
    and exists (select 1 from public.profiles where id = auth.uid() and paid_member = true)
  );

-- Maintain helpful_count on the recipient's profile
create or replace function public.bump_helpful_count()
returns trigger language plpgsql security definer as $$
begin
  if TG_OP = 'INSERT' then
    update public.profiles set helpful_count = helpful_count + 1 where id = new.to_user_id;
    return new;
  elsif TG_OP = 'DELETE' then
    update public.profiles set helpful_count = greatest(helpful_count - 1, 0) where id = old.to_user_id;
    return old;
  end if;
  return null;
end; $$;

drop trigger if exists trg_helpful_count on public.helpful_marks;
create trigger trg_helpful_count
  after insert or delete on public.helpful_marks
  for each row execute function public.bump_helpful_count();

-- --------------------------------------------------------
-- 7. Listing completions (mutual confirmation)
--    Both the listing owner and the in_progress_with user must
--    confirm before status becomes 'complete'.
-- --------------------------------------------------------
create table if not exists public.listing_completions (
  id            uuid primary key default gen_random_uuid(),
  listing_id    uuid not null references public.trade_offers(id) on delete cascade,
  user_id       uuid not null references auth.users(id) on delete cascade,
  confirmed_at  timestamptz default now(),
  unique (listing_id, user_id)
);

alter table public.listing_completions enable row level security;

drop policy if exists "anyone reads completions" on public.listing_completions;
create policy "anyone reads completions"
  on public.listing_completions for select using (true);

drop policy if exists "participants confirm completion" on public.listing_completions;
create policy "participants confirm completion"
  on public.listing_completions for insert
  to authenticated
  with check (
    user_id = auth.uid()
    and exists (
      select 1 from public.trade_offers t
      where t.id = listing_id
        and (t.user_id = auth.uid() or t.in_progress_with = auth.uid())
    )
  );

-- When both sides have confirmed, mark listing complete and start 12-month archive window
create or replace function public.maybe_complete_listing()
returns trigger language plpgsql security definer as $$
declare
  required int;
  done int;
begin
  select count(*) into required from public.trade_offers
    where id = new.listing_id and in_progress_with is not null;
  if required = 0 then return new; end if;

  select count(*) into done from public.listing_completions
    where listing_id = new.listing_id;

  if done >= 2 then
    update public.trade_offers
       set status = 'complete',
           last_activity_at = now(),
           archived_until = now() + interval '12 months'
     where id = new.listing_id;
  else
    update public.trade_offers
       set status = 'awaiting_confirmation',
           last_activity_at = now()
     where id = new.listing_id;
  end if;
  return new;
end; $$;

drop trigger if exists trg_maybe_complete on public.listing_completions;
create trigger trg_maybe_complete
  after insert on public.listing_completions
  for each row execute function public.maybe_complete_listing();

-- --------------------------------------------------------
-- 8. Digest subscriptions
--    Lightweight pairing: digest preferences live on the profile.
--    This table exists for future granular per-category opt-ins if needed.
-- --------------------------------------------------------
-- (For v1 we use the profile columns; keep this table commented out until needed.)
-- create table if not exists public.digest_subscriptions (
--   user_id     uuid primary key references auth.users(id) on delete cascade,
--   categories  text[],
--   states      text[],
--   enabled     boolean default true,
--   updated_at  timestamptz default now()
-- );

-- --------------------------------------------------------
-- 9. Public listing view (what the browse page reads)
--    Hides draft/closed; surfaces owner display_name + helpful_count.
-- --------------------------------------------------------
create or replace view public.listings_public as
select
  t.id,
  t.title,
  t.i_offer,
  t.i_want,
  t.description,
  t.category,
  t.state,
  t.suburb,
  t.status,
  t.sensitive,
  t.expires_at,
  t.last_activity_at,
  t.view_count,
  t.comment_count,
  t.is_featured,
  t.created_at,
  t.user_id,
  p.display_name as owner_name,
  p.helpful_count as owner_helpful_count
from public.trade_offers t
join public.profiles p on p.id = t.user_id
where t.status in ('open','in_progress','awaiting_confirmation','complete')
  and (t.status <> 'complete' or t.archived_until is null or t.archived_until > now());

-- View inherits RLS from underlying trade_offers + profiles (Postgres 15+ behaviour).
-- Anonymous users can read this via the existing "anyone can read active trade_offers" policy.

-- --------------------------------------------------------
-- 10. Helpful function: close expired listings
--     Called by a scheduled Edge Function once a day.
-- --------------------------------------------------------
create or replace function public.close_expired_listings()
returns int language plpgsql security definer as $$
declare
  n int;
begin
  with closed as (
    update public.trade_offers
       set status = 'closed',
           last_activity_at = now()
     where status = 'open'
       and expires_at is not null
       and expires_at < now()
     returning 1
  )
  select count(*) into n from closed;
  return n;
end; $$;

-- ============================================================
-- After running this script:
-- 1. Confirm new columns appear under Table Editor > profiles, trade_offers
-- 2. Confirm new tables: listing_categories, listing_comments,
--    contact_reveals, helpful_marks, listing_completions
-- 3. Confirm view listings_public exists under Database > Views
-- 4. Phase 2 will add the magic-link auth pages
-- ============================================================
