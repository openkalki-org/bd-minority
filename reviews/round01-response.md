# Round 1: author's response and change log (bd-minority, v02 → v03)

PRESS author-side revision, 18 Dec 2026, ~04:30–05:00Z.

**Governing documents:** [round01-decision.md](round01-decision.md) (rulings R-T, R-1 to R-4; M1–M12; minors 1–17) and the four reports (E, R1, R2, R3).

**Outputs:**
- **Manuscript:**
  - [`manuscript/v03/paper.src.md`](../manuscript/v03/paper.src.md): the source.
  - `paper.md`: the preprint.
  - `paper-anon.md` / `.docx`: the journal copy.
  - `title-page.md`.
  - `paper.pdf`: the draft v03 footer.
- **Record and audit files:**
  - RECORD **v1.2**, sha256 `fe7ec3cc…e45d`. v1.1 is archived in `record-support/archive-v1.1/`.
  - CLAIMS v1.2: 164 rows.
  - REF-AUDIT, with new rows.
  - The evidence log, now S-001 to S-283.
  - `data/case-timeline.csv`, with the new columns `confirming_src_ids` and `independence_note`.
  - `data/incident-data-comparison.csv`, rows C01, C02, C17 and C19.
  - The local repository `repo/`, rebuilt. It now holds `record/primary/A-HRC-WGAD-2026-47.pdf` and an updated `verify_sample.py`.
- **Lint and gate outputs:** `lint/v03-*`.

**Length:** 8,676 counted words (abstract 197; main text, notes and tables included; references excluded). That is within the ≤ 8,800 cap, about 76 words above the 8,600 upper target. The preprint-only positionality sentences account for about 70 of those words, so the anonymised journal copy is about 8,600.

**Evidence obtained (all legitimate copies, hashed, in RECORD v1.2):**

| Item | What was checked | Source |
|---|---|---|
| Penal Code s.53A; CrPC ss.196, 196A, 497(1), 498(1)–(2), 167A, 339C | bdlaws print pages, with the Act XI of 2026 footnotes | S-266, S-265 |
| Speedy Trial Tribunal Act s.5 | — | S-120 |
| *BLAST* 2016, 8 SCOB [2016] AD 1 | Guideline (b) on pp. 123–124; paras 180–181 recording *Saifuzzaman* | S-268 (Supreme Court PDF, sha256 812af1dc…) |
| WGAD 40/2025 | Paras 20, 24, 53, 54, 62, 76, 83, 87 | S-251 |
| WGAD 47/2026 | Paras 70, 90, 92, 95, 104, 115–117, 119 | S-264 |
| GC 35 para 38 | The potential-sentence sentence and periodic re-examination | — |
| *Lubuto v Zambia* | Para 7.3, by OCR of the scanned UN PDF, checked against the page image | S-270 |
| Basic Principles on the Role of Lawyers | Principles 16–18 | S-271 (Wayback raw copy) |
| Rabat Plan of Action | Appendix para 29 | S-269 |
| CCPR/C/BGD/CO/1 | Paras 11(b) and 26 | S-272 |
| World Prison Brief | Remand share 67.4 % on 1 Oct 2026; between 67.1 % and 81.3 % in every year reported since 1999 | S-273 |
| *The Diplomat* (Bhattacharya) | — | S-070 |
| Samakal | 135/123/38 of 296, out of 981 allegations | S-156 |
| Daily Star 2024d | The bar president's account and Asif Mahmud's full statement | S-075 |
| OHCHR | Paras 159, 234, 239, 241, 261, 262 and 307, and p. iii | S-055 |
| Statesman | The diet wording | S-102 |
| Prothom Alo 2026 | Confessional statements; denial; "relieved" | S-189 |
| Virtual hearings | — | S-089, S-094 |
| 23 Dec 2025 | — | BSS, S-176 |

Every new quotation is in RECORD §3c (Q-R01 to Q-R48) and was checked against the stored copy: 48 of 48 match.

**Not found (stated as such or cut):**
- A source for 7 Jan 2026: none was found, and the date is cut.
- The date of the Hathazari shown-arrest: not found. The text now hedges.
- A legitimate copy of *Saifuzzaman* 56 DLR 324: none was found. The case is cited through *BLAST* only.
- Case law on s.339C(4): none found. The text says so.
- The AD Rules 1988 leave limitation: not verified, so not stated.
- Flag Rules coverage: not verified, so the Flag Order point is not used.

## Rulings

| Ruling | Action in v03 |
|---|---|
| **R-T (title)** | Kept. Quotation marks on 'process as punishment' are offered to Robin as optional (1-pager). |
| **R-1 ('post-2024' is long-standing)** | 'structural feature of Bangladesh's post-2024 criminal process' is deleted. §3.2 now gives the long-standing evidence: *Saifuzzaman* (2002 facts, via *BLAST* para 181), *BLAST* 2016, OHCHR 'long-standing bad practices' (para 159), WGAD 40/2025 para 53 and the World Prison Brief baseline. §6.2 and §7 call the toolkit 'long-standing and available against whoever is out of favour'. The thesis sentence is reworded in the abstract, §1 and §7: 'separate judicial and executive decisions, none shown to have aimed at sustaining the detention'. |
| **R-2 (positionality)** | The title page (journal) and a new §2 paragraph (preprint only, ANON-removed) state the known facts: Kolkata-based, no ties to ISKCON, the Jote or community organisations. They give placeholders for nationality and for party or government affiliation and contact. They add one sentence on the safeguards: the two-source rule, both versions of each disputed fact, and the open record. The disclosure statement on the title page carries a note that it stands only if R-2(b)–(c) are nil. These are **Robin items** (RECORD O-28). |
| **R-3 (§4 stays)** | (i) A bridge sentence opens §4: the MEA framed its statement on Das's arrest against 'multiple attacks …', and the political/communal binary is the one through which Das is read. (ii) Counter-evidence is now given in full (M9). (iii) §4 is about 1,040 words excluding Table 1 (target 1,100–1,200; v02 about 1,260). (iv) §4 now says explicitly that it 'shows a contested classification, not a finding of persecution'. |
| **R-4 (the WGAD reading)** | §6.2 is rewritten in three steps. (a) The same tools appear: bail refused on seriousness or offence category, a High Court bail then an Appellate Division stay (47/2026 para 90, the source's account), shown arrest in six cases (40/2025 para 20, the source's account), mass FIRs, abetment theories and delay. (b) The Working Group found categories I, II, III and V, partly through its burden-shifting rule (para 92). The paper explains why it does not import that inference. (c) Two readings are given; the second could reach Das (OHCHR para 232); the record can neither establish nor exclude it. §6.3 adds the 'toolkit is not neutral' objection. The abstract carries the wording the editor suggested. |

## MAJOR

| # | Required change | Done in v03 | Status |
|---|---|---|---|
| **M1** | Bail rule: s.497(1) with s.53A from day one | Abstract, §1 ¶4, §3.2, §6.1 and §7 now state the rule as 'offences punishable with death or imprisonment for life', and §6.1 cites Penal Code s.53A. 'Once charged with abetting murder he fell into that category' and 'governs bail before magistrates' are deleted. s.497(1) is quoted: 'appears or is brought before a Court'. s.498 adds the superior-court power. The High Court got past the restriction, so the stay is what holds the sedition case. GC 35 para 38's potential-sentence sentence is quoted. The proviso is mentioned. The periodic-review point is conceded. RECORD: F-LAW28, F-LAW31, F-LAW34; W-72 records the withdrawn v02 wording. | Closed |
| **M2** | 'Shown arrested' as a judicial act; thesis reworded | §5.4 defines the term and cites *BLAST* guideline (b) (binding under art. 111) and *Saifuzzaman* (§3.2). s.167A (with effect from Aug 2025) post-dates the orders. Both hearings were virtual (S-089, S-094). §7 asks, without asserting non-compliance, whether guideline (b) was met. On timing, the charge sheet came eight weeks later and 'the timing proves nothing either way'. The juxtaposition is removed from the abstract. Malik's 'Arrest and Remand' is not cited: its year is unconfirmed and no copy was read. | Closed (Malik optional, not used) |
| **M3** | Domestic time limits and procedure | s.339C is covered in §6.1: 360 days ending about 18 Dec 2026; (2B); (4) is 'may'; whether the tribunal counts is unknown; no case law found. s.498(2) is in §6.1 and §7. STTA ss.5 and 10: no gazette means no s.10 clock, and the missing gazette counts against steering (§6.3). The missing sedition police report is reported (§5.2, §6.1). The s.196 cognisance sequence is set out: s.196 covers s.153A and s.196A covers s.120B, and the wording is now 'the government took the decision the law reserves to it'. Hathazari: the shown-arrest date was **not found**, and §5.4 now says I cannot tell whether the sedition stay alone held him (F-CL40). | Closed, except the Hathazari date, which is hedged as unknown (O-30) |
| **M4** | WGAD comparators | Categories and the category II and V findings are reported (paras 104, 117, 119). Para 90 (the source's account) is used as the closest parallel. 'Neither charged nor tried' is corrected: no charges in the ordinary courts, plus the ICT charges recently reported (para 95). 40/2025 is added (paras 20, 53, 62, 76, 83, 87). On the killing link: the source's claim of no direct link (47/2026 para 70) is attributed to the source, against the killing at Das's hearing. The WGAD's own finding is on the speech-to-harm link (category II). | Closed |
| **M5** | Long-standing framing, baseline, case selection | R-1 is applied. The World Prison Brief baseline is in §3.2 and §6.3. §2 now gives the case-selection rationale: best documented in both languages; alone among the cases I found in combining sedition, abetment and a High Court bail followed by an Appellate Division stay; a minority defendant, which tests whether the toolkit is party- or identity-specific. §2 also says that most post-uprising cases are against Awami League-aligned people. The source's 'seven to eight years' murder-trial figure is in RECORD (Q-R20) but is **not** used in the text, for space. | Closed (the 7–8-year figure is optional) |
| **M6** | Symmetric treatment of speech | 'A separate basis …' is replaced by the symmetric sentence (§6.1). The charge sheet's instigation conduct is a §7 test. The three confessional statements (Prothom Alo, attributed) are in §5.4 and §6.3. The Rabat six-part test replaces 'I quote it so that readers can judge' and ends 'cannot decide the question'. | Closed |
| **M7** | State 'mitigations' | 'Pressure came from outside the state' is deleted. The positive duty is added (WGAD 40/2025 para 76; Basic Principles 17–18; Mandela Rules 61, 119(2), 120). The rejecting court is an organ of the state. Later representation bears on gravity. Backlog answers intent only (*Lubuto* para 7.3; GC 35 para 37), and Islam 2019 is **cut** (REF-AUDIT L38 marked CUT). The reservation and declarations are stated exactly (§6.1), and F-LAW13 and F-LAW15 are tightened. The 70-lawyers allegation stays only in §5.3, attributed to the Jote; §6.1 rests on the empty hearing and the bar's admitted advice. | Closed |
| **M8** | Case-side balance | (a) Bhattacharya 2024 is re-keyed and summarised in §5.1 (organisational lineage, VHP ties, BJP meetings, 'Jai Shree Ram' on 22 Nov, denial of RSS/BJP links), with what it does and does not mean. The abstract now uses the organisational title. (b) The bar president's eyewitness-based account is given, and the protesters' flower pots and brick chips added. (c) The state's full sentence is given as the Daily Star's reported speech. 'Press summaries of the FIR do not report …' is used. The FIR's 120B/109/34 theory is linked to §3.2. (d) Asif Mahmud is named and his direct statement quoted. (e) The scope of the government-statement search is explained (§3.1). | Closed |
| **M9** | Counts-side balance | Samakal: 135/123/38 of 296 out of 981, non-random, with the missing Muslim Awami League victims and the officer's reply (AI translation). 'Minimise' and 'over-include' are now based on numbers, as 'undercounts' and 'overcounts' with stated figures. The Dissent wording is corrected. Table 1: C02 is reworded and a Samakal row (C17) added. MEA 1,254: the insinuation is dropped; the problem is the omitted split. OHCHR: the whole p. iii sentence, para 234 and the 14 Oct order (para 262). The police arrest figures are given as claims. Nandipara (para 239) replaces Meherpur. 'Named' is dropped from DRPW. | Closed |
| **M10** | Citation accuracy and reported speech | R2's table is applied:<br>• BSS for 23 Dec, re-described as magistrate to Sessions court.<br>• **7 Jan cut** (W-69).<br>• Daily Star 2026a for the denial.<br>• Prothom Alo 2024d for the supporter's removal.<br>• The Constitution's text for 'in force' and Kenny only for 'no amendment'.<br>• The 'preliminary' census report.<br>• Daily Star 2025f (S-027) for the 2,442 in n1, with Prothom Alo 2025c for 132/258.<br>• Diet corrected (W-68).<br>• 'Our own sources' dropped.<br>Reported speech: the state's sentence, the bar association and Asif Mahmud's first line are now attributed to the newspaper without quotation marks or as 'in The Daily Star's words'; the charge-sheet line reads 'according to The Daily Star, the charge sheet says'. §2 adds the reported-speech rule. Table 2: Alif row now reads 'confirmed (victim's status disputed, n. 4)'; 29 Nov split (E15/E15a). The FIR count 19 vs 20 is in the S2 CSV (E07). Business Standard 2024 now reads 'a report, denied by the Jote'. A sentence-by-sentence attribution check found every news quotation in the hashed copy of the source cited next to it (lint/v03-quote-attribution.txt; the 2 'CHECK' lines are English AI translations of Bengali quotations whose originals do match). | Closed |
| **M11** | Verifiability | (a) The 47/2026 PDF is deposited at `repo/record/primary/` with SHA256SUMS. The ODS check on 18 Dec ~04:40Z found it not yet issued. archive.today **not done**, as container submission returns no capture (O-29, needs a normal browser). (b) Provenance corrected: 'downloaded by Robin Dey on 18 Dec 2026 from OHCHR, hashed' (F-DEC06, S-264, README). (c) Hash-versus-Wayback sentence added in §2 and the README. (d) `confirming_src_ids` and `independence_note` added for all 41 rows. E28 regraded REPORTED; E29 'UNSUPPORTED (do not use)'. (e) `verify_sample.py` now accepts `--n N`, `--fetch` without a directory (default `./copies`) and 429/error pages (detected, retried with back-off, reported as 'no copy'), and explains hash mismatches. Tested with `--n 1 --fetch`. (f) S-003: an existing Wayback capture was found through the availability API; archive.today submission failed from the container (O-29). (g) Stable links added for OHCHR, sansad, BHBCUC, HRCBM, USCIRF, the GCs, both WGAD opinions, ICHRRF and RRAG deep links, and the new UN documents. | Closed, except the archive.today snapshots (O-29, human browser) and an ODS recheck at release |
| **M12** | Rhetoric and rhythm | 'A man convicted of nothing' now appears once (§6.3). The last sentence is now 'how much of the cost to Das, whatever the verdict, the process itself has already imposed'. Feeley is framed as effects of process only (§1, §3.2). The flagged aphorisms are merged ('That warning frames…', 'Independent journalism cuts both ways', 'Four cautions apply', 'The record cannot carry a stronger claim', 'None of these is unusual…'). The count-led enumerations are reduced ('three contributions', 'four cautions' and 'four kinds' are gone). Footnote 3 is one sentence. ai-ism-check: human-like (−1.38). | Largely closed. 'Delay is the second concern … Third … Fourth' remains in §6.1 as a deliberate signpost. |

## MINOR

| # | Item | Action |
|---|---|---|
| 1 | Abstract | M1, M2, R-4 and M8(a) applied; 197 words. 'Held … since' to be updated at submission (O-02). |
| 2 | Name the High Court bench; the rule | Justices KM Zahid Sarwar and Sheikh Abu Taher named once (§5.5); the discharged rule of Sep 2025 noted. |
| 3 | Flag Order art. 4A | **Not used.** Flag Rules coverage was not verified. The s.153A two-year maximum is used instead (verified, F-LAW39). |
| 4 | Comparative sedition (*Kedar Nath*, etc.) | Not added (optional; words). |
| 5 | CCPR/C/BGD/CO/1 | Verified. Para 26 is quoted in §6.1. Para 11(b) is in RECORD (not used). |
| 6 | Non-discrimination | Named in §6.1 (arts 2(1) and 26; GC 35 para 17); the record cannot meet it. |
| 7 | Mandela Rules 119(2) and 120 | Added in §6.1. |
| 8 | WGAD needs no treaty consent | Added in §5.5. |
| 9 | AD Rules leave limitation | Not verified, not stated (O-31). |
| 10 | Joseph & Castan; HRW 'After the Monsoon Revolution'; Body of Principles | Not added (unverified or optional; words). |
| 11 | Charter referendum | One clause added (§3.1). |
| 12 | Both roles in Prothom Alo 2024a; date of Daily Star 2024e | Both roles given (§5.1). Daily Star 2024e dated 28 Nov 2024 in the references. |
| 13 | Absconders | '23 in custody, 16 absconding' (§5.4); 'sixteen co-accused remain at large' (§6.1). |
| 14 | Dipu Das: arrests and compensation; Yunus's 'no anti-Hindu violence' | 22 arrests (§4). Yunus's 'there's no anti-Hindu violence' / 'fake news' given alongside 'political, not religious'. Compensation is in RECORD but cut for length. |
| 15 | Evidence-log hygiene | S-022 title fixed. S-083 marked 'not cited'. The annotation is removed from the Q-PL06-50 string. |
| 16 | TBS 76.74 % computed after removing the 161 | Not added to the text (the percentage is not used). It stays in RECORD and the CSV. |
| 17 | Bylines | *The Diplomat* re-keyed to Bhattacharya 2024. **Other news bylines not yet checked**, an open item for v04/G9. |

## DROPPED items (the editor's rulings): accepted

Not acted on: the email (a fixed point), the title change, cutting §4 to one paragraph, abandoning the comparator, the NGO baselines of 47 and 302 (left in S1), the Feeley cost-versus-sentence comparison, and the script fixes as a paper issue (done as repo hygiene).

## Items for Robin (release-blocking; carried to G9/G10)

**1. Positionality (R-2, O-28):**
- nationality;
- any party or government affiliation, or none;
- contact with Das, his lawyers or supporters, or the complainant's side, or none;
- whether to state religious identity (optional).

**2. The AI statement:** 'read, checked and revised the final text' must be true before release. For the journal, it must reflect real revision by Robin.

**3. Translations:** check the Bengali translations (O-03). That now includes Q-R36, Q-R41 and the Samakal figures.

**4. Two small archiving tasks (O-29):**
- open and archive.today the 47/2026 OHCHR URL and S-003 from a normal browser;
- confirm that the provenance wording ('downloaded by Robin Dey on 18 Dec 2026') is accurate.

**5. The contributor note:** confirm its content. Also optional: put 'process as punishment' in quotation marks in the title.
