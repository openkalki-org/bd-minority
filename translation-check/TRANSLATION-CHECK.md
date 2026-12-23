# bd-minority — Bengali translation cross-check (TRANSLATION-CHECK.md)

Prepared by PRESS on 22 Dec 2026 (04:05–04:20 UTC) for manuscript v06 / RECORD v1.5. **Record-first: the paper has not been changed.** This file is the proposed content for Supplementary File S3 (the evidence-log bundle), together with `translation-check/raw/`.

> **Resolution (22 Dec 2026, manuscript v07 / RECORD v1.6).** P1a → Option A: the paper now says '38 unsubstantiated' (and §4's 'incidents that did not happen' became 'unsubstantiated allegations'). P2 → Option A: 'why attacked Muslim Awami League activists were absent from the list'. P1b → Option A: kept, recorded in RECORD F-DC13 as an inference from the district sub-counts. Q1-ctx → Option A: no text change; the officer's full reply is recorded in RECORD F-DC13 and in S1 row C17. The stale 'Samakal: 8 of 9 deaths' was removed from S1/CSV row C01. Methods sentence: the recommended 29-word version. This file and `raw/` are part of Supplementary File S3 (names of public office-holders kept, as in the record; private names were never sent to any service).

## Summary

| | count |
|---|---|
| Items checked (3 in-text quotes, 9 reference headlines, 14 paraphrase items from Bengali-only sources, 5 romanisations) | 31 scored |
| AGREE | **28** |
| MINOR | **2** (P1b inference "rather than at random"; Q1-ctx partial quotation) |
| DISAGREE | **2** (P1a "38 not true"; P2 "in the same incidents") |

All three in-text Bengali quotations (Q1–Q3) and all nine translated headlines (H1–H9) **AGREE**. Both disagreements are in our English *paraphrase* of the Samakal report (§3, paper.md line 83), not in quoted text, and both make our sentence say slightly more than Samakal does.

## What was done

1. **Inventory.** Every passage in paper.md v06 containing Bengali script (3 in-text quotes, 9 reference headlines) was extracted by script; every body sentence citing a Bengali-only source (bdnews24.com 2024a/2025a/2025b/2026b, Jugantor 2024, Prothom Alo 2024a/2026a, Samakal 2024, Tanvi 2024) was read and the Bengali sentence it renders was located in the source (14 paraphrase items P1–P13 + context P2b); romanised Bengali terms and the byline were listed (R1–R5).
2. **Source copies.** Each source was re-fetched on 22 Dec 2026 (live and/or the Wayback raw `id_` capture recorded in the evidence log). SHA-256 re-matched the record for Prothom Alo 2024a and 2026a (live), Jugantor 2024 (Wayback raw) and Samakal 2024 (Wayback raw 20260924234314). bdnews24 and BBC pages carry rotating page furniture, so their live hashes differ from the record; for those the exact Bengali strings were matched in the re-fetched live page **and** in the 18 Dec 2026 Wayback capture (bdnews24 2025b: live only). Every input string below is a verbatim substring of its source copy (NFC); names of private persons were replaced by [নাম] before any string was sent to a third-party service (P5, P9, P10). Details: `raw/source-verification.json`.
3. **Machine translation, four services, no login** (`raw/mt-*.json`: endpoint, UTC time, exact input, full raw response): Google Translate via the public Chrome-dictionary endpoint `clients5.google.com/translate_a/t` (translate.googleapis.com blocks this IP); MyMemory API `api.mymemory.translated.net/get`; DuckDuckGo translation and Yandex Translate via the open-source Mozhi front-end (`mozhi.aryak.me`, `mozhi.pussthecat.org`). Tried and unavailable: Lingva (lingva.ml, garudalinux: Cloudflare challenge; others dead), LibreTranslate (libretranslate.com needs a key; .de/argosopentech/terraprint/fedilab dead or 403), Bing (edge auth empty; bing.com/ttranslatev3 demands captcha), Yandex direct (session invalid), Apertium (no Bengali pair).
4. **Fresh-context model translation.** A new Claude Opus 5.5 Subrun with only Read/Write tools received **only** the 26 Bengali strings (no English, no paper, no record) and returned translations, word-by-word glosses and ambiguity notes (`raw/fresh-model-input.txt`, `raw/fresh-model-output.json`, `raw/fresh-model-meta.json`). Limitation: it is the same model family as the drafting agents, so it is independent of our English but not of the model's own biases; the four commercial MT systems are the independent check.
5. **Literal gloss.** PRESS wrote its own dictionary-style breakdown for the quotes, headlines and every item not scored AGREE outright (below, "PRESS literal gloss"); the fresh model's gloss is given for every item.
6. **Scoring** against our English, on meaning: AGREE = same meaning; MINOR = nuance or framing a careful reader might query, claim unchanged; DISAGREE = our English adds, removes or changes something the Bengali does not say. MT garbles that are plainly machine errors (e.g. Yandex 'flag hoax', 'assistant strategist') were not counted against our English when the other services and the fresh model agree.
7. **Byline / romanisations** checked against BBC's own English-language bylines and Bangladeshi English-language press (`raw/byline-check.json`).

Nobody who reads Bengali natively has checked these items. **Robin has not checked them** (if he reads Bengali, a 5-minute spot check of Q1–Q3 and P1–P2 against the screenshots would strengthen this; optional).

## Inventory and scores

| id | kind | where in paper | source (copy check) | Bengali input (exact, from source copy) | our English (v06) | score |
|---|---|---|---|---|---|---|
| Q1 | in-text quote | §3 ¶ on Samakal (paper.md l.83; PDF p.7) | S-156 Samakal 2024 — record hash re-matched | সরকার তদন্ত করুক | let the government investigate | **AGREE** |
| Q2 | in-text quote | §4 rally ¶ (paper.md l.115; PDF p.9) | S-183 Prothom Alo 2024a — record hash re-matched | কেউ যদি আমাদের উৎখাত করে শান্তিতে থাকার চেষ্টা করেন, তাহলে এ ভূমি আফগানিস্তান হবে, সিরিয়া হবে। | If anyone tries to live in peace by uprooting us, this land will become Afghanistan, will become Syria | **AGREE** |
| Q3 | in-text quote | §5 trial ¶ (paper.md l.139; PDF p.11) | S-189 Prothom Alo 2026a — record hash re-matched | ঘটনার উসকানিদাতা হিসেবে | as the instigator of the incident | **AGREE** |
| H1 | reference headline | References: bdnews24.com 2024a | S-185 — text matched in re-fetched copy (live page hash varies) + 18 Dec Wayback copy | পতাকাকাণ্ড: সনাতন জাগরণ মঞ্চের মুখপাত্রসহ ১৯ জনের বিরুদ্ধে রাষ্ট্রদোহ মামলা | Flag incident: sedition case against 19 including the Sanatan Jagaran Mancha spokesperson | **AGREE** |
| H2 | reference headline | References: bdnews24.com 2025a | S-198 — text matched in re-fetched copy (live page hash varies) + 18 Dec Wayback copy | রাষ্ট্রদ্রোহ মামলায় চিন্ময় দাসের জামিন স্থগিত | Chinmoy Das’s bail stayed in sedition case | **AGREE** |
| H3 | reference headline | References: bdnews24.com 2025b | S-249 — text matched in re-fetched copy (live page hash varies) | আইনজীবী আলিফ হত্যার অভিযোগপত্রে প্রধান আসামি চিন্ময় | Chinmoy prime accused in charge sheet over lawyer Alif’s murder | **AGREE** |
| H4 | reference headline | References: bdnews24.com 2026b | S-191 — text matched in re-fetched copy (live page hash varies) + 18 Dec Wayback copy | চিন্ময় কৃষ্ণকে চট্টগ্রাম কারাগার থেকে কেরাণীগঞ্জে স্থানান্তর | Chinmoy Krishna moved from Chattogram jail to Keraniganj | **AGREE** |
| H5 | reference headline | References: Jugantor 2024 | CL-SRC-012 — record hash re-matched | চট্টগ্রামে গেরুয়া পতাকাকাণ্ড: ১৯ জনের বিরুদ্ধে রাষ্ট্রদ্রোহ মামলা | Saffron flag incident in Chattogram: sedition case against 19 | **AGREE** |
| H6 | reference headline | References: Prothom Alo 2024a | S-183 — record hash re-matched | চট্টগ্রামে ৮ দফা দাবিতে হিন্দু সম্প্রদায়ের গণসমাবেশ, ঢাকা অভিমুখে লংমার্চের ঘোষণা | Hindu community rally in Chattogram on eight-point demand; long march to Dhaka announced | **AGREE** |
| H7 | reference headline | References: Prothom Alo 2026a | S-189 — record hash re-matched | চিন্ময়সহ ৩৯ জনের বিচার শুরুর আদেশ | Trial of 39 including Chinmoy ordered to begin | **AGREE** |
| H8 | reference headline | References: Samakal 2024 | S-156 — record hash re-matched | সাম্প্রদায়িক সহিংসতার সত্যতা ১৩৫টিতে | Communal violence found true in 135 cases | **AGREE** |
| H9 | reference headline | References: Tanvi 2024 | S-076 — text matched in re-fetched copy (live page hash varies) + 18 Dec Wayback copy | চট্টগ্রামে নিহত আইনজীবী সাইফুল ইসলাম আলিফের পরিচয় ও ঘটনা সম্পর্কে যা জানা যাচ্ছে | What is known about the identity of lawyer Saiful Islam Alif, killed in Chattogram, and the incident | **AGREE** |
| P1 | paraphrase of Bengali source | §3 ¶ on Samakal (l.83) | S-156 — record hash re-matched | সমকাল ২১ জেলার ৯৮১ অভিযোগের ২৯৬টির তথ্যানুসন্ধান কর ১৩৫টিতে সাম্প্রদায়িক সহিংসতার সত্যতা পেয়েছে। মন্দির দখল, হামলাসহ ৩৮ অভিযোগের সত্যতা মেলেনি। বাকি ১২৩ ঘটনা রাজনৈতিক বিরোধে হয়েছে। আক্রান্তরা আওয়ামী লীগের পদধারী নেতা। | Samakal investigated 296 of 981 listed allegations in 21 districts, chosen by the paper rather than at random, and found communal violence in 135, political disputes whose victims were Awami League office-holders in 123, and 38 not true | **P1a DISAGREE / P1b MINOR** |
| P2 | paraphrase of Bengali source | §3 ¶ on Samakal (l.83) | S-156 — record hash re-matched | আওয়ামী লীগের আক্রান্ত মুসলমান নেতাকর্মীর নাম তালিকায় নেই কেন? হিন্দু নেতাকর্মী আক্রান্ত হওয়াই কী সংখ্যালঘু নির্যাতন– এসব প্রশ্নে মনীন্দ্র কুমার বলেন, ‘সরকার তদন্ত করুক। একটি সাম্প্রদায়িক সহিংসতাও তো গ্রহণযোগ্য নয়।’ | Samakal also asked why Muslim Awami League activists attacked in the same incidents were absent from the list; the council's officer replied 'let the government investigate' | **DISAGREE** |
| P2b | context for P2 | §3 ¶ on Samakal (l.83) | S-156 — record hash re-matched | যদিও ক্ষমতাচ্যুত দলের আক্রান্ত মুসলমান নেতাকর্মীর নাম নেই তালিকায়। | (context for 'attacked in the same incidents') | **(context)** |
| P3 | paraphrase of Bengali source | §4 rally ¶ (l.115) | S-183 — record hash re-matched | এলাকায় এলাকায় একেকটা যুব গোষ্ঠী গড়ে তুলুন। আমাদের দেবালয় আমরা পাহারা দেব। | He also urged followers to form youth groups to guard temples | **AGREE** |
| P4 | paraphrase of Bengali source | §4 rally ¶ (l.115) | S-183 — record hash re-matched | এটা সুশৃঙ্খল আন্দোলন, রাজনৈতিক আন্দোলন নয়। | called theirs a disciplined, not a political, movement | **AGREE** |
| P5 | paraphrase of Bengali source | §4 sedition ¶ | S-185 bdnews24 2024a (Jugantor 2024 identical sections) — text matched in re-fetched copy (live page hash varies) + 18 Dec Wayback copy | [নাম] নামের এক ব্যক্তি বুধবার গভীর রাতে নগরীর কোতোয়ালি থানায় দণ্ডিবিধির ১২০(খ)/ ১২৪(ক)/ ১৫৩(ক)/ ১০৯/৩৪ ধারায় মামলাটি দায়ের করেন। | Two Bengali-language outlets give the sections as 120B (criminal conspiracy), 124A (sedition), 153A (promoting enmity between groups), 109 (abetment) and 34 (common intention) of the Penal Code | **AGREE** |
| P6 | paraphrase of Bengali source | §5 murder ¶ | S-191 bdnews24 2026b — text matched in re-fetched copy (live page hash varies) + 18 Dec Wayback copy | ওই ঘটনায় আইনজীবী আলিফের বাবার করা মামলায় চিন্ময় কৃষ্ণ ব্রহ্মচারীর নাম না থাকলেও পুলিশ তদন্ত প্রতিবেদনে তাকে প্রধান আসামি করে। | According to bdnews24, Das was not named in the father's FIR; police later made him the prime accused | **AGREE** |
| P7 | paraphrase of Bengali source | §5 custody ¶ | S-191 bdnews24 2026b — text matched in re-fetched copy (live page hash varies) + 18 Dec Wayback copy | বিডিনিউজ টোয়েন্টিফোর ডটকমকে তিনি বলেন, ‘রুটিন’ প্রক্রিয়ার অংশ হিসেবে তাকে কেরাণীগঞ্জে স্থানান্তর করা হয়েছে। “এটি সাধারণ প্রক্রিয়া। যেকোনো হাজতি বা কয়েদীকে যেকোন কারাগারে স্থানান্তর করা যায়।” | the jail authorities described the transfer as routine | **AGREE** |
| P8 | paraphrase of Bengali source | §5 trial ¶ (l.139) | S-249 bdnews24 2025b — text matched in re-fetched copy (live page hash varies) | মোট ৩৮ জনকে আসামি করে মামলার অভিযোগপত্র আদালতে জমা দেওয়া হয়েছে। মামলার প্রধান আসামি চিন্ময় দাস ব্রহ্মচারী। | On 1 July 2025 police charged 38 people, Das as prime accused | **AGREE** |
| P9 | paraphrase of Bengali source | §5 trial ¶ (l.139) | S-189 Prothom Alo 2026a — record hash re-matched | আদালত সূত্র জানায়, সাইফুল হত্যার আসামিদের মধ্যে [নাম ১], [নাম ২] ও [নাম ৩] আদালতে স্বীকারোক্তিমূলক জবানবন্দি দিয়েছেন। এতে উল্লেখ করা হয়, আইনজীবীর ঘাড়ে বঁটি দিয়ে দুটি কোপ দেন [নাম ২]; আর কিরিচ দিয়ে কোপান [নাম ১]। | Prothom Alo reports, citing court sources, that three co-accused made confessional statements describing the attack | **AGREE** |
| P10 | paraphrase of Bengali source | §5 trial ¶ (l.139) | S-189 Prothom Alo 2026a — record hash re-matched | পরে বাদী নারাজি দিলে একই বছরের ২৫ আগস্ট আদালত আসামি [নাম]সহ ৩৯ জনের বিরুদ্ধে অভিযোগপত্র গ্রহণ করেন। | After a naraji (no-confidence) petition by the complainant, the court accepted the charge sheet against 39 accused, one more than the police had named, on 25 August 2025 | **AGREE** |
| P11 | paraphrase of Bengali source | §5 trial ¶ (l.139) | S-189 Prothom Alo 2026a — record hash re-matched | কড়া নিরাপত্তার মধ্য দিয়ে সকাল পৌনে ১০টার দিকে চিন্ময়সহ এই মামলার ২৩ আসামিকে চট্টগ্রাম কারাগার থেকে আদালতে হাজির করা হয়। মামলার বাকি ১৬ জন পলাতক। | 23 were in custody and 16 absconding | **AGREE** |
| P12 | paraphrase of Bengali source | footnote n5 | S-198 bdnews24 2025a — text matched in re-fetched copy (live page hash varies) + 18 Dec Wayback copy | এর আগে ২৯ এপ্রিল হাইকোর্ট তাকে স্থায়ী জামিন দিয়েছিল। | One Bengali report dates the High Court order 29 April 2025 | **AGREE** |
| P13 | paraphrase of Bengali source | footnote n4 | S-076 Tanvi 2024 (BBC Bangla) — text matched in re-fetched copy (live page hash varies) + 18 Dec Wayback copy | তবে, প্রাথমিকভাবে বাংলাদেশের কিছু গণমাধ্যমে তাকে সহকারী কৌশুলী হিসেবে উল্লেখ করা হলেও তিনি রাষ্ট্রের আইন কর্মকর্তা ছিলেন না বলে জানান মি. রাজ্জাক। | Early reports described Alif as an assistant public prosecutor; the general secretary of the Chattogram District Bar told BBC Bangla that he was not a state law officer | **AGREE** |
## Romanisations and byline (R1–R5)

| id | Bengali (source) | paper | check | score |
|---|---|---|---|---|
| R1 | জান্নাতুল তানভী (BBC Bangla byline, JSON-LD author and visible byline of the cited article) | Tanvi, Jannatul | BBC's own English bylines: "Jannatul Tanvi, BBC News Bangla" (BBC Somali 13 Jun 2024, BBC Afrique 16 Jun 2024, fetched 04:08Z; BBC Yoruba 14 Jun 2024 by search snippet); "Jannatul Tanvee, BBC Bangla in Dhaka" (BBC News 24 Jul 2025, fetched). Both forms are BBC usage; "Tanvi" is the 2024 form, the cited article's year. | **AGREE** (no change; optional: none) |
| R2 | নারাজি (Prothom Alo 2026a) | *naraji* (no-confidence) | Daily Star standard: "naraji (no-confidence) petition", "no-confidence (naraji) petition" (≥10 Daily Star pages). MT/fresh: "objection". | **AGREE** |
| R3 | ব্রহ্মচারী (bdnews24, Prothom Alo) | *brahmachari* (celibate monk) | Standard romanisation; bdnews24 English and TBS use "Brahmachari". Gloss correct (celibate religious student/monk). | **AGREE** |
| R4 | ওকালতনামা (Bengali press) | *vakalatnama* (power of attorney) | Standard South Asian legal-English term for the same instrument; the paper uses the English-law form, not a romanisation of the Bengali. | **AGREE** |
| R5 | সনাতন জাগরণ মঞ্চ; সম্মিলিত সনাতনী জাগরণ জোট; পুণ্ডরীক ধাম | Sanatan Jagaran Mancha; Sammilito Sanatani Jagaran Jote; Pundarik Dham | bdnews24.com English ("Sammilito Sanatani Jagaran Jote", "Pundarik Dham"), TBS and The Hindu use the same forms. MT gives "Manch" (Hindi-style); "Mancha" matches Bangladeshi English usage. | **AGREE** |

## DISAGREE and MINOR items — options (record-first: RECORD v1.6 note, then paper)

**P1a (DISAGREE) — paper.md l.83 "and 38 not true (Samakal 2024)".** Samakal: "৩৮ অভিযোগের সত্যতা মেলেনি" = 38 could not be substantiated.
- Option A (recommended, −1 word): "and 38 unsubstantiated (Samakal 2024)".
- Option B (+1 word): "and 38 not substantiated (Samakal 2024)".
- Same wording to fix in: RECORD l.1166; `PACK/supplement/S1-count-comparison.md` l.38 and its source `data/incident-data-comparison.csv` rows 2 and 18 ("38 not true"). Not in the abstract.
- **Pre-existing bug found while checking (flag):** S1 l.38 and CSV row 2 still say "Samakal: 8 of 9 deaths not communal", which S1 l.262 itself records as *not in this article* (W-73, v1.2). Remove from S1 l.38 / CSV row 2 at the next build.

**P2 (DISAGREE) — paper.md l.83 "why Muslim Awami League activists attacked in the same incidents were absent from the list".** Samakal asks why attacked Muslim Awami League leaders/activists are not on the list; it does not say "in the same incidents".
- Option A (recommended, −4 words): "why attacked Muslim Awami League activists were absent from the list".
- Same phrase to fix in RECORD l.1166, S1 l.262 and CSV row 18 ("victims of the same incidents").
- Option B (−1 word): "why Muslim Awami League activists attacked after 5 August were absent from the list" — **not recommended**: the date is from the list's period, not from this sentence.

**Q1-ctx (MINOR, fairness).** The officer's reply continues "একটি সাম্প্রদায়িক সহিংসতাও তো গ্রহণযোগ্য নয়" ("not even one act of communal violence is acceptable"). Quoting only "let the government investigate" can read as evasion.
- Option A (no text change): record in RECORD that the reply continued; S3 shows it.
- Option B (+7 words): "…replied 'সরকার তদন্ত করুক' ('let the government investigate'; AI translation), adding that no communal violence was acceptable (Samakal 2024)". Only if words allow.

**P1b (MINOR, inference).** "chosen by the paper rather than at random": Samakal does not state a selection method; the per-district counts show it chose. Option A (recommended): keep; add to RECORD that this is an inference from the district sub-counts. Option B (same length): "chosen by the paper; no sampling method is given".

**H9 (bibliographic, not scored as a translation issue).** Optional: cite the displayed headline "চট্টগ্রামে নিহত আইনজীবীর পরিচয় সম্পর্কে যা জানা যাচ্ছে" [What is known about the identity of the lawyer killed in Chattogram] instead of the `<title>` text. References are outside the [journal] count.

## Proposed Methods sentence (replaces paper.md l.41 clause)

Current (24 words by `scripts/wordcount.py`): "Bengali-language sources were used throughout; their translations were made with AI assistance and ⟨former author-confirmation placeholder: checked by the author against the Bengali originals⟩."

**Recommended (29 words, +5):**
> Bengali-language sources were used throughout; AI translations were cross-checked with four machine-translation services, a fresh-context AI translation and literal glosses, with disagreements resolved as listed in Supplementary File S3.

Paired with P1a Option A (−1) and P2 Option A (−4): **net 0 → [journal] 8,798 / 8,800** (2 words headroom kept).

Shorter alternative (23 words, −1; use if the Samakal fixes are not taken):
> Bengali-language sources were used throughout; AI translations were checked against four machine-translation services, a fresh-context AI translation and literal glosses (Supplementary File S3).

→ [journal] 8,797 alone; 8,792 with both Samakal fixes.

Naming the services in-line costs +4 words: "(Google, Yandex, DuckDuckGo, MyMemory)" — recommend naming them in S3 only.

Neither sentence claims the author checked the translations. If Robin later spot-checks them himself, the sentence may add "and spot-checked by the author" (+5) — only then.

Knock-on edits if adopted: (1) add this file + `raw/` to the S3 bundle and its README/SHA256SUMS; (2) the AI-use paragraph already says the agents "translated Bengali passages" — consistent; (3) title-page/anon versions carry the same Methods clause via build (`paper.src.md` l.41) — edit there, not in paper.md; (4) remove the corresponding item from PACK/ROBIN-1PAGER.md's list of ⟨author-confirmation placeholder⟩ placeholders; (5) RECORD v1.6 note for P1a/P2/P1b/Q1-ctx before the prose change.

## Provenance and privacy

- Scripts: `translation-check/mt.py` (MT runner). Scratch copies of the pages: `[internal path]` (PRESS private; not public).
- Raw files contain only published Bengali news text. Private persons' names (complainant, co-accused) were replaced by [নাম] before sending to any service. Two named people remain in raw inputs: the Public Prosecutor/District Bar general secretary (P13, public office-holder) and a BHBCUC officer (P2, named in Samakal) — run `repo_scripts/redact_public.py` over `translation-check/` before it enters the public repo, consistent with the paper's naming-by-role rule.
- Third-party services received only published headline/news sentences.

## Per-item outputs

### Q1 — in-text quote (S-156 Samakal 2024)

- **Bengali:** সরকার তদন্ত করুক
- **Ours (v06):** let the government investigate

| tool | UTC | output |
|---|---|---|
| Google (clients5) | 2026-12-22T04:09:44Z | Let the government investigate |
| MyMemory | 2026-12-22T04:09:46Z | The government should investigate |
| DuckDuckGo (Mozhi) | 2026-12-22T04:09:48Z | Let the government investigate |
| Yandex (Mozhi) | 2026-12-22T04:09:50Z | The government should investigate |
| Fresh-context model | 2026-12-22T04:10Z | Let the government investigate. |

- **Fresh-model gloss:** সরকার=government | তদন্ত=investigation | করুক=let-do (3rd person imperative/jussive of করা)
- **Fresh-model ambiguity note:** করুক is a 3rd-person imperative: 'let [the government] investigate' / 'the government should investigate'. It can read as a demand, a suggestion, or a deflection ('let them look into it'); tone is not fixed by the text alone.
- **PRESS literal gloss:** সরকার = government | তদন্ত = investigation | করুক = let (it) do — 3rd-person imperative/jussive of কর- 'do'. → 'let the government investigate' / 'the government should investigate'.
- **Score: AGREE** — All four services and the fresh model give 'let the government investigate' / 'the government should investigate' (জুসিভ করুক). Context note (fairness, not translation): the officer's reply continues 'একটি সাম্প্রদায়িক সহিংসতাও তো গ্রহণযোগ্য নয়' ('not even one act of communal violence is acceptable'); the paper quotes only the first sentence — see MINOR item Q1-ctx.

### Q2 — in-text quote (S-183 Prothom Alo 2024a)

- **Bengali:** কেউ যদি আমাদের উৎখাত করে শান্তিতে থাকার চেষ্টা করেন, তাহলে এ ভূমি আফগানিস্তান হবে, সিরিয়া হবে।
- **Ours (v06):** If anyone tries to live in peace by uprooting us, this land will become Afghanistan, will become Syria

| tool | UTC | output |
|---|---|---|
| Google (clients5) | 2026-12-22T04:09:52Z | If someone tries to overthrow us and live in peace, then this land will become Afghanistan, Syria. |
| MyMemory | 2026-12-22T04:09:54Z | If anyone tries to overthrow us and live in peace, this land will become Afghanistan, it will become Syria. |
| DuckDuckGo (Mozhi) | 2026-12-22T04:09:56Z | If anyone tries to overthrow us and live in peace, this land will be Afghanistan, it will be Syria. |
| Yandex (Mozhi) | 2026-12-22T04:09:58Z | If anyone tries to overthrow us and live in peace, this land will be Afghanistan, Syria. |
| Fresh-context model | 2026-12-22T04:10Z | If anyone tries to live in peace by driving us out, then this land will become Afghanistan, it will become Syria. |

- **Fresh-model gloss:** কেউ=anyone/someone | যদি=if | আমাদের=us/our | উৎখাত=uprooting/eviction/ouster | করে=having-done (conjunctive participle) | শান্তিতে=in-peace | থাকার=of-staying/living | চেষ্টা=attempt | করেন=does (3rd person, honorific present) | তাহলে=then | এ=this | ভূমি=land | আফগানিস্তান=Afghanistan | হবে=will-become | সিরিয়া=Syria | হবে=will-become
- **Fresh-model ambiguity note:** উৎখাত can be 'drive out', 'uproot', 'evict', 'oust' or 'eliminate'. 'উৎখাত করে' could be read sequentially ('having driven us out, tries to live in peace') or instrumentally ('by driving us out'). Honorific করেন with indefinite কেউ is a polite general form. 'Will become Afghanistan/Syria' can be read as a prediction or as a warning/threat; the text does not settle which.
- **PRESS literal gloss:** কেউ = anyone | যদি = if | আমাদের = us (obj.) | উৎখাত করে = having uprooted / by uprooting (উৎখাত 'uprooting, expulsion, ouster' + conjunctive participle করে) | শান্তিতে = in peace | থাকার = of staying/living | চেষ্টা করেন = tries (honorific) | তাহলে = then | এ = this | ভূমি = land | আফগানিস্তান হবে = will become Afghanistan | সিরিয়া হবে = will become Syria.
- **Score: AGREE** — Same meaning. All four MT services render উৎখাত as 'overthrow' (a sense used for governments, unidiomatic for people); the fresh model gives 'driving us out' and lists uproot/evict/oust. Our 'by uprooting us' is within that range; the instrumental reading of করে ('by …') vs sequential ('… us and live in peace') does not change the meaning.

### Q3 — in-text quote (S-189 Prothom Alo 2026a)

- **Bengali:** ঘটনার উসকানিদাতা হিসেবে
- **Ours (v06):** as the instigator of the incident

| tool | UTC | output |
|---|---|---|
| Google (clients5) | 2026-12-22T04:10:00Z | As the instigator of the incident |
| MyMemory | 2026-12-22T04:10:03Z | As the instigator of the incident |
| DuckDuckGo (Mozhi) | 2026-12-22T04:10:05Z | As the instigator of the incident |
| Yandex (Mozhi) | 2026-12-22T04:10:07Z | As the instigator of the incident |
| Fresh-context model | 2026-12-22T04:10Z | as the instigator of the incident |

- **Fresh-model gloss:** ঘটনার=of-the-incident | উসকানিদাতা=instigator (উসকানি=incitement/provocation + দাতা=giver) | হিসেবে=as
- **Fresh-model ambiguity note:** উসকানিদাতা may be rendered 'instigator', 'inciter', 'provocateur' or 'abettor'; 'instigator' is the most neutral. ঘটনা = incident/event/occurrence. Fragment: no subject or verb, so who is so described and by whom is not given.
- **PRESS literal gloss:** ঘটনার = of the incident | উসকানিদাতা = instigator (উসকানি 'incitement/instigation' + -দাতা 'giver') | হিসেবে = as.
- **Score: AGREE** — 5/5 identical: 'as the instigator of the incident'. Fresh model notes উসকানিদাতা can also be 'inciter/abettor'; 'instigator' is the neutral choice and matches the Daily Star's English 'instigation'.

### H1 — reference headline (S-185)

- **Bengali:** পতাকাকাণ্ড: সনাতন জাগরণ মঞ্চের মুখপাত্রসহ ১৯ জনের বিরুদ্ধে রাষ্ট্রদোহ মামলা
- **Ours (v06):** Flag incident: sedition case against 19 including the Sanatan Jagaran Mancha spokesperson

| tool | UTC | output |
|---|---|---|
| Google (clients5) | 2026-12-22T04:10:08Z | Flag scandal: Sedition case against 19 people including spokesperson of Sanatan Jagran Manch |
| MyMemory | 2026-12-22T04:10:10Z | Flag Incident: Sedition charges filed against 19 individuals, including the spokesperson of the Sanatan Jagran Manch |
| DuckDuckGo (Mozhi) | 2026-12-22T04:10:13Z | Sedition case filed against 19 people, including Sanatan Jagran Manch spokesperson |
| Yandex (Mozhi) | 2026-12-22T04:10:14Z | Flag hoax: sedition case against 19 people, including Spokesman of Sanatan Jagran Manch |
| Fresh-context model | 2026-12-22T04:10Z | Flag incident: sedition case against 19 people including Sanatan Jagaran Mancha spokesperson |

- **Fresh-model gloss:** পতাকাকাণ্ড=flag-affair/incident (পতাকা=flag + কাণ্ড=affair) | সনাতন=Sanatan | জাগরণ=awakening (Jagaran) | মঞ্চের=of-platform (Mancha) | মুখপাত্রসহ=spokesperson-including | ১৯=19 | জনের=of-persons | বিরুদ্ধে=against | রাষ্ট্রদোহ=sedition [sic] | মামলা=case/lawsuit
- **Fresh-model ambiguity note:** রাষ্ট্রদোহ appears to be a misspelling of রাষ্ট্রদ্রোহ ('sedition'/'treason against the state'). রাষ্ট্রদ্রোহ can be rendered 'sedition' or 'treason'; 'sedition' is the usual legal-English rendering. -কাণ্ড can be neutral ('incident', 'affair') or pejorative ('scandal', 'fiasco'). সনাতন জাগরণ মঞ্চ is an organisation name; could be translated ('Eternal [Dharma] Awakening Platform') but normally transliterated. মামলা = case (filed complaint), not necessarily charges framed.
- **PRESS literal gloss:** পতাকাকাণ্ড = flag affair/incident (-কাণ্ড 'affair', can be pejorative) | সনাতন জাগরণ মঞ্চের = of the Sanatan Jagaran Mancha | মুখপাত্রসহ = including the spokesperson | ১৯ জনের বিরুদ্ধে = against 19 persons | রাষ্ট্রদোহ [sic, for রাষ্ট্রদ্রোহ] = sedition | মামলা = case.
- **Score: AGREE** — 'Flag incident' (Google: 'flag scandal'; Yandex 'flag hoax' is an MT error for -কাণ্ড). Source headline misspells রাষ্ট্রদোহ for রাষ্ট্রদ্রোহ; our Bengali reproduces it verbatim — correct practice. Romanisation Mancha vs MT 'Manch' — 'Mancha' is the usual Bangladeshi English form.

### H2 — reference headline (S-198)

- **Bengali:** রাষ্ট্রদ্রোহ মামলায় চিন্ময় দাসের জামিন স্থগিত
- **Ours (v06):** Chinmoy Das’s bail stayed in sedition case

| tool | UTC | output |
|---|---|---|
| Google (clients5) | 2026-12-22T04:10:17Z | Bail of Chinmoy Das suspended in sedition case |
| MyMemory | 2026-12-22T04:10:19Z | Chinmoy Das's bail suspended in the sedition case |
| DuckDuckGo (Mozhi) | 2026-12-22T04:10:21Z | Chinmoy Das's bail suspended in sedition case |
| Yandex (Mozhi) | 2026-12-22T04:10:23Z | Chinmoy Das bail suspended in sedition case |
| Fresh-context model | 2026-12-22T04:10Z | Chinmoy Das's bail stayed in sedition case |

- **Fresh-model gloss:** রাষ্ট্রদ্রোহ=sedition | মামলায়=in-case | চিন্ময়=Chinmoy | দাসের=Das's | জামিন=bail | স্থগিত=stayed/suspended
- **Fresh-model ambiguity note:** স্থগিত = 'stayed', 'suspended' or 'put on hold'; in legal context 'stayed' (an order granting bail is stayed) is standard. It does not by itself mean bail was cancelled or revoked. Headline has no verb or tense; the court is not named.
- **PRESS literal gloss:** রাষ্ট্রদ্রোহ মামলায় = in the sedition case | চিন্ময় দাসের = Chinmoy Das's | জামিন = bail | স্থগিত = stayed/suspended.
- **Score: AGREE** — স্থগিত = stayed/suspended; 'stayed' is the correct legal register (fresh model concurs).

### H3 — reference headline (S-249)

- **Bengali:** আইনজীবী আলিফ হত্যার অভিযোগপত্রে প্রধান আসামি চিন্ময়
- **Ours (v06):** Chinmoy prime accused in charge sheet over lawyer Alif’s murder

| tool | UTC | output |
|---|---|---|
| Google (clients5) | 2026-12-22T04:10:25Z | Chinmoy is the main accused in the chargesheet for the murder of lawyer Alif |
| MyMemory | 2026-12-22T04:10:27Z | Chinmoy is the prime accused in the charge sheet for the murder of lawyer Alif. |
| DuckDuckGo (Mozhi) | 2026-12-22T04:10:29Z | Lawyer Alif murder case: Main accused Chinmoy |
| Yandex (Mozhi) | 2026-12-22T04:10:36Z | Chinmay is the main accused in the murder case of lawyer Alif. |
| Fresh-context model | 2026-12-22T04:10Z | Chinmoy named prime accused in charge sheet over lawyer Alif's murder |

- **Fresh-model gloss:** আইনজীবী=lawyer | আলিফ=Alif | হত্যার=of-murder/killing | অভিযোগপত্রে=in-charge-sheet | প্রধান=chief/main | আসামি=accused | চিন্ময়=Chinmoy
- **Fresh-model ambiguity note:** হত্যা = 'murder' or 'killing'; legal-neutral 'killing' is also possible. অভিযোগপত্র = 'charge sheet' (police final report recommending prosecution) — not an indictment or conviction. প্রধান আসামি = 'prime/main/principal accused'. Verb is implicit ('is/named').
- **PRESS literal gloss:** আইনজীবী = lawyer | আলিফ = Alif | হত্যার = of the murder/killing | অভিযোগপত্রে = in the charge sheet | প্রধান আসামি = prime accused | চিন্ময় = Chinmoy.
- **Score: AGREE** — Google/MyMemory/fresh: 'Chinmoy (is) the prime/main accused in the charge sheet for lawyer Alif's murder'. DDG/Yandex drop 'charge sheet' (MT loss).

### H4 — reference headline (S-191)

- **Bengali:** চিন্ময় কৃষ্ণকে চট্টগ্রাম কারাগার থেকে কেরাণীগঞ্জে স্থানান্তর
- **Ours (v06):** Chinmoy Krishna moved from Chattogram jail to Keraniganj

| tool | UTC | output |
|---|---|---|
| Google (clients5) | 2026-12-22T04:10:38Z | Transfer of Chinmoy Krishna from Chittagong Jail to Keraniganj |
| MyMemory | 2026-12-22T04:10:41Z | Transfer of Chinmoy Krishna from Chittagong Prison to Keraniganj |
| DuckDuckGo (Mozhi) | 2026-12-22T04:10:43Z | Chinmoy Krishna transferred from Chittagong jail to Keraniganj |
| Yandex (Mozhi) | 2026-12-22T04:10:44Z | Chinmay Krishna transferred from Chittagong jail to Keraniganj |
| Fresh-context model | 2026-12-22T04:10Z | Chinmoy Krishna transferred from Chattogram jail to Keraniganj |

- **Fresh-model gloss:** চিন্ময়=Chinmoy | কৃষ্ণকে=Krishna (object marker -কে) | চট্টগ্রাম=Chattogram/Chittagong | কারাগার=prison/jail | থেকে=from | কেরাণীগঞ্জে=to-Keraniganj | স্থানান্তর=transfer
- **Fresh-model ambiguity note:** Nominal headline (no finite verb); tense is implied past/recent. 'Keraniganj' here implies the prison there but the word 'prison' is not repeated. চট্টগ্রাম may be rendered Chattogram (current official) or Chittagong.
- **PRESS literal gloss:** চিন্ময় কৃষ্ণকে = Chinmoy Krishna (obj.) | চট্টগ্রাম কারাগার থেকে = from Chattogram jail | কেরাণীগঞ্জে = to Keraniganj | স্থানান্তর = transfer.
- **Score: AGREE** — All five: transferred from Chattogram/Chittagong jail to Keraniganj. Source spells কেরাণীগঞ্জ (ণ) — reproduced verbatim.

### H5 — reference headline (CL-SRC-012)

- **Bengali:** চট্টগ্রামে গেরুয়া পতাকাকাণ্ড: ১৯ জনের বিরুদ্ধে রাষ্ট্রদ্রোহ মামলা
- **Ours (v06):** Saffron flag incident in Chattogram: sedition case against 19

| tool | UTC | output |
|---|---|---|
| Google (clients5) | 2026-12-22T04:10:47Z | Ocher flag incident in Chittagong: Sedition case against 19 people |
| MyMemory | 2026-12-22T04:10:49Z | Saffron flag incident in Chittagong: Sedition case filed against 19 people |
| DuckDuckGo (Mozhi) | 2026-12-22T04:10:51Z | Chittagong saffron flag incident: Sedition case filed against 19 |
| Yandex (Mozhi) | 2026-12-22T04:10:53Z | Chittagong garua flag hoax: sedition case against 19 accused |
| Fresh-context model | 2026-12-22T04:10Z | Saffron flag incident in Chattogram: sedition case against 19 people |

- **Fresh-model gloss:** চট্টগ্রামে=in-Chattogram | গেরুয়া=saffron/ochre | পতাকাকাণ্ড=flag-affair/incident | ১৯=19 | জনের=of-persons | বিরুদ্ধে=against | রাষ্ট্রদ্রোহ=sedition | মামলা=case
- **Fresh-model ambiguity note:** গেরুয়া = saffron / ochre (colour associated with Hindu renunciants). -কাণ্ড: 'incident' vs 'affair/scandal'. রাষ্ট্রদ্রোহ: 'sedition' vs 'treason'. মামলা = case filed, not conviction.
- **PRESS literal gloss:** চট্টগ্রামে = in Chattogram | গেরুয়া = saffron/ochre | পতাকাকাণ্ড = flag affair | ১৯ জনের বিরুদ্ধে = against 19 | রাষ্ট্রদ্রোহ মামলা = sedition case.
- **Score: AGREE** — গেরুয়া = saffron/ochre; 'Saffron flag incident in Chattogram: sedition case against 19'.

### H6 — reference headline (S-183)

- **Bengali:** চট্টগ্রামে ৮ দফা দাবিতে হিন্দু সম্প্রদায়ের গণসমাবেশ, ঢাকা অভিমুখে লংমার্চের ঘোষণা
- **Ours (v06):** Hindu community rally in Chattogram on eight-point demand; long march to Dhaka announced

| tool | UTC | output |
|---|---|---|
| Google (clients5) | 2026-12-22T04:10:55Z | Mass gathering of Hindu community in Chittagong for 8-point demand, announcement of long march towards Dhaka |
| MyMemory | 2026-12-22T04:10:57Z | Hindu community holds a rally in Chittagong with 8 demands, announces a long march towards Dhaka |
| DuckDuckGo (Mozhi) | 2026-12-22T04:10:59Z | Hindu community rallies in Chittagong demanding 8-point demand, long march to Dhaka announced |
| Yandex (Mozhi) | 2026-12-22T04:11:01Z | Hindu community holds mass rally in Chittagong, announces long march towards Dhaka |
| Fresh-context model | 2026-12-22T04:10Z | Hindu community holds mass rally in Chattogram over 8-point demand, announces long march towards Dhaka |

- **Fresh-model gloss:** চট্টগ্রামে=in-Chattogram | ৮=8 | দফা=point/clause | দাবিতে=in-demand(of) | হিন্দু=Hindu | সম্প্রদায়ের=community's | গণসমাবেশ=mass-rally/gathering | ঢাকা=Dhaka | অভিমুখে=towards | লংমার্চের=of-long-march | ঘোষণা=announcement
- **Fresh-model ambiguity note:** গণসমাবেশ = 'mass rally', 'mass gathering' or 'public rally'. '৮ দফা দাবিতে' = 'pressing an 8-point demand' / 'over an 8-point charter of demands'. 'Hindu community' is the headline's attribution; who organised is not specified. Nominal headline, no finite verb.
- **PRESS literal gloss:** চট্টগ্রামে = in Chattogram | ৮ দফা দাবিতে = on/with an 8-point demand | হিন্দু সম্প্রদায়ের = of the Hindu community | গণসমাবেশ = mass rally | ঢাকা অভিমুখে = towards Dhaka | লংমার্চের = of a long march | ঘোষণা = announcement.
- **Score: AGREE** — 'Mass rally/rally of the Hindu community in Chattogram on an 8-point demand; long march towards Dhaka announced'. Yandex omits the demand (MT loss).

### H7 — reference headline (S-189)

- **Bengali:** চিন্ময়সহ ৩৯ জনের বিচার শুরুর আদেশ
- **Ours (v06):** Trial of 39 including Chinmoy ordered to begin

| tool | UTC | output |
|---|---|---|
| Google (clients5) | 2026-12-22T04:11:03Z | Order to start trial of 39 people including Chinmoy |
| MyMemory | 2026-12-22T04:11:05Z | Order to commence trial of 39 people, including Chinmoy |
| DuckDuckGo (Mozhi) | 2026-12-22T04:11:07Z | Trial of 39 including Chinmoy |
| Yandex (Mozhi) | 2026-12-22T04:11:09Z | The trial of 39 people, including |
| Fresh-context model | 2026-12-22T04:10Z | Order to start trial of 39 people including Chinmoy |

- **Fresh-model gloss:** চিন্ময়সহ=Chinmoy-including | ৩৯=39 | জনের=of-persons | বিচার=trial/judgment | শুরুর=of-beginning | আদেশ=order
- **Fresh-model ambiguity note:** বিচার শুরুর আদেশ literally 'order of the start of trial'; in South Asian procedure this usually corresponds to charges being framed and trial commencing, but the text itself only says 'order to begin trial'. বিচার can also mean 'justice/adjudication'. Issuing court not named.
- **PRESS literal gloss:** চিন্ময়সহ = including Chinmoy | ৩৯ জনের = of 39 persons | বিচার = trial | শুরুর = of the start | আদেশ = order.
- **Score: AGREE** — 'Order to start/commence trial of 39 including Chinmoy'. DDG and Yandex truncate (MT loss).

### H8 — reference headline (S-156)

- **Bengali:** সাম্প্রদায়িক সহিংসতার সত্যতা ১৩৫টিতে
- **Ours (v06):** Communal violence found true in 135 cases

| tool | UTC | output |
|---|---|---|
| Google (clients5) | 2026-12-22T04:11:11Z | The fact of communal violence in 135 |
| MyMemory | 2026-12-22T04:11:14Z | The truth about communal violence in 135 words |
| DuckDuckGo (Mozhi) | 2026-12-22T04:11:16Z | The truth of communal violence is 135 |
| Yandex (Mozhi) | 2026-12-22T04:11:18Z | The truth about communal violence in 135 |
| Fresh-context model | 2026-12-22T04:10Z | Communal violence found to be true in 135 [cases] |

- **Fresh-model gloss:** সাম্প্রদায়িক=communal/sectarian | সহিংসতার=of-violence | সত্যতা=truth/veracity/substantiation | ১৩৫টিতে=in-135 (classifier টি + locative তে)
- **Fresh-model ambiguity note:** Elliptical: the noun counted (cases/complaints/incidents) is omitted. সত্যতা '(found) true', 'substantiated', 'verified', 'corroborated'. Who did the finding is not stated in the headline. সাম্প্রদায়িক = 'communal' (South Asian sense: religious-community based) or 'sectarian'.
- **PRESS literal gloss:** সাম্প্রদায়িক = communal | সহিংসতার = of violence | সত্যতা = truth/veracity (i.e. found substantiated) | ১৩৫টিতে = in 135 (items).
- **Score: AGREE** — Literal: 'truth of communal violence in 135'; fresh: 'Communal violence found to be true in 135 [cases]'. Our 'found true in 135 cases' is right for the headline (the noun is elliptical; 'cases' is a fair supply).

### H9 — reference headline (S-076)

- **Bengali:** চট্টগ্রামে নিহত আইনজীবী সাইফুল ইসলাম আলিফের পরিচয় ও ঘটনা সম্পর্কে যা জানা যাচ্ছে
- **Ours (v06):** What is known about the identity of lawyer Saiful Islam Alif, killed in Chattogram, and the incident

| tool | UTC | output |
|---|---|---|
| Google (clients5) | 2026-12-22T04:11:20Z | What is known about the identity and incident of the lawyer Saiful Islam Alif who was killed in Chittagong |
| MyMemory | 2026-12-22T04:11:22Z | What is known about the identity of the lawyer Saifullah Islam Alif, who was killed in Chittagong, and the incident |
| DuckDuckGo (Mozhi) | 2026-12-22T04:11:24Z | What is known about the identity and incident of lawyer Saiful Islam Alif, who was killed in Chittagong |
| Yandex (Mozhi) | 2026-12-22T04:11:26Z | What is known about the identity and events of Saiful Islam Alif, a lawyer killed in Chittagong |
| Fresh-context model | 2026-12-22T04:10Z | What is known about the identity of lawyer Saiful Islam Alif, killed in Chattogram, and about the incident |

- **Fresh-model gloss:** চট্টগ্রামে=in-Chattogram | নিহত=killed/slain | আইনজীবী=lawyer | সাইফুল=Saiful | ইসলাম=Islam | আলিফের=Alif's | পরিচয়=identity/background | ও=and | ঘটনা=incident | সম্পর্কে=about | যা=what | জানা=known | যাচ্ছে=is-going (progressive passive: 'is being learned')
- **Fresh-model ambiguity note:** নিহত = 'killed' (neutral; does not by itself say murdered). পরিচয় = 'identity', 'who he was', 'background/profile'. 'যা জানা যাচ্ছে' = 'what is known (so far)' / 'what we are learning' — the progressive implies information still emerging.
- **PRESS literal gloss:** চট্টগ্রামে = in Chattogram | নিহত = killed | আইনজীবী = lawyer | সাইফুল ইসলাম আলিফের = of Saiful Islam Alif | পরিচয় = identity | ও = and | ঘটনা = the incident | সম্পর্কে = about | যা = what | জানা যাচ্ছে = is being learned/known.
- **Score: AGREE** — All five agree. Bibliographic note: the string we cite is the page's <title>/og:title; the visible on-page h1 is the shorter 'চট্টগ্রামে নিহত আইনজীবীর পরিচয় সম্পর্কে যা জানা যাচ্ছে' ('What is known about the identity of the lawyer killed in Chattogram'). Either is defensible; APA prefers the displayed headline. Optional, references only (no word-count effect).

### P1 — paraphrase of Bengali source (S-156)

- **Bengali:** সমকাল ২১ জেলার ৯৮১ অভিযোগের ২৯৬টির তথ্যানুসন্ধান কর ১৩৫টিতে সাম্প্রদায়িক সহিংসতার সত্যতা পেয়েছে। মন্দির দখল, হামলাসহ ৩৮ অভিযোগের সত্যতা মেলেনি। বাকি ১২৩ ঘটনা রাজনৈতিক বিরোধে হয়েছে। আক্রান্তরা আওয়ামী লীগের পদধারী নেতা।
- **Ours (v06):** Samakal investigated 296 of 981 listed allegations in 21 districts, chosen by the paper rather than at random, and found communal violence in 135, political disputes whose victims were Awami League office-holders in 123, and 38 not true

| tool | UTC | output |
|---|---|---|
| Google (clients5) | 2026-12-22T04:11:28Z | Samakal's investigation of 296 out of 981 complaints in 21 districts found evidence of communal violence in 135 cases. The truth of 38 allegations including temple encroachment and attack was not found. The remaining 123 incidents were due to political disputes. The victims are incumbent leaders of Awami League. |
| MyMemory | 2026-12-22T04:11:31Z | Samakal investigated 296 out of 981 complaints from 21 districts and found evidence of communal violence in 135 cases. 38 allegations, including temple takeovers and attacks, could not be verified. The remaining 123 incidents were due to political rivalry. The victims were leaders holding positions in the Awami League. |
| DuckDuckGo (Mozhi) | 2026-12-22T04:11:33Z | Of the 981 complaints in 21 districts, 296 were found to be of communal violence. The truth of 38 allegations, including temple grabbing and attacks, was not found. The remaining 123 incidents were related to political disputes. The victims are Awami League office-bearers. |
| Yandex (Mozhi) | 2026-12-22T04:11:35Z | Out of 981 complaints in 21 districts, 296 were found to be facts of communal violence and 135 were found to be facts of communal violence. 38 charges, including Temple seizure and assault, have not been substantiated. The remaining 123 cases were in political disputes. The victims are Awami League leaders. |
| Fresh-context model | 2026-12-22T04:10Z | Samakal, having carried out fact-finding on 296 of 981 complaints from 21 districts, found communal violence substantiated in 135. Thirty-eight complaints, including temple occupation and attacks, were not substantiated. The remaining 123 incidents arose from political disputes. The victims are office-holding Awami League leaders. |

- **Fresh-model gloss:** সমকাল=Samakal (newspaper) | ২১=21 | জেলার=of-districts | ৯৮১=981 | অভিযোগের=of-complaints/allegations | ২৯৬টির=of-296 | তথ্যানুসন্ধান=fact-finding/inquiry | কর=do [sic, likely করে=having-done] | ১৩৫টিতে=in-135 | সাম্প্রদায়িক=communal | সহিংসতার=of-violence | সত্যতা=truth/substantiation | পেয়েছে=has-found | মন্দির=temple | দখল=occupation/seizure/grabbing | হামলাসহ=attack-including | ৩৮=38 | অভিযোগের=of-complaints | সত্যতা=truth | মেলেনি=was-not-found/did-not-tally | বাকি=remaining | ১২৩=123 | ঘটনা=incidents | রাজনৈতিক=political | বিরোধে=in/from-dispute | হয়েছে=happened | আক্রান্তরা=the-attacked/victims | আওয়ামী=Awami | লীগের=League's | পদধারী=post-holding | নেতা=leaders
- **Fresh-model ambiguity note:** 'কর' is almost certainly a typo or truncation of 'করে' (having done); read literally the sentence is ungrammatical. 'সমকাল' at the start could be the newspaper as subject (the paper did the fact-finding) or a source tag/dateline. অভিযোগ = 'complaints' or 'allegations'. সত্যতা পেয়েছে / সত্যতা মেলেনি = 'found substantiated' / 'not substantiated' (or 'true'/'not borne out'); 'not substantiated' does not necessarily mean proven false. দখল = 'occupation', 'seizure' or 'land-grabbing'. 'রাজনৈতিক বিরোধে হয়েছে' = 'arose from / occurred due to political disputes'. Scope of the final sentence is ambiguous: 'the victims' most naturally refers to the 123 political-dispute incidents, but could be read more broadly. পদধারী নেতা = 'office-bearing leaders' / 'leaders holding party posts'. The numbers 135+38+123 = 296.
- **PRESS literal gloss:** ... ৩৮ অভিযোগের = of 38 allegations | সত্যতা = truth | মেলেনি = was not found/obtained → 'could not be substantiated', NOT 'were found false'. Also: সমকাল ... ২৯৬টির তথ্যানুসন্ধান কর[ে] = Samakal, having fact-checked 296 of them; nothing in the passage (or elsewhere in the article) states how the 296 were chosen.
- **P1a: DISAGREE** — Paper: '38 not true'. Source: '৩৮ অভিযোগের সত্যতা মেলেনি' = truth not found / not substantiated. All five renderings: 'truth … was not found' (Google, DDG), 'could not be verified' (MyMemory), 'not substantiated' (Yandex, fresh). None says 'false'. 'Not true' asserts falsity; Samakal only says it could not confirm them.
- **P1b: MINOR** — 'chosen by the paper rather than at random' is our inference, not a translation: Samakal does not describe its selection (district sub-counts — 10 of 87 Panchagarh, 10 of 44 Lalmonirhat, all 42 Bogura, all 13 Chattogram — show the paper chose them). Defensible; no change needed, but RECORD should say it is an inference.

### P2 — paraphrase of Bengali source (S-156)

- **Bengali:** আওয়ামী লীগের আক্রান্ত মুসলমান নেতাকর্মীর নাম তালিকায় নেই কেন? হিন্দু নেতাকর্মী আক্রান্ত হওয়াই কী সংখ্যালঘু নির্যাতন– এসব প্রশ্নে মনীন্দ্র কুমার বলেন, ‘সরকার তদন্ত করুক। একটি সাম্প্রদায়িক সহিংসতাও তো গ্রহণযোগ্য নয়।’
- **Ours (v06):** Samakal also asked why Muslim Awami League activists attacked in the same incidents were absent from the list; the council's officer replied 'let the government investigate'

| tool | UTC | output |
|---|---|---|
| Google (clients5) | 2026-12-22T04:11:37Z | Why is the name of Awami League Muslim leaders and activists not in the list? Manindra Kumar said to these questions, "Let the government do an investigation." Even a communal violence is not acceptable. |
| MyMemory | 2026-12-22T04:11:39Z | Why are the names of the Muslim leaders and activists of the Awami League who were attacked not included in the list? When asked whether the attacks on Hindu leaders constitute persecution of minorities, Manindra Kumar said, "Let the government investigate. Even a single instance of communal violence is unacceptable." |
| DuckDuckGo (Mozhi) | 2026-12-22T04:11:42Z | Why is the name of the Muslim leader and activist of the Awami League not on the list? Asked whether the attack on Hindu leaders and activists is a minority persecution, Manindra Kumar said, "Let the government investigate. Even a single communal violence is not acceptable. ' |
| Yandex (Mozhi) | 2026-12-22T04:11:43Z | Why is the name of the Muslim leader of the Awami League not on the list? Asked whether the attack on the Hindu leader was an atrocity on the minority community, Kumar said the government should investigate. Communal violence is unacceptable.’ |
| Fresh-context model | 2026-12-22T04:10Z | Why are the names of Awami League's Muslim leaders and activists who were attacked not on the list? Is the mere fact that Hindu leaders and activists were attacked minority persecution? To these questions, Manindra Kumar said, 'Let the government investigate. Not even a single act of communal violence is acceptable, after all.' |

- **Fresh-model gloss:** আওয়ামী=Awami | লীগের=League's | আক্রান্ত=attacked | মুসলমান=Muslim | নেতাকর্মীর=of-leaders-and-workers | নাম=names | তালিকায়=in-list | নেই=is-not | কেন=why | হিন্দু=Hindu | নেতাকর্মী=leaders-and-workers | আক্রান্ত=attacked | হওয়াই=being-itself (হওয়া=being + emphatic ই) | কী=[question particle; lit. 'what'] | সংখ্যালঘু=minority | নির্যাতন=persecution/oppression | এসব=these | প্রশ্নে=on-questions | মনীন্দ্র=Manindra | কুমার=Kumar | বলেন=said (honorific) | সরকার=government | তদন্ত=investigation | করুক=let-do | একটি=one/a-single | সাম্প্রদায়িক=communal | সহিংসতাও=violence-even | তো=surely/after-all (emphatic particle) | গ্রহণযোগ্য=acceptable | নয়=is-not
- **Fresh-model ambiguity note:** নেতাকর্মী = 'leaders and activists' / 'leaders and workers' (party cadres). 'হওয়াই কী' — standard Bengali yes/no particle is কি; কী usually means 'what'. Read as a yes/no question: 'Is the mere fact ... persecution?'; the emphatic ই gives 'merely/in itself'. নির্যাতন = 'persecution', 'oppression', 'abuse' or 'torture' depending on register; 'persecution' fits 'সংখ্যালঘু নির্যাতন'. The questions are posed by the reporter; the quote is the answer. তো adds emphasis ('surely', 'after all', 'even one... is not'); it may be left untranslated. 'Let the government investigate' see Q1 (demand vs deflection). 'একটি ... ও' = 'even one'.
- **PRESS literal gloss:** আওয়ামী লীগের = of the Awami League | আক্রান্ত = attacked | মুসলমান = Muslim | নেতাকর্মীর = of leaders/activists | নাম = names | তালিকায় = in the list | নেই কেন = why not present. No word for 'in the same incidents' (একই ঘটনায়) appears.
- **Score: DISAGREE** — Paper: 'why Muslim Awami League activists attacked in the same incidents were absent from the list'. Source asks 'আওয়ামী লীগের আক্রান্ত মুসলমান নেতাকর্মীর নাম তালিকায় নেই কেন?' = why are attacked Muslim Awami League leaders/activists not on the list. No word for 'in the same incidents' (একই ঘটনায়) appears here or in the context sentence P2b; all five renderings agree. Only the Trishal fire example (Muslim shop-owners, not AL activists) is 'the same incident'. The phrase adds a claim.

### P2b — context for P2 (S-156)

- **Bengali:** যদিও ক্ষমতাচ্যুত দলের আক্রান্ত মুসলমান নেতাকর্মীর নাম নেই তালিকায়।
- **Ours (v06):** (context for 'attacked in the same incidents')

| tool | UTC | output |
|---|---|---|
| Google (clients5) | 2026-12-22T04:11:46Z | Although the name of the affected Muslim activists of the ousted party is not in the list. |
| MyMemory | 2026-12-22T04:11:48Z | However, the list does not include the names of the Muslim leaders of the ousted party who were attacked. |
| DuckDuckGo (Mozhi) | 2026-12-22T04:11:50Z | However, the name of the Muslim leader and activist of the ousted party is not on the list. |
| Yandex (Mozhi) | 2026-12-22T04:11:52Z | However, the name of the Muslim leader of the ousted party is not on the list. |
| Fresh-context model | 2026-12-22T04:10Z | However, the names of the ousted party's Muslim leaders and activists who were attacked are not on the list. |

- **Fresh-model gloss:** যদিও=although/though | ক্ষমতাচ্যুত=deposed/ousted-from-power | দলের=party's | আক্রান্ত=attacked | মুসলমান=Muslim | নেতাকর্মীর=of-leaders-and-workers | নাম=names | নেই=is-not | তালিকায়=in-list
- **Fresh-model ambiguity note:** যদিও normally 'although' introducing a subordinate clause; used here as a standalone sentence it works as 'However,' / 'Even so,' / 'Though,'. ক্ষমতাচ্যুত = 'ousted', 'deposed', 'toppled', 'removed from power' — which party is not named in this sentence. নেতাকর্মী = 'leaders and activists/workers'.
- **PRESS literal gloss:** যদিও = although/however | ক্ষমতাচ্যুত দলের = of the ousted party | আক্রান্ত মুসলমান নেতাকর্মীর নাম = names of attacked Muslim leaders/activists | নেই তালিকায় = are not in the list.
- **Score: (context)** — Context sentence for P2; confirms no 'same incidents' wording.

### P3 — paraphrase of Bengali source (S-183)

- **Bengali:** এলাকায় এলাকায় একেকটা যুব গোষ্ঠী গড়ে তুলুন। আমাদের দেবালয় আমরা পাহারা দেব।
- **Ours (v06):** He also urged followers to form youth groups to guard temples

| tool | UTC | output |
|---|---|---|
| Google (clients5) | 2026-12-22T04:11:54Z | Build youth groups in each area. We will guard our temple. |
| MyMemory | 2026-12-22T04:11:56Z | Form youth groups in each area. We will guard our temples. |
| DuckDuckGo (Mozhi) | 2026-12-22T04:11:58Z | Create a youth group in every locality. We will guard our temples. |
| Yandex (Mozhi) | 2026-12-22T04:11:59Z | Create youth groups in the area. We will guard the temple. |
| Fresh-context model | 2026-12-22T04:10Z | Build a youth group in every area. We ourselves will guard our temples. |

- **Fresh-model gloss:** এলাকায়=in-area | এলাকায়=in-area (reduplication = in each area) | একেকটা=one-each | যুব=youth | গোষ্ঠী=group | গড়ে=building (participle) | তুলুন=raise-up (honorific imperative; গড়ে তোলা=build/form) | আমাদের=our | দেবালয়=temple(s) (lit. abode of gods) | আমরা=we | পাহারা=guard/watch | দেব=will-give (পাহারা দেওয়া=to guard)
- **Fresh-model ambiguity note:** গোষ্ঠী = 'group', 'band' or 'collective'; neutral, not inherently militant. পাহারা দেব = 'will guard', 'will keep watch over', 'will stand guard'. Repeated 'আমাদের ... আমরা' gives emphasis 'we ourselves'. দেবালয় may be singular or plural. Honorific imperative তুলুন addresses an audience politely ('please build').
- **Score: AGREE** — 'Build/form a youth group in every area. We (ourselves) will guard our temples.'

### P4 — paraphrase of Bengali source (S-183)

- **Bengali:** এটা সুশৃঙ্খল আন্দোলন, রাজনৈতিক আন্দোলন নয়।
- **Ours (v06):** called theirs a disciplined, not a political, movement

| tool | UTC | output |
|---|---|---|
| Google (clients5) | 2026-12-22T04:12:01Z | It is a disciplined movement, not a political movement. |
| MyMemory | 2026-12-22T04:12:03Z | This is a disciplined movement, not a political movement. |
| DuckDuckGo (Mozhi) | 2026-12-22T04:12:05Z | This is an orderly movement, not a political movement. |
| Yandex (Mozhi) | 2026-12-22T04:12:07Z | This is an orderly movement, not a political movement. |
| Fresh-context model | 2026-12-22T04:10Z | This is a disciplined movement, not a political movement. |

- **Fresh-model gloss:** এটা=this | সুশৃঙ্খল=disciplined/orderly (সু=good + শৃঙ্খল=order) | আন্দোলন=movement/agitation | রাজনৈতিক=political | আন্দোলন=movement | নয়=is-not
- **Fresh-model ambiguity note:** সুশৃঙ্খল = 'disciplined', 'orderly' or 'well-organised'. আন্দোলন = 'movement', 'campaign', 'agitation' or 'protest'.
- **Score: AGREE** — 'This is a disciplined (orderly) movement, not a political movement.'

### P5 — paraphrase of Bengali source (S-185 bdnews24 2024a (Jugantor 2024 identical sections))

- **Bengali:** [নাম] নামের এক ব্যক্তি বুধবার গভীর রাতে নগরীর কোতোয়ালি থানায় দণ্ডিবিধির ১২০(খ)/ ১২৪(ক)/ ১৫৩(ক)/ ১০৯/৩৪ ধারায় মামলাটি দায়ের করেন।
- *Redaction before sending:* complainant's name replaced by [নাম] before sending (paper names him by role)
- **Ours (v06):** Two Bengali-language outlets give the sections as 120B (criminal conspiracy), 124A (sedition), 153A (promoting enmity between groups), 109 (abetment) and 34 (common intention) of the Penal Code

| tool | UTC | output |
|---|---|---|
| Google (clients5) | 2026-12-22T04:12:09Z | A person named [Name] filed the case under section 120(b)/124(a)/153(a)/109/34 of the Penal Code at the city's Kotwali police station on Wednesday late night. |
| MyMemory | 2026-12-22T04:12:11Z | A person named [Name] filed the case under Sections 120(B)/124(A)/153(A)/109/34 of the Penal Code at the Kotwali Police Station in the city late on Wednesday night. |
| DuckDuckGo (Mozhi) | 2026-12-22T04:12:14Z | A man named [name] filed the case with Kotwali Police Station on Wednesday night under sections 120 (b) / 124 (a) / 153 (a) / 109 / 34 of the Penal Code. |
| Yandex (Mozhi) | 2026-12-22T04:12:15Z | A case under Sections 120(B)/ 124(A)/ 153(A)/ 109/34 of the IPC was registered at Kotwali police station on Wednesday night. |
| Fresh-context model | 2026-12-22T04:10Z | A person named [name] filed the case late on Wednesday night at the city's Kotwali police station under sections 120(B)/124(A)/153(A)/109/34 of the Penal Code. |

- **Fresh-model gloss:** [নাম]=[name] | নামের=named | এক=one/a | ব্যক্তি=person | বুধবার=Wednesday | গভীর=deep | রাতে=at-night | নগরীর=of-the-city | কোতোয়ালি=Kotwali | থানায়=at-police-station | দণ্ডিবিধির=of-Penal-Code [sic, for দণ্ডবিধির] | ১২০(খ)=120(B) | ১২৪(ক)=124(A) | ১৫৩(ক)=153(A) | ১০৯=109 | ৩৪=34 | ধারায়=under-sections | মামলাটি=the-case | দায়ের=filing | করেন=did (honorific)
- **Fresh-model ambiguity note:** দণ্ডিবিধি is a misspelling of দণ্ডবিধি ('Penal Code'). Bengali letters খ and ক stand for sub-section letters B and A. 'গভীর রাতে' = 'late at night' / 'in the dead of night'; it may fall after midnight (i.e. early Thursday), not determinable from text. 'মামলাটি দায়ের করেন' = 'filed/lodged the case'. Kotwali is a proper name (police station), not translated.
- **Score: AGREE** — Sections 120(খ=B)/124(ক=A)/153(ক=A)/109/34 of the Penal Code; source typo দণ্ডিবিধি (bdnews24) vs দণ্ডবিধি (Jugantor), same sections. Yandex 'IPC' is an MT error (Bangladesh Penal Code).

### P6 — paraphrase of Bengali source (S-191 bdnews24 2026b)

- **Bengali:** ওই ঘটনায় আইনজীবী আলিফের বাবার করা মামলায় চিন্ময় কৃষ্ণ ব্রহ্মচারীর নাম না থাকলেও পুলিশ তদন্ত প্রতিবেদনে তাকে প্রধান আসামি করে।
- **Ours (v06):** According to bdnews24, Das was not named in the father's FIR; police later made him the prime accused

| tool | UTC | output |
|---|---|---|
| Google (clients5) | 2026-12-22T04:12:18Z | In the case filed by lawyer Alif's father, Chinmoy Krishna Brahmachari was not named in the police investigation report but made him the main accused. |
| MyMemory | 2026-12-22T04:12:22Z | Although Chinmoy Krishna Brahmachari's name was not mentioned in the case filed by lawyer Alif's father, the police named him as the main accused in the investigation report. |
| DuckDuckGo (Mozhi) | 2026-12-22T04:12:24Z | Although Chinmoy Krishna Brahmachari was not named in the case filed by lawyer Alif's father, the police made him the main accused in the investigation report. |
| Yandex (Mozhi) | 2026-12-22T04:12:26Z | Chinmay Krishna Brahmachari, though not named in the case filed by lawyer Alif's father, was named as the prime accused in the police investigation report. |
| Fresh-context model | 2026-12-22T04:10Z | Although Chinmoy Krishna Brahmachari was not named in the case filed by lawyer Alif's father over that incident, the police made him the prime accused in the investigation report. |

- **Fresh-model gloss:** ওই=that | ঘটনায়=in/over-incident | আইনজীবী=lawyer | আলিফের=Alif's | বাবার=father's | করা=filed (lit. done) | মামলায়=in-case | চিন্ময়=Chinmoy | কৃষ্ণ=Krishna | ব্রহ্মচারীর=Brahmachari's | নাম=name | না=not | থাকলেও=even-though-being (থাকা=be + -লেও concessive) | পুলিশ=police | তদন্ত=investigation | প্রতিবেদনে=in-report | তাকে=him | প্রধান=prime | আসামি=accused | করে=makes/made
- **Fresh-model ambiguity note:** করে here is simple present used as narrative past ('made'). তদন্ত প্রতিবেদন = 'investigation report'; in context it may correspond to the charge sheet, but the text says 'investigation report'. প্রধান আসামি = 'prime/main/principal accused'. The concessive -লেও = 'although/even though'.
- **Score: AGREE** — 'Although not named in the case filed by Alif's father, police made him the prime accused in the investigation report' (Google garbles; others agree). 'Investigation report' = the police report/charge sheet.

### P7 — paraphrase of Bengali source (S-191 bdnews24 2026b)

- **Bengali:** বিডিনিউজ টোয়েন্টিফোর ডটকমকে তিনি বলেন, ‘রুটিন’ প্রক্রিয়ার অংশ হিসেবে তাকে কেরাণীগঞ্জে স্থানান্তর করা হয়েছে। “এটি সাধারণ প্রক্রিয়া। যেকোনো হাজতি বা কয়েদীকে যেকোন কারাগারে স্থানান্তর করা যায়।”
- **Ours (v06):** the jail authorities described the transfer as routine

| tool | UTC | output |
|---|---|---|
| Google (clients5) | 2026-12-22T04:12:28Z | He told bdnews24.com that he was transferred to Keraniganj as part of the 'routine' process. "This is the normal process. Any arrestee or prisoner can be transferred to any jail." |
| MyMemory | 2026-12-22T04:12:31Z | He told bdnews24.com that he was transferred to Keraniganj as part of the ‘routine’ process. “This is a standard procedure. Any remand prisoner or convict can be transferred to any prison.” |
| DuckDuckGo (Mozhi) | 2026-12-22T04:12:34Z | He told bdnews24.com that he has been shifted to Keraniganj as part of the 'routine' process. "This is a normal process. Any prisoner or prisoner can be transferred to any jail. " |
| Yandex (Mozhi) | 2026-12-22T04:12:35Z | He told <url> that he has been shifted to Keraniganj as part of the’ routine ' process. “This is a normal process. Any Hajjati or prisoner can be transferred to any prison.” |
| Fresh-context model | 2026-12-22T04:10Z | He told bdnews24.com that he had been transferred to Keraniganj as part of a 'routine' process. "This is a normal procedure. Any under-trial prisoner or convict can be transferred to any prison." |

- **Fresh-model gloss:** বিডিনিউজ=bdnews | টোয়েন্টিফোর=twenty-four | ডটকমকে=to-dot-com (bdnews24.com) | তিনি=he/she (honorific) | বলেন=said | রুটিন=routine | প্রক্রিয়ার=of-process | অংশ=part | হিসেবে=as | তাকে=him/her | কেরাণীগঞ্জে=to-Keraniganj | স্থানান্তর=transfer | করা=done | হয়েছে=has-been | এটি=this | সাধারণ=normal/ordinary | প্রক্রিয়া=process/procedure | যেকোনো=any | হাজতি=under-trial-detainee | বা=or | কয়েদীকে=convicted-prisoner (object) | যেকোন=any | কারাগারে=to-prison | স্থানান্তর=transfer | করা=do | যায়=can-be (passive potential)
- **Fresh-model ambiguity note:** তিনি and তাকে are gender-neutral (he/she; him/her); the speaker and the person transferred are different people, neither identified in the passage. হাজতি = detainee held in custody pending trial (under-trial prisoner); কয়েদী = convicted/sentenced prisoner — the pair together means 'any prisoner'. সাধারণ = 'normal', 'ordinary', 'standard'. 'করা হয়েছে' = 'has been/was transferred'.
- **Score: AGREE** — Jail superintendent: transfer was part of a 'routine' process (loan-word রুটিন in the Bengali).

### P8 — paraphrase of Bengali source (S-249 bdnews24 2025b)

- **Bengali:** মোট ৩৮ জনকে আসামি করে মামলার অভিযোগপত্র আদালতে জমা দেওয়া হয়েছে। মামলার প্রধান আসামি চিন্ময় দাস ব্রহ্মচারী।
- **Ours (v06):** On 1 July 2025 police charged 38 people, Das as prime accused

| tool | UTC | output |
|---|---|---|
| Google (clients5) | 2026-12-22T04:12:38Z | A total of 38 accused have been submitted to the court in the charge sheet of the case. The main accused in the case is Chinmoy Das Brahmachari. |
| MyMemory | 2026-12-22T04:12:41Z | A charge sheet naming a total of 38 accused has been submitted to the court. The prime accused in the case is Chinmoy Das Brahmachari. |
| DuckDuckGo (Mozhi) | 2026-12-22T04:12:43Z | A total of 38 people have been accused in the case. The main accused in the case is Chinmoy Das Brahmachari. |
| Yandex (Mozhi) | 2026-12-22T04:12:45Z | A total of 38 cases have been registered against the accused. The main accused in the case is Chinmoy Das Brahmachari. |
| Fresh-context model | 2026-12-22T04:10Z | The charge sheet in the case, naming a total of 38 people as accused, has been submitted to the court. The prime accused in the case is Chinmoy Das Brahmachari. |

- **Fresh-model gloss:** মোট=total | ৩৮=38 | জনকে=persons (object) | আসামি=accused | করে=having-made | মামলার=of-case | অভিযোগপত্র=charge-sheet | আদালতে=to/in-court | জমা=deposit/submission | দেওয়া=given | হয়েছে=has-been | মামলার=of-case | প্রধান=prime | আসামি=accused | চিন্ময়=Chinmoy | দাস=Das | ব্রহ্মচারী=Brahmachari
- **Fresh-model ambiguity note:** অভিযোগপত্র = 'charge sheet' (police report), not an indictment. 'জমা দেওয়া হয়েছে' = 'has been submitted/filed'; submission is not acceptance by the court. Who submitted is not stated (passive).
- **Score: AGREE** — 'Charge sheet naming 38 accused submitted; prime accused Chinmoy Das Brahmachari' (DDG/Yandex garble).

### P9 — paraphrase of Bengali source (S-189 Prothom Alo 2026a)

- **Bengali:** আদালত সূত্র জানায়, সাইফুল হত্যার আসামিদের মধ্যে [নাম ১], [নাম ২] ও [নাম ৩] আদালতে স্বীকারোক্তিমূলক জবানবন্দি দিয়েছেন। এতে উল্লেখ করা হয়, আইনজীবীর ঘাড়ে বঁটি দিয়ে দুটি কোপ দেন [নাম ২]; আর কিরিচ দিয়ে কোপান [নাম ১]।
- *Redaction before sending:* co-accused names replaced by [নাম ১–৩] before sending
- **Ours (v06):** Prothom Alo reports, citing court sources, that three co-accused made confessional statements describing the attack

| tool | UTC | output |
|---|---|---|
| Google (clients5) | 2026-12-22T04:12:47Z | According to court sources, [name 1], [name 2] and [name 3] among the accused in Saiful's murder have given a confessional statement in the court. It mentions that the lawyer's neck is tied with a noose and given two kopecks [name 2]; And Kopan [name 1] with kirich. |
| MyMemory | 2026-12-22T04:12:50Z | According to court sources, among the accused in the murder of Saifullah, [Name 1], [Name 2] and [Name 3] gave confessional statements in court. It is mentioned that [Name 2] struck the lawyer's neck twice with a machete, and [Name 1] struck him with a dagger. |
| DuckDuckGo (Mozhi) | 2026-12-22T04:12:52Z | According to court sources, among the accused in the Saiful murder, [Name 1], [Name 2] and [Name 3] gave confessional statements to the court. It was mentioned that he gave two whips to the lawyer's neck [Name 2]; and Kopan [Name 1] with a knife. |
| Yandex (Mozhi) | 2026-12-22T04:12:54Z | According to the court sources, Saiful [name 1], [Name 2] and [name 3] of the accused in the murder have given confessional testimony in the court. In it, it is mentioned that the lawyer gives two Kops with a noose around his neck [name 2]; and the Kopan with a kirich [name 1]. |
| Fresh-context model | 2026-12-22T04:10Z | Court sources said that among those accused of Saiful's murder, [name 1], [name 2] and [name 3] have given confessional statements in court. These state that [name 2] struck the lawyer twice on the neck with a boti, and [name 1] hacked him with a kirich. |

- **Fresh-model gloss:** আদালত=court | সূত্র=source(s) | জানায়=informs/said | সাইফুল=Saiful | হত্যার=of-murder | আসামিদের=of-accused | মধ্যে=among | [নাম ১]=[name 1] | [নাম ২]=[name 2] | ও=and | [নাম ৩]=[name 3] | আদালতে=in-court | স্বীকারোক্তিমূলক=confessional | জবানবন্দি=statement/deposition | দিয়েছেন=have-given | এতে=in-this | উল্লেখ=mention | করা=done | হয়=is | আইনজীবীর=lawyer's | ঘাড়ে=on-neck | বঁটি=boti (fixed curved blade) | দিয়ে=with | দুটি=two | কোপ=chop/blow | দেন=gives/gave | [নাম ২]=[name 2] | আর=and | কিরিচ=kirich (short sword/machete) | দিয়ে=with | কোপান=hacks/hacked | [নাম ১]=[name 1]
- **Fresh-model ambiguity note:** জানায় is present form used for past reporting ('said'). স্বীকারোক্তিমূলক জবানবন্দি = 'confessional statement' (recorded before a magistrate); it is an accused's statement, not a finding of guilt. ঘাড় = 'neck' / 'nape' / back of neck-shoulder. বঁটি = a curved blade mounted on a base used for cutting in kitchens; 'boti' is usually kept with a gloss. কিরিচ = 'kirich', a short sword/large knife; 'machete' is an approximation. কোপ/কোপানো = 'chop', 'hack', 'strike with a blade'. The second verb কোপান has no count, so number of blows by [name 1] is unspecified.
- **Score: AGREE** — Court sources: three accused gave confessional statements describing blows to the lawyer (Google/Yandex garble বঁটি/কোপ). Matches 'three co-accused made confessional statements describing the attack'.

### P10 — paraphrase of Bengali source (S-189 Prothom Alo 2026a)

- **Bengali:** পরে বাদী নারাজি দিলে একই বছরের ২৫ আগস্ট আদালত আসামি [নাম]সহ ৩৯ জনের বিরুদ্ধে অভিযোগপত্র গ্রহণ করেন।
- *Redaction before sending:* added accused's name replaced by [নাম]
- **Ours (v06):** After a naraji (no-confidence) petition by the complainant, the court accepted the charge sheet against 39 accused, one more than the police had named, on 25 August 2025

| tool | UTC | output |
|---|---|---|
| Google (clients5) | 2026-12-22T04:12:56Z | Later, when the plaintiff objected, on August 25 of the same year, the court accepted the charge sheet against 39 people including the accused [name]. |
| MyMemory | 2026-12-22T04:12:58Z | Later, when the plaintiff filed an objection, the court accepted the charge sheet against 39 people, including the defendant [name], on August 25 of the same year. |
| DuckDuckGo (Mozhi) | 2026-12-22T04:13:00Z | Later, on August 25 of the same year, the court accepted the charge sheet against 39 people, including the accused. |
| Yandex (Mozhi) | 2026-12-22T04:13:02Z | Later, when the plaintiff refused, on August 25 of the same year, the court accepted the charge sheet against 39 people, including the defendant [name]. |
| Fresh-context model | 2026-12-22T04:10Z | Later, after the complainant filed a naraji (objection) petition, on 25 August of the same year the court accepted the charge sheet against 39 people including the accused [name]. |

- **Fresh-model gloss:** পরে=later | বাদী=complainant/plaintiff | নারাজি=naraji (objection/no-confidence petition) | দিলে=upon-giving/when-gave (conditional -লে) | একই=same | বছরের=of-year | ২৫=25 | আগস্ট=August | আদালত=court | আসামি=accused | [নাম]সহ=[name]-including | ৩৯=39 | জনের=of-persons | বিরুদ্ধে=against | অভিযোগপত্র=charge-sheet | গ্রহণ=acceptance | করেন=did (honorific)
- **Fresh-model ambiguity note:** নারাজি (naraji) is a complainant's objection petition against a police report; rendered as 'naraji petition', 'objection petition' or 'no-confidence petition'. -লে (দিলে) can be temporal ('when/after') or conditional; here temporal. The text does not say whether the 39-person charge sheet is the same as an earlier one or a fresh one after the naraji. 'Same year' is not specified in this passage. অভিযোগপত্র গ্রহণ = 'accepted/took cognisance of the charge sheet'.
- **PRESS literal gloss:** পরে = later | বাদী = complainant | নারাজি দিলে = on filing a naraji (objection / 'no-confidence') petition | একই বছরের ২৫ আগস্ট = 25 August of the same year | আদালত = the court | আসামি [নাম]সহ ৩৯ জনের বিরুদ্ধে = against 39 persons including accused [name] | অভিযোগপত্র গ্রহণ করেন = accepted the charge sheet.
- **Score: AGREE** — After the complainant's নারাজি, on 25 Aug the court accepted the charge sheet against 39. MT/fresh render নারাজি as 'objection'; 'no-confidence (naraji) petition' is the Daily Star's standard gloss (10+ Daily Star pages, e.g. thedailystar.net/naraji-petition-against-charge-sheet-in-milky-murder-case-27755). Optional same-length alternative: '(objection)'.

### P11 — paraphrase of Bengali source (S-189 Prothom Alo 2026a)

- **Bengali:** কড়া নিরাপত্তার মধ্য দিয়ে সকাল পৌনে ১০টার দিকে চিন্ময়সহ এই মামলার ২৩ আসামিকে চট্টগ্রাম কারাগার থেকে আদালতে হাজির করা হয়। মামলার বাকি ১৬ জন পলাতক।
- **Ours (v06):** 23 were in custody and 16 absconding

| tool | UTC | output |
|---|---|---|
| Google (clients5) | 2026-12-22T04:13:04Z | The 23 accused in this case, including Chinmoy, were brought to the court from the Chittagong jail at around 10:15 am through tight security. The remaining 16 people in the case are absconding. |
| MyMemory | 2026-12-22T04:13:07Z | Under tight security, 23 accused in this case, including Chinmoy, were brought from Chittagong Central Jail to the court around 9:45 a.m. The remaining 16 accused in the case are absconding. |
| DuckDuckGo (Mozhi) | 2026-12-22T04:13:09Z | The 23 accused in the case, including Chinmoy, were produced before the court from Chittagong Jail around 10:45 am amid tight security. The remaining 16 accused in the case are absconding. |
| Yandex (Mozhi) | 2026-12-22T04:13:11Z | The 23 accused in the case, including Chinmay, were produced before the court from Chittagong jail at around 10 am. The remaining 16 are absconding. |
| Fresh-context model | 2026-12-22T04:10Z | Under tight security, at around 9:45 a.m., 23 accused in this case, including Chinmoy, were produced in court from Chattogram prison. The remaining 16 accused in the case are absconding. |

- **Fresh-model gloss:** কড়া=tight/strict | নিরাপত্তার=of-security | মধ্য=middle | দিয়ে=through (amid) | সকাল=morning | পৌনে=quarter-to | ১০টার=of-10-o'clock | দিকে=around | চিন্ময়সহ=Chinmoy-including | এই=this | মামলার=of-case | ২৩=23 | আসামিকে=accused (object) | চট্টগ্রাম=Chattogram | কারাগার=prison | থেকে=from | আদালতে=to-court | হাজির=present | করা=made | হয়=is (narrative past) | মামলার=of-case | বাকি=remaining | ১৬=16 | জন=persons | পলাতক=absconding/fugitive
- **Fresh-model ambiguity note:** পৌনে ১০টা = 'quarter to ten' (9:45). হাজির করা হয় = 'were produced/brought before' the court (present tense used as narrative past). পলাতক = 'absconding', 'fugitive', 'at large'. 'বাকি ১৬ জন' is literally 'remaining 16 persons' (of the case); 23+16 = 39.
- **Score: AGREE** — 23 accused produced from Chattogram jail; remaining 16 absconding (পৌনে ১০টা = 9:45; Google/DDG/Yandex give wrong times — irrelevant to the paper).

### P12 — paraphrase of Bengali source (S-198 bdnews24 2025a)

- **Bengali:** এর আগে ২৯ এপ্রিল হাইকোর্ট তাকে স্থায়ী জামিন দিয়েছিল।
- **Ours (v06):** One Bengali report dates the High Court order 29 April 2025

| tool | UTC | output |
|---|---|---|
| Google (clients5) | 2026-12-22T04:13:13Z | Earlier on April 29, the High Court had granted him permanent bail. |
| MyMemory | 2026-12-22T04:13:16Z | Earlier, on April 29, the High Court had granted him permanent bail. |
| DuckDuckGo (Mozhi) | 2026-12-22T04:13:18Z | Earlier on April 29, the High Court granted him permanent bail. |
| Yandex (Mozhi) | 2026-12-22T04:13:19Z | He was granted permanent bail by the High Court on April 29. |
| Fresh-context model | 2026-12-22T04:10Z | Earlier, on 29 April, the High Court had granted him permanent bail. |

- **Fresh-model gloss:** এর=of-this | আগে=before (earlier) | ২৯=29 | এপ্রিল=April | হাইকোর্ট=High-Court | তাকে=him/her | স্থায়ী=permanent | জামিন=bail | দিয়েছিল=had-given
- **Fresh-model ambiguity note:** স্থায়ী জামিন = 'permanent bail' (bail until disposal of the case, as opposed to interim/ad-interim bail); a literal 'permanent bail' may mislead non-South-Asian readers. তাকে is gender-neutral. The year is not stated. 'দিয়েছিল' is past perfect ('had granted').
- **Score: AGREE** — 'Earlier, on 29 April, the High Court had granted him permanent bail.' Supports footnote n5 (date of the HC order).

### P13 — paraphrase of Bengali source (S-076 Tanvi 2024 (BBC Bangla))

- **Bengali:** তবে, প্রাথমিকভাবে বাংলাদেশের কিছু গণমাধ্যমে তাকে সহকারী কৌশুলী হিসেবে উল্লেখ করা হলেও তিনি রাষ্ট্রের আইন কর্মকর্তা ছিলেন না বলে জানান মি. রাজ্জাক।
- **Ours (v06):** Early reports described Alif as an assistant public prosecutor; the general secretary of the Chattogram District Bar told BBC Bangla that he was not a state law officer

| tool | UTC | output |
|---|---|---|
| Google (clients5) | 2026-12-22T04:13:21Z | However, initially some media in Bangladesh referred to him as an assistant counselor, but he was not a law officer of the state, said Mr. Razzaq. |
| MyMemory | 2026-12-22T04:13:23Z | However, Mr. Razzak stated that although some media outlets in Bangladesh initially referred to him as an Assistant Attorney General, he was not a legal officer of the state. |
| DuckDuckGo (Mozhi) | 2026-12-22T04:13:26Z | However, although he was initially referred to as an assistant prosecutor in some media in Bangladesh, he was not a law officer of the state, Mr. Razzaque said. Razzaque said. |
| Yandex (Mozhi) | 2026-12-22T04:13:27Z | However, he was initially referred to in some Bangladeshi media as an assistant strategist, but he was not a law officer of the state. Razzaq. |
| Fresh-context model | 2026-12-22T04:10Z | However, although some Bangladeshi media initially described him as an assistant prosecutor, Mr Razzak said he was not a law officer of the state. |

- **Fresh-model gloss:** তবে=however | প্রাথমিকভাবে=initially | বাংলাদেশের=of-Bangladesh | কিছু=some | গণমাধ্যমে=in-media | তাকে=him/her | সহকারী=assistant | কৌশুলী=counsel/prosecutor | হিসেবে=as | উল্লেখ=mention | করা=done | হলেও=although-was (concessive) | তিনি=he/she | রাষ্ট্রের=of-the-state | আইন=law | কর্মকর্তা=officer | ছিলেন=was (honorific) | না=not | বলে=saying (quotative) | জানান=informs/said (honorific) | মি.=Mr | রাজ্জাক=Razzak
- **Fresh-model ambiguity note:** সহকারী কৌশুলী = 'assistant counsel' or 'assistant (public) prosecutor'; কৌশুলী alone is 'counsel/pleader', the state/prosecution sense is implied. রাষ্ট্রের আইন কর্মকর্তা = 'law officer of the state' (government-appointed lawyer). Scope: the quotative বলে most naturally covers only 'he was not a law officer of the state'; the concessive clause about media reports is likely the reporter's framing, though it could be read as part of Razzak's statement. তিনি/তাকে are gender-neutral; whether তিনি refers to the same person as তাকে (the person described) is the natural reading, not Razzak himself.
- **PRESS literal gloss:** প্রাথমিকভাবে = initially | কিছু গণমাধ্যমে = in some media | তাকে = him | সহকারী কৌশুলী = assistant counsel/prosecutor | হিসেবে উল্লেখ করা হলেও = although described as | তিনি রাষ্ট্রের আইন কর্মকর্তা ছিলেন না = he was not a law officer of the state | বলে জানান মি. রাজ্জাক = said Mr Razzak.
- **Score: AGREE** — 'Although some media initially described him as সহকারী কৌশুলী (assistant counsel/prosecutor), he was not a law officer of the state, said Mr Razzak.' MT variants for সহকারী কৌশুলী ('assistant counselor', 'Assistant Attorney General', 'assistant strategist') show the term is ambiguous out of context; in context the prosecutorial sense is meant. Note: the speaker is the District Bar general secretary who is also the Public Prosecutor — the footnote's role description is accurate.
