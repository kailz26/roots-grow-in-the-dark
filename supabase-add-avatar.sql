-- Add avatar column to profiles table
-- Run once in Supabase SQL editor.
-- Stores a single emoji (up to 8 chars to fit emoji + variation selector + ZWJ sequences)

ALTER TABLE public.profiles
  ADD COLUMN IF NOT EXISTS avatar text;

COMMENT ON COLUMN public.profiles.avatar IS 'Member-chosen emoji avatar. Single character or short ZWJ sequence.';

-- Optional: case-insensitive index on display_name to make the duplicate-name
-- check fast as the member table grows.
CREATE INDEX IF NOT EXISTS profiles_display_name_lower_idx
  ON public.profiles (LOWER(display_name));
