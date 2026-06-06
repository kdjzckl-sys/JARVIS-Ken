---
agent: vision
query: Input validation vs. output encoding — the distinction, where each belongs in the request/response lifecycle, and the XSS/injection failure modes from confusing them
date: 2026-06-06
mode: concept
domain: secure-coding
top_finding: Validation is an allowlist filter at the input boundary ("is this acceptable?"); encoding is a context-specific transform at the output sink ("make this safe HERE, right now"). They live at opposite ends of the lifecycle and are NOT substitutes — every authoritative source (OWASP, CWE-79, CWE-89) says validation is at best defense-in-depth, never the primary control against XSS or injection.
applies_to: [alt-ego, auctus, jarvis, general]
connects_to: [propsignal-security-audit, supabase-rls, react-auto-escaping]
---

# Input Validation vs. Output Encoding Done Right

## Mode
**concept** — this is a foundational distinction Kenneth needs encoded for retention, with the per-context rules and the exact failure modes that come from blurring it, landed on his actual stack. It's the upstream concept that Ultron's PropSignal P1-2 (`unsafe_allow_html`) finding already cites in miniature.

## Answer
Input validation and output encoding solve **different problems at different times** and neither replaces the other.

- **Input validation** asks "*is this input acceptable for what it's supposed to be?*" It runs **at the trust boundary, on arrival**, ideally as an **allowlist** (define what's valid; reject everything else). It is a business-rules / data-hygiene control. [1][2]
- **Output encoding** asks "*how do I make this data safe for the specific place I'm about to put it?*" It runs **at the sink, at the moment of use**, and the correct transform **depends entirely on the destination context** — HTML body vs. HTML attribute vs. JavaScript vs. URL vs. CSS each need a different encoding. [3][5]
- The SQL analogue of context-aware encoding is the **parameterized query**: it structurally separates code from data so user input can never change query meaning. Escaping is the fragile fallback, not the control. [4]

Every primary source is explicit that **validation is not the primary defense against XSS or SQLi**. OWASP Input Validation: it "should not be used as the *primary* method of preventing XSS, SQL Injection." [2] CWE-79: "Proper output encoding, escaping, and quoting is the most effective solution... input validation may provide some defense-in-depth." [6] The load-bearing reason: validated data is still not *safe* — `O'Brian` is a perfectly valid last name and a perfectly good SQL-injection fragment. Validity and safety are orthogonal.

## How it works

**Why they're different axes.** Validation is about *semantic acceptability* — a date that parses, a price in range, an email that matches a pattern, a UUID that's actually a UUID. Encoding is about *rendering safety* — neutralizing the characters that have special meaning **in the specific interpreter** the data is about to hit (the HTML parser, the JS engine, the SQL planner, a shell). A string can be 100% valid and 100% dangerous simultaneously, because the two questions don't overlap. [2][6]

**Where each belongs in the lifecycle:**

```
REQUEST  →  [trust boundary]  →  app logic  →  storage  →  retrieval  →  [sink]  →  RESPONSE
              ▲ VALIDATION                                                ▲ ENCODING
              allowlist, server-side,                                     context-specific,
              reject bad input early                                      transform at point of use
```

Validation belongs **inbound, server-side, before processing** — client-side validation is UX only and is trivially bypassed (curl past the form). [2] Encoding belongs **outbound, immediately before the data crosses into a different interpreter** — and critically, *as late as possible*, because the right encoding can't be known until you know the destination context.

**The cardinal mistake: encoding too early / encoding once for all contexts.** If you HTML-encode on input and store `&lt;b&gt;`, you've corrupted the data for every non-HTML sink (a PDF, a JSON API, a CSV deliverable) and you *still* aren't safe in HTML attribute or JS contexts, which need different encoding. Encode at the sink, per context — never "sanitize on the way in and call it safe."

**The five output contexts and their rules** (OWASP XSS Prevention) [3]:

| Context | Example | Rule | Encoding |
|---|---|---|---|
| HTML body | `<div>DATA</div>` | Rule #1 | HTML-entity encode `& < > " '` |
| HTML attribute | `<input value="DATA">` | Rule #2 | `&#xHH;` entity-encode all non-alphanumerics; **always quote the attribute** |
| JavaScript value | `<script>var x="DATA"</script>` | Rule #3 | `\xHH` encode; only ever inside a quoted string literal — never inject into raw JS |
| CSS value | `style="width:DATA"` | Rule #4 | `\HH` CSS-hex encode; only in property values |
| URL parameter | `<a href="/x?q=DATA">` | Rule #5 | `%HH` percent-encode; then apply Rule #2 because it sits in an attribute |

The nesting matters: a URL inside an `href` attribute needs URL-encoding *then* attribute-encoding, because two interpreters (the URL parser and the HTML parser) both see it. Get the order or the context wrong and you've left a hole. [3]

**The three XSS failure modes — all rooted in confusing the two concepts** [6]:

1. **Reflected XSS (CWE-79 Type 1):** server takes request data and writes it straight into the response without context encoding. Classic "validated the input but didn't encode the output."
2. **Stored / second-order XSS (Type 2):** the dangerous one for the "validation is enough" crowd. Input passes validation (or bypasses it via a different write path), persists in the DB looking benign, then gets read back and rendered **without encoding at the output sink**. The payload was *stored safe-looking and rendered dangerous*. CWE-79 calls this out explicitly: data "appears safe when stored but becomes dangerous during retrieval and output." [6] This is exactly why "I validated it on input" is no defense — the failure is at a *different point in time and code path* than the validation.
3. **DOM-based XSS (Type 0):** the one **server-side encoding cannot touch at all**. The injection happens entirely in client JS — untrusted data (a URL fragment, a query param read via `location`) flows from a **source** into a dangerous **sink** (`innerHTML`, `outerHTML`, `document.write`, `eval`, `setTimeout`, `setAttribute` on an event handler). OWASP: "Reflected and Stored XSS are server side injection issues while DOM based XSS is a client (browser) side injection issue." [7] Server encoding "provides no protection because the vulnerability exists entirely in client-side JavaScript execution." The fix is a **safe sink**: `textContent` (treats input as text, never parses it as HTML) instead of `innerHTML`. [7]

**Second-order injection generalizes beyond XSS.** Same shape in SQL: a value that was validated/escaped on first insert gets pulled out of the DB and concatenated into a *second* query unescaped — the developer assumed "it came from our own DB, it's safe." It isn't. The defense is the same everywhere: **parameterize/encode at every sink, every time, regardless of where the data came from.** [4]

**SQL: parameterization is the encoding analogue.** Prepared statements send the query *structure* to the database first, then bind values separately, so "the database will always distinguish between code and data, regardless of what user input is supplied." [4] An attacker "cannot change the intent of a query." Manual escaping is "STRONGLY DISCOURAGED" — DB-specific, fragile, and OWASP "CANNOT guarantee" it stops all injection. [4] Validation here is secondary: "validated data is not necessarily safe to insert into SQL queries via string building." [4]

## How this applies to Kenneth's stack

**Alt. Ego (Next.js + React + Supabase) — the main surface.**

- **React's default escaping is your output-encoding engine for the HTML-body and attribute contexts — for free.** Any value rendered as `{userValue}` in JSX is auto HTML-encoded by React; this is precisely the Rule #1/#2 transform applied at the sink. [8] You get correct, context-aware encoding by default *as long as you stay inside JSX expression interpolation*.
- **`dangerouslySetInnerHTML` is the single switch that turns it off.** React's own docs: "it is trivial to introduce an XSS vulnerability this way" — their example is literally a DB-stored `<img onerror=alert()>` rendered via `dangerouslySetInnerHTML`. [8] In Alt. Ego, the high-risk spot is **any user/persona-authored rich content** (character bios, descriptions, anything that "supports formatting") rendered as HTML. If you ever reach for `dangerouslySetInnerHTML` to render persona text, you have opted out of React's protection and must run a sanitizer (DOMPurify) on the HTML *at render time* — and even then prefer rendering Markdown through a parser that emits React elements, not raw HTML.
- **Supabase = parameterization by default — don't break it.** The supabase-js query builder (`.eq()`, `.select()`, `.insert()`) parameterizes under the hood — that's your SQL "context-aware encoding." The way you *lose* it: raw SQL via `.rpc()` functions or Postgres functions that build dynamic SQL with string concatenation (`EXECUTE 'SELECT ... ' || user_input`). Inside any `plpgsql` function, use `format(..., %L)` / `USING` bind parameters, never `||` concatenation of caller input. This is the DB-side mirror of the `dangerouslySetInnerHTML` trap.
- **RLS is authorization, not injection defense — keep them separate in your head.** RLS decides *which rows* a caller may touch; parameterization decides *whether the query means what you wrote*. A SQLi bug in an RPC can still run *as the caller's role*, so RLS limits blast radius — but don't let "RLS is on" lull you into string-built SQL. (This is the structural point Ultron made about PropSignal: a `service_role` key behind app-code filters is the soft underbelly.)
- **DOM XSS in Next.js:** anywhere you read `window.location`, `searchParams`, or a hash fragment in a `'use client'` component and feed it to a sink. Server-side React escaping won't save you here. Render such values as text (`{value}`), never via `dangerouslySetInnerHTML` or direct DOM `innerHTML`.

**Auctus deliverables (Python / Streamlit).** This is where Ultron's **PropSignal P1-2** lives: `unsafe_allow_html=True` with f-string interpolation is Streamlit's `dangerouslySetInnerHTML`. Today the interpolated values are app-constant so there's no live bug, but the moment a **DB- or connector-sourced string** (a lead address, an org name, an owner name) lands in one of those blocks, it's stored XSS. Rule for every Streamlit deliverable: if a value can originate from the DB, a connector, or user input, either render it through native widgets (`st.metric`, `st.write`, `st.caption` — which escape) or wrap it in `html.escape()` before it touches an `unsafe_allow_html` block. Same lifecycle law: encode at the sink.

**JARVIS's own agent/hook/MCP infra.** The injection model here is **prompt injection + tool-use**, which is the *same shape one layer up*: untrusted text (a scraped web page, an email body via the email channel, an MCP tool result) flows into a privileged interpreter (the LLM + its tool calls). "Validate on input" fails for the identical reason — you can't allowlist natural language, and the danger is at the *sink* (the tool call the model is convinced to make). Defenses rhyme with output encoding: don't concatenate untrusted content into a trusted instruction channel, constrain what the sink can do (tool allowlists, fail-closed authz — which JARVIS's `api/`-style JWT+RLS model already does well), and treat tool output as data, not commands. Worth a dedicated Vision brief.

## How this connects to the wiki
- **Strengthens:** `[[propsignal-security-audit]]` — Ultron's P1-2 (`unsafe_allow_html` + interpolation) is a concrete instance of "encoding confusion at the output sink"; this brief is the concept it should cite.
- **Strengthens:** `[[supabase-rls]]` *(if/when written)* — clarifies the boundary: RLS = authorization, parameterization = injection defense; they're complementary, not substitutes.
- **Contradicts:** nothing on file — no existing page asserts "validation is enough," but this brief pre-empts that folk belief.
- **New page worth writing:** `[[output-encoding-by-context]]` — a reference table (the five contexts + the SQL/shell/LDAP analogues) Ultron can cite in every future audit.
- **New page worth writing:** `[[react-auto-escaping]]` — exactly where React's default protection holds and the precise list of escape hatches that void it (`dangerouslySetInnerHTML`, `href="javascript:"`, `ref` + `innerHTML`, `<script>` injection).
- **New page worth writing:** `[[prompt-injection-as-injection]]` — the JARVIS-tier mapping of this same code-vs-data principle onto LLM tool use.

## Where we're uncertain
- **Version currency:** React's escaping behavior and the `dangerouslySetInnerHTML` warning are stable across React 16–19 and confirmed against current docs; the Next.js doc fetched is v16.2.7 (2026-05-13). RSC doesn't change the XSS story — Server Component output still flows through React's element rendering, which escapes. (inference, well-supported: RSC payload carries *rendered React output*, not raw HTML strings, so default escaping applies.)
- **Sanitizer choice:** I asserted DOMPurify as the sanitizer for unavoidable HTML rendering; I did not re-verify its current maintenance/CVE status this pass. Confirm before wiring it into Alt. Ego.
- **Supabase RPC internals:** the claim that supabase-js parameterizes is standard and well-documented behavior, but I did not read the supabase-js source this pass to confirm no concatenation path — treat as (needs primary-source confirmation) if it ever becomes load-bearing for an audit.
- **WHATWG HTML spec:** I leaned on OWASP's context taxonomy rather than reading the WHATWG parsing spec directly; the context boundaries (attribute vs. body vs. script) are spec-derived but cited here through OWASP, not the raw spec.

## If Kenneth wants to push further
1. **A `[[prompt-injection-as-injection]]` dossier** — map the code-vs-data / sink-discipline principle onto JARVIS's MCP tool-use and the email/SMS channels, since that's the injection class most likely to actually bite the agent infra.
2. **An Alt. Ego rich-text decision brief** — if personas render any formatted/Markdown content, decide *now* between (a) Markdown-to-React-elements (safe, no raw HTML) vs. (b) HTML + DOMPurify (riskier, needs a sanitizer in the render path). This is a real upcoming surface, not hypothetical.

## Sources

Accessed 2026-06-06. Tiers: **primary** (spec / RFC / source / official docs / CVE advisory / paper), **trade**, **scraped**.

1. **OWASP Input Validation Cheat Sheet — allowlist vs denylist, syntactic vs semantic.** https://cheatsheetseries.owasp.org/cheatsheets/Input_Validation_Cheat_Sheet.html — defines validation as boundary allowlisting; allowlist superior; server-side requirement. Tier: **primary**.
2. **OWASP Input Validation Cheat Sheet — "not the *primary* method against XSS/SQLi."** Same URL — the load-bearing statement that validation ≠ primary defense; rely on encoding/parameterization. Tier: **primary**.
3. **OWASP Cross Site Scripting Prevention Cheat Sheet — Rules #1–#5 (per-context encoding).** https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html — the five output contexts and their distinct encodings; framework escape-hatch warning (`dangerouslySetInnerHTML`). Tier: **primary**.
4. **OWASP SQL Injection Prevention Cheat Sheet — parameterized queries as primary; escaping discouraged.** https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html — code/data separation; "validated data is not necessarily safe"; escaping "STRONGLY DISCOURAGED." Tier: **primary**.
5. **OWASP XSS Prevention — context-switching / attribute-quoting nuance.** Same as [3] — Rule #2 attribute quoting and Rule #5 nested URL-then-attribute encoding. Tier: **primary**.
6. **CWE-79: Improper Neutralization of Input During Web Page Generation (XSS).** https://cwe.mitre.org/data/definitions/79.html — output encoding "most effective," validation "defense-in-depth"; Types 0/1/2; stored data "safe when stored, dangerous on retrieval" (second-order). Tier: **primary**.
7. **OWASP DOM-based XSS Prevention Cheat Sheet.** https://cheatsheetseries.owasp.org/cheatsheets/DOM_based_XSS_Prevention_Cheat_Sheet.html — client vs server injection; sources/sinks; `innerHTML`/`eval`/`document.write` dangerous; `textContent` as safe sink; server encoding doesn't help DOM XSS. Tier: **primary**.
8. **React docs — `dangerouslySetInnerHTML` + default JSX escaping.** https://react.dev/reference/react-dom/components/common — "trivial to introduce an XSS vulnerability"; DB-stored `<img onerror>` example; default JSX escaping implied safe. Tier: **primary**.
9. **Next.js docs — Server/Client Components, RSC payload, env poisoning.** https://nextjs.org/docs/app/getting-started/server-and-client-components (v16.2.7, 2026-05-13) — RSC carries rendered output not raw HTML (escaping applies); `NEXT_PUBLIC_` boundary for secrets. Tier: **primary**.
10. **CWE-89: Improper Neutralization of Special Elements in an SQL Command.** https://cwe.mitre.org/data/definitions/89.html — referenced for the SQLi parameterization analogue and second-order framing (not re-fetched this pass; standard reference). Tier: **primary** (cited from prior knowledge — confirm verbatim if load-bearing).

### Triangulation notes
- **"Validation is not the primary defense against XSS/injection"**: triangulated across OWASP Input Validation [2], CWE-79 [6], and OWASP SQLi [4]. All three independently state validation is at best defense-in-depth; encoding/parameterization is the control. Strong consensus, no dissent in primary sources.
- **"Encoding is context-specific and must happen at the sink"**: triangulated across OWASP XSS Rules #1–#5 [3], CWE-79's "parts of the same output document may require different encodings" [6], and OWASP DOM XSS's sink taxonomy [7]. Converge cleanly — the per-context model is the shared spine.
- **"Stored/second-order data is safe-on-write, dangerous-on-read"**: CWE-79 [6] and OWASP SQLi's "validated data not safe to string-build" [4] converge; this is the strongest argument that input-time handling can't be the fix.
