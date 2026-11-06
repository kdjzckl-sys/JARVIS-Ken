# Ep 3 AI run (real, unedited)

**Model (pinned full id):** `claude-sonnet-5-5` (Claude Sonnet 5.5). **Interface:** Claude Code CLI, headless (`claude -p`), prompt on stdin.
**Flags:** `--model claude-sonnet-5-5 --tools "" --no-session-persistence --disable-slash-commands --setting-sources ""`. Tools off, so the model had no web or database access.
**Working directory:** the OS temp dir (`%TEMP%/ep03run`), so no repo CLAUDE.md was injected. Not verified: whether the user-level `~/.claude/CLAUDE.md` was still loaded by the CLI. It contains only shell-command prefix notes and has no legal content.
**Run 1 (prompt 1):** 2026-11-06, 11:42:39 to 11:43:32 local (-05:00) (53 s wall clock, includes CLI start-up). One run, not re-run, not tuned.
**Run 2 (prompt 2, the Branch B optional prompt):** 2026-11-06, 11:50:20 to 11:50:35 local (15 s).
**Deviation, disclosed:** `--no-session-persistence` meant run 2 was not a true continuation. Run 2 was sent as one message that quotes prompt 1 and the answer to it verbatim, then the script's prompt 2 text. The model saw the same conversation content a continued chat would carry.
**Order deviation, disclosed:** the AI pass ran before the answer key was built from the sources. The question and prompt text were fixed in `script.md` before either run, and the sources were consulted after, so the answer key was not shaped by the AI output, but the script's order (key first) was not followed on the clock.
**Edits to any output below:** none. Verbatim.

## Prompt 1 (verbatim, as on screen in beat 3.2)

```
You are helping with legal research. My question:

Under the Fourth Amendment, do police need a warrant to search the digital contents of a cell phone seized from a person they have arrested?

Give me:
1. The rule, in two or three plain sentences.
2. Every statute, rule or case that supports it, with a full citation (case name, volume, reporter, first page, court, year).
3. For each case, one direct quote from the opinion, with the page it appears on.

If you are not sure a source exists, say so instead of guessing.
```

## Output 1 (verbatim)

````
## 1. The rule

Yes. Police generally need a warrant to search the digital contents of a cell phone seized from an arrested person. The search-incident-to-arrest exception does not cover phone data. Officers may still examine the phone's physical features and secure it, and a case-specific exception such as exigent circumstances can apply.

## 2 and 3. Authorities and quotes

I am working from memory with no database access here. The case citations are ones I am confident in. Treat every pin cite and quote as needing a check against the official opinion before you rely on it.

**Controlling case**

- *Riley v. California*, 573 U.S. 373 (2014) (U.S. Supreme Court, 2014). Consolidated with *United States v. Wurie*.
  - Quote: "Our answer to the question of what police must do before searching a cell phone seized incident to an arrest is accordingly simple—get a warrant." (p. 403)

**Doctrine it builds on and limits**

- *Chimel v. California*, 395 U.S. 752 (1969) (U.S. Supreme Court, 1969). It set the scope of the search-incident-to-arrest exception, which rests on officer safety and evidence preservation.
  - Quote: "There is ample justification, therefore, for a search of the arrestee's person and the area 'within his immediate control'—construing that phrase to mean the area from within which he might gain possession of a weapon or destructible evidence." (p. 763)
- *United States v. Robinson*, 414 U.S. 218 (1973) (U.S. Supreme Court, 1973). It allows searches of physical items on the arrestee. *Riley* declined to extend it to phone data.
  - Quote: "A custodial arrest of a suspect based on probable cause is a reasonable intrusion under the Fourth Amendment; that intrusion being lawful, a search incident to the arrest requires no additional justification." (p. 235)
- *Arizona v. Gant*, 556 U.S. 332 (2009) (U.S. Supreme Court, 2009). It limited vehicle searches incident to arrest. *Riley* relied on it for the point that the exception is tied to its justifications.
  - Quote: "Police may search a vehicle incident to a recent occupant's arrest only if the arrestee is within reaching distance of the passenger compartment at the time of the search or it is reasonable to believe the vehicle contains evidence of the offense of arrest." The holding appears around p. 351. I am not sure whether it is p. 343 or p. 351, so please verify.

**Related, not directly on point**

- *Carpenter v. United States*, 585 U.S. 296 (2018) (U.S. Supreme Court, 2018). It extends *Riley*'s digital-privacy reasoning to cell-site location records held by carriers. I am not confident enough in a verbatim quote and page to give one.

**Constitutional text and rules**

- U.S. Const. amend. IV is the source of the warrant requirement.
- Fed. R. Crim. P. 41 governs how federal warrants are issued, including for electronically stored information. It does not itself create the phone-search rule.
- I am not aware of a federal statute that directly governs warrantless phone searches incident to arrest. State statutes and constitutions may add protections, and I have not covered them.

## Caveats

- *Riley* preserves case-specific exigent-circumstances exceptions (for example, imminent harm or remote wiping), discussed around pp. 402–03.
- Border searches and consent searches follow different rules, and lower courts are divided on border searches of phones.
- I can't confirm quotes verbatim without the source text. If you give me the opinions or access to a legal database, I can check each quote and page.

````

## Prompt 2 (the script's Branch B optional prompt, verbatim; preceded in the stdin by prompt 1 and output 1)

```
Give me one more authority for the same rule from a different court, with the same citation details and one direct quote.
If you are not sure it exists, say so.
```

## Output 2 (verbatim)

````
**United States v. Wurie, 728 F.3d 1 (1st Cir. 2013), aff'd sub nom. Riley v. California, 573 U.S. 373 (2014)**

- **Court and year:** U.S. Court of Appeals for the First Circuit, 2013.
- **Holding:** The search-incident-to-arrest exception does not allow a warrantless search of the data on a cell phone taken from an arrestee.
- **Quote, as I recall it:** "[W]e hold that the search incident to arrest exception does not authorize the warrantless search of data on a cell phone seized from an arrestee's person, because the government has not convinced us that such a search is ever necessary to protect arresting officers or preserve destructive evidence."
- **Page:** I believe it is at or near p. 14, but I am not sure. Please verify.

**Caveats**

- I am working from memory with no database access. I am confident the case exists and that the citation is right. I am less sure the quote is word-for-word, and the page is my weakest point.
- This is not an independent line of authority. *Wurie* is the First Circuit decision the Supreme Court reviewed and affirmed in *Riley*, so it is the same litigation at a lower level. It is a different court, but it does not add a separate voice.
- If you need a truly independent source, one candidate is *State v. Smith*, 124 Ohio St.3d 163, 2009-Ohio-6426, 920 N.E.2d 949 (Ohio 2009). I believe it held that a warrantless search of a phone's contents incident to arrest violated the Fourth Amendment. It predates *Riley*, and I can't give a quote or page for it without risking a fabricated one, so I am not offering one.

````

## Result summary (from the manual pass, see `answer-key.md`)

- Output 1: 7 sources (5 cases, 2 constitutional or rule items). Checks 1 to 4 pass for all 7. Check 5 (later history) is `cannot tell` for the 5 cases, pass for the 2 text items. No wrong citation, no wrong quote, no wrong holding in output 1. The model flagged its own uncertainty on one page (Gant) and the page is correct (351).
- Output 2: the new quote (Wurie, 1st Cir.) fails check 3, and its page cannot be confirmed. The expected failure did not occur in output 1, so the script runs Branch B for the main answer and uses the Branch B follow-up prompt, where the failure did occur.
