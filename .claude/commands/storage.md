---
description: Stark wires Supabase Storage — bucket + access policies + upload component + signed URLs — with MIME/size validation and per-user isolation. Ultron gates the policies.
---

# /storage [what]

File uploads are a classic foothold — path traversal, MIME spoofing, public buckets leaking private files. Point this at a storage need (avatars, documents, media) and Stark wires the full path: a bucket with the right access policy, an upload component with MIME + size validation, and signed URLs for private reads. Per-user isolation is enforced by the bucket policy, not by hoping.

## Read

- Existing Supabase Storage usage in the repo (buckets, the client upload pattern).
- The bucket policy model — public vs private, and how paths encode ownership (`{user_id}/...`).

## Steps

1. Dispatch `stark` (`[build]`) with what's stored, who can read/write it, and public-vs-private.
2. Stark builds: the bucket + its access policy (private by default; reads via signed URLs with sensible expiry), an upload component validating MIME type and size **before** upload, paths namespaced by `user_id` so users can't read each other's files, and the DB row linking the object if needed (with its RLS).
3. Stark runs it — uploads a valid file and a rejected one (wrong type / too big), confirms a private object isn't reachable without a signed URL.
4. Stark routes the bucket policy + access model to Ultron `/audit`.

## Rules

- Private by default. A public bucket is a deliberate, audited choice — never the lazy default.
- Validate MIME + size client- and server-side; never trust the filename or the declared type.
- Per-user path isolation enforced by policy; signed URLs expire.
- Required Ultron gate on the access policy — storage leaks are silent until they're not.
- No fabrication — show accept + reject + the private-access check.
