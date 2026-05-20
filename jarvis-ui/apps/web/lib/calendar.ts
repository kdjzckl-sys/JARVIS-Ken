import { google } from "googleapis";

export interface CalendarEvent {
  /** Local-time HH:MM, 24h. Empty string for all-day events. */
  time: string;
  title: string;
  /** Original ISO start, for clients that want the raw value. */
  startIso: string | null;
  allDay: boolean;
}

function getOAuth2Client() {
  const clientId = process.env.GOOGLE_CLIENT_ID;
  const clientSecret = process.env.GOOGLE_CLIENT_SECRET;
  const refreshToken = process.env.GOOGLE_REFRESH_TOKEN;

  if (!clientId || !clientSecret || !refreshToken) {
    throw new Error(
      "Google Calendar not configured. Set GOOGLE_CLIENT_ID, GOOGLE_CLIENT_SECRET, GOOGLE_REFRESH_TOKEN in apps/web/.env.local — run `node scripts/bootstrap-google-oauth.mjs` to mint the refresh token.",
    );
  }

  const client = new google.auth.OAuth2(clientId, clientSecret);
  client.setCredentials({ refresh_token: refreshToken });
  return client;
}

function startOfDayLocal(d: Date): Date {
  return new Date(d.getFullYear(), d.getMonth(), d.getDate(), 0, 0, 0, 0);
}
function endOfDayLocal(d: Date): Date {
  return new Date(d.getFullYear(), d.getMonth(), d.getDate(), 23, 59, 59, 999);
}

/**
 * Fetch today's events on the primary calendar, sorted by start time.
 * Returns at most `limit` events (default 5 — caller decides display count).
 * Throws if OAuth env is missing.
 */
export async function listTodayEvents(limit = 5): Promise<CalendarEvent[]> {
  const auth = getOAuth2Client();
  const calendar = google.calendar({ version: "v3", auth });

  const calendarId = process.env.GOOGLE_CALENDAR_ID || "primary";
  const now = new Date();

  const { data } = await calendar.events.list({
    calendarId,
    timeMin: startOfDayLocal(now).toISOString(),
    timeMax: endOfDayLocal(now).toISOString(),
    singleEvents: true,
    orderBy: "startTime",
    maxResults: Math.max(limit * 2, 10),
  });

  const items = data.items ?? [];

  return items
    .map<CalendarEvent>((ev) => {
      const startIso = ev.start?.dateTime ?? ev.start?.date ?? null;
      const allDay = !ev.start?.dateTime && !!ev.start?.date;

      let time = "";
      if (ev.start?.dateTime) {
        const d = new Date(ev.start.dateTime);
        time = d.toLocaleTimeString("en-US", {
          hour: "2-digit",
          minute: "2-digit",
          hour12: false,
        });
      }

      return {
        time,
        title: ev.summary ?? "(no title)",
        startIso,
        allDay,
      };
    })
    .slice(0, limit);
}
