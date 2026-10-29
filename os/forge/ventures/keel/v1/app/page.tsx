import { sessionFromCookies } from "@/lib/auth/request";
import { devToolsEnabled, googleOAuthEnabled } from "@/lib/config";
import { Console } from "@/components/Console";
import { SignIn } from "@/components/SignIn";

export const dynamic = "force-dynamic";

// The one page. Signed in: the console (it loads its data from /api/queue, so the shell the
// service worker caches holds no mail). Signed out: sign-in.
export default async function Page({ searchParams }: { searchParams: Promise<Record<string, string | string[] | undefined>> }) {
  const session = await sessionFromCookies();
  if (session) return <Console vapidPublicKey={process.env.VAPID_PUBLIC_KEY ?? null} />;
  const sp = await searchParams;
  const err = typeof sp.signin === "string" && /^[a-z_]{1,40}$/.test(sp.signin) ? sp.signin : null;
  return <SignIn devLogin={devToolsEnabled()} google={googleOAuthEnabled()} error={err} />;
}
