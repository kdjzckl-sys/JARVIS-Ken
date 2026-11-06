import { redirect } from "next/navigation";
import { sessionFromCookies } from "@/lib/auth/request";
import { getDb, withUser } from "@/lib/db";
import { QUIET_LOOP_DAYS, weeklyReceiptTx } from "@/lib/receipt";
import { SubPage } from "@/components/SubPage";

export const dynamic = "force-dynamic";

// The weekly receipt, the page the Sunday push opens. Counts only, read from the same function as
// the push (lib/receipt.ts), so the two always agree.
export default async function ReceiptPage() {
  const session = await sessionFromCookies();
  if (!session) redirect("/");
  const { r, tz } = await withUser(await getDb(), session.userId, async (tx) => {
    const u = await tx.query<{ timezone: string }>("select timezone from keel.users where id = $1", [session.userId]);
    return { r: await weeklyReceiptTx(tx, session.userId, new Date()), tz: u.rows[0]?.timezone ?? "America/New_York" };
  });
  const day = (iso: string) => new Intl.DateTimeFormat("en-US", { timeZone: tz, weekday: "short", month: "short", day: "numeric" }).format(new Date(iso));
  const rows: Array<[string, number, string]> = [
    ["Drafted", r.drafted, "Decisions Keel drafted from your mail and calendar."],
    ["Opened in Gmail", r.handedOff, "Drafts you approved. Gmail opened them; you pressed send."],
    ["Held", r.held, "Brought back to you later."],
    ["Killed", r.killed, "Thrown away. Keel won't raise them again."],
  ];
  if (r.approvedFixture > 0) rows.push(["Approved (test inbox)", r.approvedFixture, "The test account's fake executor. Nothing real."]);
  return (
    <SubPage current="receipt" title="Your week with Keel" lede={`${day(r.from)} to ${day(r.to)}.`}>
      <dl className="receipt">
        {rows.map(([label, n, what]) => (
          <div key={label} className="receipt-row">
            <dt>
              <span className="receipt-label">{label}</span>
              <span className="receipt-what">{what}</span>
            </dt>
            <dd className="receipt-n">{n}</dd>
          </div>
        ))}
        <div className="receipt-row is-proof">
          <dt>
            <span className="receipt-label">Sent by Keel</span>
            <span className="receipt-what">Keel&apos;s Google access is read-only. It can&apos;t send.</span>
          </dt>
          <dd className="receipt-n">{r.sentByKeel}</dd>
        </div>
      </dl>
      <h2 className="set-subtitle" style={{ marginTop: 28 }}>
        Open loops
      </h2>
      <dl className="receipt">
        <div className="receipt-row">
          <dt>
            <span className="receipt-label">Closed this week</span>
            <span className="receipt-what">Replies and follow-ups you opened in Gmail or killed.</span>
          </dt>
          <dd className="receipt-n">{r.loopsClosed}</dd>
        </div>
        <div className="receipt-row">
          <dt>
            <span className="receipt-label">Still quiet</span>
            <span className="receipt-what">{`Open for more than ${QUIET_LOOP_DAYS} days: someone is waiting on you, or you on them.`}</span>
          </dt>
          <dd className="receipt-n">{r.quietLoops}</dd>
        </div>
      </dl>
      <p className="set-line" style={{ marginTop: 20 }}>
        {r.stillWaiting === 0
          ? "Nothing is waiting on you right now."
          : `${r.stillWaiting} ${r.stillWaiting === 1 ? "decision is" : "decisions are"} waiting on you now.`}{" "}
        <a className="inline-link" href="/">
          Open the queue
        </a>
      </p>
    </SubPage>
  );
}
