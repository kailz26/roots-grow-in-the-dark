-- Refund tracking on the payments ledger.
-- Run the whole file at once in the Supabase SQL Editor. Safe to re-run.
--
-- Why: refunds happen inside Stripe and the site had no record of them,
-- so refunded contributions kept counting toward the tax-records total.
-- These columns let the ledger tell the truth. Refunding the $2 does NOT
-- revoke membership: Kayla's stated policy is that people who cannot
-- afford the $2 stay members, so a refund only corrects the money record.

alter table public.payments add column if not exists refunded    boolean not null default false;
alter table public.payments add column if not exists refunded_at timestamptz;
alter table public.payments add column if not exists refund_note text;

-- Let the host mark refunds from the dashboard. Members still cannot
-- write to payments at all; inserts remain service_role only, so nobody
-- can fake a payment. The host could technically edit other columns with
-- this policy, but the host is the owner of the ledger.
drop policy if exists "host updates payments" on public.payments;
create policy "host updates payments"
  on public.payments for update
  to authenticated
  using ( public.is_current_user_host() )
  with check ( public.is_current_user_host() );

-- Refresh PostgREST's schema cache so the new columns are visible
-- immediately (the stale-cache lesson from 6 July 2026).
notify pgrst, 'reload schema';
