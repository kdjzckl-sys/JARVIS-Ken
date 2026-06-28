---
title: Cryptographic misuse
type: concept
created: 2026-06-27
last_updated: 2026-06-27
sources: [2026-06-27-chai-agentic-discovery-of-cryptographic-misuse-vulnerabiliti]
tags: [security, cryptography, vulnerability, jwt, x509, saml]
status: stub
---

# Cryptographic misuse

Using a correct cryptographic primitive incorrectly at the API or protocol level — wrong mode, bad nonce management, skipped verification, algorithm substitution, padding oracle exposure, etc. Distinct from breaking the cryptographic math (computationally infeasible); the attack surface is the library API and how the programmer uses it.

Chai (arXiv:2606.26933) is the founding source for this node: it shows that AI-based differential testing can catalog cryptographic misuse at the library level and propagate findings through dependency graphs to downstream applications — 100+ vulnerabilities found across X.509, JWT, and SAML.

## Why this matters to Kenneth's stack

Supabase Auth (JWT) and TLS (X.509) sit in the dependency graph of both [[alt-ego]] and [[propsignal-ai]]. Library-level misuse vulnerabilities in JWT or X.509 libraries propagate to every downstream application consuming that library. The Chai paradigm means future CVEs in these protocol classes may surface faster and in bulk — the audit frequency and tooling intensity on this surface is increasing.

## Connections

- [[jarvis]] — runs on JWT-dependent Supabase Auth; X.509 for all HTTPS surfaces (entity)
- [[auctus-systems-and-ops]] — client deliverables built on Supabase/JWT stacks are downstream consumers (entity)
- [[supabase-auth-model]] — the specific JWT access-token mechanism in scope
- [[supabase]] — platform whose auth layer is JWT-dependent
- [[2026-06-27-chai-agentic-discovery-of-cryptographic-misuse-vulnerabiliti]] — founding source

# TODO: source needed
Full Chai paper (arXiv:2606.26933) — abstract only ingested. Full paper would clarify which specific JWT/X.509 misuse classes were found and whether any apply to Supabase's library choices.
