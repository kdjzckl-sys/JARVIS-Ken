import type { GrantView } from "./types";

// Client-safe (type import only): the Permissions panel renders inside client components, so this
// must never import lib/grant.ts (which pulls lib/auth/google, node:crypto and the DB client).

/** The one-line proof under the panel. Worded from the grant, and from the real execution count. */
export function grantProof(g: GrantView, sentByKeel: number): { text: string; ok: boolean } {
  if (g.canSend) return { text: "This grant could send mail as you. Keel refuses grants like this: disconnect it.", ok: false };
  if (g.excess) return { text: "This grant carries more than read-only access. Keel refuses grants like this: disconnect it.", ok: false };
  return { text: `Sent by Keel: ${sentByKeel}, because it can't send.`, ok: sentByKeel === 0 };
}
