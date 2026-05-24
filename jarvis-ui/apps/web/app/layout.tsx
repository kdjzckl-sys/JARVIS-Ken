import type { Metadata } from "next";
import "./globals.css";
import { ConversationRoot } from "@/components/ConversationRoot";

export const metadata: Metadata = {
  title: "JARVIS",
  description: "Conversational chief of staff",
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en">
      {/* suppressHydrationWarning: Grammarly + other extensions inject
          data-* attributes on body post-load, which React's hydration check
          flags as a mismatch. Cosmetic only. */}
      <body suppressHydrationWarning>
        <ConversationRoot>{children}</ConversationRoot>
      </body>
    </html>
  );
}
