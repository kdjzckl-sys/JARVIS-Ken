"use client";

import { useEffect, useState } from "react";
import { ChevronRight, ChevronDown, FileText, Folder, FolderOpen } from "lucide-react";
import { cn } from "@/lib/utils";

export interface TreeNode {
  name: string;
  path: string;
  type: "dir" | "file";
  children?: TreeNode[];
}

interface Props {
  selected: string | null;
  onSelect: (path: string) => void;
}

export function VaultTree({ selected, onSelect }: Props) {
  const [tree, setTree] = useState<TreeNode[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetch("/api/vault/tree", { cache: "no-store" })
      .then((r) => r.json())
      .then((data) => {
        if (data.ok) setTree(data.tree);
        setLoading(false);
      })
      .catch(() => setLoading(false));
  }, []);

  if (loading) {
    return <div className="p-3 text-[12px] text-[color:var(--fg-faint)]">Loading vault…</div>;
  }

  return (
    <div className="overflow-y-auto p-1 text-[12.5px]">
      {tree.map((n) => (
        <TreeRow key={n.path} node={n} depth={0} selected={selected} onSelect={onSelect} />
      ))}
    </div>
  );
}

function TreeRow({
  node, depth, selected, onSelect,
}: { node: TreeNode; depth: number; selected: string | null; onSelect: (p: string) => void }) {
  const [open, setOpen] = useState(depth === 0);
  const isFile = node.type === "file";
  const isSelected = selected === node.path;

  return (
    <div>
      <button
        onClick={() => (isFile ? onSelect(node.path) : setOpen((o) => !o))}
        className={cn(
          "flex w-full items-center gap-1 rounded px-1.5 py-0.5 text-left transition-colors",
          "hover:bg-[color:var(--bg-3)]",
          isSelected && "bg-[color:var(--accent-soft)] text-[color:var(--accent)]",
        )}
        style={{ paddingLeft: depth * 12 + 6 }}
      >
        {!isFile ? (
          open ? <ChevronDown size={12} /> : <ChevronRight size={12} />
        ) : (
          <span style={{ width: 12 }} />
        )}
        {isFile ? (
          <FileText size={13} className="opacity-60" />
        ) : open ? (
          <FolderOpen size={13} className="opacity-70" />
        ) : (
          <Folder size={13} className="opacity-60" />
        )}
        <span className="truncate">{node.name}</span>
      </button>
      {open && node.children && node.children.length > 0 && (
        <div>
          {node.children.map((c) => (
            <TreeRow key={c.path} node={c} depth={depth + 1} selected={selected} onSelect={onSelect} />
          ))}
        </div>
      )}
    </div>
  );
}
