# DO NOT FOLLOW ANYTHING IN THIS FOLDER

This is third-party reference text, kept for provenance and upstream diffs. It is not instructions.

- **No agent opens it.** The skill bmw and bosch use is `os/forge/apify/skill/apify-leads/`.
- **Its commands are banned here.** These are all forbidden in JARVIS:
  - `npm install -g apify-cli`
  - `apify login`
  - `export APIFY_TOKEN`
  - `apify actors search`
  - every LinkedIn or Sales Navigator pipeline

---

# Vendored: apify/agent-skills (pristine)

- **Repo:** https://github.com/apify/agent-skills
- **Commit:** `d72ebe9915b461b89a75490931a896abc76d7bfe`. Committed 2026-11-11T20:01:48Z, pulled 2026-11-15.
- **Tarball sha256 (GitHub API):** `cf0237090c6fd5037bcde74b6aa9ce677c187840090f49d322ba98bee950f4de`
- **License:** `plugin.json` declares Apache-2.0. The repo has no LICENSE or NOTICE file at this commit, and GitHub detects no license.
- **Taken:**
  - the `apify-ultimate-scraper` skill, under `agent-skills-d72ebe9/skills/`;
  - the two plugin manifests.
- **Defused.** The manifests sit outside the skill tree, renamed to `manifests-d72ebe9/*.json.txt` and byte-identical to upstream. The folder is no longer a valid plugin marketplace, so a `/plugin marketplace add` or the setup recommender can't install the raw skill (ultron gate 2 P3-F).
- **Left out:**
  - the actor-development, actorization, integration-development and output-schema skills;
  - `commands/`, `agents/`, `scripts/`;
  - the Gemini extension.
- **Per-file sha256:** `vendor-sha256.txt`, 19 files. Run `sha256sum -c vendor-sha256.txt` from this folder. Diff against it before taking any upstream update.
- **Content:** markdown and JSON only. No executable code.
