---
title: 'Supplementary File S2. The full case chronology: the detention of Chinmoy Krishna Das, 2024–2026'
lang: en-GB
---

Supplementary material to Robin Dey, 'Process as Punishment: Sedition, Abetment Liability and the Detention of Chinmoy Krishna Das in Bangladesh, 2024–2026' (preprint, December 2026). OpenKalki, Kolkata, India. Licence: CC BY 4.0 (our text and data; quoted third-party text remains its owners').

Charges are charges, not findings: every accused person is presumed innocent. Each event carries its status under the paper's two-source rule and the sources that decide it; for disputed events both versions are given with their sources. Table 2 of the paper is a short extract. Machine-readable copy: `S2-case-timeline.csv`.

## Status scale

- **CONFIRMED** — at least two independent reputable sources, or one primary document.
- **REPORTED** — one reputable source.
- **CLAIMED** — a party, advocacy group, official or lawyer speaking for their own side.
- **DISPUTED** — reputable sources disagree; `version_a` and `version_b` give both, with their sources in brackets.
Indian outlets carrying the same ANI/IANS/PTI wire count as one source. A government relaying NGO figures does not make them independent.

## Codebook

| column | meaning |
|---|---|
| event_id | E01 … E40 (chronological; E15a added in v1.2). |
| date | ISO date (YYYY-MM-DD, or YYYY-MM for month precision; `2024-10-30/31` = overnight). |
| date_precision | day / night / month / approx; times of day where reported. |
| event | What happened, written neutrally; allegations are attributed. Charges are charges, not findings: everyone accused is presumed innocent. |
| status | CONFIRMED / REPORTED / CLAIMED / DISPUTED (see above). `CONFIRMED (victim's status DISPUTED, D-02)` = the event is confirmed, one detail is disputed. `UNSUPPORTED (do not use)` = a date or detail we could not find in any source (kept for the audit trail; v1.2: E29). |
| version_a, version_b | For DISPUTED (and some CLAIMED) rows: the two accounts, each with its sources. |
| record_fact_ids | Fact ids in the paper's frozen record (RECORD.md §2). |
| src_ids | Sources (evidence-log S-ids), main source first. |
| urls, archive_urls | Same order as src_ids, separated by ` | `. |
| confirming_src_ids | (v1.2) The sources that carry this specific event and decide its status under the two-source rule: two independent reputable outlets, or one primary document. `src_ids` may list more (background or later reports). |
| independence_note | (v1.2) Why the confirming sources count as independent, or why the event is only REPORTED/CLAIMED. Wire copies count once; a government relaying NGO figures does not make them independent. |
Private individuals are not named except where already widely named in reputable reporting in a public role (judges, lawyers on record, officials) or as the victim of the killing at the centre of the case.

## Events

### E01. 2024-08-05 (day)

Prime Minister Sheikh Hasina resigns and leaves for India after the student-led uprising

- **Status:** CONFIRMED
- **Confirming sources:** S-107; S-215
- **Independence:** Al Jazeera and BBC: two independent international outlets
- **All sources:** S-107 | S-215
- **Record ids:** F-PL01
- **Archived copies:** <https://web.archive.org/web/20261218002727/https://www.aljazeera.com/news/2024/8/8/muhammad-yunus-takes-oath-as-head-of-bangladeshs-interim-government>; <https://web.archive.org/web/20261218002434/https://www.bbc.com/news/articles/clyg7we8xvno>

### E02. 2024-08-05 (day)

An ISKCON centre (rented, per ISKCON) in Meherpur town is vandalised and set on fire; perpetrators not established

- **Status:** CONFIRMED
- **Confirming sources:** S-055 (para 239: arson, 5–15 Aug window); S-036; S-157
- **Independence:** OHCHR primary report gives the arson within 5–15 Aug; the 5 Aug date and the vandalism rest on local Bangladeshi press (S-036, S-157) and ISKCON (S-035, interested party)
- **All sources:** S-035 | S-036 | S-055 | S-157
- **Record ids:** F-DC16
- **Archived copies:** <https://web.archive.org/web/20251127083455/https://www.indiatoday.in/world/story/bangladesh-unrest-iskcon-temple-vandalised-idols-burnt-hindu-temples-attacked-2577570-2024-08-06>; <https://web.archive.org/web/20261217233518/https://sobarsongbad.com/meherpur-jela-jateeztabadee-ainjeebee-foramer-iskn-mndir-pridrsn>; <https://web.archive.org/web/20261027104615/https://www.ohchr.org/sites/default/files/documents/countries/bangladesh/ohchr-fftb-hr-violations-bd.pdf>; <https://web.archive.org/web/20241130125624/https://www.jaijaidinbd.com/wholecountry/482342>

### E03. 2024-08-08 (day)

Muhammad Yunus sworn in as Chief Adviser of the interim government

- **Status:** CONFIRMED
- **Confirming sources:** S-107; S-215
- **Independence:** two independent international outlets
- **All sources:** S-107 | S-215
- **Record ids:** F-PL01
- **Archived copies:** <https://web.archive.org/web/20261218002727/https://www.aljazeera.com/news/2024/8/8/muhammad-yunus-takes-oath-as-head-of-bangladeshs-interim-government>; <https://web.archive.org/web/20261218002434/https://www.bbc.com/news/articles/clyg7we8xvno>

### E04. 2024-07 (month)

ISKCON Bangladesh says it expelled Chinmoy Krishna Das for breach of organisational discipline (ISKCON's account, given 28 Nov 2024; disputed by a supporter)

- **Status:** CLAIMED
- **Version A:** ISKCON Bangladesh: expelled July 2024 for breach of discipline
- **Version B:** A supporter (himself removed by ISKCON) to BBC: allegations false; internal feud
- **Confirming sources:** S-067; S-182
- **Independence:** ISKCON Bangladesh's own statement as reported by Prothom Alo and TBS: confirmed only as what ISKCON says (CLAIMED)
- **All sources:** S-067 | S-182 | S-240 | S-238
- **Record ids:** F-CL01 | F-ISK03 | F-ISK07
- **Archived copies:** <https://web.archive.org/web/20261217231816/https://en.prothomalo.com/bangladesh/bc6rml14ek>; <https://web.archive.org/web/20261218002939/https://www.tbsnews.net/bangladesh/not-involved-any-conflict-chinmoys-actions-completely-personal-iskcon-1004701>; <https://web.archive.org/web/20260217060434/https://bangladeshtoday.net/bangladesh/2024/11/28/54333>; <https://web.archive.org/web/20261218004829/https://www.bbc.com/news/articles/ceql54yxy89o>

### E05. 2024-10-03 (day)

ISKCON Bangladesh states that Das is not its spokesperson (as described by ISKCON on 28 Nov 2024; original text not seen)

- **Status:** CLAIMED
- **Confirming sources:** S-067; S-182
- **Independence:** ISKCON's description of its own 3 Oct statement (text not seen): CLAIMED
- **All sources:** S-067 | S-182 | S-240
- **Record ids:** F-ISK04
- **Archived copies:** <https://web.archive.org/web/20261217231816/https://en.prothomalo.com/bangladesh/bc6rml14ek>; <https://web.archive.org/web/20261218002939/https://www.tbsnews.net/bangladesh/not-involved-any-conflict-chinmoys-actions-completely-personal-iskcon-1004701>; <https://web.archive.org/web/20260217060434/https://bangladeshtoday.net/bangladesh/2024/11/28/54333>

### E06. 2024-10-25 (day)

Bangladesh Sanatan Jagaran Mancha rally at Laldighi Maidan, Chattogram, behind an eight-point demand; Das, as spokesperson, announces a long march

- **Status:** DISPUTED
- **Version A:** crowd: thousands (Prothom Alo Bangla; AI translation of the Bengali, not a quotation)
- **Version B:** crowd: lakhs (bdnews24 Bangla; AI translation of the Bengali, not a quotation)
- **Confirming sources:** S-071; S-183; S-184
- **Independence:** Daily Star, Prothom Alo (Bangla), Indian Express: independent; crowd size disputed (thousands vs lakhs)
- **All sources:** S-071 | S-183 | S-184
- **Record ids:** F-CL03 | F-CL35
- **Archived copies:** <https://web.archive.org/web/20261218000339/https://www.thedailystar.net/news/bangladesh/news/hindus-announce-march-dhaka-8-demands-3736671>; <https://web.archive.org/web/20261218000531/https://www.prothomalo.com/bangladesh/district/jp9q1zmewi>; <https://web.archive.org/web/20261218002744/https://www.newindianexpress.com/world/2024/Oct/26/hindus-in-bangladesh-stage-major-rally-in-chittagong-demanding-minority-rights>

### E07. 2024-10-30/31 (night)

Sedition case (Penal Code ss.120B/124A/153A/109/34 as reported) filed at Kotwali PS, Chattogram, by a local BNP ward official (later expelled or relieved of his post by the BNP) against 19 named people incl. Das, alleging a saffron flag was placed above the national flag at the New Market roundabout on 25 Oct

- **Status:** DISPUTED
- **Version A:** filed late night Wed 30 Oct (contemporaneous Bengali reports)
- **Version B:** filed 31 Oct (later court-based reports)
- **Confirming sources:** S-185; S-187; S-186; S-188
- **Independence:** bdnews24 Bangla, Jugantor, Prothom Alo Bangla, Dhaka Post: independent Bangladeshi outlets; filing date disputed (night of 30–31 Oct); named accused 19 (most) vs 'Chinmoy and 19 others' (bdnews24 2026)
- **All sources:** S-068 | S-185 | S-186 | S-187 | S-188 | S-189 | S-072
- **Record ids:** F-CL04 | F-CL05
- **Archived copies:** <https://web.archive.org/web/20261218000240/https://www.thedailystar.net/news/bangladesh/news/disrespecting-natl-flag-withdraw-case-72hrs-or-face-tough-programme-3741476>; <https://web.archive.org/web/20261218000512/https://bangla.bdnews24.com/ctg/fabcf4fdaea5>; <https://web.archive.org/web/20261218000651/https://www.prothomalo.com/bangladesh/district/nm4ac0ctts>; <https://web.archive.org/web/20250306180505/https://www.jugantor.com/country-news/872526>; <https://web.archive.org/web/20261218000810/https://www.dhakapost.com/national/319306>; <https://web.archive.org/web/20261218000409/https://www.prothomalo.com/bangladesh/district/yo1e860cwt>; <https://web.archive.org/web/20261217232009/https://www.rightsrisks.org/press-release/press-release-complaint-filed-with-the-un-working-group-on-arbitrary-detention-against-arbitrary-detention-iskcon-leader-chinmoy-brahmachari-by-bangladesh-govt/>

### E08. 2024-11-17 (approx)

Mancha and Sammilito Sankhaloghu Jote merge into the Bangladesh Sammilito Sanatani Jagaran Jote; Das made spokesperson

- **Status:** REPORTED
- **Confirming sources:** S-070; S-069
- **Independence:** The Diplomat (merger ~17 Nov) and Prothom Alo (joint programmes): date rests on one outlet
- **All sources:** S-069 | S-070 | S-076
- **Record ids:** F-CL02
- **Archived copies:** <https://web.archive.org/web/20261218000305/https://en.prothomalo.com/bangladesh/zoo5awlmfd>; <https://web.archive.org/web/20261217231916/https://thediplomat.com/2024/12/the-rise-of-the-bjps-hindutva-ideology-in-bangladesh/>; <https://web.archive.org/web/20261218000936/https://www.bbc.com/bengali/articles/ckglqk5zpyeo>

### E09. 2024-11-25 (day)

Das detained by Dhaka Metropolitan Police Detective Branch at Hazrat Shahjalal International Airport in the sedition case

- **Status:** CONFIRMED
- **Confirming sources:** S-069; S-190; S-191
- **Independence:** Prothom Alo, Daily Star, bdnews24 Bangla: independent
- **All sources:** S-069 | S-190 | S-191
- **Record ids:** F-CL08
- **Archived copies:** <https://web.archive.org/web/20261218000305/https://en.prothomalo.com/bangladesh/zoo5awlmfd>; <https://web.archive.org/web/20251226223700/https://www.thedailystar.net/news/bangladesh/crime-justice/news/ex-iskcon-leader-arrested-hsia-3761491>; <https://web.archive.org/web/20261218000334/https://bangla.bdnews24.com/ctg/isoctbn4bv>

### E10. 2024-11-26 (day (~12:30))

Chattogram Metropolitan Magistrate refuses bail and sends Das to jail

- **Status:** CONFIRMED
- **Confirming sources:** S-075; S-087; S-076
- **Independence:** Daily Star, Prothom Alo, BBC Bangla: independent
- **All sources:** S-075 | S-076 | S-087
- **Record ids:** F-CL09
- **Archived copies:** <https://web.archive.org/web/20261217232113/https://www.thedailystar.net/news/bangladesh/news/arrest-chinmoy-lawyer-killed-amid-clashes-chattogram-3762226>; <https://web.archive.org/web/20261218000936/https://www.bbc.com/bengali/articles/ckglqk5zpyeo>; <https://web.archive.org/web/20261218001126/https://en.prothomalo.com/bangladesh/local-news/0x3gwj9u4m>

### E11. 2024-11-26 (day (~14:45-16:00))

Supporters block the prison van; police and BGB disperse them; clashes follow; Advocate Saiful Islam Alif is killed near the court. Das is in custody throughout; reports indicate he had been removed from the scene before the attack

- **Status:** CONFIRMED (victim's status DISPUTED, D-02)
- **Version A:** Alif described as "assistant public prosecutor" (early reports)
- **Version B:** Alif was not a state law officer (Chattogram Bar general secretary to BBC Bangla)
- **Confirming sources:** S-075; S-087; S-076; S-096; S-097
- **Independence:** killing and place: Daily Star, Prothom Alo, BBC Bangla (independent) → CONFIRMED; disputed item = the victim's professional status only (D-02)
- **All sources:** S-075 | S-076 | S-087 | S-191 | S-088 | S-189
- **Record ids:** F-CL10 | F-CL11
- **Archived copies:** <https://web.archive.org/web/20261217232113/https://www.thedailystar.net/news/bangladesh/news/arrest-chinmoy-lawyer-killed-amid-clashes-chattogram-3762226>; <https://web.archive.org/web/20261218000936/https://www.bbc.com/bengali/articles/ckglqk5zpyeo>; <https://web.archive.org/web/20261218001126/https://en.prothomalo.com/bangladesh/local-news/0x3gwj9u4m>; <https://web.archive.org/web/20261218000334/https://bangla.bdnews24.com/ctg/isoctbn4bv>; <https://web.archive.org/web/20261217232220/https://bdnews24.com/bangladesh/qm6f8j849o>; <https://web.archive.org/web/20261218000409/https://www.prothomalo.com/bangladesh/district/yo1e860cwt>

### E12. 2024-11-26 (day)

India's MEA expresses "deep concern" at the arrest and bail denial; Bangladesh's MOFA replies the statement misrepresents facts and that the judiciary is independent

- **Status:** CONFIRMED
- **Confirming sources:** S-106; S-214
- **Independence:** Daily Star and Indian Express each quote both ministries' statements
- **All sources:** S-106 | S-214
- **Record ids:** F-CL32
- **Archived copies:** <https://web.archive.org/web/20261218002537/https://www.thedailystar.net/news/bangladesh/diplomacy/news/indias-statement-contrary-spirit-friendship-3762346>; <https://web.archive.org/web/20261218003112/https://indianexpress.com/article/india/bangladesh-chinmoy-krishna-das-arrest-mea-reaction-9691221/>

### E13. 2024-11-28 (day)

High Court declines to pass a suo motu order banning ISKCON, citing government steps (plea raised 27 Nov by one Supreme Court lawyer)

- **Status:** CONFIRMED
- **Confirming sources:** S-090; S-192
- **Independence:** Daily Star and BSS
- **All sources:** S-090 | S-192
- **Record ids:** F-CL13
- **Archived copies:** <https://web.archive.org/web/20261218001228/https://www.thedailystar.net/news/bangladesh/news/hc-refuses-order-ban-iskcon-3763616>; <https://web.archive.org/web/20241211190033/https://www.bssnews.net/news-flash/226937>

### E14. 2024-11-28 (day)

ISKCON Bangladesh press briefing distances the organisation from Das and from "the ongoing movement"

- **Status:** CONFIRMED
- **Confirming sources:** S-067; S-182; S-240
- **Independence:** three outlets report the same briefing (attributed to ISKCON)
- **All sources:** S-067 | S-182 | S-240
- **Record ids:** F-ISK05
- **Archived copies:** <https://web.archive.org/web/20261217231816/https://en.prothomalo.com/bangladesh/bc6rml14ek>; <https://web.archive.org/web/20261218002939/https://www.tbsnews.net/bangladesh/not-involved-any-conflict-chinmoys-actions-completely-personal-iskcon-1004701>; <https://web.archive.org/web/20260217060434/https://bangladeshtoday.net/bangladesh/2024/11/28/54333>

### E15. 2024-11-29 (day)

Alif's father files the murder case (31 named)

- **Status:** CONFIRMED
- **Confirming sources:** S-089; S-189
- **Independence:** filing and 31 named: Daily Star, Prothom Alo (independent) → CONFIRMED. 'Das not named in the father's FIR' rests on bdnews24 Bangla (S-191) alone → REPORTED (row E15a)
- **All sources:** S-089 | S-189 | S-191
- **Record ids:** F-CL12
- **Archived copies:** <https://web.archive.org/web/20261218001157/https://www.thedailystar.net/news/bangladesh/crime-justice/news/chinmoy-das-shown-arrested-advocate-alif-murder-case-3887151>; <https://web.archive.org/web/20261218000409/https://www.prothomalo.com/bangladesh/district/yo1e860cwt>; <https://web.archive.org/web/20261218000334/https://bangla.bdnews24.com/ctg/isoctbn4bv>

### E15a. 2024-11-29 (day)

Das is not named in Alif's father's FIR; police later made him prime accused in the investigation report

- **Status:** REPORTED
- **Confirming sources:** S-191
- **Independence:** bdnews24 Bangla only (consistent with Prothom Alo Bangla: made accused as instigator, S-189)
- **All sources:** S-191
- **Record ids:** F-CL12
- **Archived copies:** <https://web.archive.org/web/20261218001157/https://www.thedailystar.net/news/bangladesh/crime-justice/news/chinmoy-das-shown-arrested-advocate-alif-murder-case-3887151>; <https://web.archive.org/web/20261218000409/https://www.prothomalo.com/bangladesh/district/yo1e860cwt>; <https://web.archive.org/web/20261218000334/https://bangla.bdnews24.com/ctg/isoctbn4bv>

### E16. 2024-12-03 (day)

No lawyer appears for Das at the bail hearing; Chattogram District Bar Association admits advising members not to take part in hearings related to the case

- **Status:** CONFIRMED
- **Confirming sources:** S-091; S-194; S-195
- **Independence:** bdnews24, TBS: independent; the bar association's admitted advice is bdnews24's reported speech
- **All sources:** S-091 | S-092 | S-193 | S-194 | S-195
- **Record ids:** F-CL14
- **Archived copies:** <https://web.archive.org/web/20261217232419/https://bdnews24.com/bangladesh/b5152e63db59>; <https://web.archive.org/web/20261218001428/https://www.thedailystar.net/news/bangladesh/crime-justice/news/ctg-court-denies-bail-chinmoy-3790036>; <https://web.archive.org/web/20261218001217/https://www.thedailystar.net/news/bangladesh/crime-justice/news/court-asks-hc-lawyer-bring-local-counsel-ctg-defend-chinmoy-3774546>; <https://web.archive.org/web/20251003015300/https://www.tbsnews.net/bangladesh/court/chinmoys-bail-hearing-rescheduled-2-jan-1008636>; <https://web.archive.org/web/20261218001059/https://bdnews24.com/bangladesh/0d8e70027925>

### E17. 2024-12-11 (day)

Metropolitan Sessions Judge rejects petitions by a Dhaka-based senior advocate for lack of a vakalatnama; the advocate alleges harassment

- **Status:** CONFIRMED
- **Confirming sources:** S-091; S-193
- **Independence:** bdnews24 and Daily Star: independent
- **All sources:** S-091 | S-092 | S-193 | S-194 | S-195 | S-198
- **Record ids:** F-CL14 | F-CL16
- **Archived copies:** <https://web.archive.org/web/20261217232419/https://bdnews24.com/bangladesh/b5152e63db59>; <https://web.archive.org/web/20261218001428/https://www.thedailystar.net/news/bangladesh/crime-justice/news/ctg-court-denies-bail-chinmoy-3790036>; <https://web.archive.org/web/20261218001217/https://www.thedailystar.net/news/bangladesh/crime-justice/news/court-asks-hc-lawyer-bring-local-counsel-ctg-defend-chinmoy-3774546>; <https://web.archive.org/web/20251003015300/https://www.tbsnews.net/bangladesh/court/chinmoys-bail-hearing-rescheduled-2-jan-1008636>; <https://web.archive.org/web/20261218001059/https://bdnews24.com/bangladesh/0d8e70027925>; <https://web.archive.org/web/20261218000453/https://bangla.bdnews24.com/bangladesh/0529143207d3>

### E18. 2025-01-02 (day)

Metropolitan Sessions Judge refuses bail after hearing an 11-lawyer defence team

- **Status:** CONFIRMED
- **Confirming sources:** S-092; S-198
- **Independence:** Daily Star, bdnews24 Bangla: independent
- **All sources:** S-092 | S-198 | S-091 | S-193 | S-194 | S-195
- **Record ids:** F-CL16 | F-CL14
- **Archived copies:** <https://web.archive.org/web/20261218001428/https://www.thedailystar.net/news/bangladesh/crime-justice/news/ctg-court-denies-bail-chinmoy-3790036>; <https://web.archive.org/web/20261218000453/https://bangla.bdnews24.com/bangladesh/0529143207d3>; <https://web.archive.org/web/20261217232419/https://bdnews24.com/bangladesh/b5152e63db59>; <https://web.archive.org/web/20261218001217/https://www.thedailystar.net/news/bangladesh/crime-justice/news/court-asks-hc-lawyer-bring-local-counsel-ctg-defend-chinmoy-3774546>; <https://web.archive.org/web/20251003015300/https://www.tbsnews.net/bangladesh/court/chinmoys-bail-hearing-rescheduled-2-jan-1008636>; <https://web.archive.org/web/20261218001059/https://bdnews24.com/bangladesh/0d8e70027925>

### E19. 2025-01-11 (day)

Chief Adviser's Press Wing publishes a police review of BHBCUC allegations: of 1,769, 1,234 "political", 20 communal, 161 false (government claim)

- **Status:** CLAIMED
- **Confirming sources:** S-025; S-026
- **Independence:** TBS and Indian Express quote the Press Wing statement: confirmed as the government's claim (CLAIMED)
- **All sources:** S-026 | S-216 | S-025 | S-055
- **Record ids:** F-PL03 | F-DC11
- **Archived copies:** <https://web.archive.org/web/20261217233010/https://indianexpress.com/article/news-today/most-of-attacks-on-minorities-political-bangladesh-police-9773911/>; <https://web.archive.org/web/20261218002624/https://www.tribuneindia.com/news/world/majority-of-attacks-on-minorities-not-of-communal-nature-bangla-police/>; <https://web.archive.org/web/20261217232815/https://www.tbsnews.net/bangladesh/7674-minority-attacks-political-nature-124-communal-police-report-1040601>; <https://web.archive.org/web/20261027104615/https://www.ohchr.org/sites/default/files/documents/countries/bangladesh/ohchr-fftb-hr-violations-bd.pdf>

### E20. 2025-02-04 (day)

High Court issues a rule on bail in the sedition case

- **Status:** CONFIRMED
- **Confirming sources:** S-073; S-198
- **Independence:** Daily Star, bdnews24 Bangla
- **All sources:** S-073 | S-198
- **Record ids:** F-CL17
- **Archived copies:** <https://web.archive.org/web/20261218000811/https://www.thedailystar.net/news/bangladesh/crime-justice/news/hc-rejects-chinmoys-bail-petition-3815896>; <https://web.archive.org/web/20261218000453/https://bangla.bdnews24.com/bangladesh/0529143207d3>

### E21. 2025-02-12 (day)

OHCHR fact-finding report published: attacks on minorities driven by "different and often intersecting motives"

- **Status:** CONFIRMED
- **Confirming sources:** S-055; S-084
- **Independence:** primary OHCHR report and press release
- **All sources:** S-055 | S-084 | S-023 | S-024
- **Record ids:** F-PL10 | F-DC10
- **Archived copies:** <https://web.archive.org/web/20261027104615/https://www.ohchr.org/sites/default/files/documents/countries/bangladesh/ohchr-fftb-hr-violations-bd.pdf>; <https://web.archive.org/web/20261217235014/https://www.ohchr.org/en/press-releases/2025/02/bangladesh-un-report-finds-brutal-systematic-repression-protests-calls>; <https://web.archive.org/web/20261101074602/https://www.ohchr.org/en/documents/country-reports/ohchr-fact-finding-report-human-rights-violations-and-abuses-related>; <https://web.archive.org/web/20260211182431/https://www.tbsnews.net/bangladesh/attacks-hindu-ahmadiyya-cht-communities-mostly-centred-political-affiliation-suppression>

### E22. 2025-04-30 (day)

High Court grants bail in the sedition case; the Appellate Division chamber judge stays it and withdraws the stay the same day

- **Status:** DISPUTED
- **Version A:** HC order 30 Apr 2025 (Daily Star, TBS, Amar Sangbad)
- **Version B:** HC order 29 Apr 2025 (bdnews24 Bangla)
- **Confirming sources:** S-074; S-199; S-200
- **Independence:** Daily Star, TBS, Amar Sangbad: date 30 Apr; bdnews24 Bangla (S-198) gives 29 Apr (D-03)
- **All sources:** S-074 | S-094 | S-198 | S-199 | S-200 | S-201
- **Record ids:** F-CL18
- **Archived copies:** <https://web.archive.org/web/20261218000854/https://www.thedailystar.net/news/bangladesh/crime-justice/news/chinmoy-das-granted-bail-3883906>; <https://web.archive.org/web/20261218001459/https://www.thedailystar.net/news/bangladesh/news/sc-stays-hc-bail-order-chinmoy-3888201>; <https://web.archive.org/web/20261218000453/https://bangla.bdnews24.com/bangladesh/0529143207d3>; <https://web.archive.org/web/20261218001327/https://www.tbsnews.net/bangladesh/court/sc-stays-bail-chinmoy-das-sedition-case-1135446>; <https://web.archive.org/web/20261218001332/https://www.amarsangbad.com/law-court/news/312925>; <https://web.archive.org/web/20261218002649/https://www.prothomalo.com/bangladesh/za96zutr5e>

### E23. 2025-05-05 (day)

Das "shown arrested" in the Alif murder case

- **Status:** CONFIRMED
- **Confirming sources:** S-089; S-198
- **Independence:** Daily Star, bdnews24 Bangla: independent; hearing virtual (S-089)
- **All sources:** S-089 | S-094 | S-198
- **Record ids:** F-CL19
- **Archived copies:** <https://web.archive.org/web/20261218001157/https://www.thedailystar.net/news/bangladesh/crime-justice/news/chinmoy-das-shown-arrested-advocate-alif-murder-case-3887151>; <https://web.archive.org/web/20261218001459/https://www.thedailystar.net/news/bangladesh/news/sc-stays-hc-bail-order-chinmoy-3888201>; <https://web.archive.org/web/20261218000453/https://bangla.bdnews24.com/bangladesh/0529143207d3>

### E24. 2025-05-06 (day)

Das shown arrested in four more cases over the 26 Nov violence; Appellate Division chamber judge stays the sedition bail pending leave to appeal

- **Status:** CONFIRMED
- **Confirming sources:** S-094; S-198; S-199
- **Independence:** Daily Star, bdnews24 Bangla, TBS: independent; hearing virtual (S-094); four cases = three police cases + the brother's case (S-198)
- **All sources:** S-089 | S-094 | S-198 | S-074 | S-199 | S-200 | S-201
- **Record ids:** F-CL19 | F-CL18
- **Archived copies:** <https://web.archive.org/web/20261218001157/https://www.thedailystar.net/news/bangladesh/crime-justice/news/chinmoy-das-shown-arrested-advocate-alif-murder-case-3887151>; <https://web.archive.org/web/20261218001459/https://www.thedailystar.net/news/bangladesh/news/sc-stays-hc-bail-order-chinmoy-3888201>; <https://web.archive.org/web/20261218000453/https://bangla.bdnews24.com/bangladesh/0529143207d3>; <https://web.archive.org/web/20261218000854/https://www.thedailystar.net/news/bangladesh/crime-justice/news/chinmoy-das-granted-bail-3883906>; <https://web.archive.org/web/20261218001327/https://www.tbsnews.net/bangladesh/court/sc-stays-bail-chinmoy-das-sedition-case-1135446>; <https://web.archive.org/web/20261218001332/https://www.amarsangbad.com/law-court/news/312925>; <https://web.archive.org/web/20261218002649/https://www.prothomalo.com/bangladesh/za96zutr5e>

### E25. 2025-05-12 (day)

Gazette banning Awami League activities under the amended Anti-Terrorism Act

- **Status:** CONFIRMED
- **Confirming sources:** S-109; S-217; S-218
- **Independence:** Prothom Alo, Al Jazeera, TBS
- **All sources:** S-109 | S-217 | S-218
- **Record ids:** F-PL04
- **Archived copies:** <https://web.archive.org/web/20261218002926/https://en.prothomalo.com/bangladesh/politics/vs4jx9zvmc>; <https://web.archive.org/web/20261218002325/https://www.aljazeera.com/news/2025/5/11/bangladesh-bans-activities-of-awami-league-the-party-of-ousted-pm-hasina>; <https://web.archive.org/web/20261218002346/https://www.tbsnews.net/bangladesh/politics/awami-league-banned-1140321>

### E25a. 2025-06-03 (day)

Metropolitan Magistrate refuses bail in five cases, including the murder case, after a hearing (no reasons reported)

- **Status:** REPORTED
- **Confirming sources:** S-313
- **Independence:** bdnews24; the 3 Jun refusal is also reported by Prothom Alo (S-327, 24 Jul 2025)
- **All sources:** S-313
- **Record ids:** F-RT15
- **Archived copies:** <https://web.archive.org/web/20261222142352/https://bdnews24.com/bangladesh/325a7a00ec7a>

### E25b. 2025-07-24 (day)

On a further bail application, the Chattogram Metropolitan Sessions Judge refuses bail in the same five cases, including the murder case, after hearing both sides (no reasons reported; defence argued Das was not named in the FIRs and is ill)

- **Status:** REPORTED
- **Confirming sources:** S-327
- **Independence:** Prothom Alo only (it also confirms the 3 Jun 2025 refusal)
- **All sources:** S-327
- **Record ids:** F-V08B-01
- **Archived copies:** <https://web.archive.org/web/20261222152712/https://www.prothomalo.com/bangladesh/district/6s848b2pe5>

### E26. 2025-07-01 (day)

Police charge sheet in the murder case names 38 people, with Das as prime accused (police allege the killing followed Das's "instigation and provocation", wording as in the Daily Star S-096; BSS's "June 1, 2025" is a source error)

- **Status:** CONFIRMED
- **Confirming sources:** S-249; S-095; S-189
- **Independence:** bdnews24 Bangla (IO quoted), ANI, Prothom Alo Bangla: independent; BSS S-176 'June 1' is a source error (W-63)
- **All sources:** S-095 | S-189 | S-096 | S-249 | S-176
- **Record ids:** F-CL20
- **Archived copies:** <https://web.archive.org/web/20261217232921/https://aninews.in/news/world/asia/bangladesh-chinmoy-krishna-das-shifted-to-dhaka-central-jail-amid-tight-security16020261116194018/>; <https://web.archive.org/web/20261218000409/https://www.prothomalo.com/bangladesh/district/yo1e860cwt>; <https://web.archive.org/web/20261217233013/https://www.thedailystar.net/news/bangladesh/crime-justice/news/chinmoy-krishna-das-38-others-indicted-ctg-lawyer-killing-case-4084756>; <https://web.archive.org/web/20261218020036/https://bangla.bdnews24.com/ctg/29fa976cf433>; <https://web.archive.org/web/20260214215819/https://www.bssnews.net/others/344519>

### E27. 2025-08-25 (day)

After a naraji petition, the court accepts the charge sheet against 39 accused

- **Status:** CONFIRMED
- **Confirming sources:** S-095; S-189
- **Independence:** ANI and Prothom Alo Bangla
- **All sources:** S-095 | S-189
- **Record ids:** F-CL20
- **Archived copies:** <https://web.archive.org/web/20261217232921/https://aninews.in/news/world/asia/bangladesh-chinmoy-krishna-das-shifted-to-dhaka-central-jail-amid-tight-security16020261116194018/>; <https://web.archive.org/web/20261218000409/https://www.prothomalo.com/bangladesh/district/yo1e860cwt>

### E28. 2025-12-23 (day)

A Chattogram Metropolitan Magistrate orders the murder case sent to the Metropolitan Sessions Judge Court for trial

- **Status:** REPORTED
- **Confirming sources:** S-176
- **Independence:** BSS (state news agency) only: a Metropolitan Magistrate ordered the case sent to the Metropolitan Sessions Judge Court on Tue 23 Dec 2025; Prothom Alo says only 'last month'. v1.3 date check: the same date, 23 Dec 2025, is also when the complainant applied to the government for a Speedy Trial Tribunal trial (bdnews24, S-088); BSS dates the magistrate's order "on Tuesday" with a Dec 23, 2025 dateline, so the two events are distinct and not conflated.
- **All sources:** S-088 | S-176 | S-189
- **Record ids:** F-CL21
- **Archived copies:** <https://web.archive.org/web/20261217232220/https://bdnews24.com/bangladesh/qm6f8j849o>; <https://web.archive.org/web/20261218011734/https://www.bssnews.net/others/344519>; <https://web.archive.org/web/20261218000409/https://www.prothomalo.com/bangladesh/district/yo1e860cwt>

### E29. 2026-01-07 (day)

Metropolitan Sessions Judge sends the case to the Chattogram Divisional Speedy Trial Tribunal (no s.6 gazette, per complainant's counsel)

- **Status:** UNSUPPORTED (do not use)
- **Confirming sources:** —
- **Independence:** NO SOURCE: the date 7 Jan 2026 appears in none of S-088, S-176, S-189 (W-69). The record supports only that by 19 Jan 2026 the case was before the Divisional Speedy Trial Tribunal (E30)
- **All sources:** S-088 | S-176 | S-189
- **Record ids:** F-CL21
- **Archived copies:** <https://web.archive.org/web/20261217232220/https://bdnews24.com/bangladesh/qm6f8j849o>; <https://web.archive.org/web/20261218011734/https://www.bssnews.net/others/344519>; <https://web.archive.org/web/20261218000409/https://www.prothomalo.com/bangladesh/district/yo1e860cwt>

### E30. 2026-01-19 (day)

Charges framed against 39 accused; Das under Penal Code s.302 read with s.109 (abetment of murder); he denies involvement

- **Status:** CONFIRMED
- **Version A:** co-accused: ss.147/448/449/302/34 (TBS)
- **Version B:** all accused aggregate: ss.147/148/149/302/109/34 (desh.tv, Naya Diganta)
- **Confirming sources:** S-096; S-097; S-189
- **Independence:** Daily Star, TBS, Prothom Alo Bangla: independent; co-accused sections reported differently (D-09)
- **All sources:** S-096 | S-097 | S-189 | S-230 | S-231
- **Record ids:** F-CL22 | F-CL36
- **Archived copies:** <https://web.archive.org/web/20261217233013/https://www.thedailystar.net/news/bangladesh/crime-justice/news/chinmoy-krishna-das-38-others-indicted-ctg-lawyer-killing-case-4084756>; <https://web.archive.org/web/20261217233039/https://www.tbsnews.net/bangladesh/court/lawyer-alif-murder-charges-framed-against-39-including-chinmoy-das-1338121>; <https://web.archive.org/web/20261218000409/https://www.prothomalo.com/bangladesh/district/yo1e860cwt>; <https://web.archive.org/web/20261218004344/https://www.desh.tv/law-justice/77652>; <https://web.archive.org/web/20261218004445/https://dailynayadiganta.com/printed-edition/lAcAtshF6u8b>

### E31. 2026-02-12 (day)

13th parliamentary election and July Charter referendum; BNP wins 209 of 297 published seats

- **Status:** CONFIRMED
- **Confirming sources:** S-222; S-223; S-219; S-220
- **Independence:** TBS, Al Jazeera, BSS Bangla, Prothom Alo: party counts 209/68/6
- **All sources:** S-110 | S-219 | S-220 | S-221 | S-222 | S-223
- **Record ids:** F-PL05
- **Archived copies:** <https://web.archive.org/web/20261217234512/https://www.aljazeera.com/news/2026/2/13/bangladesh-election-results-2026-who-won-who-lost-whats-next>; <https://web.archive.org/web/20260214212937/https://www.bssnews.net/bangla/news-flash/283143>; <https://web.archive.org/web/20261218003329/https://www.prothomalo.com/politics/pjduu700tj>; <https://web.archive.org/web/20261218003404/https://bangla.thedailystar.net/thirteenth-national-parliamentary-election/news-3898116>; <https://web.archive.org/web/20261218002024/https://www.tbsnews.net/bangladesh-election-2026/bangladesh-goes-polls-1359001>; <https://web.archive.org/web/20261218002114/https://www.aljazeera.com/news/2026/2/13/bangladeshs-bnp-claims-landslide-win-in-first-election-since-2024-uprising>

### E32. 2026-02-17 (day)

Tarique Rahman (BNP) sworn in as Prime Minister

- **Status:** REPORTED
- **Confirming sources:** S-224
- **Independence:** Indian Express only (Reuters S-177 unarchivable)
- **All sources:** S-177 | S-224
- **Record ids:** F-PL06
- **Archived copies:** <https://web.archive.org/web/20261218011829/https://www.reuters.com/world/asia-pacific/tarique-rahman-sworn-bangladeshs-pm-after-landslide-election-victory-2026-02-17/>; <https://web.archive.org/web/20261218002135/https://indianexpress.com/article/world/tarique-rahman-sworn-in-bangladesh-prime-minister-bnp-victory-13th-parliament-10536076/>

### E33. 2026-04-16 (day)

Bail granted in a 2023 Hathazari case

- **Status:** REPORTED
- **Confirming sources:** S-203
- **Independence:** Daily Star only in the log (other outlets found on 18 Dec 2026 not yet archived)
- **All sources:** S-098 | S-099 | S-202 | S-203 | S-204 | S-205 | S-206
- **Record ids:** F-CL24
- **Archived copies:** <https://web.archive.org/web/20261217233129/https://www.tbsnews.net/bangladesh/court/hc-denies-bail-chinmoy-krishna-das-lawyer-alif-murder-case-1434806>; <https://web.archive.org/web/20261217233218/https://www.thehindu.com/news/international/bangladesh-court-grants-bail-to-jailed-hindu-rights-leader-release-from-prison-unlikely/article71298906.ece>; <https://web.archive.org/web/20261218001801/https://bdnews24.com/bangladesh/bd7d11f5dd7e>; <https://web.archive.org/web/20261218001824/https://www.thedailystar.net/news/crime-justice/news/chattogram-court-grants-bail-chinmoy-krishna-das-one-case-4153341>; <https://web.archive.org/web/20261218001401/https://www.thedailystar.net/news/crime-justice/news/hc-grants-bail-chinmoy-krishna-das-release-stalled-other-cases-4238451>; <https://web.archive.org/web/20261218001455/https://www.tbsnews.net/bangladesh/court/chinmoy-krishna-das-granted-bail-2-cases-remains-behind-bars-1534881>; <https://web.archive.org/web/20261218001514/https://www.indiatoday.in/world/story/chinmoy-krishna-das-bail-bangladesh-high-court-two-more-cases-ptag-2988396-2026-09-06>

### E34. 2026-05-10 (day)

High Court refuses bail in the murder case

- **Status:** CONFIRMED
- **Confirming sources:** S-098; S-202
- **Independence:** TBS and bdnews24 English: independent; bdnews24 adds that the bench discharged a rule issued on 1 Sep 2025
- **All sources:** S-098 | S-099 | S-202 | S-203 | S-204 | S-205 | S-206
- **Record ids:** F-CL24
- **Archived copies:** <https://web.archive.org/web/20261217233129/https://www.tbsnews.net/bangladesh/court/hc-denies-bail-chinmoy-krishna-das-lawyer-alif-murder-case-1434806>; <https://web.archive.org/web/20261217233218/https://www.thehindu.com/news/international/bangladesh-court-grants-bail-to-jailed-hindu-rights-leader-release-from-prison-unlikely/article71298906.ece>; <https://web.archive.org/web/20261218001801/https://bdnews24.com/bangladesh/bd7d11f5dd7e>; <https://web.archive.org/web/20261218001824/https://www.thedailystar.net/news/crime-justice/news/chattogram-court-grants-bail-chinmoy-krishna-das-one-case-4153341>; <https://web.archive.org/web/20261218001401/https://www.thedailystar.net/news/crime-justice/news/hc-grants-bail-chinmoy-krishna-das-release-stalled-other-cases-4238451>; <https://web.archive.org/web/20261218001455/https://www.tbsnews.net/bangladesh/court/chinmoy-krishna-das-granted-bail-2-cases-remains-behind-bars-1534881>; <https://web.archive.org/web/20261218001514/https://www.indiatoday.in/world/story/chinmoy-krishna-das-bail-bangladesh-high-court-two-more-cases-ptag-2988396-2026-09-06>

### E34a. 2026-07-20 (day)

Speedy Trial Tribunal refuses bail in the murder case; refused again on 20 Aug 2026 (no reasons reported)

- **Status:** CONFIRMED
- **Confirming sources:** S-309; S-310; S-308
- **Independence:** NTV and Ittefaq (national); Lawyers Club and local outlets corroborate
- **All sources:** S-309 | S-310 | S-308 | S-311 | S-312
- **Record ids:** F-RT14
- **Archived copies:** <https://web.archive.org/web/20261222142325/https://www.ntvbd.com/bangladesh/news-1774669>; <https://web.archive.org/web/20260821081221/https://www.ittefaq.com.bd/805257/%E0%A6%86%E0%A6%B2%E0%A6%BF%E0%A6%AB-%E0%A6%B9%E0%A6%A4%E0%A7%8D%E0%A6%AF%E0%A6%BE-%E0%A6%AE%E0%A6%BE%E0%A6%AE%E0%A6%B2%E0%A6%BE-%E0%A6%A4%E0%A7%83%E0%A6%A4%E0%A7%80%E0%A7%9F-%E0%A6%B8%E0%A6%BE%E0%A6%95%E0%A7%8D%E0%A6%B7%E0%A7%80%E0%A6%B0-%E0%A6%B8%E0%A6%BE%E0%A6%95%E0%A7%8D%E0%A6%B7%E0%A7%8D%E0%A6%AF-%E0%A6%9A%E0%A6%BF%E0%A6%A8%E0%A7%8D%E0%A6%AE%E0%A7%9F%E0%A7%87%E0%A6%B0>; <https://web.archive.org/web/20261222142003/https://lawyersclubbangladesh.com/2026/07/20/advocate-alif-murder-case-witness-breaks-down-chittagong-court-chinmoy-krishna-bail-rejected/>; <https://web.archive.org/web/20261222142207/https://chatganews.com/%E0%A6%86%E0%A6%B2%E0%A6%BF%E0%A6%AB-%E0%A6%B9%E0%A6%A4%E0%A7%8D%E0%A6%AF%E0%A6%BE-%E0%A6%9A%E0%A6%BF%E0%A6%A8%E0%A7%8D%E0%A6%AE%E0%A6%AF%E0%A6%BC%E0%A7%87%E0%A6%B0-%E0%A6%9C%E0%A6%BE%E0%A6%AE/>; <https://web.archive.org/web/20261222142137/https://batayon24.com/archives/10028>

### E35. 2026-08-02 (day)

High Court grants bail in two further cases

- **Status:** CONFIRMED
- **Confirming sources:** S-204; S-099
- **Independence:** Daily Star and The Hindu: independent
- **All sources:** S-098 | S-099 | S-202 | S-203 | S-204 | S-205 | S-206
- **Record ids:** F-CL24
- **Archived copies:** <https://web.archive.org/web/20261217233129/https://www.tbsnews.net/bangladesh/court/hc-denies-bail-chinmoy-krishna-das-lawyer-alif-murder-case-1434806>; <https://web.archive.org/web/20261217233218/https://www.thehindu.com/news/international/bangladesh-court-grants-bail-to-jailed-hindu-rights-leader-release-from-prison-unlikely/article71298906.ece>; <https://web.archive.org/web/20261218001801/https://bdnews24.com/bangladesh/bd7d11f5dd7e>; <https://web.archive.org/web/20261218001824/https://www.thedailystar.net/news/crime-justice/news/chattogram-court-grants-bail-chinmoy-krishna-das-one-case-4153341>; <https://web.archive.org/web/20261218001401/https://www.thedailystar.net/news/crime-justice/news/hc-grants-bail-chinmoy-krishna-das-release-stalled-other-cases-4238451>; <https://web.archive.org/web/20261218001455/https://www.tbsnews.net/bangladesh/court/chinmoy-krishna-das-granted-bail-2-cases-remains-behind-bars-1534881>; <https://web.archive.org/web/20261218001514/https://www.indiatoday.in/world/story/chinmoy-krishna-das-bail-bangladesh-high-court-two-more-cases-ptag-2988396-2026-09-06>

### E36. 2026-09-06 (day)

High Court grants bail in two more cases

- **Status:** DISPUTED
- **Version A:** bail in 4 cases by Sep 2026 (defence)
- **Version B:** bail in 5 cases (Daily Star, 10 Sep 2026)
- **Confirming sources:** S-205; S-206
- **Independence:** TBS and India Today: independent; total number of bails disputed (D-05)
- **All sources:** S-098 | S-099 | S-202 | S-203 | S-204 | S-205 | S-206
- **Record ids:** F-CL24
- **Archived copies:** <https://web.archive.org/web/20261217233129/https://www.tbsnews.net/bangladesh/court/hc-denies-bail-chinmoy-krishna-das-lawyer-alif-murder-case-1434806>; <https://web.archive.org/web/20261217233218/https://www.thehindu.com/news/international/bangladesh-court-grants-bail-to-jailed-hindu-rights-leader-release-from-prison-unlikely/article71298906.ece>; <https://web.archive.org/web/20261218001801/https://bdnews24.com/bangladesh/bd7d11f5dd7e>; <https://web.archive.org/web/20261218001824/https://www.thedailystar.net/news/crime-justice/news/chattogram-court-grants-bail-chinmoy-krishna-das-one-case-4153341>; <https://web.archive.org/web/20261218001401/https://www.thedailystar.net/news/crime-justice/news/hc-grants-bail-chinmoy-krishna-das-release-stalled-other-cases-4238451>; <https://web.archive.org/web/20261218001455/https://www.tbsnews.net/bangladesh/court/chinmoy-krishna-das-granted-bail-2-cases-remains-behind-bars-1534881>; <https://web.archive.org/web/20261218001514/https://www.indiatoday.in/world/story/chinmoy-krishna-das-bail-bangladesh-high-court-two-more-cases-ptag-2988396-2026-09-06>

### E37. 2026-09-10 (day)

Das's mother dies; Deputy Commissioner grants five hours' parole for the cremation

- **Status:** CONFIRMED
- **Confirming sources:** S-100; S-207; S-191
- **Independence:** Daily Star, TBS, bdnews24 Bangla
- **All sources:** S-100 | S-191 | S-207
- **Record ids:** F-CL25
- **Archived copies:** <https://web.archive.org/web/20261218001930/https://www.thedailystar.net/news/news/chinmoy-krishna-das-gets-5-hour-parole-attend-mothers-cremation-4269481>; <https://web.archive.org/web/20261218000334/https://bangla.bdnews24.com/ctg/isoctbn4bv>; <https://web.archive.org/web/20261218001613/https://www.tbsnews.net/bangladesh/chinmoy-krishna-das-gets-5-hour-parole-attend-mothers-funeral-1538946>

### E38. 2026-11-16 (day)

Das moved from Chattogram Central Jail to the central jail at Keraniganj, Dhaka ("routine", per the jail superintendent); his lawyer raises health and diet concerns (lawyer's claim)

- **Status:** DISPUTED
- **Version A:** prison: "Dhaka Central Jail, Keraniganj" (Daily Star, risingbd)
- **Version B:** prison: special central jail, Keraniganj (bdnews24 Bangla; AI translation of the Bengali, not a quotation)
- **Confirming sources:** S-101; S-191; S-209; S-210
- **Independence:** Daily Star, bdnews24 Bangla, Jugantor, risingbd: date/time confirmed; prison name varies (D-06)
- **All sources:** S-095 | S-101 | S-191 | S-208 | S-209 | S-210 | S-102
- **Record ids:** F-CL26 | F-CL27
- **Archived copies:** <https://web.archive.org/web/20261217232921/https://aninews.in/news/world/asia/bangladesh-chinmoy-krishna-das-shifted-to-dhaka-central-jail-amid-tight-security16020261116194018/>; <https://web.archive.org/web/20261217233420/https://www.thedailystar.net/news/news/chinmoy-krishna-das-moved-dhaka-central-jail-under-heavy-security-4325476>; <https://web.archive.org/web/20261218000334/https://bangla.bdnews24.com/ctg/isoctbn4bv>; <https://web.archive.org/web/20261218001716/https://www.jugantor.com/country-news/1185270>; <https://web.archive.org/web/20261218001735/https://www.risingbd.com/law-crime/news/671423>; <https://web.archive.org/web/20261218002128/https://www.thestatesman.com/world/chinmoy-krishna-das-shifted-to-dhaka-jail-lawyer-raises-health-concerns-1503663428.html>

### E39. 2026-11 (month (late))

Murder trial: 4 of 49 prosecution witnesses examined, none cross-examined by Das's lawyer (counsel for other accused cross-examined); Das's lawyer awaits HC hearing on his challenge to the charges

- **Status:** REPORTED
- **Confirming sources:** S-088; S-306
- **Independence:** bdnews24 English and Bangla (same outlet)
- **All sources:** S-088 | S-306
- **Record ids:** F-CL23 | F-RT13
- **Archived copies:** <https://web.archive.org/web/20261217232220/https://bdnews24.com/bangladesh/qm6f8j849o>; <https://web.archive.org/web/20261222141910/https://bangla.bdnews24.com/ctg/eqywq6kcjd>

### E40. 2026-12-13 (day)

ICHRRF (US advocacy NGO) names Das a "prisoner of conscience" (no legal effect)

- **Status:** CONFIRMED
- **Version A:** ICHRRF release dated 13 Dec 2026
- **Version B:** one advocacy aggregator gives 8 Dec; IANS reported 14 Dec
- **Confirming sources:** S-104
- **Independence:** ICHRRF's own release (primary for what ICHRRF said)
- **All sources:** S-104 | S-211 | S-212 | S-213
- **Record ids:** F-CL29
- **Archived copies:** <https://web.archive.org/web/20261222121707/https://www.ichrrf.org/home/publications-media/pr_12-13-2026>; <https://web.archive.org/web/20261218001915/https://www.ichrrf.org/>; <https://web.archive.org/web/20261218001849/https://www.socialnews.xyz/2026/12/14/prisoner-of-conscience-global-rights-body-condemns-incarceration-of-hindu-priest-in-bdesh/>; <https://web.archive.org/web/20261218002024/https://indiapost.com/irvine-hindu-mandir-holds-shradhanjali-and-prayer-ceremony-commemorating-hindu-victims-of-the-1971-bangladesh-genocide/>

