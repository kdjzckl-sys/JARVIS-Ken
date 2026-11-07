import { sessionFromCookies } from "@/lib/auth/request";
import { devToolsEnabled, googleOAuthEnabled } from "@/lib/config";
import { getDb } from "@/lib/db";
import { accountView } from "@/lib/queue/repo";
import { queueViewFor } from "@/lib/queue/view";
import { Console } from "@/components/Console";
import { Onboarding } from "@/components/Onboarding";
import { SignIn } from "@/components/SignIn";

export const dynamic = "force-dynamic";

// The one page. Signed in: the console, or, for a Google account that hasn't started yet, the
// plain-language onboarding screen. Signed out: sign-in.
// The console's first view is rendered into this response (the same object GET /api/queue serves),
// so a phone on a slow network paints the queue with the HTML instead of after a second round trip.
// That is safe because the page is private, no-store (middleware.ts) and the service worker never
// stores a navigation (public/sw.js); afterwards the console keeps itself current from the API.
export default async function Page({ searchParams }: { searchParams: Promise<Record<string, string | string[] | undefined>> }) {
  const session = await sessionFromCookies();
  if (session) {
    const account = await accountView(await getDb(), session.userId);
    if (account.kind === "google" && account.connection === "active" && !account.onboarded) {
      return <Onboarding email={account.googleEmail} grant={account.grant} sentByKeel={account.sentByKeel} />;
    }
    return <Console initial={await queueViewFor(session.userId)} />;
  }
  const sp = await searchParams;
  const err = typeof sp.signin === "string" && /^[a-z_]{1,40}$/.test(sp.signin) ? sp.signin : null;
  return <SignIn devLogin={devToolsEnabled()} google={googleOAuthEnabled()} error={err} />;
}
