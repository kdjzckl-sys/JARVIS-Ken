"use client";

import { useSound } from "./SoundManager";
import { Volume2, VolumeX } from "lucide-react";
import { cn } from "@/lib/utils";

export function SoundToggle() {
  const { enabled, toggle, play } = useSound();
  return (
    <button
      type="button"
      onClick={() => {
        toggle();
        // play a tick on the new state so the user hears the change
        if (!enabled) play("tick");
      }}
      title={enabled ? "Sound on (click to mute)" : "Sound off (click to unmute)"}
      className={cn(
        "flex h-6 w-6 items-center justify-center rounded-full border transition-colors",
        enabled
          ? "border-[color:var(--accent-edge)] bg-[color:var(--accent-soft)] text-[color:var(--accent)]"
          : "border-[color:var(--line)] bg-[color:var(--bg-2)] text-[color:var(--fg-faint)] hover:text-[color:var(--fg-muted)]",
      )}
    >
      {enabled ? (
        <Volume2 className="h-3 w-3" />
      ) : (
        <VolumeX className="h-3 w-3" />
      )}
    </button>
  );
}
