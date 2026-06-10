// @ts-check
/**
 * renderMarkdownSafe — escape-first safe markdown -> HTML for the brief viewer.
 *
 * WHY THIS EXISTS (and why it is NOT a verbatim port of the Odysseus PART-2
 * sanitizer it descends from)
 * -------------------------------------------------------------------------
 * The 2026-06-09 Odysseus parts audit said: when jarvis-ui renders model output
 * as HTML, route it through a sanitizer (their PART-2 `sanitizeAllowedHtml`).
 * That sanitizer PARSES untrusted *HTML* into an inert <template> and tree-walks
 * a tag allowlist — the right tool when your input is already HTML.
 *
 * Our input is NOT HTML. Agent briefs are *markdown*. For markdown the strictly
 * safer move is escape-first: HTML-escape the entire source BEFORE doing
 * anything else, so after step 1 there is ZERO live HTML in the string — any
 * `<script>`, `<img onerror=...>`, MXSS namespace trick, or stray `<` a sender
 * embedded is already inert text. We then emit a small, fixed whitelist of tags
 * derived only from markdown *syntax* (headings, lists, code, links, etc.).
 * There is no code path that passes raw author HTML through to the DOM, so the
 * XSS class the PART-2 sanitizer defends against is unrepresentable here rather
 * than filtered — the same structural-guarantee philosophy as
 * `jarvis-voice/jarvis_voice/mail_sanitizer.py` (FencedEmail.role hardcoded).
 *
 * This is pure string-in/string-out (no DOM, no DOMParser) so it runs in SSR,
 * in the client, and under `node --test` with zero dependencies.
 *
 * Threat model: brief markdown is treated as UNTRUSTED (an agent could be
 * prompt-injected upstream; defense in depth). The two real sinks are (a) raw
 * HTML/script in the source and (b) javascript:/data: URLs in links. (a) dies at
 * escapeHtml(); (b) dies at the link-scheme allowlist.
 *
 * See: wiki/raw/agents/ultron/2026-06-09-odysseus-parts-audit.md (PART-2),
 *      and the §2.3 "HTML -> text" requirement in the email-triage spec.
 */

/**
 * Escape the five HTML-significant characters. This is the load-bearing line:
 * everything downstream operates on already-escaped text, so author-supplied
 * `<`/`>`/`&`/`"`/`'` can never re-enter the DOM as markup or break out of an
 * attribute. Ported from Odysseus `esc` (uiModule.esc), single source of truth.
 * @param {string} s
 * @returns {string}
 */
export function escapeHtml(s) {
  return String(s)
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;")
    .replace(/'/g, "&#39;");
}

/**
 * URL-scheme allowlist for links. Operates on the RAW (pre-escape) href so we
 * can read the scheme, then the value is escaped before it lands in the
 * attribute. Anything not http(s)/mailto/relative/anchor is rejected and the
 * link renders as plain text — kills javascript:, data:, vbscript:, file:, etc.
 * @param {string} raw
 * @returns {string|null} a safe href, or null to refuse the link
 */
function safeHref(raw) {
  const url = raw.trim();
  // Relative path or in-page anchor — safe by construction.
  if (url.startsWith("/") || url.startsWith("#")) return url;
  // Reject anything with a control char or whitespace smuggled in.
  for (let k = 0; k < url.length; k++) if (url.charCodeAt(k) < 0x20) return null;
  // Strip a leading scheme and check it against the allowlist. A bare
  // "example.com/x" (no scheme, no slash) is treated as http.
  const schemeMatch = url.match(/^([a-zA-Z][a-zA-Z0-9+.-]*):/);
  if (schemeMatch) {
    const scheme = schemeMatch[1].toLowerCase();
    if (scheme === "http" || scheme === "https" || scheme === "mailto") return url;
    return null; // javascript:, data:, vbscript:, file:, etc.
  }
  // No scheme: only accept things that look like a domain, default to https.
  if (/^[\w.-]+\.[a-zA-Z]{2,}(\/|$)/.test(url)) return "https://" + url;
  return null;
}

/**
 * Inline markdown on an ALREADY-ESCAPED line: code spans, bold, italics, links.
 * Order matters — code spans first so their contents aren't re-parsed.
 * @param {string} escaped  text that has already passed escapeHtml()
 * @returns {string}
 */
function renderInline(escaped) {
  let out = escaped;

  // Inline code: `code`. Contents are already escaped; just wrap. Use a
  // placeholder pass so emphasis inside backticks isn't touched.
  /** @type {string[]} */
  const codeSpans = [];
  out = out.replace(/`([^`]+)`/g, (_m, code) => {
    codeSpans.push(`<code>${code}</code>`);
    return "zZCODESPANZz" + (codeSpans.length - 1) + "zZENDZz";
  });

  // Links: [text](href). `href` here is escaped text; to scheme-check we must
  // unescape &amp; back to & for the comparison, but we re-escape on output.
  out = out.replace(/\[([^\]]+)\]\(([^)\s]+)\)/g, (_m, text, href) => {
    const rawHref = String(href).replace(/&amp;/g, "&");
    const safe = safeHref(rawHref);
    if (!safe) return `${text}`; // refuse: render link text only
    return `<a href="${escapeHtml(safe)}" rel="noopener noreferrer" target="_blank">${text}</a>`;
  });

  // Bold then italic. **x** / __x__, then *x* / _x_.
  out = out.replace(/\*\*([^*]+)\*\*/g, "<strong>$1</strong>");
  out = out.replace(/__([^_]+)__/g, "<strong>$1</strong>");
  out = out.replace(/\*([^*]+)\*/g, "<em>$1</em>");
  out = out.replace(/(^|[^\w])_([^_]+)_(?=[^\w]|$)/g, "$1<em>$2</em>");

  // Restore code spans.
  out = out.replace(/zZCODESPANZz(\d+)zZENDZz/g, (_m, i) => codeSpans[Number(i)]);
  return out;
}

/**
 * Render a markdown string to a safe HTML string.
 * @param {string} md
 * @returns {string}
 */
export function renderMarkdownSafe(md) {
  if (!md) return "";
  // Step 1 — the guarantee: escape the entire source up front.
  const escaped = escapeHtml(md.replace(/\r\n/g, "\n").replace(/\r/g, "\n"));
  const lines = escaped.split("\n");

  /** @type {string[]} */
  const html = [];
  let i = 0;

  /** @type {null | "ul" | "ol"} */
  let listType = null;
  const closeList = () => {
    if (listType) {
      html.push(`</${listType}>`);
      listType = null;
    }
  };

  while (i < lines.length) {
    const line = lines[i];

    // Fenced code block: ``` ... ``` (escaped backticks are still backticks).
    const fence = line.match(/^\s*```(.*)$/);
    if (fence) {
      closeList();
      const body = [];
      i++;
      while (i < lines.length && !/^\s*```\s*$/.test(lines[i])) {
        body.push(lines[i]);
        i++;
      }
      i++; // consume closing fence (or EOF)
      html.push(`<pre><code>${body.join("\n")}</code></pre>`);
      continue;
    }

    // Blank line — paragraph/list break.
    if (/^\s*$/.test(line)) {
      closeList();
      i++;
      continue;
    }

    // Horizontal rule.
    if (/^\s*([-*_])(\s*\1){2,}\s*$/.test(line)) {
      closeList();
      html.push("<hr />");
      i++;
      continue;
    }

    // Headings # .. ###### (cap at h3 for the brief viewer's type scale).
    const heading = line.match(/^\s*(#{1,6})\s+(.*)$/);
    if (heading) {
      closeList();
      const level = Math.min(heading[1].length, 3);
      html.push(`<h${level}>${renderInline(heading[2].trim())}</h${level}>`);
      i++;
      continue;
    }

    // Blockquote.
    const quote = line.match(/^\s*&gt;\s?(.*)$/);
    if (quote) {
      closeList();
      html.push(`<blockquote>${renderInline(quote[1])}</blockquote>`);
      i++;
      continue;
    }

    // Table: a header row `| a | b |` followed by a `|---|---|` separator.
    if (/^\s*\|(.+)\|\s*$/.test(line) && i + 1 < lines.length && /^\s*\|?[\s:|-]+\|?\s*$/.test(lines[i + 1]) && lines[i + 1].includes("-")) {
      closeList();
      const splitRow = (r) => r.replace(/^\s*\|/, "").replace(/\|\s*$/, "").split("|").map((c) => c.trim());
      const headers = splitRow(line);
      i += 2; // skip header + separator
      const rows = [];
      while (i < lines.length && /^\s*\|(.+)\|\s*$/.test(lines[i])) {
        rows.push(splitRow(lines[i]));
        i++;
      }
      const thead = `<thead><tr>${headers.map((h) => `<th>${renderInline(h)}</th>`).join("")}</tr></thead>`;
      const tbody = `<tbody>${rows
        .map((r) => `<tr>${r.map((c) => `<td>${renderInline(c)}</td>`).join("")}</tr>`)
        .join("")}</tbody>`;
      html.push(`<table>${thead}${tbody}</table>`);
      continue;
    }

    // Unordered list item.
    const uli = line.match(/^\s*[-*+]\s+(.*)$/);
    if (uli) {
      if (listType !== "ul") {
        closeList();
        html.push("<ul>");
        listType = "ul";
      }
      html.push(`<li>${renderInline(uli[1])}</li>`);
      i++;
      continue;
    }

    // Ordered list item.
    const oli = line.match(/^\s*\d+\.\s+(.*)$/);
    if (oli) {
      if (listType !== "ol") {
        closeList();
        html.push("<ol>");
        listType = "ol";
      }
      html.push(`<li>${renderInline(oli[1])}</li>`);
      i++;
      continue;
    }

    // Paragraph: greedily consume consecutive non-blank, non-structural lines.
    closeList();
    const para = [line];
    i++;
    while (
      i < lines.length &&
      !/^\s*$/.test(lines[i]) &&
      !/^\s*(#{1,6}\s|[-*+]\s|\d+\.\s|&gt;|```)/.test(lines[i]) &&
      !/^\s*([-*_])(\s*\1){2,}\s*$/.test(lines[i])
    ) {
      para.push(lines[i]);
      i++;
    }
    html.push(`<p>${renderInline(para.join(" ").trim())}</p>`);
  }

  closeList();
  return html.join("\n");
}
