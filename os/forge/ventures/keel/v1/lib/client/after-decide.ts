// Which card the console shows after a decide tap. Pure, so it is tested without a browser.
//
// The rule: Keel never opens the next card by itself after an Approve, after a result another
// device already wrote, or after an answer that never came back. The last one matters most: the
// tap may have landed (the retry says already_decided), and a card that opened by itself is one
// the founder didn't pick (KQ-R1-01).

export type DecideSettled =
  /** The server answered ok. */
  | "ok"
  /** Another device or window decided it first (409 already_decided). */
  | "already_decided"
  /** The server answered and refused; the card is still open. */
  | "refused"
  /** No answer: the connection dropped or the body didn't parse. The tap may have landed. */
  | "lost";

export interface AfterDecide {
  parked: boolean;
  selectedId: string | null;
}

export function afterDecide(
  action: "approve" | "hold" | "kill",
  settled: DecideSettled,
  pending: ReadonlyArray<{ id: string }>,
  currentId: string,
): AfterDecide {
  if (settled === "lost" || settled === "already_decided" || action === "approve") return { parked: true, selectedId: null };
  // Hold or Kill that the server answered: step to the neighbour the founder was working through.
  const idx = pending.findIndex((d) => d.id === currentId);
  return { parked: false, selectedId: (pending[idx + 1] ?? pending[idx - 1])?.id ?? null };
}
