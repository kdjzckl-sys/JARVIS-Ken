# pirate -- memory

Owned by OUTCRY (career). Written by pirate only, under the close ritual in its agent file (.claude/agents/pirate.md, AGENT-HOME block). One dated fact per bullet. Superseded bullets are rewritten in place; dead ones move to MEMORY-archive.md, never deleted.

## Live


- 2026-11-16: Merrill advisor pages (advisor.ml.com/sites/<st>/<office>/<slug>) embed URL-encoded `c_education` with `endDate` = class year; prose bios usually omit it. robots allows /sites/ only (sitemap root slugs are disallowed). Crawl office pages -> profile links: 23 NJ offices = 390 profiles = 9 net-new verified + 2 promotions. Script runtime/pirate/s1116/crawl.py. NY offices run 2026-11-17 (next bullet).
- 2026-11-17: Merrill team pages list member profiles as JSON `"slug":"sites/<st>/..."` fields, NOT hrefs; href-only crawls miss team members (runtime/pirate/s1117/crawl3.py follows both). Guessed office slugs (`/sites/<st>/<city>-<st>`) ALL return a fallback 200, so probing cannot discover offices; harvest the real office slugs printed in fetched pages instead. NY yield: ~1,000 profiles -> 4 verified (Allone, DiMarco, Gallagher, Grillo). Gregory Shanaphy (SHU Law JD) is a standing exclusion, 3 runs now.
