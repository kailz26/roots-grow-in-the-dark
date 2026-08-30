-- ============================================================
-- ROOTS GROW IN THE DARK - host moderation additions
-- Paste into Supabase SQL Editor and Run. Safe to re-run.
--
-- Adds:
--   * host can delete listings + comments + contact reveals
--   * profiles.banned flag (for soft-ban without deleting the auth user)
--   * a 'banned' guard added to the paid-member-only insert policies
-- ============================================================

-- Soft-ban flag on profile
alter table public.profiles add column if not exists banned boolean default false;
alter table public.profiles add column if not exists banned_at timestamptz;
alter table public.profiles add column if not exists banned_reason text;

-- ----------------------------------------------------------
-- Host can delete listings, comments, and contact reveals
-- ----------------------------------------------------------
drop policy if exists "host can delete trade_offers" on public.trade_offers;
create policy "host can delete trade_offers"
  on public.trade_offers for delete
  using ( exists (select 1 from public.profiles where id = auth.uid() and role = 'host') );

drop policy if exists "host can delete comments" on public.listing_comments;
create policy "host can delete comments"
  on public.listing_comments for delete
  using ( exists (select 1 from public.profiles where id = auth.uid() and role = 'host') );

drop policy if exists "host can delete contact_reveals" on public.contact_reveals;
create policy "host can delete contact_reveals"
  on public.contact_reveals for delete
  using ( exists (select 1 from public.profiles where id = auth.uid() and role = 'host') );

-- ----------------------------------------------------------
-- Re-create the paid-member insert policies so they ALSO reject banned users
-- (we re-issue them so they take effect immediately)
-- ----------------------------------------------------------
drop policy if exists "paid members can comment" on public.listing_comments;
create policy "paid members can comment"
  on public.listing_comments for insert
  to authenticated
  with check (
    user_id = auth.uid()
    and exists (
      select 1 from public.profiles
      where id = auth.uid()
        and paid_member = true
        and coalesce(banned, false) = false
    )
  );

drop policy if exists "paid members can insert trade_offers" on public.trade_offers;
create policy "paid members can insert trade_offers"
  on public.trade_offers for insert
  to authenticated
  with check (
    exists (
      select 1 from public.profiles
      where id = auth.uid()
        and paid_member = true
        and coalesce(banned, false) = false
    )
  );

drop policy if exists "users insert own reveals" on public.contact_reveals;
create policy "users insert own reveals"
  on public.contact_reveals for insert
  to authenticated
  with check (
    from_user_id = auth.uid()
    and exists (
      select 1 from public.profiles
      where id = auth.uid()
        and paid_member = true
        and coalesce(banned, false) = false
    )
    and (
      select count(*) from public.contact_reveals
      where from_user_id = auth.uid()
        and listing_id = contact_reveals.listing_id
        and to_user_id = contact_reveals.to_user_id
    ) < 2
  );

drop policy if exists "members mark helpful" on public.helpful_marks;
create policy "members mark helpful"
  on public.helpful_marks for insert
  to authenticated
  with check (
    from_user_id = auth.uid()
    and from_user_id <> to_user_id
    and exists (
      select 1 from public.profiles
      where id = auth.uid()
        and paid_member = true
        and coalesce(banned, false) = false
    )
  );
