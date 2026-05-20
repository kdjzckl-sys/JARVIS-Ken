"use client";

import { useState } from "react";
import { Orb, OrbStateCycler, type OrbState } from "./Orb";

/**
 * Wraps Orb + the dev state cycler. Step 6 will replace the local useState
 * with the derived state from useConversation(). The cycler is dev-only.
 */
export function OrbStage() {
  const [state, setState] = useState<OrbState>("idle");
  const isDev = process.env.NODE_ENV !== "production";

  return (
    <>
      <Orb state={state} amplitude={0} />
      {isDev ? <OrbStateCycler state={state} setState={setState} /> : null}
    </>
  );
}
