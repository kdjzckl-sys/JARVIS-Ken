import { redirect } from "next/navigation";
import { sessionFromCookies } from "@/lib/auth/request";
import { connectionsView } from "@/lib/connections";
import { getDb } from "@/lib/db";
import { Connections } from "@/components/Connections";
import { SubPage } from "@/components/SubPage";

export const dynamic = "force-dynamic";

// Connections: what Keel reads, and the proof of what it can't do. Holds no mail and no token.
export default async function ConnectionsPage() {
  const session = await sessionFromCookies();
  if (!session) redirect("/");
  const view = await connectionsView(await getDb(), session.userId, new Date());
  return (
    <SubPage current="connections" title="Connections" lede="What Keel reads, and what Google lets it do. Keel only ever asks for read access.">
      <Connections initial={view} />
    </SubPage>
  );
}
