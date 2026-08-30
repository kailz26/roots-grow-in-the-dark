-- Business directory: vetted Australian businesses, managed by host via admin.html.
-- Public can read approved entries. Only host can write.
-- Safe to re-run.

create table if not exists public.directory_listings (
  id           uuid primary key default gen_random_uuid(),
  name         text not null,
  category     text not null,
  state        text not null,
  suburb       text,
  what         text not null,
  website      text,
  phone        text,
  email        text,
  abn          text,
  licence      text,
  tags         text[],
  verified     boolean default false,
  published    boolean default true,
  created_at   timestamptz default now(),
  updated_at   timestamptz default now()
);

create index if not exists directory_listings_category_idx on public.directory_listings (category);
create index if not exists directory_listings_state_idx    on public.directory_listings (state);
create index if not exists directory_listings_published_idx on public.directory_listings (published) where published = true;

alter table public.directory_listings enable row level security;

drop policy if exists "anyone reads published directory listings" on public.directory_listings;
create policy "anyone reads published directory listings"
  on public.directory_listings for select
  using ( published = true );

drop policy if exists "host reads all directory listings" on public.directory_listings;
create policy "host reads all directory listings"
  on public.directory_listings for select
  to authenticated
  using ( public.is_current_user_host() );

drop policy if exists "host inserts directory listings" on public.directory_listings;
create policy "host inserts directory listings"
  on public.directory_listings for insert
  to authenticated
  with check ( public.is_current_user_host() );

drop policy if exists "host updates directory listings" on public.directory_listings;
create policy "host updates directory listings"
  on public.directory_listings for update
  to authenticated
  using ( public.is_current_user_host() )
  with check ( public.is_current_user_host() );

drop policy if exists "host deletes directory listings" on public.directory_listings;
create policy "host deletes directory listings"
  on public.directory_listings for delete
  to authenticated
  using ( public.is_current_user_host() );

-- Trigger to bump updated_at on edits
create or replace function public.touch_directory_listings()
returns trigger
language plpgsql
security definer
set search_path = public
as $$
begin
  new.updated_at := now();
  return new;
end;
$$;

drop trigger if exists trg_touch_directory_listings on public.directory_listings;
create trigger trg_touch_directory_listings
  before update on public.directory_listings
  for each row
  execute function public.touch_directory_listings();
