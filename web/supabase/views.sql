-- JARVIS Life OS — derived views
-- Paste into the Supabase SQL editor AFTER running schema.sql.
--
-- The web app references these views in two places (listAreas + dashboard
-- open-loops query). Everything else uses select-aliasing in TS instead of
-- views, so this file stays small on purpose.

-- ─────────────────────────────────────────────────────────────────────────────
-- v_areas_with_meta — areas with the aggregations the UI needs.
--
-- openThreadCount: count of open threads in each area.
-- lastTouchedAt: most recent activity across state edits, new threads, parking.
--
-- Column names are quoted in camelCase so supabase-js returns them directly
-- in the shape the TS Area type expects — no per-call mapping needed.
-- ─────────────────────────────────────────────────────────────────────────────
drop view if exists v_areas_with_meta;

create view v_areas_with_meta as
  select
    a.slug,
    a.display_name as "displayName",
    a.position,
    coalesce(
      (select count(*)::int
         from area_threads t
         where t.area_slug = a.slug
           and t.status = 'open'),
      0
    ) as "openThreadCount",
    greatest(
      (select max(updated_at)     from area_state   s where s.area_slug = a.slug),
      (select max(created_at)     from area_threads t where t.area_slug = a.slug),
      (select max(last_parked_at) from area_parked  p where p.area_slug = a.slug)
    ) as "lastTouchedAt"
  from areas a
  order by a.position;
