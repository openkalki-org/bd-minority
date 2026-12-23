# G8b error check — bd-minority manuscript v05

- Text checked: `[internal path]`, made with `pandoc -t plain` from `manuscript/v05/paper.md`. This was a fresh reader: I opened no other file in the paper folder.
- Date: 18 Dec 2026. The reader was a fresh PRESS subrun.
- How I checked: I recomputed every calculation in Python. I checked the law against official texts: the Bangladeshi statutes on bdlaws.minlaw.gov.bd (fetched 18 Dec 2026), the UN documents via the documents.un.org API (GC 22/32/34/35, CCPR/C/BGD/CO/1, A/RES/70/175, WGAD 40/2025, A/HRC/61/NGO/162), the UNTC ICCPR status page, the OHCHR report (Wayback raw copy) and the BLAST judgment (supremecourt.gov.bd 8 SCOB AD 1). I resolved every DOI through Crossref. I also spot-checked key press sources: bdnews24 2024b, 2026a and 2026c; Daily Star 2025b, 2026a and 2026c; TBS 2025; BBC 2026; Prothom Alo 2025c; and the Lok Sabha and Rajya Sabha PDFs.
- Not verifiable here: WGAD Opinion 47/2026. The OHCHR URL and the UN documents API both return a Cloudflare 403, and the rule bars me from the deposited copy. Also not checked: ANI 2026, Samakal, the BHBCUC and HRCBM reports, and most other news items.

## Findings

### High confidence
None. I found no high-confidence errors of fact, arithmetic or law.

### Medium confidence

**1. §6.1 (Fourth, access to counsel) — claim stronger than the evidence**
- Text: "Das had no counsel willing to appear on 3 December 2024, after the bar association's advice to its members".
- Why: the source, bdnews24 2024b, says only that "no lawyer stood for Chinmoy at his bail hearing on Dec 3". The same article names his lawyer (Subhashish Sharma). §5.3 says, correctly, "No lawyer appeared". "No counsel willing" asserts a state of mind that rests on a partisan claim (Rabindra Ghosh: "No local lawyers are willing").
- Fix: "No lawyer appeared for Das on 3 December 2024, after …".

**2. §6.1 — the High Court's reasoning is asserted without the order**
- Text: "The prosecution argued, and the High Court's later grant assumed, that the restriction also covers sedition".
- Why: §2 says "I … have not seen the bail orders". What the High Court "assumed" cannot be known without the order.
- Fix: "and nothing reported suggests the High Court's later grant disputed".

**3. §6.1, last sentence of the counsel paragraph — possible undercount of unrepresented hearings**
- Text: "here the record shows one unrepresented hearing followed by representation from January 2025".
- Why: on 11 December 2024 the Sessions Judge rejected the Dhaka lawyer's petitions for want of a vakalatnama (bdnews24 2024b). Daily Star 2025b says that on 11 December "the same court rejected his bail petition in the same case". On those reports, 11 December was a second hearing without accepted counsel.
- Fix: check S2. If 11 December holds, say "at least one unrepresented bail hearing (3 December) and a rejected attempt at representation (11 December)".

**4. §5.4 and §1/§5.5 — number of accused (internal consistency)**
- Text: "On 1 July 2025 police charged 38 people" against "accepted the charge sheet against 39 accused" and "his 38 co-accused".
- Why: the reader is not told how 38 became 39. Daily Star 2026a says the investigating officer's charge sheet implicated 39. bdnews24 2025b and 2026c say 38. Note 2 covers "the number of cases", not the number of accused.
- Fix: one clause, e.g. "38 people (39 in other reports)", or say that the naraji petition added an accused if a source shows that.

### Low confidence / minor

**5. §5.4 — day count**
- Text: "granted bail … on 30 April 2025, after 156 days in jail".
- Why: 25 Nov 2024 to 30 Apr 2025 is 156 days, but that counts from the arrest. He was sent to jail on 26 Nov, so it is 155 days in jail.
- Fix: "156 days after his arrest".

**6. Note 3 — citation key does not match the reference list**
- Text: "(BBC Bangla 2024)", but the reference list entry is "BBC News Bangla. 2024." Similarly, the text cites "bdnews24" while the list uses "bdnews24.com".
- Fix: harmonise the keys.

**7. Reference list — "USCIRF 2025b" has no 2025a**
- Fix: drop the suffix.

**8. §6.2 — paragraph pin for WGAD 40/2025**
- Text: "'deprived of liberty on discriminatory grounds, on the basis of political opinions' (WGAD 2026, paras. 104, 117, 119; WGAD 2025, para. 87)".
- Why: in 40/2025 the discriminatory-grounds finding is para. 85 ("deprived of his liberty on discriminatory grounds, on the basis of his political opinions"). Para. 87 is the finding on categories I, II, III and V. The quoted wording is presumably from 47/2026, which I could not verify.
- Fix: "WGAD 2025, paras. 85, 87".

**9. §3.1 — reference without an antecedent**
- Text: "so the party could not contest that election".
- Why: no election has been mentioned yet; the February 2026 election first appears in the next sentence.
- Fix: "the February 2026 election".

**10. §5.4 — source fit for a 2025 court step**
- Text: "the court accepted the charge sheet against 39 accused on 25 August 2025 (ANI 2026)".
- Why: ANI 2026 is a November 2026 story about the jail transfer. It may carry this background (I could not open it: 403), but a contemporaneous source would be stronger.

**11. §4 / Table 1 — BHBCUC 2026 window versus the report's title**
- Why: the text and table give the window as "5 Aug 2024–30 Jun 2026", but the reference title is "January 1 to June 30, 2026". This is fine if the report contains a cumulative table; worth confirming the page.

**12. Reference list — Daily Star 2025b date**
- Why: the reference date is 5 February 2025, but the article was published 4 February 2025 (updated 5 February) and reports a hearing on 3 February.
- Fix: optional, use 4 February.

**13. §5.2 — paraphrase of CrPC s.196**
- Why: the paraphrase "by order of, or under authority from, the government" omits "or some officer empowered in this behalf by the Government" (s.196, s.196A).
- Fix: harmless, but add "or an empowered officer" for exactness.

**14. §1 — dating "two decades" with a 2016 citation**
- Text: "tools Bangladeshi courts have recognised for two decades (Bangladesh v BLAST 2016)".
- Why: the two decades run from Saifuzzaman (56 DLR 324, 2004) and the 2003 High Court BLAST judgment, not from the 2016 citation.
- Fix: cite Saifuzzaman alongside.

**15. §6.1 — rule 111(2) paraphrase**
- Why: the rule reads "Unconvicted prisoners are presumed to be innocent and shall be treated as such". The paper writes "untried prisoners 'are presumed …'". This is acceptable because the term is outside the quotation marks, but strictly the rule says "unconvicted".

## Verified, no error found (by class)

**(1) Calculations.** All of these recompute correctly:
- 1,769 − 1,234 − 20 − 161 = 354 unclassified. TBS confirms that 76.74% = 1,234/1,608 after removing the 161 false claims.
- 1,234 + 20 = 1,254, matching the Lok Sabha 2025 wording "verified 1254 incidents".
- Samakal: 135 + 123 + 38 = 296.
- 23 + 16 = 39 at charge-framing (Daily Star 2026a).
- 5 May to 1 Jul 2025 = 57 days, about 8 weeks.
- 23 Dec 2025 + 360 days = 18 Dec 2026.
- The OHCHR mandate window (1 Jul–15 Aug 2024) is stated correctly.

**Percentages:**
- Hindus 7.96% in 2022 (final BBS national report; the preliminary figure was 7.95%) and 8.54% in 2011: correct.
- Remand share 67.4% on 1 Oct 2026, and 67.1–81.3% for the reported years 1999, 2003, 2006, 2010, 2015, 2019 and 2026 (World Prison Brief): correct.
- 73.7% (BHBCUC 2026): not verifiable without the report.

**(2) Numbers between abstract, text and tables.** These agree:
- 209/297 BNP and 68 Jamaat (BSS, TBS, Al Jazeera).
- 2,010 / 1,705, 2,963, 1,445, 146, 42 / 1 / 15, 2,200, about 3,100, 645 / 71, and 23 deaths / 152 temples (Lok Sabha AU694).

**(3) Dates and days of the week.** All court dates fall on Bangladeshi working days:
- 26 Nov 2024 Tue, 3 Dec 2024 Tue, 2 Jan 2025 Thu, 30 Apr 2025 Wed, 5 May Mon, 6 May Tue, 1 Jul Tue, 25 Aug Mon, 23 Dec 2025 Tue, 19 Jan 2026 Mon, 16 Apr Thu, 10 May 2026 Sun, 2 Aug Sun, 6 Sep Sun.
- bdnews24 2026a confirms the 10 May order was given "On Sunday" and that the rule was issued 1 Sept 2025.
- The timeline in §5 and Table 2 is internally consistent. The 14 Oct 2024 order window (15 Jul–8 Aug) does cover only part of 4–20 Aug.

**Law (bdlaws official text, read 18 Dec 2026):**
- **Penal Code:**
  - s.124A: maximum imprisonment for life; wording as paraphrased.
  - s.153A: maximum 2 years.
  - ss.34, 107, 109 ("in consequence of the abetment"), 111, 113, 120B and 149: as described.
  - s.53A(1): "transportation for life" in any other law is to be read as "imprisonment for life".
  - s.302: death or imprisonment for life.
- **CrPC:**
  - s.497(1) quote verbatim, including "transportation for life" and the proviso for the "sick or infirm"; s.497(2) correctly summarised.
  - s.498(1) quote verbatim; s.498(2) "reasonable and fair conditions" inserted by Act XI of 2026 with effect from 10 Aug 2025.
  - s.167(5)(b): 120 days, Court of Session, reasons to be recorded, and sanction time excluded — all correct.
  - s.167A: right to be heard, inserted by Act XI of 2026 with effect from 10 Aug 2025.
  - s.339C(2): 360 days from receipt for trial. (2A) "shall run consecutively", (2B) transfer does not restart the clock, (4) quote verbatim, (6)(b) absconsion after bail — all correct.
  - ss.196 and 196A: correct, subject to item 13.
- **Speedy Trial Tribunal Act 2002 (Act 28 of 2002):** s.5 (gazette transfer) and s.10(1) (90 working days, with extensions) are correct.
- **Constitution:** art. 2A quote verbatim; arts. 8 and 12 secularism; art. 35(3) "speedy and public trial"; art. 111 binding effect — all correct.
- **BLAST judgment (8 SCOB [2016] AD 1, 24 May 2016, CA 53/2004):**
  - "shown arrested in 12 different cases one after another whenever they were enlarged on bail in one case" and "passing mechanical orders on the asking of the police officers" are verbatim.
  - The Saifuzzaman facts (arrests on 25 Feb 2002 at Sudha Sadan) are at paras. 180–181.
  - The guideline quote is verbatim at pp. 123–124.

**ICCPR and UN texts:**
- **GC 35:** para. 38 quotes verbatim, including "periodic re-examination"; para. 37 quotes verbatim; para. 17 on discrimination — correct.
- **GC 34:** para. 22 "strict tests of necessity and proportionality"; para. 30 "Extreme care … crafted and applied" covering sedition laws; para. 38 "disrespect for flags and symbols" — correct.
- **GC 32:** para. 34 quote verbatim.
- **GC 22:** para. 4 on dietary regulations — correct.
- **CCPR/C/BGD/CO/1:** para. 26 quote verbatim.
- **Nelson Mandela Rules:** rules 61, 111(2) and 119(2) correct.
- **UNTC:** Bangladesh's reservation (art. 14(3)(d), trial in absentia) and its declarations (arts. 10(3), 11, 14(3)(d) legal aid, 14(6)) leave arts. 9, 18, 19, 26 and 27 untouched, so the statement is correct.
- **ICCPR:** 999 UNTS 171; adopted 16 Dec 1966; in force 23 Mar 1976 — correct.

**WGAD 40/2025:** these paragraphs are correct:
- para. 20: nine cases; "shown arrest" in six.
- para. 24: "seven to eight years".
- para. 53: "long-standing bad practices".
- para. 62: "cognizable and non-bailable" … "does not suggest an individualized determination".
- para. 76: both quotes, with a correct ellipsis.
- para. 83: "treatment has been equal …".
- para. 87: categories I, II, III and V.

**OHCHR 2025:** paras. 159, 230, 232, 234, 239, 262 and 307 and the executive-summary "100 arrests" sentence are verbatim. Note 1 is correct: the report contains no "2,924".

**Other sources:**
- A/HRC/61/NGO/162 does abbreviate the Oikyo Parishad USA as "BHBCUC".
- Lok Sabha AU4366: 2,200 up to 8 Dec 2024, sourced to "minority/human rights organisations" (no specific source named). Rajya Sabha AU2313: "about 3100".
- The Yunus/Zeteo quotes (Prothom Alo 2025c) are verbatim, and the interviewer is Mehdi Hasan.
- BBC 2026 is correct on Dipu Das: 18 Dec, 22 arrested, "treating this as a hate crime", and ASK's figures "narrower than" the government tally.
- bdnews24 2026c is correct: 4 of 49 witnesses, none cross-examined, "another 12 years", the 23 Dec 2025 application, "pending as a sessions case", and the lawyers' forum urging the government.
- Daily Star 2025b: the AAG quote is verbatim.
- Daily Star 2026a: 39 accused, ss. 302/109, 23 in custody / 16 absconding, "sought further investigation", and the charge-sheet "instigation and provocation" quote are all correct.
- Anderson et al. 2024: "generally indistinguishable" matches the abstract.

**(5) Logic.** The intent/effect distinction is held consistently throughout. The conclusions are hedged to match the evidence, apart from items 1 and 2.

**(6) Statistics.** The paper uses no inferential statistics. The Samakal sample is correctly flagged as non-random.

**(8) References.** Every in-text citation has a reference-list entry and every entry is cited; the only exceptions are key-format items 6 and 7. All 20 DOIs resolve on Crossref, with matching authors, titles, volumes and pages. Advance-online items (Chattoraj & Ranjan, Sultana, Suykens et al.) carry no volume, which is correct.
