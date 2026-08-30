-- Owners can read their OWN listings regardless of status.
-- Run the whole file in the Supabase SQL Editor. Safe to re-run.
--
-- Why: without this, a regular member's archived (closed) listings were
-- invisible even to them. It only ever worked for Kayla because the
-- host read-all policy covered her. Found 6 July 2026 while fixing
-- "Listing not found" on archived listings opened from the dashboard.

drop policy if exists "owner reads own trade_offers" on public.trade_offers;
create policy "owner reads own trade_offers"
  on public.trade_offers for select
  to authenticated
  using ( user_id = auth.uid() );

notify pgrst, 'reload schema';
