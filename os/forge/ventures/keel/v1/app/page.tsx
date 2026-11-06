import { sessionFromCookies } from "@/lib/auth/request";
import { devToolsEnabled, googleOAuthEnabled } from "@/lib/config";
import { getDb } from "@/lib/db";
import { accountView } from "@/lib/queue/repo";
import { Console } from "@/components/Console";
import { Onboarding } from "@/components/Onboarding";
import { SignIn } from "@/components/SignIn";

export const dynamic = "force-dynamic";

// The one page. Signed in: the console (it loads its data from /api/queue, so the shell the
// service worker caches holds no mail), or, for a Google account that hasn't started yet, the
// plain-language onboarding screen. Signed out: sign-in.
export default async function Page({ searchParams }: { searchParams: Promise<Record<string, string | string[] | undefined>> }) {
  const session = await sessionFromCookies();
  if (session) {
    const account = await accountView(await getDb(), session.userId);
    if (account.kind === "google" && account.connection === "active" && !account.onboarded) {
      return <Onboarding email={account.googleEmail} grant={account.grant} sentByKeel={account.sentByKeel} />;
    }
    return <Console />;
  }
  const sp = await searchParams;
  const err = typeof sp.signin === "string" && /^[a-z_]{1,40}$/.test(sp.signin) ? sp.signin : null;
  return <SignIn devLogin={devToolsEnabled()} google={googleOAuthEnabled()} error={err} />;
}
