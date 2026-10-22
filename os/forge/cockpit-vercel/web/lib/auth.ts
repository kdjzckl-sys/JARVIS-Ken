// Server-side session check for every data-loading server component and route.
// middleware.ts checks too. Both are required (ruling: the 08-17 portal P0 was a
// layout used as the gate while the page rendered the data anyway).

import { cookies } from "next/headers";
import { redirect } from "next/navigation";
import { authEnv } from "./env";
import { SESSION_COOKIE, verifySession } from "./session";

export async function hasSession(): Promise<boolean> {
  const jar = await cookies();
  return verifySession(authEnv(), jar.get(SESSION_COOKIE)?.value);
}

/** Call FIRST in any server component that loads state. Never returns without a session. */
export async function requireSession(): Promise<void> {
  if (!(await hasSession())) redirect("/login");
}
