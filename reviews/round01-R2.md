# G8 round 01: Referee R2 (methods and sources)

**Manuscript:** `manuscript/v02/paper.md` ("Process as Punishment…", draft v02, 18 Dec 2026)
**Venue:** preprint now; *[journal]* later
**Inputs used:** manuscript; RECORD.md (v1.1); REF-AUDIT.tsv; data/*.csv and data/evidence-log.tsv; record-support/evidence-log*; record-support/o04-wgad-search.md (only for S-264 provenance); repo/README.md and repo/scripts/verify_sample.py. I did not open PLAN, CLAIMS, WRITER-NOTES or earlier reviews.
**Date of checks:** 18 Dec 2026, 03:55–04:40Z. I fetched Wayback `id_` raw copies of the logged snapshots myself, plus statutes and the Constitution live from bdlaws.minlaw.gov.bd, and resolved all 25 DOIs through the Crossref API. I used no shadow-library copies, and none are left on disk.

## How I sampled

- **References.** The list has 117 entries. I drew 30 at random (Python `random.seed(18122026)`) and added 26 that carry the case chronology and the counts. In total I read 56 references (48 %) against their archived or primary copy, and checked each against the sentence(s) that cite it. For the remaining DOI-bearing works I checked metadata through Crossref (all 25 DOIs resolve, and authors, titles, volumes and pages match). I could not open WGAD Opinion 47/2026 (see Major 2).
- **Numbers and dates.** Every number and date in the text, both tables and the notes was compared with RECORD §2 and the N-table. Apart from the items listed below, all of them match RECORD.
- **Quotations.** All 65 quotations in the body appear verbatim in RECORD §3 (scripted check). I re-read 31 of them in the archived source myself. All 31 are verbatim, but three are newspaper paraphrase presented as an actor's words (Major 4).
- **Repo script.** `python3 -I repo/scripts/verify_sample.py --n 10 --fetch`, run from outside the repo exactly as briefed, **crashes** (`IndexError`: `--fetch` requires a directory argument, and `--n` is not an option). The documented form `verify_sample.py 10 --seed 4242 --fetch <dir>` works. Results for 10 random claims:
  - 2 of the 10 are synthesis rows with no sources (F-BF04, F-ISK09).
  - The other 8 cite 29 sources. I obtained 28 copies; the one gap is S-236 (Reuters), which has no snapshot.
  - **Hash matches: 12 of 28 (43 %).** The other 16 copies are genuine pages, not bot or 429 pages (I checked), but their hashes differ because the log hashes the live copy that was read, not the Wayback replay.
  - **Quotations: 7 exact matches of 8; the eighth scores 0.81 shingle overlap.** That eighth row, Q-PL06-50, has the annotation "(search snippet; page archived)" stored inside the quoted text in RECORD.
  - **Snapshot hit rate for my own reading: 55 of 56 logged snapshots opened.** S-003 (*The Dacca*) is logged OK, and the availability API lists it, but the capture returned HTTP 404 on two attempts. The live page's sha256 equals the logged hash. Wayback also throttled me (HTTP 429) several times. The script does not detect a 429 page; it would hash it, report "differs", and then report quotations as "not found".

## Summary

The article reconstructs, from press reports of court steps, statutes and UN and NGO documents, how Chinmoy Krishna Das has been held without a verdict since 25 November 2024. It argues that ordinary rules applied in sequence produce a punitive effect without evidence of political direction: a statutory bail restriction, a chamber-judge stay of his sedition bail, "shown arrested" orders, and a slow trial. It measures that effect against ICCPR arts 9(3), 14(3)(b)–(c) and 19, finding concerns but not a violation. It also uses a WGAD opinion on two journalists from the opposing camp to suggest that the pattern is structural, and lays the competing counts of anti-minority violence side by side without adding them up.

The sourcing is unusually transparent, and most of what I checked holds. Every number I tested against its source matched, as did the statute and treaty quotations and the core chronology from 25 Nov 2024 to 10 May 2026. Most quoted passages are verbatim, and the Bengali quotation and translation I checked are accurate. The weaknesses are of a different kind:
- one legal premise is wrong;
- the central comparative document cannot be checked by anyone outside the author's desk;
- the citations on several sentences point to a source that does not carry the claim, although RECORD does hold one that does;
- the triangulation rule is not applied event by event in the published chronology.

## Major issues

**1. The section 497 bail restriction covers sedition too, not only "capital offences" (Abstract; §1 ¶4; §3.2 ¶1; §6.1 ¶2–3; §7 ¶1–2).**
- The paper quotes s.497(1) CrPC correctly: bail is barred where there are reasonable grounds to believe the accused guilty of an offence "punishable with death or transportation for life". It then describes this throughout as a "restriction on bail for capital offences". §6.1 argues that "once Das was charged with abetting murder he fell into that category".
- But Penal Code s.53A(1) (bdlaws act-print-11, read 18 Dec 2026) provides that any reference to "transportation for life" in any other law "shall be construed as a reference to 'imprisonment for life'". Section 124A carries imprisonment for life. **The sedition charge itself therefore fell within the s.497(1) restriction from 25 November 2024.** This is exactly what the public prosecutor argued on 2 January 2025, and the paper quotes him ("carries a punishment of life imprisonment").
- §6.1 also says "That restriction governs bail before magistrates". Section 497 applies to any accused who "appears or is brought before a Court". Section 498 gives the High Court Division and Sessions courts an additional discretion; it does not take them outside s.497.
- **Why it matters:** the causal story (sedition, then the murder-abetment charge moves him into the restricted category) is legally wrong. So is the Abstract's "capital offences", and the article 9(3) analysis is built on that premise. The corrected version actually strengthens the paper's thesis: the category rule bit from day one.
- **Fix:** restate the rule as "offences punishable with death or imprisonment for life (s.497(1) CrPC read with s.53A PC)". Revise §3.2 ¶1 ("Das faces a capital charge…"), §6.1 and §7, and the Abstract. Add s.53A to the record (F-LAW) and the reference to the Penal Code.

**2. WGAD Opinion 47/2026 cannot be verified by any reader or referee (Abstract; §6.2; §7 ¶2; Table 2 is unaffected).**
- §6.2 quotes paras 26, 89, 98, 111, 115 and 119, and the Abstract and Conclusion lean on this opinion for the "structural" claim.
- Evidence-log row S-264 says: no snapshot (SPN HTTP 520 ×3); not on UN ODS; the OHCHR URL is Cloudflare-blocked; "copy obtained manually by the author in a normal browser on 18 Dec 2026 and hashed".
- I could not open it either: curl, r.jina.ai and a headless browser all hit Cloudflare 403, and the ODS symbol is not issued.
- What I could confirm independently is narrower. Doughty Street Chambers (S-262, archived, 25 Nov 2026) confirms that a WGAD opinion found the detention of Farzana Rupa and Shakil Ahmed arbitrary. It gives no opinion number and none of the paragraph content.
- RECORD §0 also states that "Robin has not yet read this record", so the log's "the author" needs to be pinned down: who obtained the copy, when and how.
- **Fix, before release:** (a) deposit the hashed PDF in the release repository. It is a public UN document and no personal data beyond what the paper already uses needs redacting; if the author prefers not to, at minimum archive it with archive.today or Perma.cc from a normal browser. (b) Name who obtained it in the evidence log. (c) Re-check ODS for A/HRC/WGAD/2026/47 at release and cite the ODS link if issued. (d) Until (a)–(c) are done, this section's quotations are not independently checkable, contrary to §2's claim that every source can be checked.

**3. Citations on several sentences do not carry the claim, although the right source sits in RECORD (sampled error rate about 1 in 5 citation instances, mostly small).**

These are the instances where the cited reference does not support the sentence as written:

| Location | Sentence | What the cited source says | Fix |
|---|---|---|---|
| §5.4 ¶3 | "The case went to the trial court on 23 December 2025, and on 7 January 2026 the Metropolitan Sessions Judge sent it to the … Tribunal (Prothom Alo 2026)" | Prothom Alo 2026 says only that "last month" the case came from the magistrate's court to the tribunal. 23 Dec 2025 is in BSS (S-176), which is **not in the reference list**; there it is the Metropolitan Magistrate sending the case to the Sessions Judge court. bdnews24 2026c's 23 Dec is the father's application for a speedy trial. **I found 7 Jan 2026 in none of the three sources listed for F-CL21 / timeline row 2026-01-07 (S-088, S-176, S-189).** | Cite BSS for 23 Dec. Find a source for 7 Jan or cut the date. Downgrade the timeline row (see Major 6). |
| §5.4 ¶3 | Das "denied involvement and asked for further investigation (Business Standard 2026b)" | BS 2026b gives only the 25 minutes and the "killer, killer" chant. Daily Star 2026a carries "sought further investigation, claiming he had no involvement". Prothom Alo 2026 has him calling himself innocent and the charge sheet defective. | Add Daily Star 2026a. |
| §5.1 ¶1 | "a supporter, himself removed by ISKCON, told BBC News…" | BBC 2024c names the supporter but does not say he was removed; that fact is in Prothom Alo 2024d and TBS (F-ISK03). | Add Prothom Alo 2024d. |
| §4 ¶8 | "On 5 August 2024 an ISKCON centre in Meherpur was vandalised and set on fire (OHCHR 2025, para. 239)" | Para 239 says "an arson attack in Meherpur on a temple of [ISKCON]" within "between 5 and 15 August". The date and the vandalism come from S-036/S-157. | Add the local source, or say "in the days after 5 August". |
| §3.1 ¶3 | "articles 8 and 12 remained in force (Kenny 2026)" | Kenny (IDEA blog) discusses the 18th Amendment route but never mentions arts 8 or 12 or secularism. | Cite the Constitution's current text (bdlaws, art. 12 present on 18 Dec 2026) for "in force", and Kenny for "no amendment enacted". |
| §3.1 ¶1 | "a fall the census report linked to out-migration and lower fertility (BBS n.d., Table P08; Prothom Alo 2022)" | RECORD F-DC22: it was the *preliminary* report that gave the reasons; Table P08 gives only shares. | "the preliminary census report linked…" |
| n1 | "rolling total of 2,010 + 132 + 258 gives 2,400 rather than the 2,442 it announced in July 2025" | No citation at all. | Daily Star 2025g carries the July 2025 announcement of 2,442; cite it, plus the source of 132 and 258 (RECORD F-DC03). |
| §5.5 ¶3 | Das "cannot eat food he has not cooked himself" (Statesman 2026) | The lawyer says Das "cannot eat just any type of food", that **a fellow inmate prepared his meals** in Chattogram, and that he has eaten only fruit in Dhaka. | Correct the paraphrase. As written it is a factual error. |
| §4 ¶5 | "The Dissent found no evidence of a communal motive in 16 of 44 deaths" | The Dissent "analyzed 16 cases" of 44, from press reports without fieldwork, found the evidence "did not establish … planned communal violence", and "has not reached a conclusion about the remaining cases". | "examined 16 of the 44 deaths from press reports and found none shown to be planned communal violence; it reached no view on the rest". |
| §4 ¶5 | "Samakal checked 296 … and found 38 of them untrue, while confirming communal violence in many others" | Samakal: 296 of 981 allegations checked in 21 districts; **135 confirmed communal**; 38 untrue. | Give 135. Omitting the one number that favours the council, in a section about selective counting, invites the charge of selectivity. The same omission is in `incident-data-comparison.csv` row C01. |
| §4 ¶3 | DRPW "lists 146 named deaths" (South Asia Times 2026) | SAT says "146 deaths"; "named" is not in the cited source. | Drop "named", or cite the source that shows it. |

I see no fabrication. The pattern is that the G6 text cites one reference per sentence while the RECORD fact rests on several. **Fix:** re-run the citation map sentence by sentence against the S-ids of each F-row, and add the missing references (BSS 2025, and any source for 7 Jan 2026).

**4. Newspaper paraphrase is quoted as if it were the actor's own words (§5.2 ¶2, §5.3 ¶2, §5.4 ¶1).**
- **'the government issued an order for filing the sedition case'**, attributed to "the state". In Daily Star 2025b this is the reporter's indirect speech ("…opposed the bail petition…, saying that the government issued an order…"), with no quotation marks in the source.
- **'as someone accused of sedition, not as a leader of a community'**, attributed to "The interim government". In Daily Star 2024d it is indirect speech by *Local Government Adviser Asif Mahmud Sajib Bhuiyan*.
- **'the killing occurred following instigation and provocation by Chinmoy'**, given as "Police allege…". Daily Star 2026a: "In the charge sheet, police said the killing occurred…", again reported speech.

Each string is verbatim from the newspaper, so the word-for-word check passes. But putting it in quotation marks after "the state told the High Court" or "Police allege" implies a direct quotation of that actor. **Fix:** either "according to The Daily Star, the additional attorneys general said the government had issued an order…" without quotation marks, or keep the marks and attribute them to the newspaper. Name the Local Government Adviser rather than "the interim government". Methods should say that press reports of court submissions are reported speech.

**5. The checkability claim in §2 is stronger than what a reader can actually do.**
- §2 says each source "was archived … and the copy read was fingerprinted with a SHA-256 checksum; 242 of the 267 sources in the evidence log have a working snapshot".
- In my verify_sample run, only 43 % of fetched snapshots match the logged hash. That is expected, because the hash is of the live copy, and the log notes this per row. But §2 and the README do not say it, and a reader will take a mismatch for tampering.
- One logged-OK snapshot (S-003) did not replay on 18 Dec.
- WGAD 47/2026 has no public copy at all (Major 2).
- The script fails on the obvious invocation and does not detect Wayback 429 pages.
- **Fix:**
  - (a) One sentence in §2 and the README: "the checksum identifies the copy read; Wayback replays of dynamic pages will usually differ, and the hash matches only where the log says 'hash = Wayback raw copy'".
  - (b) Deposit, where licences allow, the text of the primary documents the argument rests on (UN, Indian parliamentary answers, BHBCUC and HRCBM reports, WGAD 47/2026). Their hashes then become checkable.
  - (c) verify_sample.py: accept `--fetch` with no argument (default `copies/`) and `--n N`, and treat any copy whose first 3 KB contains "Too Many Requests" or "has not archived that URL" as no copy, with a retry and back-off.
  - (d) Re-save S-003 with archive.today as a second snapshot.

**6. The triangulation rule is stated well but not auditable event by event, and two rows fail it (§2 ¶2; Table 2; Supplementary S2 = `data/case-timeline.csv`).**
- In the CSV, several rows share one bundled source list that is not specific to the event. 2026-04-16, 2026-05-10 and 2026-08-02 each list the same seven sources (S-098, S-099, S-202 … S-206), some of which predate or postdate the event. So a reader cannot see which two independent sources, or which primary document, confirm each step.
- Rows 2025-12-23 and 2026-01-07 are marked CONFIRMED:
  - 23 Dec rests on BSS alone (a state news agency; Prothom Alo says only "last month"), so it is REPORTED.
  - 7 Jan has no supporting source among those listed (Major 3).
- Rows that do pass on my check (two independent outlets, or a primary document):

  | Date | Sources |
  |---|---|
  | 25 Nov 2024 | Prothom Alo, Daily Star, bdnews24 |
  | 29 Nov 2024 | DS, Prothom Alo |
  | 2 Jan 2025 | DS, bdnews24 |
  | 4 Feb 2025 | DS 2025b, bdnews24 2025a |
  | 5–6 May 2025 | DS, bdnews24 2025a |
  | 1 Jul 2025 | ANI, Prothom Alo, BSS. BSS's "June 1" is correctly logged as a source error. |
  | 25 Aug 2025 | ANI, Prothom Alo |
  | 19 Jan 2026 | TBS, DS, Prothom Alo |
  | 10 May 2026 | bdnews24 2026a, TBS |
- Table 2 marks the killing of Alif "disputed" because of his professional status. A reader skimming the table will read the killing itself as disputed. Mark it "confirmed (victim's status disputed, n4)".
- **Fix:** add a `confirming_src_ids` column per event in case-timeline.csv, with the independence reasoning, and re-grade 23 Dec and 7 Jan.

## Minor issues

1. **§5.2 ¶1**, the number of people named in the sedition FIR: the paper says 19. DS and Prothom Alo 2026 say 19 in all ("Chinmoy and 18 others"; "১৯ জনের বিরুদ্ধে"), but bdnews24 2026a says "Chinmoy and 19 others". Add this to the discrepancy list in n3.
2. **§3.1 ¶3:** RECORD F-PL07 holds the 12 Feb 2026 referendum approving the July Charter (Yes 47,225,980; No 21,960,231, revised gazette of 25 Feb 2026). The paragraph discusses the Charter and "no amendment enacted" without mentioning that voters approved it. One clause would close the gap.
3. **§5.3 ¶3:** "Police filed three cases … naming 79 people and about 1,400 unnamed others". This is supported (DS 2026a, DS 2025e). Prothom Alo 2026 and ANI say "five more cases" besides the murder case; n3 already flags the count, but say here that the four "shown arrested" cases of 6 May are three police cases plus the brother's (bdnews24 2025a).
4. **§5.1 ¶2:** "Das spoke as principal of Pundarik Dham." Prothom Alo 2024a introduces him as the Mancha's spokesperson *and* principal. Use both roles.
5. **§5.5 ¶2, "the same bench"** is correct (Justices KM Zahid Sarwar and Sheikh Abu Taher on 10 May and 2 Aug; DS 2026c, bdnews24 2026a), but name the bench once so the referent is clear. bdnews24 2026a adds that the murder bail was refused by "dismissing an earlier rule" issued on 1 Sep 2025; consider adding this to §6.1, since it is the only detail of the test applied that is publicly reported.
6. **§5.3 ¶3:** "Das was not named in the father's FIR" rests on bdnews24 alone (REPORTED), and the text attributes it correctly ("According to bdnews24"). But Table 2 marks the 29 Nov row "confirmed" while the row includes "Das not named in it". Split the row, or mark the non-naming as "reported".
7. **§4 ¶2, "our own sources":** in BHBCUC 2026 this phrase describes the Jan–Jun 2026 compilation, not the 2,963 total. Either move it or say "the 2026 part of which was compiled from…".
8. **§5.3 ¶4:** "The Chattogram District Bar Association denied obstructing his representation but admitted 'advising its members…'". The quoted words are bdnews24's, not the association's ("it admitted advising…"). This is the same issue as Major 4.
9. **§6.3 ¶1:** "some with false claims about it, including a report that his lawyer had been attacked (Business Standard 2024)". TBS reports the Jagaran Jote's denial (Ramen Roy was injured but was not Das's lawyer). The falsity rests on an interested party plus TBS's framing. "a report, denied by the Jote, that…" is safer.
10. **Reference list, deep links:**
    - ICHRRF 2026 and RRAG 2024 point to home pages although the log has the specific URLs (S-104; S-072).
    - OHCHR 2025, Lok Sabha 2024/2025, Rajya Sabha 2026, BHBCUC 2024/2026, HRCBM 2026, USCIRF 2025a/b, the General Comments and WGAD 2026 carry no URL or UN symbol link. For a paper that sells checkability, give the stable link (ODS symbol URL, sansad.in PDF, utfs.io file URL) for each.
11. **Daily Star 2024e** is dated 29 Nov 2024 in the reference list; the page shows "Published: 28 November 2024 · Updated: 29 November 2024". Use 28 Nov, or note that 29 Nov is the print date.
12. **USCIRF 2025a, p. 76:** confirmed (printed p. 76, PDF p. 80). USCIRF 2025b, p. 4: confirmed (the 2,924 figure; I also confirmed that OHCHR contains no "2,924").
13. **Evidence-log hygiene:**
    - S-022's title field reads "Factsheet: Freedom of Religion or Belief in Libya" (PDF metadata). The document is the July 2025 Bangladesh factsheet.
    - S-083 (Samakal 269972) and S-156 (269971) are easily confused. The paper cites 269971 correctly; label S-083 "not cited".
    - Q-PL06-50 has an editorial annotation inside the quotation string.
14. **Author line:** the manuscript gives `openkalki@proton.me`; the standard author line for this programme is robin@openkalki.org. Confirm which one Robin wants.
15. **Bengali sources:** use is good and, where I checked, accurate:
    - the Prothom Alo 2024a quotation is verbatim and the English rendering is faithful;
    - BBC Bangla: the Bar general secretary says Alif "was not a state law officer";
    - bdnews24 2025a: 29 April, the Monday/Tuesday "shown arrested" orders, and the 3 + 1 cases.

    Prothom Alo 2026 holds more than the paper uses: Das's in-court denial, the defence plea for discharge, and the three confessional statements that name him as instigator. The last is relevant to the "evidence, not legal possibility" point at the end of §3.2 and should at least be noted, attributed, as the prosecution's evidentiary basis.
16. **No summing across datasets:** complied with. Table 1 and `incident-data-comparison.csv` have no totals. The only arithmetic (n1; the 354 unclassified; 1,254 = 1,234 + 20) stays within one producer's figures, and I re-did it: 1,769 − (1,234 + 20 + 161) = 354; 2,184 + 522 + 257 = 2,963; 1,234 / (1,769 − 161) = 76.74 % (matches TBS's 76.74 %). One addition would help the reader: TBS shows that the 76.74 % "political" share is computed *after* removing the 161 false claims.
17. **Verified correct (for the record):**
    - **Statute and treaty quotations:** CrPC ss. 196, 497(1), 498; PC ss. 34, 107, 109, 124A, 149; Constitution arts 2A, 12, 35(3). All verbatim against bdlaws on 18 Dec 2026.
    - **Earlier chronology and counts:** 156 days; the 1,452 entries dated 5 Aug; the MEA figures (2,200 to 8 Dec 2024; 23 deaths and 152 temple attacks; about 3,100); "police investigations subsequently verified 1254 incidents".
    - **OHCHR:** paras 229, 230, 232, 239 and 262, and p. iii.
    - **Netra:** "bore clear signs…" and "lacks a methodology".
    - **2025 Press Wing statements:** 27 deaths, none communal; 71 of 645.
    - **Later case steps:** 4 of 49 witnesses; the "another 12 years" line; the gazette never issued; parole by the DC; the bail on 16 Apr 2026; 2 Aug and 6 Sep 2026.
    - **Dipu Das:** "extremely vague" and "treating this as a hate crime".
    - **Dismislab:** 60–70 houses; earliest false claims from pro-AL accounts.
    - **BHBCUC 2024:** 2,010 incidents, 1,705 families, 68 of 76.
    - **HRCBM:** 1,445; §3.2 inclusion criteria at p. 37.
    - **Literature:** Brown 2018's abstract supports the §3.2 gloss.

## Recommendation

**Major revision.** The evidence base is real and mostly sound. But the s.497/s.53A error undermines the legal mechanism at the paper's core; WGAD 47/2026 is uncheckable as things stand; and roughly one sampled citation in five needs re-pointing. That includes one unsupported date (7 Jan 2026) and one factual misstatement (the diet claim). All of this can be fixed from material already in RECORD, plus one deposit (WGAD 47/2026) and one legal correction.
