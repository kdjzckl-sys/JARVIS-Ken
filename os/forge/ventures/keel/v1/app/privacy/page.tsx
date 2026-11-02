import fs from "node:fs";
import path from "node:path";
import { Mark } from "@/components/Icons";
import { renderMarkdown } from "@/lib/markdown";

// The privacy statement, rendered from content/privacy.md at build time (static: no session, no
// data, nothing per user). The file states what the code does; vision checks it against Google's
// Limited Use policy.
export const dynamic = "force-static";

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
