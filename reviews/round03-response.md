# Round 3: desk-fix log (bd-minority, v04 → v05)

PRESS desk, 18 Dec 2026.

**Governing document:** [round03-decision.md](round03-decision.md), which accepted the paper for sign-off subject to desk fixes D-1 to D-26.

**Outputs:**
- **Manuscript:** `manuscript/v05/`: `paper.src.md`, `paper.md`, `paper-anon.md` and `.docx`, `title-page.md`, `paper.pdf` (DRAFT v05 footer).
- **Record:** RECORD **v1.4**, sha256 in `RECORD.sha256`; v1.3 is archived in `record-support/archive-v1.3/`.
- **Lint:** `lint/v05-*`, including `lint/v05-archive-check.txt`.

**Counts:**
- Preprint: **8,789**.
- Anonymised copy: **8,708** (8,196 in the body plus 512 words of tables after the references).
- Abstract: **198**.

All three are under the caps. To get the preprint back under 8,800, the letter's first named cut was applied: the §6.3 sentence on 'The prosecution blames the defence …' (D-word-count).

## Fix log

| D | Done | Evidence / check |
|---|---|---|
| D-1 | §4 ¶2 now carries the 'accounts given to one source', 'was not always clear' and 'witnesses to some incidents' hedges | S-055 para 234; Q-S33 |
| D-2 | 'a window that covers only part of the 4–20 August period counted by the minority council (below)' | — |
| D-3 | S-003 re-archiving **failed**, and the evidence-log row and RECORD §1 say so. Details below the table. | `lint/v05-archive-check.txt` |
| D-4 | 'sent it to the Speedy Trial Tribunal "for disposal"', in both places | S-088 |
| D-5 | 'police dispersed the crowd at about 2:50 pm and took him to jail "in another vehicle"' | S-075 |
| D-6 | Jote reply attributed to The Daily Star ('In a statement that night'). Das's words now read 'According to The Daily Star, he told the crowd: "We are not against the state and the government"'; S-075 checked, and the sentence ends there. | Q-S34, Q-S37 |
| D-7 | '(HRCBM 2026, 7, 37); the Melbourne-based …'; 'narrower than' the government's tally | — |
| D-8 | 'argued his bail and left under police escort'; 'a hearing of over an hour' | S-092, S-075 |
| D-9 | Para 38 sentence replaced as directed ('on my reading, subject to the same requirements') | — |
| D-10 | Abstract and §1 ¶4 now read 'on its terms covers sedition' / '… the sedition charge (Section 6.1)' | — |
| D-11 | Cross-references are now generated from the footnote labels by `make_tables.py`, using `{note:nX}` resolved by order of first reference. Number of cases → **note 2**; victim's status → **note 3**, in the caption and the Table 2 row. Checked in the PDF and the anonymised copy. | — |
| D-12 | §7: 'keyed to the offence's maximum penalty'; 'orders authorising his detention in further cases'; 'by the maximum penalty for the offence' | — |
| D-13 | §6.1 ¶2 'a refusal of bail under it implies that the court found reasonable grounds against the accused'. §6.1 ¶3 'the High Court re-examined bail on a rule issued in September 2025 and refused it on 10 May 2026, though I have not seen the order'. §6.3 'A refusal under section 497 implies …'. | S-098, S-202 and S-204 report no lower-court murder-bail refusals, so nothing was added. No logged source states that the 10 May refusal was under s.497, hence the conditional wording (RECORD F-BF04 v1.4 note). |
| D-14 | ', and subject to the exclusion of time lost to an accused's absconsion after bail (s. 339C(6)(b))'. This is a paraphrase; the statute reads 'the days spent on account of the absconsion of an accused after his release on bail, if any, shall not be counted'. | S-265 |
| D-15 | '90-working-day limits' | — |
| D-16 | 'as it passes the earliest possible 360-day point (about 18 December 2026)' | — |
| D-17 | §6.2 rewritten as directed | — |
| D-18 | 'with "Bangladesh Hindu Buddhist Christian Oikyo Parishad, USA, Inc.", abbreviated in the statement as "BHBCUC" (UN Human Rights Council 2026), and whose report is served from a host named for the council'. A reference for A/HRC/61/NGO/162 was added. | S-261 raw text: '…Oikyo Parishad, USA, Inc. (BHBCUC)'; Q-S35, Q-S36 |
| D-19 | 'Asked by Mehdi Hasan in a Zeteo interview'; 'is consistent with that position' | S-284 |
| D-20 | Table 1: '23 Hindu deaths; 152 attacks on Hindu temples since Aug 2024' | — |
| D-21 | Blank line inserted; the PDF now shows separate paragraphs | — |
| Optional | 'accounts mostly geolocated to India' | RECORD F-DC14 |
| D-22 | C18/C19 `publisher_type` now matches `ownership_affiliation`. 'Funding not stated in the sources read' added where blank. `data/README.md` set to data v1.4 / RECORD v1.4; the src_id range is updated to S-284. 'Das is not named in this FIR' removed from E15 (it stays in E15a). | — |
| D-23 | 'the sources themselves are not redistributed here' deleted from the repo README. Provenance is now 'obtained by the author (Robin Dey) on 18 Dec 2026 from the OHCHR website [[TODO: Robin to reconfirm before release (O-29)]]', and the same wording is used in RECORD F-DEC06 and evidence-log S-264. The title-page confirmation placeholder is kept. | the coordinating agent reports the download at 02:56Z |
| D-24 | New `v05_key` column in REF-AUDIT.tsv, filled from the v05 citation map and the institutional and literature keys: 193 of 340 rows carry a v05 key, and the others are marked '(not cited in v05)' | — |
| D-25 | `verify_sample.py`: a closing SUMMARY line (claims, sources, fetched, hash match/differs, quote MATCH/fuzzy/not found/table data); `--help` prints usage and exits; table-data rows (e.g. Q-DC22-118) are reported as 'not checkable by automatic text match'. README note: '`--fetch` needs about 50–100 MB'. Tested with `--help` and `--ids F-DC22,F-CL22`. | — |
| D-26 | RECORD v1.4: S-003 status; Q-S33–Q-S37; F-CL16 'anticipatory' wording corrected; F-BF04 murder-bail wording rule; F-DEC06 provenance wording. v1.3 archived and the sha updated. CLAIMS notes for I04, L04, Z06 and D17 cover D-10, D-13, D-16 and D-19. | — |

**D-3 in detail:**
- The logged capture `20261217231905` is listed by CDX as 200 but replays HTTP 404.
- Save Page Now GET returned HTTP 520 twice, and the SPN2 form returned no job.
- The live page re-downloaded on 18 Dec 2026 has the same sha256 as the logged hash (`8ddaba8f…`), so the live hash stands.
- archive.today needs a normal browser (O-29).
- Archive-resolution pass over all cited rows (`lint/v05-archive-check.txt`): **96 of 102 resolve**.
  - S-104 (ICHRRF) also replays 404, and SPN failed (520). The row now says 'archive failed'; the live page was re-checked and still carries both quoted phrases.
  - S-264 is deposited in the repository rather than archived.
  - S-269, S-270 and S-272 use UN ODS symbol links, which Wayback cannot capture.

## Desk verification

- **Integrity gate:** 6 BLOCK, all of them allowed placeholders (anonymised copy: 2). No number outside the record.
- **Quotation check:** 121/121 in RECORD §3, every new or changed quotation included.
- **Attribution check:** 31 news quotations match the hashed copy of the source cited next to them. The 2 'CHECK' lines are English AI renderings of Bengali originals that match.
- **Grep:** 'potential sentence', 'adding Das', 'repeated bail', 'branch' and 'puts that position' return **0** hits.
- **Note cross-references in the PDF:** note 2 and note 3, as required.

## Not done / still open

- **O-29:** Robin to reconfirm that he downloaded the WGAD 47/2026 copy, which would remove the TODO and the placeholder. archive.today snapshots of 47/2026 and of The Dacca still need a normal browser.
- **O-28, O-03, AI statement, O-02/O-33:** as listed in the decision letter.
- **Bylines:** news bylines in author-date form (round 1 minor 17), apart from Bhattacharya and the coordinating agent. Desk work for G9.
