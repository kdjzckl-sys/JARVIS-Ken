"use client";

// Tappable rows that open a bottom-sheet drill-down. Rows and sheets are
// rendered on the server and arrive here as finished React nodes, so no label
// map or data-to-text logic ships in the client bundle.

import { AnimatePresence, motion, MotionConfig, type PanInfo } from "framer-motion";
import { useCallback, useEffect, useRef, useState } from "react";

export type LaneRow = { key: string; title: string; row: React.ReactNode; sheet: React.ReactNode };

export default function Lanes({ rows }: { rows: LaneRow[] }) {
  const [open, setOpen] = useState<string | null>(null);
  const opener = useRef<HTMLButtonElement | null>(null);
  const sheetRef = useRef<HTMLDivElement | null>(null);
  const current = rows.find((r) => r.key === open) ?? null;

  const close = useCallback(() => {
    setOpen(null);
    opener.current?.focus();
  }, []);

  useEffect(() => {
    if (!open) return;
    const onKey = (e: KeyboardEvent) => {
      if (e.key === "Escape") close();
    };
    document.addEventListener("keydown", onKey);
    const prev = document.body.style.overflow;
    document.body.style.overflow = "hidden";
    sheetRef.current?.focus();
    return () => {
      document.removeEventListener("keydown", onKey);
      document.body.style.overflow = prev;
    };
  }, [open, close]);

  const onDragEnd = (_: unknown, info: PanInfo) => {
    if (info.offset.y > 120 || info.velocity.y > 600) close();
  };

  return (
    <MotionConfig reducedMotion="user">
      <ul className="divide-y divide-[var(--rule)] border-y border-[var(--rule)]">
        {rows.map((r) => (
          <li key={r.key}>
            <button
              type="button"
              className="block w-full px-4 py-4 text-left transition-colors hover:bg-[var(--ground-2)] active:bg-[var(--ground-2)]"
              aria-haspopup="dialog"
              aria-label={`${r.title}: open details`}
              onClick={(e) => {
                opener.current = e.currentTarget;
                setOpen(r.key);
              }}
            >
              <div className="mx-auto max-w-xl">{r.row}</div>
            </button>
          </li>
        ))}
      </ul>

      <AnimatePresence>
        {current && (
          <>
            <motion.div
              key="scrim"
              className="fixed inset-0 z-40 bg-black/60"
              initial={{ opacity: 0 }}
              animate={{ opacity: 1 }}
              exit={{ opacity: 0 }}
              onClick={close}
              aria-hidden="true"
            />
            <motion.div
              key="sheet"
              ref={sheetRef}
              role="dialog"
              aria-modal="true"
              aria-label={current.title}
              tabIndex={-1}
              className="fixed inset-x-0 bottom-0 z-50 max-h-[85dvh] overflow-y-auto rounded-t-[20px] bg-[var(--ground-2)] pb-[max(1.5rem,env(safe-area-inset-bottom))] outline-none"
              initial={{ y: "100%" }}
              animate={{ y: 0 }}
              exit={{ y: "100%" }}
              transition={{ type: "spring", damping: 34, stiffness: 340 }}
              drag="y"
              dragConstraints={{ top: 0, bottom: 0 }}
              dragElastic={{ top: 0, bottom: 0.6 }}
              onDragEnd={onDragEnd}
            >
              <div className="sticky top-0 flex items-center justify-between bg-[var(--ground-2)] px-4 pt-2">
                <span className="mx-auto mt-1 h-1.5 w-10 rounded-full bg-[var(--faint)]" aria-hidden="true" />
              </div>
              <div className="mx-auto flex max-w-xl items-start justify-between gap-4 px-4 pt-2">
                <h2 className="display text-[2rem] font-bold leading-none tracking-[0.04em]">{current.title}</h2>
                <button
                  type="button"
                  onClick={close}
                  className="-mr-2 -mt-2 grid h-12 min-w-12 place-items-center rounded-full px-3 text-[0.9375rem] text-[var(--mute)] hover:text-[var(--ink)]"
                >
                  Close
                </button>
              </div>
              <div className="mx-auto max-w-xl px-4 pt-4">{current.sheet}</div>
            </motion.div>
          </>
        )}
      </AnimatePresence>
    </MotionConfig>
  );
}
