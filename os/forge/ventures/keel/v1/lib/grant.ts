import { scopeViolation } from "./auth/google";
import type { Capability, GrantView } from "./types";

// What a Google grant can do, derived from its scopes. Pure. The Connections screen, onboarding
// and the console's Permissions panel all render THIS, from the scopes stored on the user's
// connection (grantedScopes() of what Google itself returned at the callback and on every refresh),
// never from a hardcoded description. If the stored list ever carried gmail.send, "Send mail as
// you" would read "Can" and the panel would turn red (tests/permissions.test.ts pins that).

export type { Capability, GrantView };

const G = "https://www.googleapis.com/auth/";
const FULL_MAIL = "https://mail.google.com/";

const CAPABILITY_SCOPES: Array<{ id: Capability["id"]; label: string; scopes: string[] }> = [
  { id: "read_mail", label: "Read your mail", scopes: [FULL_MAIL, `${G}gmail.readonly`, `${G}gmail.modify`, `${G}gmail.metadata`] },
  {
    id: "read_calendar",
    label: "Read your calendar",
    scopes: [`${G}calendar`, `${G}calendar.readonly`, `${G}calendar.events`, `${G}calendar.events.readonly`],
  },
  // Every scope Gmail's messages.send and drafts.send accept.
  {
    id: "send_mail",
    label: "Send mail as you",
    scopes: [FULL_MAIL, `${G}gmail.modify`, `${G}gmail.compose`, `${G}gmail.send`, `${G}gmail.addons.current.action.compose`],
  },
  {
    id: "change_mail",
    label: "Label, archive, draft or delete mail",
    scopes: [FULL_MAIL, `${G}gmail.modify`, `${G}gmail.compose`, `${G}gmail.labels`, `${G}gmail.insert`],
  },
  { id: "forward_mail", label: "Set up forwarding", scopes: [FULL_MAIL, `${G}gmail.settings.sharing`, `${G}gmail.settings.basic`] },
  { id: "change_calendar", label: "Create, move or delete events", scopes: [`${G}calendar`, `${G}calendar.events`] },
];

const SCOPE_LABEL: Record<string, string> = {
  openid: "Sign you in with your Google account",
  email: "See your email address",
  [`${G}userinfo.email`]: "See your email address",
  [`${G}gmail.readonly`]: "Read your mail and its settings",
  [`${G}calendar.readonly`]: "Read your calendar",
};

export function describeGrant(scopes: readonly string[]): GrantView {
  const granted = new Set(scopes);
  const capabilities = CAPABILITY_SCOPES.map((c) => ({ id: c.id, label: c.label, via: c.scopes.filter((s) => granted.has(s)) }));
  return {
    scopes: [...granted].map((s) => ({ scope: s, label: SCOPE_LABEL[s] ?? "A permission Keel doesn't recognize", known: s in SCOPE_LABEL })),
    capabilities,
    canSend: capabilities.some((c) => c.id === "send_mail" && c.via.length > 0),
    // The very check the callback and every refresh revoke on, so the panel and the refusal can't disagree.
    excess: scopeViolation([...granted].join(" ")) === "excess_scopes",
  };
}

/** The one-line proof under the panel. Worded from the grant, and from the real execution count. */
export function grantProof(g: GrantView, sentByKeel: number): { text: string; ok: boolean } {
  if (g.canSend) return { text: "This grant could send mail as you. Keel refuses grants like this: disconnect it.", ok: false };
  if (g.excess) return { text: "This grant carries more than read-only access. Keel refuses grants like this: disconnect it.", ok: false };
  return { text: `Sent by Keel: ${sentByKeel}, because it can't send.`, ok: sentByKeel === 0 };
}
