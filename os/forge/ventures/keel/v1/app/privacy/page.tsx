import fs from "node:fs";
import path from "node:path";
import { Mark } from "@/components/Icons";
import { renderMarkdown } from "@/lib/markdown";

// The privacy statement, rendered from content/privacy.md (no session, no data, nothing per user).
// The file states what the code does; vision checks it against Google's Limited Use policy.
// Rendered per request, not prerendered: the CSP nonce (middleware.ts) is per request, and a
// prerendered page carries no nonce, so the root layout's scripts (service worker registration,
// install prompt) would be blocked on it.
export const dynamic = "force-dynamic";

export const metadata = { title: "Keel: privacy" };

export default function PrivacyPage() {
  const src = fs.readFileSync(path.join(process.cwd(), "content", "privacy.md"), "utf8");
  return (
    <div className="app">
      <header className="topbar">
        <a className="brand" href="/" aria-label="Keel home">
          <Mark size={26} />
          <span className="wordmark">Keel</span>
        </a>
      </header>
      <main className="wrap">
        <article className="doc">{renderMarkdown(src)}</article>
      </main>
    </div>
  );
}
