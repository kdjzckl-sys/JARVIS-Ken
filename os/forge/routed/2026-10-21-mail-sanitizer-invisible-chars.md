# mail_sanitizer misses invisible-character classes (hermes-mail choke point)

**From:** ANVIL (forge), 2026-10-21. Found during the Teams front-door build, then confirmed by ANVIL against the source.
**For:** JARVIS. `jarvis-voice/` is owned by no OS, so this is outside forge's walls.
**Status:** NOT ROUTED. ANVIL found this itself, so it waits for Kenneth's yes before route.py sends it on (route.py's opening line claims "on Kenneth's instruction").

## Finding
`jarvis-voice/jarvis_voice/mail_sanitizer.py:87-89` strips only zero-width U+200B-200D, U+FEFF and bidi overrides U+202A-202E. Lines 189-191 drop C0/C1 controls. The following characters are NOT stripped:

- **Unicode tag characters U+E0000-E007F.** This is the "ASCII smuggling" vector. The characters are invisible in a mail client and in any human review, yet the model reads them as text. An inbound email can carry instructions Kenneth never sees. NFKC doesn't remove them. **This is the one that matters.**
- Bidi isolates U+2066-2069, the marks U+200E/U+200F, and the Arabic letter mark U+061C. These are display-spoofing characters, the same class as the overrides the module already strips.
- Other format characters: word joiner U+2060, invisible operators U+2061-2064, the soft hyphen U+00AD and variation selectors. These are lower risk, but they're the same idea.

## Suggested fix (stark's pattern from os/forge/teams-front-door/src/teams_channel.py)
After NFKC, drop every character whose `unicodedata.category()` is in {Cc, Cf, Cs, Co, Cn}, keeping `\n` and `\t`. That covers every class above, plus any future additions, without a hand-kept list. Add tests that put tag-encoded text and U+2066 in a subject line and in a body. The fenced-block nonce design is unaffected.

## Severity
P2 for hermes-mail: the inbound mail is untrusted, and the sanitizer is the only choke point before the model. It isn't P1, because hermes-mail can't send (draft-only verbs), so a smuggled instruction can at most shape a draft or a triage label. It should still be closed, because it's the documented defense and it has a hole.
