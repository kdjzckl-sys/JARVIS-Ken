import { ChatSlot } from "@/components/layout/ChatSlot";
import { Sidebar } from "@/components/layout/Sidebar";
import { Topbar } from "@/components/layout/Topbar";
import type { Metadata } from "next";
import type { ReactNode } from "react";
import "./globals.css";

export const metadata: Metadata = {
  title: "JARVIS — Life OS",
  description: "Kenneth's personal chief of staff.",
};

// Every page reads live, mutable state (compass, inbox, journal, memory) through
// the supabase-js SDK, which Next can't detect as a dynamic data source — so it
// would otherwise try to statically prerender them at build time (baking a stale
// snapshot into HTML, and fanning out one render worker per CPU). This cockpit is
// server-rendered per request; inherited by every nested route.
export const dynamic = "force-dynamic";

export default function RootLayout({ children }: { children: ReactNode }) {
  return (
    <html lang="en">
      <body className="h-screen bg-bg text-text antialiased">
        <div className="flex h-screen">
          <Sidebar />
          <div className="flex flex-1 flex-col overflow-hidden">
            <Topbar />
            <main className="flex-1 overflow-y-auto">
              <div className="mx-auto w-full max-w-6xl px-6 py-6">
                {children}
              </div>
            </main>
          </div>
          <ChatSlot />
        </div>
      </body>
    </html>
  );
}
