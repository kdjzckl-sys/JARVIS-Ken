import { redirect } from "next/navigation";
import { sessionFromCookies } from "@/lib/auth/request";
import { getDb, withUser } from "@/lib/db";
import { listDevices } from "@/lib/push/devices";
import { readPrefsTx } from "@/lib/push/notify";
import { NotificationSettings } from "@/components/NotificationSettings";
import { SubPage } from "@/components/SubPage";

export const dynamic = "force-dynamic";

// Notifications: this device's pushes, every device on the account, which kinds Keel sends, quiet
// hours. Holds no mail.
export default async function SettingsPage() {
  const session = await sessionFromCookies();
  if (!session) redirect("/");
  const { prefs, timeZone } = await withUser(await getDb(), session.userId, async (tx) => {
    const u = await tx.query<{ timezone: string }>("select timezone from keel.users where id = $1", [session.userId]);
    return { prefs: await readPrefsTx(tx, session.userId), timeZone: u.rows[0]?.timezone ?? "America/New_York" };
  });
  const devices = await listDevices(await getDb(), session.userId);
  return (
    <SubPage current="settings" title="Notifications" lede="Keel pushes counts, never content. Each one says what's waiting and that nothing was sent.">
      <NotificationSettings vapidPublicKey={process.env.VAPID_PUBLIC_KEY ?? null} initialPrefs={prefs} timeZone={timeZone} initialDevices={devices} />
    </SubPage>
  );
}
