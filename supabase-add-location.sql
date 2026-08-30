-- ============================================================
-- ROOTS GROW IN THE DARK - Add location fields for listings + notification prefs
-- Paste into Supabase SQL Editor and Run. Safe to re-run.
-- Builds on supabase-a9-trade-system.sql
--
-- Adds:
--   * postcode, latitude, longitude on listings and profiles
--   * notification_preferences table (Phase 3 prep)
--   * distance_km helper function (haversine)
--   * index for postcode lookups
-- ============================================================

-- --------------------------------------------------------
-- 1. Location fields on listings
-- --------------------------------------------------------
alter table public.trade_offers add column if not exists postcode text;
alter table public.trade_offers add column if not exists latitude numeric(9,6);
alter table public.trade_offers add column if not exists longitude numeric(9,6);

create index if not exists trade_offers_postcode_idx on public.trade_offers (postcode);
create index if not exists trade_offers_latlng_idx on public.trade_offers (latitude, longitude)
  where latitude is not null and longitude is not null;

-- --------------------------------------------------------
-- 2. Location fields on profiles (so users can save their home
--    postcode and it auto-fills on new listings + drives radius
--    filtering when browsing)
-- --------------------------------------------------------
alter table public.profiles add column if not exists postcode text;
alter table public.profiles add column if not exists latitude numeric(9,6);
alter table public.profiles add column if not exists longitude numeric(9,6);
alter table public.profiles add column if not exists preferred_radius_km int default 50;

-- --------------------------------------------------------
-- 3. Notification preferences table (Phase 3)
--    Kept separate from profile so we can extend with more
--    channels later (SMS, web push) without churning profiles.
-- --------------------------------------------------------
create table if not exists public.notification_preferences (
  user_id           uuid primary key references auth.users(id) on delete cascade,
  email_enabled     boolean default true,
  categories        text[],       -- which listing categories to be notified about
  radius_km         int default 50,
  min_urgency       text default 'any',  -- 'any' | 'urgent' only
  quiet_hours_start int default 22,      -- 22 = 10pm
  quiet_hours_end   int default 7,       -- 7 = 7am
  timezone          text default 'Australia/Perth',
  last_notified_at  timestamptz,
  created_at        timestamptz default now(),
  updated_at        timestamptz default now()
);

alter table public.notification_preferences enable row level security;

drop policy if exists "user reads own prefs" on public.notification_preferences;
create policy "user reads own prefs" on public.notification_preferences
  for select using (auth.uid() = user_id);

drop policy if exists "user upserts own prefs" on public.notification_preferences;
create policy "user upserts own prefs" on public.notification_preferences
  for all using (auth.uid() = user_id) with check (auth.uid() = user_id);

-- --------------------------------------------------------
-- 4. Haversine distance function
--    Returns distance in kilometres between two lat/lng points.
--    Used for radius filtering in queries.
-- --------------------------------------------------------
create or replace function public.distance_km(
  lat1 numeric, lng1 numeric, lat2 numeric, lng2 numeric
) returns numeric as $$
  select 6371 * 2 * asin(sqrt(
    power(sin(radians(lat2 - lat1) / 2), 2) +
    cos(radians(lat1)) * cos(radians(lat2)) *
    power(sin(radians(lng2 - lng1) / 2), 2)
  ));
$$ language sql immutable;

-- --------------------------------------------------------
-- 5. Notification queue (Phase 3 will populate this)
--    A row per notification-to-send, so the Edge Function can
--    pick them up, send, and mark sent. Separate from the
--    preferences table so a listing can queue many notifications
--    without blocking the listing insert.
-- --------------------------------------------------------
create table if not exists public.notification_queue (
  id            uuid primary key default gen_random_uuid(),
  user_id       uuid not null references auth.users(id) on delete cascade,
  listing_id    uuid not null references public.trade_offers(id) on delete cascade,
  channel       text not null default 'email',
  status        text not null default 'pending',  -- 'pending' | 'sent' | 'failed' | 'skipped'
  scheduled_for timestamptz default now(),
  sent_at       timestamptz,
  failure_reason text,
  created_at    timestamptz default now()
);

create index if not exists notif_queue_pending_idx on public.notification_queue (scheduled_for)
  where status = 'pending';

alter table public.notification_queue enable row level security;

-- Only service role / edge function can access this queue
drop policy if exists "queue is service-role only" on public.notification_queue;
create policy "queue is service-role only" on public.notification_queue
  for all using (auth.role() = 'service_role');

-- --------------------------------------------------------
-- 6. Trigger to enqueue notifications when a new listing is open
--    Populates notification_queue for every user whose prefs match.
--    The Edge Function then picks these up and sends emails.
-- --------------------------------------------------------
create or replace function public.enqueue_listing_notifications()
returns trigger as $$
begin
  -- Only fire on new listings entering the 'open' state
  if new.status is distinct from 'open' then
    return new;
  end if;

  -- Skip if the listing doesn't have location (we can't match by radius)
  if new.latitude is null or new.longitude is null then
    return new;
  end if;

  insert into public.notification_queue (user_id, listing_id, channel, status, scheduled_for)
  select
    p.user_id,
    new.id,
    'email',
    'pending',
    now()
  from public.notification_preferences p
  -- profiles.id equals auth.uid() (see schema); notification_preferences.user_id
  -- also equals auth.uid(). Joining on those.
  join public.profiles pr on pr.id = p.user_id
  where
    p.email_enabled = true
    and p.user_id != new.user_id  -- don't notify the poster about their own listing
    and (
      -- Category match: user's list is empty (all cats) OR contains this listing's category
      p.categories is null
      or array_length(p.categories, 1) is null
      or new.category = any(p.categories)
    )
    and (
      -- Distance match: user has a home location AND listing is within radius
      pr.latitude is not null
      and pr.longitude is not null
      and public.distance_km(pr.latitude, pr.longitude, new.latitude, new.longitude) <= p.radius_km
    );
  return new;
end;
$$ language plpgsql security definer set search_path = public;

drop trigger if exists trg_enqueue_listing_notifications on public.trade_offers;
create trigger trg_enqueue_listing_notifications
  after insert or update of status on public.trade_offers
  for each row execute function public.enqueue_listing_notifications();

-- --------------------------------------------------------
-- 7. Extend listings_public view to include location fields
--    The trade.html page reads this view; without the columns
--    added here, the client-side radius filter has nothing to
--    work with.
--
--    DROP + CREATE (not CREATE OR REPLACE) because we're inserting
--    postcode/latitude/longitude between suburb and status, which
--    changes column positions. CREATE OR REPLACE only tolerates
--    ADDING columns at the end, not re-ordering.
-- --------------------------------------------------------
drop view if exists public.listings_public;

create view public.listings_public as
select
  t.id,
  t.title,
  t.i_offer,
  t.i_want,
  t.description,
  t.category,
  t.state,
  t.suburb,
  t.postcode,
  t.latitude,
  t.longitude,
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

-- ============================================================
-- Done. Verify with:
--   select * from public.notification_preferences limit 1;
--   select * from public.notification_queue limit 1;
--   select public.distance_km(-31.95, 115.86, -32.00, 116.00);  -- Perth to a nearby point, ~14 km
--   select id, title, postcode, latitude, longitude from public.listings_public limit 5;
-- ============================================================
