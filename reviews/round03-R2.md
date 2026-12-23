# Round 3 — R2 (methods and sources): focused check of v04

**Referee:** R2, methods and sources (a fresh subrun, 18 Dec 2026, about 05:20–06:10Z).

**Inputs:**
- `manuscript/v04/paper.md`, `paper-anon.md`, `title-page.md` and `citation-map.tsv`;
- RECORD v1.3 (sha256 `9504d45a…`, which matches `RECORD.sha256`);
- `REF-AUDIT.tsv`;
- `data/` (the case timeline, the incident comparison and the evidence log);
- `repo/` (README, scripts and the deposited WGAD 47/2026 PDF);
- `reviews/round02-decision.md` and `round02-response.md`.

**How I checked.** I did not rely on the author's stored text. I wrote my own fetcher and downloaded **81 source copies independently**:
- Wayback raw `id_` captures at the archive URLs in the evidence log and citation map, decompressed and converted to text;
- the deposited 47/2026 PDF;
- live pages where Wayback failed.

I then searched every quotation and figure listed below against those copies. Everything came from legitimate copies: UN documents, statutes, news pages and NGO PDFs. No shadow libraries were used. The copies are in `[internal path]` (PRESS-private, not `/tmp`).

## Summary

v04 argues the following:
- Das's two-year pretrial detention has been sustained by separate, recorded decisions under ordinary rules:
  - s. 497(1) CrPC;
  - an Appellate Division chamber judge's stay;
  - shown-arrest orders;
  - a slow trial.
- None of these decisions has been shown to be politically directed, and the public record shows no court weighing whether continued detention is necessary.
- The effects raise concerns under ICCPR arts 9(3), 14(3)(b)–(d) and 19, but establish no violation.
- Competing counts of anti-minority violence each turn on who defines 'communal'.

On sources, v04 is in good shape:
- **Every new or changed quotation I checked is verbatim**, apart from the one context problem in Major 1.
- The Yunus line is now correctly attributed.
- The 23 December 2025 date refers to two distinct events, and they are not conflated.
- All numbers I checked against RECORD agree.
- The independent 20-claim reproduction gives **20/20 claims supported**; precise hit rates are in §A.

I found **one quotation-context error that must be fixed** (OHCHR para. 234) and **one broken archive link** (Dacca 2026). Everything else is minor.

## A. Robin's 20-claim reproduction (verify_sample.py)

**Command:** `python3 -I [internal path] --n 20 --fetch`. I ran it from `[internal path]`, not `/tmp`, because `/tmp` had **28 MB free** (99 % full) and the `--fetch` copies take tens of MB.

**Run:** seed **815713** (random, printed by the script). The script drew 20 claims from 146 usable claims with status OK. Full output is in `[internal path]`.

| Measure | Result |
|---|---|
| Claims drawn | 20 |
| Claims with a complete trace chain (claim → strength → sources → evidence-log row → quotations) | **20/20** |
| Claims citing sources directly | 17 |
| Syntheses of other F-rows (F-BF01, F-BF05, F-DC23) | 3. I checked their components by hand against S-069/S-097/S-075 and S-073 respectively; all are consistent. |
| Source entries attempted | 36 |
| sha256 **matches** the log exactly | **20** |
| Hash differs, as expected for a live-page hash against a Wayback replay | **15**. I compared the text instead (see the quotation rows). |
| No copy | **1**: S-236 (Reuters), logged `FAILED (no snapshot)` by design. F-PL17 rests on 5 other sources. |
| Quotations checked | **45** |
| Automatic **exact MATCH** | **42/45 = 93.3 %** |
| Automatic fuzzy | 2: Q-LAW03-63 (Y 0.94) and Q-PL11-54 (Y 0.61). Both are composite quotations with ellipses or footnote text. I confirmed **each component verbatim** in S-266 and S-267. |
| Automatic 'not found' | 1: Q-DC22-118, the BBS Table P08 figures. These are table data, never in quotation marks. I confirmed the row `National 150415066 … 13143749 … 488555 … 1001927 … 101195` in the hash-matched S-044 PDF. |
| **Quotations supported after manual adjudication** | **45/45 = 100 %** |
| **Claims supported at the stated strength** | **20/20 = 100 %** (17/17 sourced claims supported by the fetched copies) |

**Script notes (minor, but relevant for Robin's repro requirement):**
1. `verify_sample.py` prints **no summary line**. A reader has to tally MATCH, fuzzy and not-found results by hand. Add a closing summary like the table above.
2. It has **no `--help`**. `verify_sample.py --help` silently runs a 20-claim sample (it did for me, with seed 745696).
3. The automatic quote checker reports false 'not found' results for table data (F-DC22). Either mark Q-rows of type 'table data' as not checkable, or normalise the digit grouping.
4. The README's suggested working directory is fine, but warn that `--fetch` needs about 50–100 MB of free space.

## B. New or changed citations and quotations since v03: all checked against my own copies

| Item (v04 location) | Source (my copy) | Result |
|---|---|---|
| Counsel's 'The case is currently pending as a sessions case'; 'for disposal'; the 23 Dec 2025 application; 'no order has been issued on the matter to date'; the Forum 'urged the government to issue the necessary order without delay'; the investigators' theory; 4 of 49 witnesses; 'another 12 years'; the defence's High Court challenge (§5.4, §5.5, §6.1, §6.3) | bdnews24 2026c, S-088 (Wayback 20261217232220) | **Verbatim.** Minor 1: the source says the Sessions Judge sent the case 'to the Speedy Trial Tribunal for disposal', but v04 says 'to the tribunal judge'. |
| The market employee's 'Some Chinmoy followers hacked the lawyer on the road next to Rangam Convention Hall.'; the Jote's 'trying to shift the blame on Hindus'; 'beloved party member'; 'in another vehicle'; 2:50 pm; about 3:30 pm; 'We are not against the state' (§5.3) | Daily Star 2024d, S-075 | The wording is verbatim. See Minors 2–4 on attribution of the 2:50 pm time, the Jote paraphrase, and a truncated quotation. |
| 'there was no restriction on lawyers from outside the district from appearing for hearings'; the bar's admitted advice; the 70-lawyers allegation (§5.3) | bdnews24 2024b, S-091 | **Verbatim.** This is bdnews24's reported speech, which v04 correctly attributes ('According to bdnews24 …'). |
| ASK: 42 incidents, one dead, 15 injured, 'narrower than … the government's tally'; Dipu Das; 22 arrested; 'treating this as a hate crime' (§4, Table 1) | BBC News 2026, S-008 | **Verified.** Minor 5: there is a stray comma inside the quotation. |
| Yunus: 'are you saying there's no anti-Hindu violence?' (the interviewer); 'It's true. There is a normal kind of relationship that goes on. There's some conflict sometimes, some family problem, land problem and something'; 'fake news' (§4) | Prothom Alo 2025c, S-284 (Wayback 20260618021008; `datePublished` 2025-10-01) | **Correctly attributed now.** The question is Mehdi Hasan's ('Question:'), the answer is Yunus's, and 'First of all, these are fake news.' precedes it. See Minor 6 (naming the interview) and Minor 7 ('puts that position into practice'). |
| OHCHR para. 234 ('victory processions'; BNP/Jamaat attacker testimony; protection efforts) | OHCHR 2025, S-055 PDF | **Wording verbatim, context stripped. See Major 1.** |
| OHCHR para. 262 (the 14 Oct 2024 order; 'acts between July 15 and August 8'; '"mostly done as desperate self-defence or in response to extreme provocation"') | S-055 | **Verified.** The 'window covers only part of the council's' gloss is correct: 15 Jul–8 Aug overlaps 4–20 Aug only on 4–8 Aug. |
| OHCHR para. 307 (§2); para. 159 'long-standing bad practices'; paras 230, 232, 239; exec. summary p. iii 'many perpetrators …' | S-055 | **Verified.** The p. iii quotation is on printed page iii (PDF p. 6). Minor 8 covers the reuse of 'long-standing bad practices' in §6.2. |
| GC 35 para. 38 ('mandatory … individual circumstances'; 'relevant factors … vague and expansive standards'); para. 37 (both sentences); para. 17 'in principle arbitrary' | HRC 2014, S-178 (UN ODS) | **Verbatim.** Minor 9 concerns how para. 38 is glossed for the stay. |
| CrPC s. 497(1), including 'appears or is brought before a Court', 'shall not be so released if there appear reasonable grounds …' and the proviso; s. 497(2); s. 498(1)–(2); s. 339C(2), (2A), (2B), (4); s. 167(5)(b) with the sanction proviso and Explanation; s. 167A (w.e.f. 10 Aug 2025) | S-265 (bdlaws act-print-75; my fetch reproduced sha256 `217a92d6…` through verify_sample) | **Verbatim.** Minor 10: **s. 339C(6)(b)** is not mentioned. |
| STTA s. 5 (gazette); s. 10 limits | S-120 | **Verified.** Minor 11: s. 10(1) is **90 *working* days** from transfer. |
| WGAD 40/2025 paras 20, 24 ('generally takes about seven to eight years', source's account), 53, 62, 76 (both the 'protecting lawyers …' and 'failure to provide adequate protection from mob violence …' passages), 83, 87 | S-251 (UN ODS) | **Verified.** Minor 12: the political-opinion finding is in para. **85**, not 87. |
| WGAD 47/2026 paras 26, 70, 90, 92, 95, 98, 104, 117, 119; 21 Aug 2024 arrest | Deposited PDF, sha256 `e0598f5d…5c1510` (matches the README, the evidence log and the reference) | **Verified.** Para. 90 sits under '(c) Additional information submitted by the source', so v04's 'the source reported' is right. Para. 70 is also the source's account, as v04 says. |
| *BLAST* guideline (b): 'Magistrate or Judge or Tribunal' 'shall not allow such prayer unless …'; *Saifuzzaman* via para. 181 | S-268 (Supreme Court bulletin PDF, printed p. 123; also the p. 3 headnote) | **Verified.** |
| GC 34 paras 22 ('strict tests of necessity and proportionality'), 30 ('Extreme care … crafted and applied'), 33–35, 38 ('disrespect for flags and symbols') | S-126 | **Verified.** The paragraph numbers are correct. |
| BSS 2025: magistrate's order 'on Tuesday', Dec 23, 2025 dateline | S-176 (my hash `639582622124` = RECORD, Wayback raw) | **Verified.** See §C. |
| CCPR/C/BGD/CO/1 para. 26 'in the context of overcrowding' | S-272 (UN ODS) | **Verified.** Para. 26 opens with 'reduce overcrowding'. |
| Mandela Rules 61, 111(2), 119(2) | S-129 | **Verified.** |
| GC 32 para. 34 'without restrictions, influence, pressure or undue interference from any quarter' | S-179 | **Verified.** |
| Lok Sabha 2024/2025 ('police investigations subsequently verified 1254 incidents'; 23 deaths and 152 temple attacks) | S-056, S-057 (sansad PDFs) | **Verified.** Minor 13 covers the Table 1 wording. |
| S-261, joint statement (V11) | A/HRC/61/NGO/162 (UN ODS) | **Verified.** The joint authors are HRCBM and 'Bangladesh Hindu Buddhist Christian Oikyo Parishad, USA, Inc.', **which the statement itself abbreviates '(BHBCUC)'**. See Minor 14. |
| HRCBM 2026: 1,445 incidents; inclusion rule (pp. 6, 37); `bhbcuc-api…workers.dev` host | S-064 (18 MB PDF) | Host **verified**. The inclusion criteria are on printed p. 37 (verified). **The 1,445 figure is on printed p. 7** (PDF p. 8), not p. 6 (Minor 15). |
| Kenny 2026 byline (V11) | S-118 | **Verified**: 'November 23, 2026 • By Emma Kenny'. |
| Daily Star 2025b on 11 Dec 2024 (V11) | S-073 | The article says 'On December 11 last year, the same court rejected his bail petition'. v04 does not use this. It is consistent with N-17, the rejection of the Dhaka lawyer's petitions, and v04 correctly does not count it as a bail refusal. (RECORD F-CL16 calls this an 'anticipatory bail petition', which is not the right term for someone already in custody. This is a RECORD wording point only.) |

## C. Specific checks the editor asked for

1. **Yunus attribution: closed.** See §B. The quotation is word-perfect. The paper now gives the interviewer's question as a question and Yunus's answer as his.
2. **23 December 2025: two events, not conflated. Closed.**
   - BSS (S-176) says a Chattogram Metropolitan Magistrate 'issued this order on Tuesday', with the dateline 'CHATTOGRAM, Dec 23, 2025 (BSS)'. I confirmed that 23 Dec 2025 was a Tuesday.
   - bdnews24 (S-088) quotes counsel: 'On Dec 23, 2025, Alif's father … submitted an application to the government through the Chattogram deputy commissioner'.
   - The actors (court, complainant) and the routes (judicial, executive) differ. Timeline E28 rightly marks the magistrate's order REPORTED, on BSS alone.
   - 23 Dec 2025 + 360 days = **18 Dec 2026**, so 'no earlier than about 18 December 2026' is arithmetically right. (BSS's 'June 1, 2025' for the charge sheet is a known source error, W-63; v04 uses 1 July.)
3. **Table 1 ownership column consistency: mostly closed.**
   - The descriptors in Table 1 match `publisher_type` and `ownership_affiliation` in `data/incident-data-comparison.csv` for every row shown.
   - The ASK row is verified (C15, S-008).
   - The '23 deaths; 152 temple attacks' row is now sourced through its label (C07, S-057).
   - Every one of the 19 CSV rows has an `ownership_affiliation` entry.
   - Residuals: Minor 13 and Minor 16.
4. **Two-source rule per timeline row (`data/case-timeline.csv`, 41 rows).** I checked programmatically that every CONFIRMED row has two or more distinct publishers in `confirming_src_ids`, or a primary document (UN, statute or court).
   - **40/41 pass outright.**
   - E40 (ICHRRF) has one confirming source, which is ICHRRF's own release, a primary document for what ICHRRF did. It passes under the paper's 'one primary document' limb.
   - All REPORTED rows (E08, E15a, E28, E32, E33, E39) rest on one reputable source and are labelled as such.
   - **One inconsistency inside a row: E15.** The `event` text still reads '…(31 named); Das is not named in this FIR', yet the row is CONFIRMED and its own `independence_note` says the not-named clause is REPORTED (E15a). Delete the clause from E15's `event` cell. Table 2 already splits the two correctly.
5. **Numbers and dates against RECORD.** All of the following agree with RECORD and with the sources I fetched:
   - 67.4 % / 67.1–81.3 % (WPB, S-273: '67.4% (1.10.2026)'; the 1999–2019 series runs 74.6 down to 81.3);
   - 209/297/68;
   - 156 days;
   - 2,010/1,705/68 of 76;
   - 2,963/73.7 %;
   - 1,445;
   - 146;
   - 2,200 (to 8 Dec);
   - about 3,100;
   - 1,769/1,234/20/161 (TBS: 'At least 161'), and 354 (= 1,769 − 1,234 − 20 − 161);
   - 62 cases/35 arrests; 115 cases/at least 100;
   - 27 deaths; 71 of 645;
   - 296 of 981/21 districts/135/123/38;
   - 16 of 44;
   - 22 arrested;
   - 79/1,400/31/115/70;
   - 38 → 39 accused; 23/16 (TBS 2026b, Daily Star 2026a);
   - 4 of 49;
   - 25 Aug 2025 (ANI);
   - 10 May 2026, with the rule of 1 Sept 2025 (TBS 2026d: 'The High Court had issued the rules on 1 September last year');
   - Justices Zahid Sarwar and Abu Taher;
   - five hours' parole;
   - eleven SC lawyers.
6. **The 47/2026 deposit.** The PDF in `repo/record/primary/` hashes to `e0598f5d…5c1510`, matching the README, the evidence log and the reference. UN ODS still returns no PDF for A/HRC/WGAD/2026/47 (I tried the API: it returns an HTML shell). The OHCHR URL returns 403 to curl, so the deposit is still needed.
   - **O-29 remains open and release-blocking.** The v04 title page correctly carries the placeholder. **However, `repo/README.md` (§'How the record was made', Archiving bullet) still asserts as fact that 'Robin Dey downloaded the PDF … in a normal browser on 18 Dec 2026'.** It must change together with the title page once Robin answers.
7. **Licence carve-out.** It is present in:
   - the preprint data statement;
   - the title page;
   - `repo/README.md` §'Licence carve-out';
   - `data/README.md`.

   But `repo/README.md` §'Licence and citation' still says '**the sources themselves are not redistributed here**', which the 47/2026 deposit contradicts. Fix that sentence (Minor 17).
8. **Word counts** (re-run with `repo/scripts/wordcount.py`):
   - **Preprint: 8,689** (abstract 200 + main 7,867 + notes 112 + tables 510).
   - **Anonymised: 8,098 + 510 tables = 8,608.** The script counts 0 for tables because they come after the references; I confirmed that both tables are present at lines 444 and 462.
   - Both are **≤ 8,800**, and the abstract is exactly 200.
   - (The conservative count, with keywords and declarations, is 8,835. It is outside the editor's rule but worth knowing if the journal counts differently.)
   - No identifying string in the anonymised copy, apart from 'Kolkata' inside a news headline (Business Standard 2024: 'Iskcon Kolkata Claim'), which is harmless.

## D. Random ≥ 30 % sample of all citations

There are 117 reference-list entries. Beyond the mandatory items in §B, I drew a seeded random sample of 24 news, NGO and treaty sources (seed 20261218) and checked others where §B led me. In total I checked about **61 distinct sources (≈ 52 %)** against my own copies:
- S-003, S-018, S-019, S-022, S-025–S-028, S-030, S-031, S-064, S-067, S-073, S-074, S-076, S-087, S-089, S-092, S-095–S-098, S-100, S-102, S-107, S-109, S-113/S-267, S-116, S-118, S-122, S-123, S-129, S-179, S-180, S-183, S-187, S-189, S-191, S-198, S-202, S-204, S-224, S-249, S-261, S-272, S-273;
- plus the §B set.

**All support the sentences they are cited for.** The exceptions are the items listed under Major and Minor below.

Two items of reproducibility hygiene:
- **Dacca 2026 (S-003): the archived snapshot is dead (Major 2).**
- **BBC News 2024b:** the reference title is the page's `<title>`/`og:title` ('Far-right spreads false claims about Muslim attacks in Bangladesh'), but the on-page H1 is 'The far-right videos distorting the truth of Bangladesh minority attacks'. Either is acceptable; consider giving the H1. The claim it supports, 'accounts located in India', fits BBC's 'Accounts that were mostly geolocated to India drove the trend'. 'Mostly geolocated to' would be more exact.

---

## Major issues

**1. OHCHR para. 234 is quoted without its own hedges (§4 ¶2).** v04 writes: "Attacks were 'primarily carried out by individuals involved in "victory processions"', and witnesses testified 'that the attackers were local supporters of the BNP, Jamaat-e-Islami, and other organized groups' …". The source reads:

> 'Witnesses and victims accounts **provided to one source indicated** that attacks were primarily carried out by individuals involved in "victory processions" … **While the identity of the perpetrators in these attacks was not always clear, witnesses to some of the incidents** testified that the attackers were local supporters of the BNP, Jamaat-e-Islami, and other organized groups.'

**Why it matters.**
- The quoted words are exact, but v04 turns a single-source *indication* into a statement in OHCHR's own voice.
- It drops 'not always clear' and 'some of the incidents'.
- This is the balance paragraph the editor asked for (M7d), so an overstatement in the perpetrator direction is exactly what a hostile reader on either side will check.

**Fix** (about 10 more words). For example: 'According to accounts given to one source, attacks were "primarily carried out by individuals involved in 'victory processions'"; the perpetrators' identity "was not always clear", but witnesses to some incidents testified "that the attackers were local supporters of the BNP, Jamaat-e-Islami, and other organized groups" …'.

**2. A cited source has no working archive copy: Dacca 2026 (S-003).** The archive URL in the evidence log and in `citation-map.tsv` (`web.archive.org/web/20261217231905/https://thedacca.com/misleading-numbers/`) returns **HTTP 404 'Wayback Machine'**, both raw (`id_`) and in replay, and so does the `2026id_` wildcard. The live page still serves the copy read (sha256 `8ddaba8f80ee…`, which matches the log), and it supports every v04 use: 1,770 entries, duplicates, '≥ 28 … Awami League office-holders', 'The report records none of these roles'.

**Why it matters.**
- The paper's method claim is that each source 'was archived where possible'.
- For S-003 the logged archive does not exist.
- A reader following the repro route gets a 404. The Dacca audit is one of the two sources behind the BHBCUC critique.

**Fix.**
- Re-submit to Save Page Now (and archive.today in a normal browser; see O-29).
- Update `archive_url` in the evidence log, the citation map and RECORD.
- Re-run an archive-resolution pass over all evidence-log rows before release. In my 81-copy fetch this was the only dead link among the cited sources, so it is a one-row fix.

(Both items are mechanical. Neither changes the argument.)

## Minor issues

1. **§5.4 and §6.1, 'sent it to the tribunal judge "for disposal"'.** The source says 'send the case to the Speedy Trial Tribunal for disposal'. Use the source's words. Any 'sitting as a sessions judge' reading is yours and should be marked as such.
2. **§5.3, the time of removal.** 'police took him away "in another vehicle" at about 2:50 pm'. The Daily Star dates the *dispersal* to 2:50 pm ('At 2:50pm, members of the BGB and police fired several stun grenades …'), then separately says 'Police had to take Chinmoy to the jail in another vehicle', without a time. Prothom Alo 2024c gives 2:45 pm for the dispersal. bdnews24 2026b gives the order: dispersal, then removal, then the killing. Suggested wording: 'police dispersed the crowd at about 2:50 pm and took him to jail in another vehicle; the attack came at about 3:30 pm'.
3. **§5.3, 'The Jote replied that "the group that killed the lawyer was trying to shift the blame on Hindus"'.** This is the Daily Star's paraphrase of a statement issued 'last night' ('stating the group that killed …'), not a quotation, and not a reply to the eyewitness. Suggested wording: 'In a statement that night, according to The Daily Star, the Jote said the group that killed the lawyer "was trying to shift the blame on Hindus"'.
4. **§5.3, 'We are not against the state'.** The source reads '"We are not against the state **and the government**. We, the Sanatanis, are a part of the state…"'. In a sedition case about disaffection towards *the government*, cutting off the clause that bears most directly on the charge is avoidable: quote it in full. Also, 'While the van was blocked he was heard urging calm' is a placement inferred from paragraph order (the source says only 'he said'). Write 'He told the crowd …' or 'According to The Daily Star, he said …'.
5. **§4 ¶3, 'figures BBC calls "narrower than, the government's tally"'.** The comma comes from the source's 'broadly overlap with, but are narrower than, the government's tally'. Write 'narrower than … the government's tally' or paraphrase it. The same sentence also has a comma splice before 'the Melbourne-based group DRPW' and needs a semicolon.
6. **§4 ¶5, 'Asked in an interview'.** Name it: 'Asked by Mehdi Hasan of Zeteo in September 2025 (transcript, Prothom Alo 2025c)'. Prothom Alo spells it 'Hassan'. The editor asked for the transcript's date, which is now only in the reference.
7. **§4 ¶5, 'The Press Wing's classification puts that position into practice'.** This claims a causal or intentional link between a police classification (Jan 2025 and Jan 2026) and the Chief Adviser's view, a link no source shows. That cuts against the paper's own effects-not-intent discipline. Suggested wording: 'The Press Wing's classification is consistent with that position.'
8. **§6.2, "offence-category bail, serial shown arrests and mass FIRs, 'long-standing bad practices' (OHCHR para. 159; WGAD para. 53)".** Both sources apply the phrase only to mass-FIR arrests. Attach the quotation to 'mass FIRs' only.
9. **§6.1 ¶3, 'Keeping a person in custody after a court has found release appropriate needs individual reasons and periodic re-examination (HRC 2014, para. 38)'.** Para. 38 states the general requirements: an individualised determination of necessity, and 'periodic re-examination of whether it continues to be reasonable and necessary'. Its application to a *stay of a release order* is your inference. Suggested wording: 'Para. 38 requires an individualised determination of necessity and periodic re-examination; a stay that keeps a person in custody after a court has found release appropriate is subject to the same requirements, and the public record shows neither.'
10. **§6.1 ¶5, s. 339C(6)(b).** It provides that 'the days spent on account of the absconsion of an accused after his release on bail, if any, shall not be counted'. With 16 co-accused absconding, one clause ('and subject to the exclusion of absconsion time in s. 339C(6)(b)') makes the 18 December 2026 date honest. Whether any of the absconders were ever bailed is not on record.
11. **§6.1 ¶5, 'the tribunal's own 90-day limits'.** STTA s. 10(1) reads 'নব্বই কার্য দিবস' (ninety *working* days) from the date of transfer, with a 30-working-day extension under s. 10(2). Write '90-working-day'.
12. **§6.2 ¶2, '(WGAD 2026, paras. 104, 117, 119; WGAD 2025, para. 87)'.** In 40/2025, the finding of deprivation of liberty 'on discriminatory grounds, on the basis of his political opinions' is para. **85**. Para. 87 is the categories disposition. Cite 'paras. 85, 87'.
13. **Table 1, merged Lok Sabha row: '23 deaths and 152 temple attacks'.** The source reads 'deaths of 23 Hindus and 152 incidents of attack on Hindu temples', and CSV C07 says '23 Hindu deaths'. Write '23 Hindu deaths; 152 attacks on Hindu temples'.
14. **§4 ¶3 and Table 1, HRCBM 'has made a joint UN statement with the council's US branch'.** The response says that whether the US body is organisationally the same as the Dhaka council 'is not established'. 'Branch' asserts that it is. The safe wording is also stronger: '… with "Bangladesh Hindu Buddhist Christian Oikyo Parishad, USA, Inc.", which the statement itself abbreviates "BHBCUC" (A/HRC/61/NGO/162)'.
15. **§4 ¶3, '(HRCBM 2026, 6, 37)'.** The 1,445 figure is in the executive summary on printed **p. 7** (PDF p. 8). Printed p. 6 is the content-warning page. The inclusion criteria are on p. 37 (correct). Change to '7, 37'.
16. **`data/incident-data-comparison.csv`.**
    - The C18/C19 `publisher_type` cells still say 'New Bangladeshi outlet (ownership to che[ck])' while `ownership_affiliation` says 'not verified (O-16)'. Make them agree.
    - The M7(b) 'one line per producer on ownership, affiliation **and funding**' is uneven: funding is stated for C01/C05/C18/C19 but not for C04 (HRCBM), C15 (ASK), C16/C17 or the government rows. Add 'funding not stated in the sources read' where that applies.
    - `data/README.md` still says 'data version v1.1, matching RECORD v1.1'. Update it to v1.3.
17. **`repo/README.md` §'Licence and citation'.** Delete 'the sources themselves are not redistributed here', which the WGAD 47/2026 deposit contradicts. The carve-out section that follows is correct.
18. **§7 ¶1, 'orders adding Das to further cases'.** ✱ Minor 3 of round 2 required that 'shown arrested' not be described as adding him as an accused. §5.4 is fixed, but §7 still says 'adding'. Write 'orders authorising his detention in further cases'.
19. **Abstract and §1 ¶4.** These state flatly that the s. 497(1) restriction 'covered the sedition charge from the start / from the day of arrest'. §6.1 now, correctly under M2(e), presents that reading as the prosecution's argument and the premise of the High Court's grant, with 'I found no Bangladeshi ruling on the point'. The statutory chain (s. 124A life → s. 53A → s. 497(1)) is straightforward, so I do not call this an error, but the two levels of confidence should match. At minimum, change §1 ¶4 to 'which on its terms covers the sedition charge (Section 6.1)'.
20. **§5.3, 'a team of eleven Supreme Court lawyers argued his bail under police escort'.** In the source, the escort was for leaving the premises ('left the court premises in two microbuses with a police escort'). Write '… argued his bail and left under police escort', or drop 'under police escort'. Also, 'a hearing of about an hour' (26 Nov) should be 'over an hour' ('after over an hour-long hearing').
21. **`data/case-timeline.csv` E15.** Remove 'Das is not named in this FIR' from the `event` cell of this CONFIRMED row. It belongs in E15a (REPORTED). See §C4.
22. **REF-AUDIT key labels.** The `key_or_short` column still carries **v02 in-text keys**, several of which now point to different works in v04:
    - 'Prothom Alo 2025c' was the communal-violence article (S-002) and is now the Yunus transcript (S-284);
    - 'Daily Star 2024e' was S-090 and is now S-193;
    - 'Daily Star 2025e/f/g' have each shifted by one.

    `manuscript/v04/citation-map.tsv` resolves v04 keys correctly. Add a `v04_key` column to REF-AUDIT, or a header note that the citation map governs, so that an outside auditor is not misled.
23. **Formatting.** §6.1 ¶6–7 ('…representation from January 2025.' / 'The presumption of innocence…') have no blank line between them in `paper.md`, so Markdown renders them as one paragraph. Check the PDF.

## Release blockers outside peer review (carried, not new)

- **O-29.** The 47/2026 provenance must be literally true. As noted in §C6, the README states Robin as the downloader.
- O-28, O-03, O-02/O-33, the AI statement, and the round 1 bylines are unchanged from the decision letter. I confirmed only the Kenny byline.

## Recommendation

**Minor revision (accept once the two mechanical majors are fixed).**

From R2's side, v04 meets the evidence standard:
- every new and changed quotation is verbatim;
- the Yunus attribution and the 23 December dates are right;
- the numbers match RECORD;
- the timeline rows meet the two-source rule;
- the independent 20-claim reproduction is 20/20, with exact automatic quote matches of 42/45 and 45/45 after adjudication.

The OHCHR para. 234 hedges must be restored, and the Dacca archive link must be repaired before release. Neither needs a further referee read.
