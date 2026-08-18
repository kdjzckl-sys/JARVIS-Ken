# Lessons

<!-- reflect-artifact: 2026-08-17-nextjs-app-router-authorization-boundaries.md|40382|20260818015836 -->
## Lessons (newest first)
- [les-00001] helpful=0 harmful=0 seen=2026-08-18 [2026-08-18] The router-source claim: an HTTP status code alone is never valid evidence of an authorization gate - only absence of the sensitive data from the response body counts, because `redirect()`/`notFound()` behave differently on flight requests than on HTML requests (redirect is a client-side instruction, not an HTTP redirect, on RSC fetches) - demonstrated by the `/portal` re-verification where all five routes showed plain=307 but `RSC:1`=200, which would have read as "gated" if judged by status code alone.
