# G8b triage: error check of manuscript v05 (bd-minority)

PRESS finisher, 18 Dec 2026. Input: [error-check-v05.md](error-check-v05.md), 15 findings (0 high, 4 medium, 11 low). Each was checked against RECORD v1.4 and the hashed stored copies (`data/evidence-log.tsv`). Fixes were applied in `manuscript/v06/paper.src.md` (log: `manuscript/v06/CHANGES.md`). RECORD went to **v1.5** for items 4, 5, 8 and 10 (precision only; no fact, number or strength changed).

| # | Finding | Verdict | Check and action |
|---|---|---|---|
| 1 | 'no counsel willing to appear on 3 December 2024' states a state of mind | **FIX** | RECORD F-CL14 has CONFIRMED 'no lawyer appeared'; 'unwilling' rests on a CLAIMED source. Now: 'No lawyer appeared for Das on 3 December 2024, after the bar association's advice to its members'. |
| 2 | 'the High Court's later grant assumed' that s. 497(1) covers sedition | **FIX** | §2 says the bail orders were not seen. Clause cut: 'The prosecution argued that the restriction also covers sedition, since …'. |
| 3 | 'one unrepresented hearing' undercounts | **FIX** | RECORD F-CL14/F-CL16, N-16, N-17: 3 Dec no lawyer; 11 Dec petitions of a Dhaka-based advocate rejected for want of a *vakalatnama*. Now: 'a hearing at which no lawyer appeared (3 December), petitions rejected for want of a *vakalatnama* (11 December), and representation from January 2025'. |
| 4 | 38 charged, 39 accepted, unexplained | **FIX** | RECORD F-CL20, N-29/N-30; S-189 and S-095 both say the court accepted 39 after the complainant's *naraji* petition. No source says who was added, so the text says only 'against 39 accused, one more than the police had named'. |
| 5 | '156 days in jail' counts from the arrest | **FIX** | 25 Nov 2024 → 30 Apr 2025 = 156 days (recomputed). Now '156 days after his arrest'. RECORD F-CL18 note. |
| 6 | 'BBC Bangla 2024' / 'bdnews24' keys do not match the reference entries | **FIX** | The BBC Bangla item now has its byline (Tanvi 2024, see bylines below); the bdnews24.com key now matches its entry ('bdnews24.com 2025b'). Fixed in `scripts/make_refs_v06.py`. |
| 7 | 'USCIRF 2025b' without 2025a | **FIX** | 2025a is not cited. Key is now 'USCIRF 2025' (text, reference list and REF-AUDIT `v06_key`). |
| 8 | WGAD 40/2025 discriminatory-grounds finding is para. 85, not 87 | **FIX** | Checked in the hashed copy (A/HRC/WGAD/2025/40, sha256 6f915dc5281c…): para. 85 'deprived of his liberty on discriminatory grounds, on the basis of his political opinions'; para. 87 is the category finding. Now 'WGAD 2025, paras. 85, 87'. RECORD v1.5 F-CL38, N-84. The quoted words remain those of 47/2026 para. 117 (Q-R23). |
| 9 | 'that election' has no antecedent | **FIX** | Now 'could not contest the February 2026 election'. |
| 10 | ANI 2026 is the only source for the 25 Aug 2025 acceptance | **FIX** | The Prothom Alo Bangla report of 19 Jan 2026 (S-189, already cited) says the same (verbatim in RECORD v1.5 F-CL20). Now cited first: (Prothom Alo 2026a; ANI 2026). |
| 11 | BHBCUC 2026 window vs the report's title | **FALSE POSITIVE** | The report presented on 27 Jul 2026 gives a 23-month comparative total for 5 Aug 2024–30 Jun 2026 (2,963 = 2,184 + 522 + 257): RECORD F-DC02, N-46, Q-PD13 (primary PD-08). |
| 12 | Daily Star 2025b dated 5 Feb, page shows 4 Feb | **FALSE POSITIVE** | The stored copy's `datePublished` is 2025-02-05T00:00:40+06:00 (Dhaka time); the 4 Feb display is the server's UTC date. All news dates in the list follow the same rule (JSON-LD `datePublished`, local time), stated in the script header. |
| 13 | s. 196 paraphrase omits the empowered officer | **FIX** | RECORD F-LAW11 has 'or some officer empowered'. Now 'by order of, or under authority from, the government or an empowered officer'. |
| 14 | 'two decades' dated by a 2016 citation | **FALSE POSITIVE** | *BLAST* 2016 affirms the 2003 High Court judgment and records the 2002 *Saifuzzaman* facts (RECORD F-LAW33, N-80). RECORD forbids citing *Saifuzzaman* directly (no legitimate copy of 56 DLR 324 reached), so the 2016 judgment is the right citation for the earlier recognition. |
| 15 | rule 111(2) says 'unconvicted', the text 'untried' | **FIX** | Same word count: 'unconvicted prisoners'. |

**Summary:** 12 FIX, 3 FALSE POSITIVE, 0 ROBIN. None of the fixes changes the argument.

## Desk item: news bylines (round 1 minor 17, open since round 1)
Every cited news item's stored copy was read for a byline (JSON-LD `author`, `meta name=author`, visible byline line; script `[internal path]`, copy in `scripts/v06/`). Personal bylines now lead the reference entry and the in-text key ([publisher] Chicago author-date):

| S-id | Was | Now |
|---|---|---|
| S-008 | BBC News 2026 | Biswas 2026 (Soutik Biswas) |
| S-031 | BBC News 2024b | Wakefield 2024 (Jacqui Wakefield) |
| S-033 | Dismislab 2026 | Abrar and Islam 2026 (visible byline 'By Ahamed Yaseer Abrar and Md. Touhidul Islam'; JSON-LD has only 'Ashraf', the uploader) |
| S-076 | BBC Bangla 2024 | Tanvi 2024 (byline জান্নাতুল তানভী, **romanised by PRESS as 'Jannatul Tanvi' — Robin to check**) |
| S-088 | bdnews24 2026c | Chowdhury 2026 (Mitoon Chowdhury) |
| S-102 | Statesman 2026 | Arora 2026 (Kamna Arora) |
| S-154 | South Asia Times 2026 | Nanda 2026 (Neeraj Nanda) |
| S-214 | Indian Express 2024 | Roy 2024 (Shubhajit Roy) |
| S-215 | BBC News 2024a | Hussain 2024 (Samira Hussain) |
| S-238 | BBC News 2024c | Ethirajan 2024 (Anbarasan Ethirajan) |

Kept outlet-as-author (desk, staff or wire credit, or none shown): Daily Star ('Staff Correspondent', 'Star Online/Digital Report'), Business Standard ('TBS Report'), Prothom Alo ('Staff/Special Correspondent', 'নিজস্ব প্রতিবেদক', 'Prothom Alo English Desk'), bdnews24.com ('Chattogram Bureau', 'Senior Correspondent', desk), Jugantor (desk), Samakal (none), Dissent ('The Dissent Desk'), ANI, BSS, ETV Bharat and The Hindu (PTI), Al Jazeera ('Al Jazeera Staff'), Indian Express 2025 and 2026 ('Express Global Desk' / none), Netra News, Amnesty International, Dacca ('The Dacca Desk'). The earlier Bhattacharya 2024 and Kenny 2026 bylines stand.
