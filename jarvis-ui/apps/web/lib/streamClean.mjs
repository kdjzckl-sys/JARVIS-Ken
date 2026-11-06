/**
 * streamClean: strip the control tokens some NVIDIA-served models leak into streamed content ("<channel|>",
 * "<|message|>"). Seen 2026-11-06 at the start of a /markets answer. Shared by the cockpit's streaming routes.
 * Class C.
 */

export const CONTROL_TOKEN = /<\|?(?:channel|message|start|end|constrain|return|call)\|?>/g;

/**
 * Feed each delta through this with the previous `carry`. It strips whole tokens and holds back a trailing
 * partial "<..." (up to 16 chars, no closing ">") so a token split across two chunks can't slip through.
 * Call finish(carry) once at the end of the stream.
 */
export function cleanChunk(carry, delta) {
  const text = (carry || "") + (delta || "");
  const lt = text.lastIndexOf("<");
  const hold = lt >= 0 && lt > text.length - 16 && text.indexOf(">", lt) === -1;
  const head = hold ? text.slice(0, lt) : text;
  return { emit: head.replace(CONTROL_TOKEN, ""), carry: hold ? text.slice(lt) : "" };
}

/** Whatever was held back at the end of the stream, cleaned. */
export function finish(carry) {
  return String(carry || "").replace(CONTROL_TOKEN, "");
}
