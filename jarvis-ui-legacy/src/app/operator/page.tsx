"use client";

import { useState } from "react";
import { Header } from "@/components/Header";
import { VaultTree } from "@/components/operator/VaultTree";
import { FileViewer } from "@/components/operator/FileViewer";

/**
 * Operator mode — manual file-tree view of the vault. Same data Theatre
 * mode visualizes, but raw and editable. Folder-tree on the left, viewer
 * on the right.
 */
export default function OperatorPage() {
  const [selected, setSelected] = useState<string | null>(null);

  return (
    <div className="relative flex h-screen flex-col">
      <Header
        syncPath=""
        syncReadable={true}
        syncMtime={null}
      />
      <main className="relative z-10 grid flex-1 min-h-0 grid-cols-[280px_1fr] overflow-hidden">
        <aside className="border-r border-[color:var(--line)] bg-[color:var(--bg-2)]">
          <div className="flex items-center justify-between border-b border-[color:var(--line)] px-3 py-2">
            <span className="text-[10.5px] font-medium tracking-[0.22em] uppercase text-[color:var(--fg-faint)]">
              Vault
            </span>
          </div>
          <VaultTree selected={selected} onSelect={setSelected} />
        </aside>
        <section className="overflow-hidden">
          <FileViewer path={selected} />
        </section>
      </main>
    </div>
  );
}
