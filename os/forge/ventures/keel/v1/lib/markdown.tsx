import { Fragment, type ReactNode } from "react";

// A deliberately tiny Markdown renderer for content/privacy.md: headings (# and ##), paragraphs,
// "- " and "1. " lists, **bold** and `code`. It builds React elements from text, so nothing in the
// file can become HTML or script. Anything it doesn't know renders as plain text.

function inline(text: string, key: string): ReactNode[] {
  const out: ReactNode[] = [];
  const re = /\*\*([^*]+)\*\*|`([^`]+)`/g;
  let at = 0;
  let m: RegExpExecArray | null;
  let i = 0;
  while ((m = re.exec(text))) {
    if (m.index > at) out.push(<Fragment key={`${key}t${i++}`}>{text.slice(at, m.index)}</Fragment>);
    out.push(m[1] !== undefined ? <strong key={`${key}b${i++}`}>{m[1]}</strong> : <code key={`${key}c${i++}`}>{m[2]}</code>);
    at = m.index + m[0].length;
  }
  if (at < text.length) out.push(<Fragment key={`${key}t${i++}`}>{text.slice(at)}</Fragment>);
  return out;
}

export function renderMarkdown(src: string): ReactNode[] {
  const blocks = src.replace(/\r\n?/g, "\n").split(/\n{2,}/);
  return blocks.map((b, n) => {
    const lines = b.split("\n").filter((l) => l.trim() !== "");
    const k = `b${n}`;
    if (lines.length === 0) return null;
    const first = lines[0] as string;
    if (first.startsWith("## ")) return <h2 key={k}>{inline(first.slice(3), k)}</h2>;
    if (first.startsWith("# ")) return <h1 key={k}>{inline(first.slice(2), k)}</h1>;
    if (lines.every((l) => /^- /.test(l))) return <ul key={k}>{lines.map((l, j) => <li key={`${k}${j}`}>{inline(l.slice(2), `${k}${j}`)}</li>)}</ul>;
    if (lines.every((l) => /^\d+\. /.test(l)))
      return <ol key={k}>{lines.map((l, j) => <li key={`${k}${j}`}>{inline(l.replace(/^\d+\. /, ""), `${k}${j}`)}</li>)}</ol>;
    return <p key={k}>{inline(lines.join(" "), k)}</p>;
  });
}
