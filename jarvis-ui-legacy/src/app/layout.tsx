import { ModeProvider } from "@/components/ModeProvider";
import { SoundProvider } from "@/components/SoundManager";
import type { Metadata } from "next";
import type { ReactNode } from "react";
import "./globals.css";

export const metadata: Metadata = {
  title: "JARVIS",
  description: "Personal chief of staff.",
};

export default function RootLayout({ children }: { children: ReactNode }) {
  return (
    <html lang="en" data-mode="theater" suppressHydrationWarning>
      <body suppressHydrationWarning>
        <SoundProvider>
          <ModeProvider>{children}</ModeProvider>
        </SoundProvider>
      </body>
    </html>
  );
}
