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
      <body>
        <ConversationRoot>{children}</ConversationRoot>
      </body>
    </html>
  );
}
