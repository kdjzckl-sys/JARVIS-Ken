/**
 * Live transcript stream. Step 7 wires this to the ElevenLabs conversation
 * onMessage callback. For now: empty when idle (per spec — no placeholder text).
 */
export function Transcript() {
  return (
    <div
      className="pointer-events-none mt-8 grid place-items-center text-center"
      style={{ minHeight: "5em", maxWidth: "50vw" }}
    >
      {/* intentionally empty when no session is active */}
    </div>
  );
}
