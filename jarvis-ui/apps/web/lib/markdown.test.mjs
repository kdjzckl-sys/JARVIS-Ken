// @ts-check
// Security + correctness vectors for renderMarkdownSafe. Zero-dependency:
//   node --test apps/web/lib/markdown.test.mjs
// The thesis under test: escape-first rendering makes XSS unrepresentable, so
// no crafted markdown can emit live <script>, an event-handler attribute, or a
// javascript:/data: href. Mirrors the MXSS intent of the Odysseus PART-2 audit.
import { test } from "node:test";
import assert from "node:assert/strict";
import { renderMarkdownSafe, escapeHtml } from "./markdown.mjs";

const has = (md, frag) => renderMarkdownSafe(md).includes(frag);

test("escapeHtml neutralizes all five significant chars", () => {
  assert.equal(escapeHtml(`<>&"'`), "&lt;&gt;&amp;&quot;&#39;");
});

test("raw <script> never survives as a live tag", () => {
  const out = renderMarkdownSafe("hello <script>alert(1)</script> world");
  assert.ok(!out.includes("<script>"));
  assert.ok(out.includes("&lt;script&gt;"));
});

test("img onerror handler is inert (escaped, not an attribute)", () => {
  const out = renderMarkdownSafe('<img src=x onerror="alert(1)">');
  // The whole tag is escaped to text; assert no LIVE tag and no raw-quote attr.
  assert.ok(!out.includes("<img"));
  assert.ok(!out.includes('onerror="'));
  assert.ok(out.includes("&lt;img"));
});

test("MXSS namespace/SVG trick is escaped", () => {
  const out = renderMarkdownSafe("<svg><script>alert(1)</script></svg>");
  assert.ok(!out.includes("<svg>"));
  assert.ok(!out.includes("<script>"));
});

test("javascript: link is refused, renders text only", () => {
  const out = renderMarkdownSafe("[click](javascript:alert(1))");
  assert.ok(!out.includes("javascript:"));
  assert.ok(!out.includes("<a "));
  assert.ok(out.includes("click"));
});

test("data: link is refused", () => {
  const out = renderMarkdownSafe("[x](data:text/html;base64,PHNjcmlwdD4=)");
  assert.ok(!out.includes("<a "));
  assert.ok(!out.includes("data:"));
});

test("vbscript: link is refused", () => {
  assert.ok(!renderMarkdownSafe("[x](vbscript:msgbox(1))").includes("<a "));
});

test("valid https link renders with rel=noopener", () => {
  const out = renderMarkdownSafe("[ok](https://example.com/a?b=1&c=2)");
  assert.ok(out.includes('<a href="https://example.com/a?b=1&amp;c=2"'));
  assert.ok(out.includes('rel="noopener noreferrer"'));
});

test("mailto link is allowed", () => {
  assert.ok(renderMarkdownSafe("[mail](mailto:a@b.com)").includes('<a href="mailto:a@b.com"'));
});

test("attribute-breakout in link text cannot inject a handler", () => {
  const out = renderMarkdownSafe('[a" onmouseover="evil](https://e.com)');
  // The handler text lands inert in element CONTENT with escaped quotes; the
  // breakout is defeated because no raw double-quote survives to open an attr.
  assert.ok(!out.includes('onmouseover="'));
  assert.ok(out.includes("onmouseover=&quot;"));
  // the only safe href we emitted is the scheme-checked one
  assert.ok(out.includes('<a href="https://e.com"'));
});

test("bold, italic, inline code render to whitelisted tags", () => {
  assert.ok(has("**b**", "<strong>b</strong>"));
  assert.ok(has("*i*", "<em>i</em>"));
  assert.ok(has("`c`", "<code>c</code>"));
});

test("html inside inline code stays escaped", () => {
  const out = renderMarkdownSafe("`<b>x</b>`");
  assert.ok(out.includes("<code>&lt;b&gt;x&lt;/b&gt;</code>"));
});

test("heading renders and caps at h3", () => {
  assert.ok(renderMarkdownSafe("# Title").includes("<h1>Title</h1>"));
  assert.ok(renderMarkdownSafe("###### Deep").includes("<h3>Deep</h3>"));
});

test("blockquote renders", () => {
  assert.ok(renderMarkdownSafe("> quoted").includes("<blockquote>quoted</blockquote>"));
});

test("unordered and ordered lists render", () => {
  assert.ok(renderMarkdownSafe("- a\n- b").includes("<ul>\n<li>a</li>\n<li>b</li>\n</ul>"));
  assert.ok(renderMarkdownSafe("1. a\n2. b").includes("<ol>\n<li>a</li>\n<li>b</li>\n</ol>"));
});

test("table renders th/td and escapes cell html", () => {
  const md = "| a | b |\n|---|---|\n| 1 | <x> |";
  const out = renderMarkdownSafe(md);
  assert.ok(out.includes("<table>"));
  assert.ok(out.includes("<th>a</th>"));
  assert.ok(out.includes("<td>1</td>"));
  assert.ok(out.includes("&lt;x&gt;"));
  assert.ok(!out.includes("<x>"));
});

test("fenced code block escapes its contents", () => {
  const md = "```\n<script>alert(1)</script>\n```";
  const out = renderMarkdownSafe(md);
  assert.ok(out.includes("<pre><code>"));
  assert.ok(!out.includes("<script>"));
  assert.ok(out.includes("&lt;script&gt;"));
});

test("empty input yields empty string", () => {
  assert.equal(renderMarkdownSafe(""), "");
});
