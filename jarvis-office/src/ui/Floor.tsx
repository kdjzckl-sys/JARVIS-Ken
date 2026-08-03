import React, { useEffect, useRef, useState } from "react";
import { SceneManager } from "../simulation/SceneManager";
import { SceneContext } from "../simulation/SceneContext";
import { useUiStore } from "../integration/store/uiStore";
import { useFleetStore } from "../jarvis/fleetStore";
import { agentAtIndex } from "../data/agents";
import { STATE_META } from "./state";

/**
 * The 3D floor plus the DOM name tags that ride on top of it.
 *
 * Tags are DOM, not sprites, on purpose: they stay crisp, they're selectable,
 * and their positions come from the one screen-space projection the render loop
 * already does each frame.
 */
export const Floor: React.FC = () => {
  const canvasRef = useRef<HTMLDivElement>(null);
  const managerRef = useRef<SceneManager | null>(null);
  const [scene, setScene] = useState<SceneManager | null>(null);

  useEffect(() => {
    if (!canvasRef.current || managerRef.current) return;
    const manager = new SceneManager(canvasRef.current);
    managerRef.current = manager;
    setScene(manager);
    return () => {
      manager.dispose();
      managerRef.current = null;
      setScene(null);
    };
  }, []);

  return (
    <SceneContext.Provider value={scene}>
      <div className="relative flex-1 min-h-0 min-w-0 overflow-hidden">
        <div ref={canvasRef} className="absolute inset-0" />
        <NameTags />
      </div>
    </SceneContext.Provider>
  );
};

/** A label per character, positioned from the render loop's projection. */
const NameTags: React.FC = () => {
  const positions = useUiStore((s) => s.npcScreenPositions);
  const selected = useUiStore((s) => s.selectedNpcIndex);
  const hovered = useUiStore((s) => s.hoveredNpcIndex);
  const setSelected = useUiStore((s) => s.setSelectedNpc);
  const byIndex = useFleetStore((s) => s.byIndex);

  return (
    <div className="pointer-events-none absolute inset-0 overflow-hidden">
      {Object.entries(positions).map(([key, pos]) => {
        const index = Number(key);
        const codename = agentAtIndex(index);
        // Index 0 is Kenneth — he has no agent record and needs no tag.
        if (!codename) return null;
        const agent = byIndex[index];
        if (!agent) return null;

        const meta = STATE_META[agent.state];
        const isSelected = selected === index;
        const isActive = agent.state !== "idle";

        // Thirty-odd permanent labels is an unreadable wall of pills. Idle
        // agents are still visible as characters and still listed in the rail;
        // their name only surfaces when you point at one or select it.
        if (!isActive && !isSelected && hovered !== index) return null;

        return (
          <button
            key={key}
            onClick={() => setSelected(isSelected ? null : index)}
            style={{ left: pos.x, top: pos.y }}
            className={[
              "pointer-events-auto absolute -translate-x-1/2 -translate-y-full",
              "flex items-center gap-1.5 rounded-full border px-2 py-[3px]",
              "text-[10px] font-medium whitespace-nowrap backdrop-blur-sm transition-opacity",
              isSelected
                ? "border-white/40 bg-zinc-900/90 text-white"
                : isActive
                  ? "border-white/15 bg-zinc-900/70 text-zinc-100"
                  : "border-white/10 bg-zinc-900/40 text-zinc-400 opacity-60 hover:opacity-100",
            ].join(" ")}
          >
            <span className={`h-1.5 w-1.5 rounded-full ${meta.dot}`} />
            {agent.label}
          </button>
        );
      })}
    </div>
  );
};
