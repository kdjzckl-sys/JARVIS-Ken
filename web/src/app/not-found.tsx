import Link from "next/link";

export default function NotFound() {
  return (
    <div className="flex flex-col items-start gap-3 py-12">
      <p className="font-mono text-xs text-text-faint">404</p>
      <h1 className="text-xl font-semibold tracking-tightest text-text">
        Not here.
      </h1>
      <p className="text-sm text-text-muted">
        Either it doesn&apos;t exist yet, or you haven&apos;t written it.
      </p>
      <Link
        href="/"
        className="text-sm text-accent hover:text-accent-hover"
      >
        Back to dashboard
      </Link>
    </div>
  );
}
