import { redirect } from "next/navigation";
import { sessionFromCookies } from "@/lib/auth/request";
import { getDb } from "@/lib/db";
import { accountView } from "@/lib/queue/repo";
import { Profile } from "@/components/Profile";

export const dynamic = "force-dynamic";

// "What Keel knows about you". The facts load from /api/profile, so this shell holds no data.
export default async function ProfilePage({ searchParams }: { searchParams: Promise<Record<string, string | string[] | undefined>> }) {
  const session = await sessionFromCookies();
  if (!session) redirect("/");
  const account = await accountView(await getDb(), session.userId);
  const sp = await searchParams;
  return <Profile account={account} welcome={sp.welcome === "1"} />;
}
