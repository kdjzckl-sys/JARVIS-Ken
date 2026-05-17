// Single import surface for all data access.
// Set DATA_SOURCE=supabase to flip the whole app to live data.
//
// Pages should only ever import from "@/lib/data" — never from
// "./mock" or "./supabase" directly. That keeps the seam clean.

import * as mock from "./mock";
import * as live from "./supabase";

const useSupabase = process.env.DATA_SOURCE === "supabase";
const impl = useSupabase ? live : mock;

export const {
  listAreas,
  getArea,
  getCompass,
  getCadence,
  getTodayFocusContract,
  listInbox,
  listDecisions,
  getDecision,
  listDailyNotes,
  getDailyNote,
  listWeeklyReviews,
  getWeeklyReview,
  getMemory,
  getDashboardSnapshot,
  captureToInbox,
} = impl;

export type * from "./types";
