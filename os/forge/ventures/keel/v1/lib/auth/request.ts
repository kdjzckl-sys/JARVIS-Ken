import { cookies } from "next/headers";
import type { NextRequest, NextResponse } from "next/server";
import { getDb } from "../db";
import { type SessionInfo, SESSION_TTL_DAYS, resolveSession, sessionCookieName } from "./session";

// Session plumbing for route handlers and server components.

export async function sessionFromRequest(req: NextRequest): Promise<SessionInfo | null> {
  const token = req.cookies.get(sessionCookieName())?.value;
  if (!token) return null;
  return resolveSession(await getDb(), token);
}

export async function sessionFromCookies(): Promise<SessionInfo | null> {
  const token = (await cookies()).get(sessionCookieName())?.value;
  if (!token) return null;
  return resolveSession(await getDb(), token);
}

export function setSessionCookie(res: NextResponse, token: string, expiresAt: Date): void {
  res.cookies.set({
    name: sessionCookieName(),
    value: token,
    httpOnly: true,
    secure: process.env.NODE_ENV === "production",
    sameSite: "lax",
    path: "/",
    expires: expiresAt,
    maxAge: SESSION_TTL_DAYS * 86_400,
  });
}

export function clearSessionCookie(res: NextResponse): void {
  res.cookies.set({
    name: sessionCookieName(),
    value: "",
    httpOnly: true,
    secure: process.env.NODE_ENV === "production",
    sameSite: "lax",
    path: "/",
    maxAge: 0,
  });
}
