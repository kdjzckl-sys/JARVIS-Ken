import { grantProof } from "@/lib/grant-copy";
import type { GrantView } from "@/lib/types";

// "Cannot send", visible and provable (ANGLE-2026-11-06 change 1). Rendered from the GrantView of the
// scopes stored on the user's connection, which are what Google itself returned: never a hardcoded
// "read-only". If a send or write scope ever reached the stored token, its line reads "Can" and the
// proof turns red, using the same scope test the callback and every refresh revoke on.
// No hooks: the onboarding screen, the console and Connections all render it.

export function PermissionsPanel({
  grant,
  sentByKeel,
  id = "perm-title",
  title = "Permissions Google granted",
}: {
  grant: GrantView;
  sentByKeel: number;
  id?: string;
  title?: string;
}) {
  const granted = grant.capabilities.filter((c) => c.via.length > 0);
  const notGranted = grant.capabilities.filter((c) => c.via.length === 0);
  const proof = grantProof(grant, sentByKeel);
  return (
    <section className="perm" aria-labelledby={id} data-can-send={grant.canSend ? "true" : "false"}>
      <h3 id={id} className="set-subtitle">
        {title}
      </h3>
      <p className="perm-lead">Read from the access Google gave Keel, not from a description of it.</p>
      <ul className="perm-list">
        {granted.map((c) => (
          <li key={c.id} className={`perm-row is-yes${c.id === "read_mail" || c.id === "read_calendar" ? "" : " is-risk"}`} data-cap={c.id}>
            <span className="perm-mark" aria-hidden="true">
              Can
            </span>
            <span>
              <span className="sr-only">Can: </span>
              {c.label}
            </span>
          </li>
        ))}
        {notGranted.map((c) => (
          <li key={c.id} className="perm-row is-no" data-cap={c.id}>
            <span className="perm-mark" aria-hidden="true">
              Can&apos;t
            </span>
            <span>
              <span className="sr-only">Can&apos;t: </span>
              {c.label}
            </span>
          </li>
        ))}
      </ul>
      <p className={`perm-proof${proof.ok ? "" : " is-bad"}`} role={proof.ok ? undefined : "alert"}>
        {proof.text}
      </p>
      <details className="perm-raw">
        <summary>The scopes, exactly as Google returned them</summary>
        <ul>
          {grant.scopes.map((s) => (
            <li key={s.scope}>
              <code>{s.scope}</code> <span>{s.label}</span>
            </li>
          ))}
        </ul>
      </details>
    </section>
  );
}
