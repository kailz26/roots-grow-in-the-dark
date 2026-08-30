-- ============================================================
-- ROOTS GROW IN THE DARK - doc body overrides (CMS-lite)
-- Paste into Supabase SQL Editor and Run. Safe to re-run.
--
-- Stores edited versions of doc bodies (the markdown that fills doc.html).
-- The live site reads the override if it exists, otherwise falls back to the
-- original /content/*.js file shipped with the deploy.
--
-- Anyone can READ overrides (so visitors get the latest copy).
-- Only the host can WRITE.
-- ============================================================

create table if not exists public.doc_overrides (
  slug        text primary key,
  body        text not null,
  edited_by   uuid references auth.users(id) on delete set null,
  updated_at  timestamptz default now()
);

alter table public.doc_overrides enable row level security;

drop policy if exists "anyone reads doc overrides" on public.doc_overrides;
create policy "anyone reads doc overrides"
  on public.doc_overrides for select
  using (true);

drop policy if exists "host can insert doc overrides" on public.doc_overrides;
create policy "host can insert doc overrides"
  on public.doc_overrides for insert
  to authenticated
  with check ( exists (select 1 from public.profiles where id = auth.uid() and role = 'host') );

drop policy if exists "host can update doc overrides" on public.doc_overrides;
create policy "host can update doc overrides"
  on public.doc_overrides for update
  using ( exists (select 1 from public.profiles where id = auth.uid() and role = 'host') );

drop policy if exists "host can delete doc overrides" on public.doc_overrides;
create policy "host can delete doc overrides"
  on public.doc_overrides for delete
  using ( exists (select 1 from public.profiles where id = auth.uid() and role = 'host') );

-- Bump updated_at automatically on edits
create or replace function public.touch_doc_override_updated_at()
returns trigger language plpgsql security definer as $$
begin
  new.updated_at := now();
  return new;
end; $$;

drop trigger if exists trg_doc_override_updated on public.doc_overrides;
create trigger trg_doc_override_updated
  before update on public.doc_overrides
  for each row execute function public.touch_doc_override_updated_at();

alter function public.touch_doc_override_updated_at() set search_path = '';
revoke execute on function public.touch_doc_override_updated_at() from public, authenticated;
