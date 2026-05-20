"use client";

/**
 * Placeholder for the ElevenLabs Orb. Step 5 swaps the inner element for the
 * real <Orb agentState={...} colors={...} /> from @elevenlabs/ui. The outer
 * positioning + sizing here is what the real component will inherit.
 */
export function Orb() {
  return (
    <div
      aria-hidden
      className="pointer-events-auto relative grid place-items-center"
      style={{ height: "32vmin", width: "32vmin" }}
    >
      <div
        className="absolute inset-0 rounded-full"
        style={{
          background:
            "radial-gradient(circle at 50% 45%, rgba(94, 234, 212, 0.55) 0%, rgba(13, 148, 136, 0.35) 38%, rgba(13, 148, 136, 0.05) 70%, transparent 100%)",
          boxShadow:
            "0 0 80px rgba(94, 234, 212, 0.25), inset 0 0 60px rgba(94, 234, 212, 0.15)",
        }}
      />
      <div className="relative text-[10px] text-accent/60 tracking-wide2 uppercase">
        orb · unwired
      </div>
    </div>
  );
}
