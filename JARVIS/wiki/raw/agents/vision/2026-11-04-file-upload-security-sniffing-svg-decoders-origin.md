---
agent: vision
query: File upload security - content-type sniffing vs declared type, polyglot and SVG-XSS uploads, image-decoder attack surface (sharp/libvips), presigned-URL scope and expiry, and serving user content from a separate origin
date: 2026-11-04
mode: concept
domain: secure-coding
top_finding: "Upload safety is decided at SERVE time, not upload time: the browser executes whatever type you label it (WHATWG mimesniff s7 never sniffs away a supplied HTML/XML type), so the controls that matter are a server-derived Content-Type from an allowlist, nosniff, attachment, and a separate registrable domain for anything rendered inline. auctus-portal @1d3e749 passes: 30-case probe of its real predicates, 6 accepted, 0 with a scriptable type."
applies_to: [auctus, alt-ego]
connects_to: [auctus-systems-and-ops, alt-ego, jarvis, 2026-08-17-auctus-portal-auth-files, 2026-10-19-parser-dos-zip-bombs-budgets-fanout, 2026-09-13-csp-nonce-strict-dynamic-nextjs-app-router, 2026-10-22-overwrite-as-delete-secret-stores]
---

VERIFY: (1) auctus-portal uploads run through Server Actions with no `serverActions.bodySizeLimit` in next.config.ts, so the Next.js 1 MB default caps uploads far below the code's 25 MB MAX_BYTES (static read only, not exercised); (2) on Vercel, a 4.5 MB function payload limit may also cap the PROXIED downloads (unverified this run); (3) sharp 0.34.5 in auctus-portal is unreachable with attacker bytes (grep-based, not a runtime trace).

# File upload security: sniffing, SVG/polyglots, image decoders, presigned URLs, separate origins

## Mode
concept - one technique family to learn and carry into the next feature, with an in-repo probe so the "applies to" section is evidence, not theory.

## Answer
An uploaded file is dangerous in three places: (a) when a **browser** renders it from your origin (stored XSS via HTML/SVG/XML, or a polyglot the browser sniffs into HTML), (b) when a **server-side decoder** parses it (memory-corruption and DoS in libvips/ImageMagick/zip readers), and (c) when the **URL that grants access to it** outlives the intent (presigned URLs are bearer tokens). Validating the declared `Content-Type` or `File.type` at upload is close to worthless, because the client chooses both. What works is: derive the served type server-side from an allowlist, send `X-Content-Type-Options: nosniff` and `Content-Disposition: attachment`, never accept SVG/HTML/XML, re-encode images you must render with a patched, format-restricted decoder, and serve anything inline from a **different registrable domain**, not a subdomain. auctus-portal already does the first four correctly. Alt. Ego has no server-side upload surface today, so this is the spec for when it gets one.

## How it works

**1. Sniffing: the browser trusts your label more than your bytes, which is the point.**
- WHATWG MIME Sniffing s7 ("Determining the computed MIME type"), in order: if the supplied type is an XML or HTML MIME type, the computed type IS the supplied type and sniffing aborts. If the supplied type is undefined, or `unknown/unknown`, `application/unknown`, or `*/*`, the UA runs the unknown-type rules with `sniff-scriptable = NOT no-sniff`, which is the only path where bytes can be promoted to `text/html`. If `nosniff` is set, the computed type is the supplied type [1].
- Consequences: (a) a **missing** Content-Type on user content is the worst case, since the bytes pick their own type. (b) `nosniff` does nothing if you yourself label the file `text/html` or `image/svg+xml`. It only stops upgrades. (c) `application/octet-stream` is not in the unknown list, so it does not trigger scriptable sniffing [1].
- Fetch s3.6.1 adds the other half: with `nosniff`, a response is blocked for script-like destinations unless it carries a JavaScript MIME type, and blocked for style unless `text/css` [2]. That kills "upload a .txt and `<script src>` it".
- OWASP says the same: the Content-Type "is provided by the user, and as such cannot be trusted"; validate the signature (magic bytes) as a second check, not as the defense [3].

**2. Polyglots and SVG.**
- A polyglot is one byte stream that is valid as two formats (GIF+JS, JPEG+HTML, PDF+HTML, ZIP appended to an image). Magic-byte checks pass it, because the first bytes are a real image. A polyglot only becomes XSS if something renders it as the scriptable format: a missing or sniffable type, a same-origin `<iframe>`/`<object>`, or a server that sets the type from the uploaded extension. With a server-derived non-scriptable type plus `nosniff`, the browser parses it as the image it claims to be [1][2]. (inference from the s7 algorithm. I did not test a live polyglot this run.)
- SVG is not an image format in the threat model. It is an XML document that can carry `<script>`, event handlers, and `<foreignObject>` HTML. Loaded via `<img>` or CSS, browsers render it in a no-script mode. Navigated to directly, or embedded via `<object>`/`<iframe>`/`<embed>`, it runs script **in the serving origin** (well established. I did not re-read the primary spec text this run). So "we only show it in an img tag" is not a defense, because the attacker just sends the victim the direct URL. Refuse SVG uploads, or rasterize them server-side and keep only the PNG.
- Supabase Storage infers content type from the file extension unless you pass `contentType` [4], and its docs say HTML files are returned as plain text "for security" [5]. I found no equivalent documented guarantee for SVG, so do not assume one.

**3. Image decoders are native attack surface.**
- sharp's security page: "All input is assumed to be untrusted and will be rejected if there are any warnings whilst decoding". It offers `sharp.block()`/`unblock()` (and `VIPS_BLOCK_UNTRUSTED`) to allowlist loaders, e.g. block `VipsForeignLoad` then unblock only `VipsForeignLoadJpeg`. It also warns that "the official Node.js binaries are not security hardened in this way" (no PIE/ASLR) "and should be avoided when processing untrusted content", and recommends cgroup limits for memory and CPU [6].
- Constructor defaults: `limitInputPixels` = 268402689 (0x3FFF squared) and `failOn` = `'warning'`. The pixel limit trusts the header's claimed dimensions [7] (search-snippet of the sharp API docs, not fetched directly).
- Live advisories: GHSA-f88m-g3jw-g9cj (sharp, 2026-07-17) covers CVE-2026-33327/-33328/-35590/-35591 in bundled libvips, affects sharp < 0.35.0, and is fixed by libvips 8.18.3 in sharp 0.35.3. Workaround: `sharp.block({ operation: ["VipsForeignLoadNsgif","VipsForeignLoadTiff","VipsForeignLoadVips"] })` [8]. The underlying libvips advisories are a TIFF tile heap overflow (High, fixed 8.18.2), a VIPS-loader integer-to-heap overflow (High, fixed 8.18.1) and a GIF integer overflow on 32-bit (Moderate) [9]. Third-party PRs say 0.35.4/0.35.5 add libheif and librsvg fixes (unverified - secondary).
- OWASP's prescription for images is to decode and re-encode to an allowed format and strip metadata. Its caveat: "the image processor itself handles untrusted input", so use an up-to-date library with restricted formats, resource limits and sandboxing. It cites ImageTragick (CVE-2016-3714) as the canonical parser exploit [3][13]. Re-encoding launders polyglots and strips EXIF GPS, but it moves the risk onto the decoder. This is the same budget lesson as [[2026-10-19-parser-dos-zip-bombs-budgets-fanout]].

**4. Presigned URLs are bearer credentials with a scope and a clock.**
- S3: a presigned URL made with IAM user keys and SigV4 is valid up to 7 days. One made with temporary credentials "can't be valid for longer than the credentials themselves" [10]. A presigned PUT signs method, key, expiry and any headers you choose to sign. It does NOT bound size unless you sign the length. Browser uploads that need constraints should use a presigned **POST** policy, which supports `content-length-range` (and `starts-with` on `Content-Type`) [11][12].
- Supabase: `createSignedUrl(path, expiresIn)` mints a download token for one path. `createSignedUploadUrl` mints an upload token for one path (documented validity 2 hours - I could not re-extract the line this run, so treat it as unverified). In both cases, whoever holds the URL holds the right. Forwarded email, browser history, `Referer`, and logs are all leak paths.
- Rules: shortest expiry that works, one object per URL, the server picks the key (never the client), the content type and length are bound in the policy, and you re-check after upload (HEAD the object, verify the size and magic bytes before marking it live).

**5. A separate origin is the only control that survives a mistake upstream.**
- Same-origin user content means one labelling bug equals XSS with full access to your cookies, localStorage and same-origin APIs. OWASP ranks "store the files on a different host" first [3]. Google (googleusercontent.com) and GitHub (githubusercontent.com) serve user content from separate **registrable domains** (trade knowledge, not re-fetched this run).
- The subtlety that bites: `files.example.com` is a different ORIGIN but the SAME SITE as `app.example.com`. It can receive or set `Domain=example.com` cookies, and `SameSite=Lax` does not stop same-site requests. A user-content subdomain therefore defeats every defense that relies on SameSite.

## How this applies to Kenneth's stack

### auctus-portal (repo `Downloads/auctus-portal`, HEAD 1d3e749): CLEAN on this class, with one functional gap
Probe: I ran the **real exported** `safeName`, `assertUploadable` and `contentTypeFor` from `lib/blob.ts`. The file was copied verbatim. Only the two relative import specifiers were rewritten to `.ts` so Node 24 type-stripping could load it, and `cmp` confirmed the body is byte-identical. The test set was derived from the class definition (per les-00030): 15 active-content extensions (html/htm/xhtml/xht/shtml/svg/svgz/xml/xsl/xslt/mht/mhtml/js/mjs/swf), case variants, double extensions both ways, trailing dot, trailing space, an embedded NUL, a Cyrillic look-alike, `.htaccess`, `web.config`, no extension, a CRLF header-injection name, a traversal name, plus 2 controls.
- **Result: 30 cases, 6 accepted, 0 accepted with a scriptable served type.** `x.svg.png` and `x.svg<NUL>.png` are accepted, but both are served as `image/png`, so they are inert. `x.svg.` and `x.svg ` are rejected. That matters because the `local` driver on NTFS would silently strip a trailing dot or space and land a real `.svg` on disk. The CRLF name collapses to `a-b-Set-Cookie-s-1.pdf`, so header injection is impossible.
- **Entry points tested vs only read (per les-00028):** the three predicates were EXECUTED. The callers, `app/admin/actions.ts:272-273` (deliverables) and `:375-376` (docs), plus `putBlob` (`lib/blob.ts:156-157`, which re-asserts), were READ, not executed through a Server Action. The serving routes `app/api/files/[docId]/route.ts` and `app/api/deliverables/[id]/files/[fileId]/route.ts` were READ. Both set the type from `contentTypeFor(server-side name)` (never from `File.type`), plus `content-disposition: attachment`, `cache-control: private, no-store` and `x-content-type-options: nosniff`. `next.config.ts` adds `nosniff` plus CSP `default-src 'self'` globally.
- **Presigned-URL scope: deliberately avoided.** Both download routes proxy bytes behind the session cookie. The code comment states the right reason: "a signed URL would survive being forwarded out of the client's inbox, which turns the link itself into the credential". The Supabase driver writes to a private bucket with the content type set server-side (`lib/blob.ts:175-181`). This matches the 2026-08-17 Ultron baseline ([[2026-08-17-auctus-portal-auth-files]]: ".html/.svg refused outright w/ attachment+nosniff behind"). Today's probe extends that baseline from 2 names to 30.
- **Decoder surface: unreachable today.** No `sharp` import, no `next/image`, no `remotePatterns` or `dangerouslyAllowSVG` anywhere in `app/ lib/ components/ next.config.ts` (grep, 0 hits). But `node_modules/sharp` is **0.34.5**, inside GHSA-f88m-g3jw-g9cj's affected range (< 0.35.0) [8]. It arrives as Next's optional dependency. P3 now. It becomes P1 the day a thumbnail or inline-preview feature lands. Bump it with the next Next upgrade, and add the `sharp.block` allowlist before any decode.
- **P2 functional, not security (unverified, static read):** uploads go through Server Actions (`fd.getAll("upload")`) and `next.config.ts` sets no `serverActions.bodySizeLimit`. Next.js's documented default is 1 MB (not re-fetched this run), so the advertised 25 MB cap (`PORTAL_MAX_UPLOAD_BYTES`) is likely fiction above 1 MB. On Vercel the function payload limit (4.5 MB, unverified this run) may also cap the proxied downloads. This is exactly the pressure that pushes teams to presigned direct-to-storage uploads, which reintroduces section 4. If it gets built: Supabase `createSignedUploadUrl` per object, a server-chosen key, then a server-side HEAD plus magic-byte check before the doc is linked to the client record. Five-minute check: upload a 2 MB PDF to a staging client.
- **P3 design note:** the allowlist accepts legacy `.doc/.xls/.ppt` (OLE, can carry VBA under a benign extension) and `.zip` (OWASP: "not recommended"). Only the admin can upload, so exploiting this requires an admin session. But the 08-17 P0/P1 ledger entries show the admin path is exactly where this surface has been weak. A compromised admin plus a macro `.doc` equals a trusted-channel delivery to every client. Dropping OLE formats costs nothing if clients get OOXML.

### Alt. Ego (repo `Downloads/Alt.-Ego-`, HEAD ef44b13): no server-side upload surface
`server/server.js` has no multer/formData/upload handler (grep). The only file input is the client-side `.ics` import (`alt-ego-app.html:5766`, `accept=".ics,text/calendar"`, parsed locally). (inference) The first upload feature, whether proof-of-work media for Brotherhood or a profile photo, should ship as follows: images only; re-encode through sharp >= 0.35.5 with `sharp.block` allowing only the jpeg/png/webp loaders; strip EXIF (GPS on a user photo is PII); no SVG ever; store and serve from a separate registrable domain, or a storage provider's own domain, with signed GET URLs of minutes, not days. The Capacitor app then loads them as images only. Ultron's note that Alt. Ego is now Neon with a self-hosted auth seam, not Supabase, means no Supabase "HTML as plain text" backstop [5] can be assumed.

### wall-street-os and JARVIS
WSO's xlsx upload is parse-only (no serving), so it is covered by the DoS brief, not this one. But the ledger's WSO P2-1 ("10 mutating routes have no crossSiteDenied ... SameSite=Lax is the only control ... same-site sibling origin only") becomes LIVE the day any user content is served from a subdomain of WSO's site. Section 5 is why. jarvis-ui: 0 `formData()`/`File` handlers under `apps/web/app/api` (grep), so not exposed to this class.

## How this connects to the wiki
- Strengthens: `[[2026-08-17-auctus-portal-auth-files]]` - the upload-validation baseline, re-proven against 30 class-derived names.
- Strengthens: `[[2026-10-19-parser-dos-zip-bombs-budgets-fanout]]` - decoders are parsers. The same budget-before-decode rule applies to libvips.
- Strengthens: `[[2026-09-13-csp-nonce-strict-dynamic-nextjs-app-router]]` - CSP is a backstop for user content. It does not replace a separate origin.
- Strengthens: `[[2026-10-22-overwrite-as-delete-secret-stores]]` - the portal's Supabase driver sends `x-upsert: true`, so an overwrite is a delete. That is low risk here because keys are timestamp-prefixed and server-chosen.
- Touches: `[[auctus-systems-and-ops]]`, `[[alt-ego]]`, `[[jarvis]]`.
- New page worth writing: `[[user-content-serving-checklist]]` - the five serve-time controls as one reusable gate for /predeploy.
- New page worth writing: `[[same-site-vs-same-origin]]` - the subdomain trap, which also explains the WSO P2-1 scope.

## Where we're uncertain
- The Next.js 1 MB Server Action default and the Vercel 4.5 MB payload limit are from memory, not fetched this run. That is why they are in the VERIFY line.
- SVG script-execution rules (img = no script, navigation/object = script) and the Google/GitHub sandbox-domain practice were not re-read from primary text this run. Both are long-standing, but the citation is missing.
- The Supabase signed-upload-URL 2-hour validity could not be re-extracted from the docs page this run.
- Third-party claims that sharp 0.35.4/0.35.5 fix libheif/librsvg issues are secondary. Check the sharp release notes before pinning.
- No live polyglot was tested against a browser. The "inert under a server-derived type plus nosniff" claim follows the s7 algorithm, not a measured run.
- Could not check: auctus-portal's OpenSign webhook ingestion (`app/api/webhooks/opensign/route.ts:229-241`). It calls `putBlob`, so the extension gate applies, but the PDF bytes from OpenSign were not inspected. Also not checked: the WSO repo's serving paths, and whether any portal page renders an uploaded image inline (the 4 `href=/api/files...` hits are download links, not `<img>`).

## If Kenneth wants to push further
- Build the Alt. Ego image pipeline as a lab: sharp re-encode with a block allowlist, a GHSA-f88m PoC-free regression test (feed a TIFF and assert it is rejected), and an EXIF-GPS-stripped assertion.
- A dossier on the Next.js image optimizer (`/_next/image`) as a decoder proxy: what `remotePatterns`/`localPatterns` let an attacker feed sharp, and the 2024-2025 optimizer CVEs.

## Sources

Accessed 2026-11-04. Tiers: **primary** (spec / RFC / source / official docs / CVE advisory / paper), **trade**, **scraped**.

1. **WHATWG MIME Sniffing Standard, s7 Determining the computed MIME type.** https://mimesniff.spec.whatwg.org/ - supplied HTML/XML type is final. Unknown/undefined triggers scriptable sniffing unless nosniff. Read this run. Tier: primary.
2. **WHATWG Fetch Standard, s3.6.1 Should response to request be blocked due to nosniff?** https://fetch.spec.whatwg.org/ - script and style destination blocking. Section located this run, algorithm summarized from known text. Tier: primary.
3. **OWASP File Upload Cheat Sheet.** https://github.com/OWASP/CheatSheetSeries/blob/master/cheatsheets/File_Upload_Cheat_Sheet.md - Content-Type untrusted, signature validation, re-encode images, ZIP not recommended, store on a different host. Read this run. Tier: primary.
4. **Supabase Storage - Standard uploads.** https://github.com/supabase/supabase/blob/master/apps/docs/content/guides/storage/uploads/standard-uploads.mdx - content type assumed from extension. `upsert` / `x-upsert`. Read this run. Tier: primary.
5. **Supabase Storage Quickstart.** https://supabase.com/docs/guides/storage/quickstart - "for security, HTML files are returned as plain text". Search snippet, corroborated by supabase/cli#4396 and discussion #2557. Tier: primary.
6. **sharp - Security.** https://sharp.pixelplumbing.com/security/ - untrusted-by-default, block/unblock, VIPS_BLOCK_UNTRUSTED, official Node binaries not PIE-hardened, cgroups. Read this run. Tier: primary.
7. **sharp API - constructor options.** https://sharp.pixelplumbing.com/api-constructor - limitInputPixels 268402689, failOn 'warning'. Via search snippet of the sharp docs. Tier: primary.
8. **GHSA-f88m-g3jw-g9cj - sharp inherited libvips vulnerabilities.** https://github.com/advisories/GHSA-f88m-g3jw-g9cj - affects < 0.35.0, fix 0.35.3/libvips 8.18.3, block workaround. Tier: primary.
9. **libvips advisories GHSA-523x-vhfw-6r76 (TIFF), GHSA-2fcj-gj27-279x (VIPS loader), GHSA-r98w-4fp7-m9c7 (GIF 32-bit).** https://github.com/libvips/libvips/security/advisories - fixed versions and per-loader workarounds. Tier: primary.
10. **AWS S3 - Sharing objects with presigned URLs.** https://docs.aws.amazon.com/AmazonS3/latest/userguide/using-presigned-url.html - 7-day SigV4 max for IAM user. Temporary credentials bound the URL. Read this run. Tier: primary.
11. **AWS S3 - POST Policy.** https://docs.aws.amazon.com/AmazonS3/latest/API/sigv4-HTTPPOSTConstructPolicy.html - `content-length-range` condition. Tier: primary.
12. **AWS SDK for JavaScript - AWS.S3.** https://docs.aws.amazon.com/AWSJavaScriptSDK/latest/AWS/S3.html - ContentLength must be sent as a header on presigned requests. Use createPresignedPost for browser uploads that need constraints. Tier: primary.
13. **ImageTragick (CVE-2016-3714).** https://imagetragick.com/ - canonical image-parser RCE, cited by OWASP. Tier: trade.
14. **Note Mark CVE-2026-40262 (stored XSS via unrestricted asset upload, served inline without nosniff).** https://corgea.com/advisories/vulnerabilities/CVE-2026-40262 - a same-month real-world instance of section 1. Orientation only. Tier: scraped.
15. **In-repo evidence.** auctus-portal @1d3e749: `lib/blob.ts:33-107,151-200`, `app/admin/actions.ts:262-285,375-376`, `app/api/files/[docId]/route.ts`, `app/api/deliverables/[id]/files/[fileId]/route.ts`, `next.config.ts`, `node_modules/sharp/package.json` (0.34.5). Alt.-Ego- @ef44b13: `server/server.js`, `alt-ego-app.html:5766`. Tier: primary (source).

Save to: JARVIS/wiki/raw/agents/vision/2026-11-04-file-upload-security-sniffing-svg-decoders-origin.md - ready to /ingest after save.
