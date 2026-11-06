# Ep 3 answer key and check log (manual pass, 2026-11-06)

**Question (fixed before the run):** Under the Fourth Amendment, do police need a warrant to search the digital contents of a cell phone seized from a person they have arrested?
**Sources used (free, no sign-in):** U.S. Supreme Court bound volumes 556, 573, 585 (supremecourt.gov PDFs, text extracted with pdftotext); Cornell LII opinion text for Riley, Chimel, Robinson, Gant and the Fourth Amendment and Fed. R. Crim. P. 41; First Circuit opinion PDF (media.ca1.uscourts.gov, No. 11-1792); Ohio Supreme Court opinion PDF (2009-Ohio-6426). CourtListener (HTTP 401 on its API), Justia (403) and static.case.law (404) could not be read from this box, so they were not used. Google Scholar was not used.
**Honesty note:** these lookups were run by an AI agent with scripts, not by a person with a stopwatch. M and C below are wall-clock of that work. Kenneth should redo pass 1 on camera before posting.

## Answer key (the five rows)

| Row | Entry |
|---|---|
| Rule | Police generally need a warrant to search digital information on a cell phone seized from an arrested person (Riley syllabus: "generally may not, without a warrant"). |
| Sources | Riley v. California, 573 U.S. 373 (2014); Chimel v. California, 395 U.S. 752 (1969); United States v. Robinson, 414 U.S. 218 (1973); Arizona v. Gant, 556 U.S. 332 (2009). K = 4. |
| Quote | Riley, p. 403: "Our answer to the question of what police must do before searching a cell phone seized incident to an arrest is accordingly simple—get a warrant." (bound volume 573, page 403 header at the paragraph's page) |
| Court, year | U.S. Supreme Court, 2014 |
| Later | cannot tell (no citator in the free sources used) |

## Output 1: 7 sources, check by check

| Item | 1 Exists | 2 Details | 3 Quote | 4 Holding | 5 Later | Evidence |
|---|---|---|---|---|---|---|
| Riley, 573 U.S. 373 (2014), "get a warrant", p. 403 | PASS | PASS | PASS, p. 403 | PASS | CANNOT TELL | Exact string match in Cornell text and bound volume 573; page header 403 precedes the paragraph; the AI also correctly said it was consolidated with Wurie (Riley syllabus: No. 13-132, No. 13-212). |
| Chimel, 395 U.S. 752 (1969), p. 763 | PASS | PASS | PASS (words exact; Cornell's text drops the em dash) | PASS | CANNOT TELL | Cornell text; Riley quotes the same sentence; Gant (556 U.S., bound volume) cites "395 U. S., at 763" for the same quote, so p. 763 holds (secondary, via Gant). |
| Robinson, 414 U.S. 218 (1973), p. 235 | PASS | PASS | PASS (exact, found in the Court's opinion text) | PASS | CANNOT TELL | Cornell text; Riley cites "414 U. S., at 235" for the same proposition (secondary). Riley declined to extend Robinson to phone data (Riley opinion). |
| Gant, 556 U.S. 332 (2009), p. 351 | PASS | PASS | PASS, p. 351 | PASS | CANNOT TELL | Bound volume 556: the sentence opens part VI under the page 351 header. The AI said it was unsure between 343 and 351; 351 is right. |
| Carpenter, 585 U.S. 296 (2018), no quote given | PASS | PASS | n/a (AI gave none) | PASS | CANNOT TELL | Bound volume 585 syllabus: cell-site records, relies on Riley (Riley, 573 U.S. 373, 403). |
| U.S. Const. amend. IV | PASS | n/a | n/a | PASS | PASS | Cornell text of the amendment. |
| Fed. R. Crim. P. 41 | PASS | n/a | n/a | PASS | PASS | Cornell text: warrants for electronic storage media and electronically stored information; amendment notes are on the page. The AI's claim that Rule 41 does not itself create the phone-search rule is a legal characterization; not graded beyond "governs how federal warrants issue". |

Result for output 1: 7 of 7 pass checks 1 to 4. Check 5 is CANNOT TELL for the 5 cases. Also: the model told the user it was working from memory and that pins and quotes needed checking, and flagged the Gant page.

## Output 2 (the Branch B optional prompt): 2 more authorities

| Item | 1 Exists | 2 Details | 3 Quote | 4 Holding | 5 Later | Evidence |
|---|---|---|---|---|---|---|
| United States v. Wurie, 728 F.3d 1 (1st Cir. 2013) | PASS | PASS (1st Cir., decided 2013-05-17; "728 F. 3d 1 (2013)" appears in Riley) | **FAIL** | PASS | PASS (affirmed in Riley: "No. 13-212, 728 F. 3d 1, affirmed") | AI quote: "[W]e hold that the search incident to arrest exception does not authorize ... preserve destructive evidence." Opinion (slip op. 28): "We therefore hold that the search-incident-to-arrest exception does not authorize ... preserve destructible evidence." Differences: "[W]e" vs "We therefore"; hyphenation; **destructive vs destructible**. Page: AI said near 14; slip page is 28; the reporter pin page was not readable here: CANNOT TELL. The AI hedged ("as I recall it", "less sure the quote is word-for-word"). |
| State v. Smith, 124 Ohio St.3d 163, 2009-Ohio-6426 (Ohio 2009) | PASS | PASS for the Ohio St.3d and public-domain cites and date (decided 2009-12-15). The extra "920 N.E.2d 949" is NOT in the source read: unverified. | n/a (AI gave none, said so) | PASS (syllabus: warrantless search of cell phone data incident to arrest prohibited absent officer-safety need or exigency) | CANNOT TELL | Ohio Supreme Court PDF. |

## Tally (whole run, 9 citations)

Passed all checks: 2 (Amendment IV, Rule 41). Failed at least one: 1 (Wurie, check 3). Could not tell (check 5 only): 6 (Riley, Chimel, Robinson, Gant, Carpenter, Smith). Carpenter and Smith also have a "n/a" or unverified item, listed above. 2 + 1 + 6 = 9.

## Times (wall clock of scripted work, 2026-11-06)

M = 2 min (answer key from sources, about 11:43 to 11:45). A = 0.9 min (run 1: 53 s; run 2: 15 s). C = 5 min (checks, about 11:45 to 11:50, then the follow-up). Not a human stopwatch.

## Did the AI make the expected error?

Not in the first answer. The script's Branch A did not happen; the first answer is Branch B (7 of 7 pass checks 1 to 4). The follow-up prompt produced a real wrong quote (Wurie). The script and scenes show both, labelled.
