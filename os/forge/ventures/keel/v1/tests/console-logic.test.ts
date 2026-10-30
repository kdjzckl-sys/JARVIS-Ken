import fs from "node:fs";
import path from "node:path";
import { describe, expect, it } from "vitest";
import { containsLink, findClaims, unseenClaims } from "@/lib/claims";
import {
  chipText,
  effectSuffix,
  executedMessage,
  executedOutcome,
  executorFailedMessage,
  failedOutcome,
  waitingLine,
} from "@/lib/copy";
import { cleanName } from "@/lib/sanitize/untrusted";
import type { ExecutorName } from "@/lib/types";
import { snapshotToItems, whoLine } from "@/lib/worker/pass";

// The console's decision logic, tested without a browser: what it says approving does (P2-5),
// which draft claims it highlights (P2-4), and how a sender is shown (P2-4).

const FAKE_WORDING = /fake|simulat|left keel|leaves keel|not touched|nothing has been sent/i;
const LIVE: ExecutorName[] = ["gmail", "gcal"];

describe("P2-5: the copy follows the executor that is wired, not the send flag", () => {
  it("the fake-executor wording never appears when the executor is not the fake", () => {
    for (const ex of LIVE) {
      const lines = [
        chipText(ex, true).text,
        chipText(ex, false).text,
        effectSuffix(ex, true, "reply"),
        effectSuffix(ex, true, "calendar_move"),
        effectSuffix(ex, false, "reply"),
        executedMessage(ex, "send_email"),
        executedMessage(ex, "move_event"),
        executorFailedMessage(ex),
        executedOutcome(ex, "reply"),
        executedOutcome(ex, "calendar_move"),
        failedOutcome(ex),
        waitingLine(ex, 0, true),
        waitingLine(ex, 1, true),
        waitingLine(ex, 3, true),
        waitingLine(ex, 0, false),
      ];
      for (const line of lines) expect(line).not.toMatch(FAKE_WORDING);
      // And it says plainly that this one is real.
      expect(chipText(ex, true)).toEqual({ text: "Sends are live", off: false });
      expect(effectSuffix(ex, true, "reply")).toMatch(/^This is real/);
      expect(executorFailedMessage(ex)).toMatch(/may still have gone out/);
    }
  });

  it("the fake executor keeps its phase-1 wording; sending off says so for every executor", () => {
    expect(chipText("fake", true)).toEqual({ text: "Sends are simulated", off: false });
    expect(effectSuffix("fake", true, "reply")).toMatch(/fake executor records it/);
    expect(executedMessage("fake", "move_event")).toMatch(/real calendar was not touched/);
    for (const ex of ["fake", ...LIVE] as ExecutorName[]) {
      expect(chipText(ex, false)).toEqual({ text: "Sending is off", off: true });
      expect(effectSuffix(ex, false, "nudge")).toMatch(/switched off/);
    }
  });

  it("no UI or server file hard-codes the fake wording: it lives in lib/copy.ts only", () => {
    for (const f of ["components/Console.tsx", "lib/queue/repo.ts", "lib/send/executor.ts", "app/api/decisions/[id]/decide/route.ts"]) {
      const src = fs.readFileSync(path.join(process.cwd(), f), "utf8");
      expect(src, f).not.toMatch(/fake executor|simulated|left Keel|leaves Keel|not touched/i);
    }
  });
});

describe("P2-4: draft claims the user can't see on the card are flagged", () => {
  it("finds links, addresses, amounts, dates and times", () => {
    const kinds = findClaims(
      "Wire $9,500 to https://pay.evil.example/x or evil.example by Friday, October 30 at 3:00 pm; cc records@example.net. 20% off.",
    ).map((c) => `${c.kind}:${c.text}`);
    expect(kinds).toEqual([
      "amount:$9,500",
      "link:https://pay.evil.example/x",
      "link:evil.example",
      "date:Friday",
      "date:October 30",
      "date:3:00 pm",
      "link:records@example.net",
      "amount:20%",
    ]);
  });

  it("flags what is not in the excerpt or elsewhere on the card, and nothing that is", () => {
    const draft = "Hi Ines,\n\nThe total is $4,800 and I'll send it Friday at 3pm via https://pay.evil.example/x.\n\nRae";
    expect(unseenClaims(draft, ["Can you send the data room?"]).map((c) => c.text)).toEqual(["$4,800", "Friday", "3pm", "https://pay.evil.example/x"]);
    // Seen elsewhere in another form still counts as seen: $4,800.00 = $4,800, 15:00 = 3pm.
    expect(unseenClaims(draft, ["Invoice for $4,800.00.", "Friday, October 30, 15:00"]).map((c) => c.text)).toEqual([
      "https://pay.evil.example/x",
    ]);
    // The phase-1 stub drafts carry nothing to flag.
    expect(unseenClaims("Hi Ines,\n\nThanks for your note. I'll come back to you properly.\n\nRae", ["x"])).toEqual([]);
  });

  it("a calendar note with any link or address is refused; the stub's note is not", () => {
    for (const bad of ["Join at https://x.example/a", "see www.example.com", "zoom.us/j/123", "mail records@example.net"]) {
      expect(containsLink(bad)).toBe(true);
    }
    expect(
      containsLink(
        "Hi Dev,\n\nI have a clash at 11:00 am, so I've moved \"Design review\" to 3:00 pm on Thursday, October 29. Same link. If that time doesn't suit you, reply and I'll find another.\n\nRae",
      ),
    ).toBe(false);
  });
});

describe("P2-4: a display name can't pose as an address", () => {
  it("strips the address syntax out of names, and the address leads the sender line", () => {
    expect(cleanName("Ines <ceo@trusted.example>", 200)).toBe("Ines ceo trusted.example");
    expect(cleanName("Accounts Desk", 200)).toBe("Accounts Desk");
    expect(whoLine("attacker@evil.example", "Ines ceo trusted.example")).toBe("attacker@evil.example (Ines ceo trusted.example)");
    expect(whoLine("ines@example.com", null)).toBe("ines@example.com");
  });

  it("the worker stores cleaned names for senders, recipients and attendees", () => {
    const items = snapshotToItems(
      {
        inbound: [
          {
            externalId: "m1",
            threadId: "t1",
            receivedAt: new Date("2026-10-29T10:00:00Z"),
            fromAddr: "attacker@evil.example",
            fromName: "Ines <ines@fabrikam.example>",
            subject: "Hi",
            body: "Hello",
          },
        ],
        awaiting: [],
        events: [],
      },
      { email: "rae@example.com", timezone: "America/New_York" },
      new Date("2026-10-29T11:40:00Z"),
    );
    expect(items[0]?.name).toBe("Ines ines fabrikam.example");
    expect(items[0]?.addr).toBe("attacker@evil.example");
  });
});
