import Link from "next/link";

export default function NotFound() {
  return (
    <div className="grid h-screen place-items-center">
      <div className="flex flex-col items-center gap-3 text-center">
        <p className="font-mono text-[10.5px] uppercase tracking-[0.32em] text-[color:var(--fg-faint)]">
          404
        </p>
        <p className="text-[15px] text-[color:var(--fg)]">Not here.</p>
        <Link
          href="/"
          className="font-mono text-[11px] uppercase tracking-[0.18em] text-[color:var(--accent)] hover:text-[color:var(--accent)]/80"
        >
          Back to dashboard
        </Link>
      </div>
    </div>
  );
}
