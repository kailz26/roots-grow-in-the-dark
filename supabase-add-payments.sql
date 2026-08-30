-- Payments ledger: one row per successful Stripe charge.
-- Lets the host see who contributed when + total received (for tax records).
-- Safe to re-run.

create table if not exists public.payments (
  id                     uuid primary key default gen_random_uuid(),
  user_id                uuid references auth.users(id) on delete set null,
  email                  text,                -- captured at payment time; survives user deletion
  amount_cents           int not null,
  currency               text not null default 'aud',
  stripe_session_id      text unique,         -- ON CONFLICT target; makes webhook idempotent
  stripe_payment_intent  text,
  created_at             timestamptz default now()
);

create index if not exists payments_user_idx       on public.payments (user_id);
create index if not exists payments_created_at_idx on public.payments (created_at desc);

alter table public.payments enable row level security;

-- Members read their own payment history
drop policy if exists "users read own payments" on public.payments;
create policy "users read own payments"
  on public.payments for select
  to authenticated
  using ( user_id = auth.uid() );

-- Host reads everything (uses the non-recursive helper from supabase-add-payments earlier work)
drop policy if exists "host reads all payments" on public.payments;
create policy "host reads all payments"
  on public.payments for select
  to authenticated
  using ( public.is_current_user_host() );

-- Only service_role (used by Edge Function) can insert / update / delete.
-- No frontend-facing insert policy = no member can fake a payment.
