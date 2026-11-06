import fs from "node:fs";
import path from "node:path";
import { createElement } from "react";
import { renderToStaticMarkup } from "react-dom/server";
import { afterAll, afterEach, describe, expect, it } from "vitest";
import { GOOGLE_SCOPES, grantedScopes, scopeViolation } from "@/lib/auth/google";
import { handoffEffect } from "@/lib/copy";
import { type Db, withService } from "@/lib/db/client";
import { describeGrant, grantProof } from "@/lib/grant";
import { accountView } from "@/lib/queue/repo";
import { PermissionsPanel } from "@/components/Permissions";
import { makeGoogleUser } from "./google-helpers";
import { freshDb, makeUser } from "./helpers";

// ANGLE-2026-11-06 change 1: "cannot send", visible and provable. The panel in onboarding, the
// console and Connections renders the stored token's granted scopes, and it turns red on exactly
// the grants the OAuth callback and every refresh refuse.

const dbs: Db[] = [];
async function db0(): Promise<Db> {
  const d = await freshDb();
  dbs.push(d);
  return d;
}
afterEach(async () => {
  for (const d of dbs.splice(0)) await d.close();
});
afterAll(async () => {
  for (const d of dbs.splice(0)) await d.close();
});

const G = "https://www.googleapis.com/auth/";
/** The token string Google returns for Keel's consent (email comes back as userinfo.email). */
const FIXTURE_TOKEN_SCOPE = `${GOOGLE_SCOPES.join(" ")} ${G}userinfo.email`;
const render = (scopes: string[], sentByKeel = 0) => renderToStaticMarkup(createElement(PermissionsPanel, { grant: describeGrant(scopes), sentByKeel }));

describe("the panel derives from the granted list", () => {
  it("the real read-only token: reads mail and calendar, can't send, proof says sent by Keel: 0", () => {
    const scopes = grantedScopes(FIXTURE_TOKEN_SCOPE);
    expect(scopeViolation(FIXTURE_TOKEN_SCOPE)).toBeNull();
    const g = describeGrant(scopes);
    expect(g).toMatchObject({ canSend: false, excess: false });
    expect(grantProof(g, 0)).toEqual({ text: "Sent by Keel: 0, because it can't send.", ok: true });
    const html = render(scopes);
    expect(html).toContain('data-can-send="false"');
    expect(html).toMatch(/data-cap="read_mail"[^>]*>.*?Can</);
    expect(html).toMatch(/data-cap="send_mail"[^>]*>.*?Can&#x27;t/);
    expect(html).not.toContain("is-bad");
    // Every scope on the token is listed verbatim, and nothing that isn't on it.
    for (const s of scopes) expect(html).toContain(`<code>${s}</code>`);
    expect(html.match(/<code>/g)).toHaveLength(scopes.length);
  });

  // The mutant the angle asks for: add a scope to the fixture token. The refusal and the panel must
  // BOTH turn red, from the same string, for every write-capable or unknown scope.
  it("a scope added to the fixture token turns the refusal and the panel red together", () => {
    for (const extra of [`${G}gmail.send`, `${G}gmail.compose`, `${G}gmail.modify`, "https://mail.google.com/", `${G}gmail.labels`, `${G}drive.readonly`]) {
      const token = `${FIXTURE_TOKEN_SCOPE} ${extra}`;
      expect(scopeViolation(token), extra).toBe("excess_scopes");
      const g = describeGrant(grantedScopes(token));
      expect(g.excess, extra).toBe(true);
      expect(grantProof(g, 0).ok, extra).toBe(false);
      const html = render(grantedScopes(token));
      expect(html, extra).toContain("perm-proof is-bad");
      expect(html, extra).toContain('role="alert"');
      expect(html, extra).not.toContain("because it can&#x27;t send");
    }
    // A send scope reads "Can" on the send line itself.
    const send = render(grantedScopes(`${FIXTURE_TOKEN_SCOPE} ${G}gmail.send`));
    expect(send).toContain('data-can-send="true"');
    expect(send).toMatch(/perm-row is-yes is-risk" data-cap="send_mail"/);
  });

  it("the proof counts real sends; it never prints a literal 0 over a non-zero count", () => {
    const g = describeGrant(grantedScopes(FIXTURE_TOKEN_SCOPE));
    expect(grantProof(g, 2)).toEqual({ text: "Sent by Keel: 2, because it can't send.", ok: false });
  });
});

describe("the stored token is what the console and onboarding read", () => {
  it("accountView renders the scopes on the row; a scope added to the stored token flips it", async () => {
    const db = await db0();
    const u = await makeGoogleUser(db);
    const a = await accountView(db, u.userId);
    expect(a.grant?.scopes.map((s) => s.scope)).toEqual(["openid", `${G}gmail.readonly`, `${G}calendar.readonly`]);
    expect(a.grant).toMatchObject({ canSend: false, excess: false });
    expect(a.sentByKeel).toBe(0);
    await withService(db, (tx) =>
      tx.query("update keel.google_connections set scopes = array_append(scopes, $2) where user_id = $1", [u.userId, `${G}gmail.send`]),
    );
    const b = await accountView(db, u.userId);
    expect(b.grant).toMatchObject({ canSend: true, excess: true });
    expect(grantProof(b.grant!, b.sentByKeel).ok).toBe(false);
  });

  it("no Google connection, no panel data (the fixture user)", async () => {
    const db = await db0();
    const u = await makeUser(db, "rae@example.com");
    expect((await accountView(db, u.userId)).grant).toBeNull();
  });

  it("onboarding and the console render the panel; onboarding no longer asserts read-only in prose", () => {
    const read = (f: string) => fs.readFileSync(path.join(process.cwd(), "components", f), "utf8");
    const onb = read("Onboarding.tsx");
    expect(onb).toMatch(/<PermissionsPanel grant=\{grant\}/);
    expect(onb).not.toMatch(/Google gave it read-only access/);
    // Start stays disabled on a grant the callback would have refused.
    expect(onb).toMatch(/disabled=\{busy \|\| !grant \|\| grant\.canSend \|\| grant\.excess\}/);
    expect(read("Console.tsx")).toMatch(/<PermissionsPanel grant=\{view\.account\.grant\}/);
    expect(read("Connections.tsx")).toMatch(/<PermissionsPanel grant=\{g\.grant\}/);
    // The panel is a client-rendered component: it must not import the server-side grant module.
    expect(read("Permissions.tsx")).not.toMatch(/@\/lib\/grant"/);
  });

  it("each card's 'If you approve' line says where To: comes from", () => {
    expect(handoffEffect("reply", "Ines", true)).toContain("To: from this thread's headers.");
    expect(handoffEffect("nudge", "Contoso", true)).toContain("To: from this thread's headers.");
    expect(handoffEffect("calendar_move", "Mara", true)).toContain("To: from the event's attendee list.");
  });
});
