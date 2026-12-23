# bd-minority — second Bengali translation check (TRANSLATION-CHECK-2.md)

Prepared by PRESS on 22 Dec 2026, 12:40–13:10 UTC, against manuscript **v07d** (`manuscript/v07d/paper.src.md`; the checked sentences are identical in v07e). **Record-first: the manuscript was not edited.** This is a second, independent check of the items most exposed to translation error. It adds to the first check (`TRANSLATION-CHECK.md`, 22 Dec 04:05–04:20 UTC, v06). Raw files: `translation-check/raw2/`.

**Who checked.** Machine translation services and fresh-context AI model runs only. **No human reader of Bengali has checked these items. The author does not read Bengali and has not checked them.**

## Verdicts

| id | what (paper v07d) | verdict vs our English |
|---|---|---|
| P1a | §4 l.85 "…and 38 unsubstantiated" | **AGREE** |
| P1c | §4 l.85 "investigated 296 of 981 listed allegations in 21 districts … found communal violence in 135, political disputes whose victims were Awami League office-holders in 123" | **AGREE** |
| P1b | §4 l.85 "chosen by the paper rather than at random" | **MINOR** (our inference; "rather than at random" is not stated by Samakal) |
| P2 | §4 l.85 "Samakal also asked why attacked Muslim Awami League activists were absent from the list; the council's officer replied …" | **AGREE** (nuances noted, no change needed) |
| Q1 | §4 l.85 'সরকার তদন্ত করুক' ('let the government investigate') | **AGREE** |
| Q2 | §4 l.102 'কেউ যদি আমাদের উৎখাত করে …' ('If anyone tries to live in peace by uprooting us, this land will become Afghanistan, will become Syria') | **AGREE** |
| Q3 | §5 l.126 'ঘটনার উসকানিদাতা হিসেবে' ('as the instigator of the incident') | **AGREE** (phrase) |
| Q3-attr | §5 l.126 "Prothom Alo reports, citing court sources, that … and that Das was made an accused …" | **MINOR** (scope of "citing court sources") |

Totals: 6 AGREE, 2 MINOR, **0 DISAGREE**. Both v06 DISAGREE items from check 1 (P1a "38 not true", P2 "in the same incidents") are fixed in v07d and now AGREE on every service and both fresh models.

## Proposed fixes (optional, conservative; not applied)

1. **P1b** (l.85). Replace "chosen by the paper rather than at random" with "**chosen by the paper, which does not say how**". Word delta **+1** (8 → 9). Reason: Samakal reports district sub-counts (10 of 87 in Panchagarh, 10 of 44 in Lalmonirhat, all 42 in Bogura, all 13 in Chattogram), which show the paper chose which allegations to check, but it never states a selection method, and no Samakal sentence says "not at random"; the back-translation C turned our phrase into an explicit source claim ('দৈবচয়নের ভিত্তিতে নয়', 'not on a random basis') that has no counterpart in the source. If kept, RECORD F-DC13 already marks it as an inference (check 1, P1b).
2. **Q3-attr** (l.126). Replace "describing the attack and that Das was made an accused" with "describing the attack, and **states** that Das was made an accused". Word delta **+1**. Reason: in Prothom Alo, 'আদালত সূত্র জানায়' ('court sources said') introduces the confessions sentence; the sentence 'ঘটনার উসকানিদাতা হিসেবে চিন্ময়কে এই মামলার আসামি করা হয়।' is a separate, unattributed passive sentence (agent not stated) after the description of the attack. Our "citing court sources, that … and that …" lets a reader take the court-sources attribution over both. The back-translation C kept that wider attribution ('আদালত সূত্রের বরাত দিয়ে … এবং দাসকে … আসামি করা হয়েছে'). The quote itself is exact.

Neither fix changes a finding. Net effect if both applied: +2 words.

## Method (so anyone can re-run it)

1. **Source copies, re-fetched and re-hashed 22 Dec 2026 12:40:33–12:40:36 UTC** (`curl -sL -A 'Mozilla/5.0'`). All three match the SHA-256 in the evidence log (`data/evidence-log.tsv`):

| source | record URL | archived snapshot | copy read (fetched from) | bytes | SHA-256 now = record |
|---|---|---|---|---|---|
| S-156 Samakal 2024 (12 Dec 2024) | https://samakal.com/bangladesh/article/269971/ | https://web.archive.org/web/20260924234314/https://samakal.com/bangladesh/article/269971 | Wayback raw `…/20260924234314id_/…` (gzip body; text read after gunzip) | 20,226 | `70e63dc43f66ab61b122dcf39553383aedbb2f9b5c3d06544acbd2e6e6f7c7af` ✔ |
| S-183 Prothom Alo 2024a | https://www.prothomalo.com/bangladesh/district/jp9q1zmewi | https://web.archive.org/web/20261218000531/https://www.prothomalo.com/bangladesh/district/jp9q1zmewi | live URL | 2,923,057 | `22560f70216a220eb006c2cb7478743a66e1bdb6da550aa01037fd2997482857` ✔ |
| S-189 Prothom Alo 2026a | https://www.prothomalo.com/bangladesh/district/yo1e860cwt | https://web.archive.org/web/20261218000409/https://www.prothomalo.com/bangladesh/district/yo1e860cwt | live URL | 2,912,632 | `49905cb1180755e76289eb67c2f4946658fe45c5c0ee8547e59aae6b94291761` ✔ |

   The Q2 and Q3 strings were also found verbatim in the Wayback raw captures of the two Prothom Alo pages (12:40:34Z / 12:40:36Z; sha256 `413ebf22…` and `5913792e…`, which differ from the live page only in page furniture).
2. **Inputs.** Each Bengali string was copied from the source copy and checked by script to be a verbatim substring after Unicode NFC (`raw2/build_items.py` → `raw2/items-and-source-hashes.json`, which also gives the SHA-256 of each string as sent). Names of people were replaced before any string left PRESS: the council officer (P2, P2-ctx → `[নাম]`; in P2-ctx the genitive became `[নাম]-এর`) and three private co-accused (Q3-ctx → `[নাম ১]`, `[নাম ২]`, `[নাম ৩]`). Public figures named in the paper (Chinmoy, the victim Saiful) were kept. 12 strings: P1, P1-sel-a…d (the four district sub-count sentences that bear on P1b), P2-ctx, P2, Q1, Q2, Q3, Q3-sent, Q3-ctx.
3. **Two independent fresh-context AI translations.** Two new Subruns of **Claude Opus 5.5 (model id `claude-opus-5-5`)**, tools Read+Write only, each given only `raw2/fresh-input-bn-only.txt` (the 12 Bengali strings, no English, no paper, no record, no first check, not each other's output). Run ids: **A `4e108f77-0b18-4d3e-96e1-27861096ccc1`** (output written 12:42:34Z), **B `38f79b8d-4f83-4637-9ed7-830150b000d6`** (12:42:45Z); both dispatched c. 12:41:45Z. Task text (identical): *"Translate each numbered Bengali string… give (a) a faithful English translation, (b) a word-by-word literal gloss, (c) notes on any ambiguity, hedging, or words whose strength matters (e.g. does a phrase mean 'false' vs 'not verified'; who did what). Do not guess at context beyond the strings."* Disclosure: the 'false vs not verified' example leans towards the P1a issue from check 1; it supplies no rendering. Outputs: `raw2/fresh-A-output.json`, `raw2/fresh-B-output.json`; metadata `raw2/fresh-runs-meta.json`. Limitation: same model family as the drafting agents, so independent of our wording, not of the model's biases.
4. **Back-translation.** A third fresh Subrun (**C `56106a54-0c6e-4e29-856c-bc56773bfb11`**, Claude Opus 5.5, Read+Write only, dispatched c. 12:52:25Z, output 12:52:47Z) received only our six English strings (`raw2/backtrans-input-en-only.txt`) and translated them into Bengali, keeping hedges at the same strength (`raw2/backtrans-C-output.json`). PRESS compared its Bengali with the source sentences (table below).
5. **Four MT services, re-run 12:53:01–12:54:35 UTC** with the exact strings sent (`raw2/mt2.py`; full request URLs, UTC per call, HTTP status and raw responses in `raw2/mt-all-services.json`; 48 calls, all HTTP 200): Google Translate via `https://clients5.google.com/translate_a/t?client=dict-chrome-ex&sl=bn&tl=en`; MyMemory `https://api.mymemory.translated.net/get?langpair=bn|en` (a translation memory: it may return earlier cached segments); DuckDuckGo and Yandex via the Mozhi front-end `https://mozhi.pussthecat.org/api/translate?engine=…&from=bn&to=en`. Change from check 1: DuckDuckGo moved from `mozhi.aryak.me` (now unreachable / HTTP 500) to `mozhi.pussthecat.org`.
6. **Scoring** on meaning, as in check 1: AGREE = same meaning; MINOR = nuance a careful reader might query, claim unchanged; DISAGREE = our English adds, removes or changes something the Bengali does not say. Plain MT garbles (e.g. Yandex 'explored 10 phenomena'; DuckDuckGo dropping 135 in P1 and the three names in Q3-ctx; Google/Yandex scrambling the P2 reply) are not counted against our English when the other services and both fresh models agree.

## Literal glosses (PRESS) and reasoning per item

**P1** — সমকাল = Samakal | ২১ জেলার = of 21 districts | ৯৮১ অভিযোগের = of 981 allegations | ২৯৬টির = of 296 [of them] | তথ্যানুসন্ধান কর[ে] = having fact-checked ('কর' is a typo in the source for 'করে'; noted by A and B) | ১৩৫টিতে = in 135 | সাম্প্রদায়িক সহিংসতার = of communal violence | সত্যতা পেয়েছে = found the truth (= found substantiated). মন্দির দখল, হামলাসহ = including temple seizure, attacks | ৩৮ অভিযোগের = of 38 allegations | সত্যতা মেলেনি = truth was not found (= not substantiated; not 'false'). বাকি ১২৩ ঘটনা = the remaining 123 incidents | রাজনৈতিক বিরোধে হয়েছে = happened in/from political disputes. আক্রান্তরা = the attacked (victims) | আওয়ামী লীগের পদধারী নেতা = office-holding leaders of the Awami League.
- *P1a AGREE.* Every rendering: "not found / could not be verified / not substantiated" (Google, MyMemory, DuckDuckGo, Yandex, A, B). Back-translation C rendered "unsubstantiated" as 'সত্যতা মেলেনি' — the source's exact words — and noted it avoided 'মিথ্যা/ভিত্তিহীন' (false/baseless).
- *P1c AGREE.* Numbers 296/981/21/135/123 agree in Google, MyMemory, Yandex, A and B (DuckDuckGo garbles the first sentence, dropping 135 — a machine error). "Victims were Awami League office-holders": A and B note the victims sentence most naturally attaches to the 123; that is how we use it. C's 'পদধারী' matches the source word.
- *P1b MINOR.* Sub-count sentences: P1-sel-a 'পঞ্চগড়ে ৮৭টি … সমকাল ১০টি ঘটনার অনুসন্ধান করেছে' (Samakal investigated 10 of 87); P1-sel-b 10 of 44 (Lalmonirhat); P1-sel-c 'সমকাল সব অনুসন্ধান করে ২৯ ঘটনার সত্যতা পেয়েছে' (all 42 in Bogura, 29 substantiated); P1-sel-d all 13 in Chattogram, 2 substantiated. All MT and A/B agree. These show Samakal chose its cases (full coverage in some districts, partial in others). No sentence in the article states a method; a search of the article text for নমুনা (sample), দৈবচয়ন (random selection), বাছাই (selection) and প্রতিনিধিত্বমূলক (representative) found none. So "chosen by the paper" is supported; "rather than at random" is our inference. Fix 1 above.

**P2-ctx** — সাম্প্রদায়িক সহিংসতার ব্যাখ্যা কী = what the explanation (definition) of communal violence is | ঐক্য পরিষদের তথ্য সংগ্রহ ও মনিটরিং সেলের সদস্য সচিব [নাম] = [name], member-secretary of the council's data-collection and monitoring cell | -এর কাছে জানতে চেয়েছিল সমকাল = Samakal asked of. Supports "Samakal asked" and "the council's officer". All agree.

**P2** — আওয়ামী লীগের = of the Awami League | আক্রান্ত = attacked | মুসলমান = Muslim | নেতাকর্মীর নাম = names of leaders-and-activists | তালিকায় নেই কেন = why not in the list? | হিন্দু নেতাকর্মী আক্রান্ত হওয়াই কী সংখ্যালঘু নির্যাতন = is the very fact that Hindu leaders-activists were attacked minority persecution? | এসব প্রশ্নে [নাম] বলেন = to these questions [name] said | ‘সরকার তদন্ত করুক। একটি সাম্প্রদায়িক সহিংসতাও তো গ্রহণযোগ্য নয়।’ = 'Let the government investigate. Not even one act of communal violence is acceptable.'
- *AGREE.* Back-translation C ('সমকাল আরও জানতে চায়, হামলার শিকার মুসলিম আওয়ামী লীগ কর্মীরা কেন তালিকায় নেই; এর জবাবে পরিষদের এক কর্মকর্তা বলেন, ‘সরকার তদন্ত করুক’') matches the source's question and reply. Nuances, none changing the claim: (i) নেতাকর্মী = 'leaders and activists'; we say 'activists' (narrower, not stronger); (ii) the reply answers two questions together ('এসব প্রশ্নে'), the second being whether attacks on Hindu party members are in themselves minority persecution; (iii) the reply continues 'not even one act of communal violence is acceptable'. (ii)–(iii) are recorded in RECORD F-DC13 and S1 row C17 (check 1, Q1-ctx). A and B both read the reply as a deflection/call for inquiry, not an admission or denial — consistent with our neutral "replied".

**Q1** — সরকার = government | তদন্ত = investigation | করুক = let [it] do (3rd-person jussive). *AGREE*: Google, DuckDuckGo, A, B 'Let the government investigate'; MyMemory, Yandex 'The government should investigate'. C back-translated identically ('সরকার তদন্ত করুক').

**Q2** — কেউ = anyone | যদি = if | আমাদের = us | উৎখাত করে = by/after uprooting, driving out | শান্তিতে থাকার চেষ্টা করেন = tries to live in peace | তাহলে = then | এ ভূমি = this land | আফগানিস্তান হবে, সিরিয়া হবে = will become Afghanistan, will become Syria. *AGREE*: all four MT give 'overthrow us and live in peace' (overthrow is the government sense of উৎখাত, unidiomatic for people); A 'uprooting/driving us out', B 'after driving us out'. 'By' (instrumental) vs 'after' (sequential) reading of করে does not change meaning. C: 'আমাদের উচ্ছেদ করে কেউ যদি শান্তিতে থাকতে চায়, তাহলে এই দেশ আফগানিস্তান হবে, সিরিয়া হবে' — same meaning (উচ্ছেদ ≈ উৎখাত; 'চায়' wants/tries vs 'চেষ্টা করেন' tries). Source context: the sentence is introduced 'প্রধান বক্তা চিন্ময় কৃষ্ণ দাস ব্রহ্মচারী আরও বলেন' (the chief speaker … also said), supporting "According to Prothom Alo, he said".

**Q3** — ঘটনার = of the incident | উসকানিদাতা = instigator (উসকানি incitement + দাতা giver) | হিসেবে = as. *AGREE*: all six forward renderings 'as the instigator of the incident'; C back-translated to the identical string. Full sentence (Q3-sent) 'ঘটনার উসকানিদাতা হিসেবে চিন্ময়কে এই মামলার আসামি করা হয়।' = 'Chinmoy was made an accused in this case as the instigator of the incident' (DuckDuckGo, A and B word for word; Google/Yandex 'was accused'; MyMemory 'named as an accused'), matching our "Das was made an accused". A and B note: passive, agent not stated; আসামি = accused, not convicted.
- *Q3-attr MINOR.* Q3-ctx 'আদালত সূত্র জানায়, … [নাম ১], [নাম ২] ও [নাম ৩] আদালতে স্বীকারোক্তিমূলক জবানবন্দি দিয়েছেন।' = 'Court sources said … three of the accused have made confessional statements in court' (all agree; check 1 P9 covers the following sentence describing the blows, which supports "describing the attack"). The instigator sentence comes two sentences later and carries no attribution of its own. Fix 2 above.

## Back-translation comparison (C)

| # | our English (v07d) | C's Bengali | compared with source | result |
|---|---|---|---|---|
| 1 | Samakal investigated 296 of 981 listed allegations in 21 districts, chosen by the paper rather than at random, and found communal violence in 135, political disputes whose victims were Awami League office-holders in 123, and 38 unsubstantiated. | সমকাল ২১টি জেলায় তালিকাভুক্ত ৯৮১টি অভিযোগের মধ্যে ২৯৬টি অনুসন্ধান করে—যেগুলো দৈবচয়নের ভিত্তিতে নয়, পত্রিকাটি নিজেই বাছাই করেছিল—এবং দেখতে পায়, ১৩৫টিতে সাম্প্রদায়িক সহিংসতা ঘটেছে, ১২৩টি ছিল রাজনৈতিক বিরোধ, যার ভুক্তভোগীরা আওয়ামী লীগের পদধারী, আর ৩৮টির সত্যতা মেলেনি। | Numbers, 'সত্যতা মেলেনি', 'রাজনৈতিক বিরোধ', 'পদধারী' match the source. The clause 'দৈবচয়নের ভিত্তিতে নয়, পত্রিকাটি নিজেই বাছাই করেছিল' has no source counterpart. | AGREE except P1b (MINOR) |
| 2 | Samakal also asked why attacked Muslim Awami League activists were absent from the list; the council's officer replied 'let the government investigate'. | সমকাল আরও জানতে চায়, হামলার শিকার মুসলিম আওয়ামী লীগ কর্মীরা কেন তালিকায় নেই; এর জবাবে পরিষদের এক কর্মকর্তা বলেন, 'সরকার তদন্ত করুক'। | Source: 'আওয়ামী লীগের আক্রান্ত মুসলমান নেতাকর্মীর নাম তালিকায় নেই কেন? … এসব প্রশ্নে [নাম] বলেন, ‘সরকার তদন্ত করুক।…’' — same question and reply; source has 'নেতাকর্মী' (leaders and activists) and a second question. | AGREE |
| 3 | let the government investigate | সরকার তদন্ত করুক | identical to source | AGREE |
| 4 | If anyone tries to live in peace by uprooting us, this land will become Afghanistan, will become Syria | আমাদের উচ্ছেদ করে কেউ যদি শান্তিতে থাকতে চায়, তাহলে এই দেশ আফগানিস্তান হবে, সিরিয়া হবে। | same meaning; synonyms উচ্ছেদ/উৎখাত, দেশ/ভূমি, চায়/চেষ্টা করেন | AGREE |
| 5 | Prothom Alo reports, citing court sources, that three co-accused made confessional statements describing the attack and that Das was made an accused 'as the instigator of the incident'. | আদালত সূত্রের বরাত দিয়ে প্রথম আলো জানিয়েছে, তিনজন সহ-আসামি হামলার বর্ণনা দিয়ে স্বীকারোক্তিমূলক জবানবন্দি দিয়েছেন এবং দাসকে 'ঘটনার উসকানিদাতা হিসেবে' আসামি করা হয়েছে। | content matches; attribution 'আদালত সূত্রের বরাত দিয়ে' spans both clauses, whereas the source attaches 'আদালত সূত্র জানায়' only to the confessions | AGREE, attribution MINOR |
| 6 | as the instigator of the incident | ঘটনার উসকানিদাতা হিসেবে | identical to source | AGREE |

## All outputs (forward translations)

#### P1 (input #1, S-156; sha256 of sent string `01e65a696891c830…`)

- **Bengali sent:** সমকাল ২১ জেলার ৯৮১ অভিযোগের ২৯৬টির তথ্যানুসন্ধান কর ১৩৫টিতে সাম্প্রদায়িক সহিংসতার সত্যতা পেয়েছে। মন্দির দখল, হামলাসহ ৩৮ অভিযোগের সত্যতা মেলেনি। বাকি ১২৩ ঘটনা রাজনৈতিক বিরোধে হয়েছে। আক্রান্তরা আওয়ামী লীগের পদধারী নেতা।

| tool | UTC | output |
|---|---|---|
| Google (clients5) | 2026-12-22T12:53:01Z | Samakal's investigation of 296 out of 981 complaints in 21 districts found evidence of communal violence in 135 cases. The truth of 38 allegations including temple encroachment and attack was not found. The remaining 123 incidents were due to political disputes. The victims are incumbent leaders of Awami League. |
| MyMemory | 2026-12-22T12:53:02Z | Samakal investigated 296 out of 981 complaints from 21 districts and found evidence of communal violence in 135 cases. 38 allegations, including temple takeovers and attacks, could not be verified. The remaining 123 incidents were due to political rivalry. The victims were leaders holding positions in the Awami League. |
| DuckDuckGo (Mozhi) | 2026-12-22T12:53:05Z | Of the 981 complaints in 21 districts, 296 were found to be of communal violence. The truth of 38 allegations, including temple grabbing and attacks, was not found. The remaining 123 incidents were related to political disputes. The victims are Awami League office-bearers. |
| Yandex (Mozhi) | 2026-12-22T12:53:07Z | Out of 981 allegations of communal violence in 21 districts, 296 were investigated and 135 were found to be true. 38 charges, including Temple seizure, assault, have not been substantiated. The remaining 123 cases were in political disputes. The victims are Awami League leaders. |
| Fresh model A (run 4e108f77) | 2026-12-22T12:42:34Z | Samakal investigated 296 of 981 allegations from 21 districts and found communal violence to be substantiated in 135. Allegations in 38 cases, including temple occupation/seizure and attacks, were not substantiated. The remaining 123 incidents occurred due to political disputes. The victims are office-holding leaders of the Awami League. |
| Fresh model B (run 38f79b8d) | 2026-12-22T12:42:45Z | Samakal fact-checked 296 of 981 allegations from 21 districts and found communal violence substantiated in 135. In 38 allegations, including temple seizure and attacks, the allegations could not be substantiated. The remaining 123 incidents arose from political disputes. The victims are office-holding leaders of the Awami League. |

#### P1-sel-a (input #2, S-156; sha256 of sent string `33da5aa33eea57d7…`)

- **Bengali sent:** ঐক্য পরিষদের পরিসংখ্যান অনুযায়ী, পঞ্চগড়ে ৮৭টি সাম্প্রদায়িক সহিংসতার ঘটনা ঘটেছে। সমকাল ১০টি ঘটনার অনুসন্ধান করেছে।

| tool | UTC | output |
|---|---|---|
| Google (clients5) | 2026-12-22T12:53:09Z | According to Oikya Parishad statistics, there have been 87 incidents of communal violence in Panchagarh. Samakal investigated 10 incidents. |
| MyMemory | 2026-12-22T12:53:10Z | According to the statistics of the Unity Council, 87 incidents of communal violence occurred in Panchagarh. Samakal investigated 10 of these incidents. |
| DuckDuckGo (Mozhi) | 2026-12-22T12:53:12Z | According to the statistics of the Oikya Parishad, there were 87 incidents of communal violence in Panchagarh. Samakal investigated 10 incidents. |
| Yandex (Mozhi) | 2026-12-22T12:53:14Z | According to Ekta Parishad statistics, there were 87 incidents of communal violence in Panchagarh. Samakal investigated 10 cases. |
| Fresh model A (run 4e108f77) | 2026-12-22T12:42:34Z | According to the Oikya Parishad's statistics, 87 incidents of communal violence took place in Panchagarh. Samakal investigated 10 incidents. |
| Fresh model B (run 38f79b8d) | 2026-12-22T12:42:45Z | According to the Oikya Parishad's statistics, 87 incidents of communal violence took place in Panchagarh. Samakal investigated 10 of the incidents. |

#### P1-sel-b (input #3, S-156; sha256 of sent string `d0d6892248e10b27…`)

- **Bengali sent:** ঐক্য পরিষদের তালিকা অনুযায়ী লালমনিরহাটে ৪৪টি হামলা হয়েছে। সমকাল ১০টি ঘটনা অনুসন্ধান করেছে।

| tool | UTC | output |
|---|---|---|
| Google (clients5) | 2026-12-22T12:53:17Z | According to the list of Oikya Parishad, there have been 44 attacks in Lalmonirhat. Samakal investigated 10 incidents. |
| MyMemory | 2026-12-22T12:53:19Z | According to the list of the Unity Council, 44 attacks took place in Lalmonirhat. Samakal investigated 10 of these incidents. |
| DuckDuckGo (Mozhi) | 2026-12-22T12:53:21Z | According to the list of the Oikya Parishad, there were 44 attacks in Lalmonirhat. The Samakal investigated 10 incidents. |
| Yandex (Mozhi) | 2026-12-22T12:53:23Z | According to the Ekta Parishad list, there were 44 attacks in Lalmonirhat. Samakal explored 10 phenomena. |
| Fresh model A (run 4e108f77) | 2026-12-22T12:42:34Z | According to the Oikya Parishad's list, 44 attacks took place in Lalmonirhat. Samakal investigated 10 incidents. |
| Fresh model B (run 38f79b8d) | 2026-12-22T12:42:45Z | According to the Oikya Parishad's list, 44 attacks took place in Lalmonirhat. Samakal investigated 10 incidents. |

#### P1-sel-c (input #4, S-156; sha256 of sent string `d9a1d78bc8b3e0cc…`)

- **Bengali sent:** বগুড়ায় ৪২টি ঘটনা রয়েছে তালিকায়। সমকাল সব অনুসন্ধান করে ২৯ ঘটনার সত্যতা পেয়েছে।

| tool | UTC | output |
|---|---|---|
| Google (clients5) | 2026-12-22T12:53:25Z | Bogra has 42 incidents in the list. Samakal found 29 facts after investigating all. |
| MyMemory | 2026-12-22T12:53:26Z | The list includes 42 incidents in Bogura. After thorough investigation, Samakal confirmed the authenticity of 29 incidents. |
| DuckDuckGo (Mozhi) | 2026-12-22T12:53:29Z | There are 42 incidents in Bogra in the list. The Samakal has found the truth of 29 incidents after investigating everything. |
| Yandex (Mozhi) | 2026-12-22T12:53:30Z | There are 42 cases in the list. A total of 29 cases have been confirmed. |
| Fresh model A (run 4e108f77) | 2026-12-22T12:42:34Z | There are 42 incidents on the list in Bogura. Samakal investigated all of them and found 29 incidents to be substantiated. |
| Fresh model B (run 38f79b8d) | 2026-12-22T12:42:45Z | There are 42 incidents from Bogura on the list. Samakal investigated all of them and found 29 incidents to be substantiated. |

#### P1-sel-d (input #5, S-156; sha256 of sent string `541faf608a6b2801…`)

- **Bengali sent:** চট্টগ্রামের ১৩ ঘটনার সবক’টির অনুসন্ধান করে দুটির সত্যতা পেয়েছে সমকাল।

| tool | UTC | output |
|---|---|---|
| Google (clients5) | 2026-12-22T12:53:32Z | Samakal found two of the 13 incidents in Chittagong to be true. |
| MyMemory | 2026-12-22T12:53:34Z | Samakal investigated all 13 incidents in Chittagong and found two of them to be true. |
| DuckDuckGo (Mozhi) | 2026-12-22T12:53:36Z | Samakal has investigated all the 13 incidents in Chittagong and found the truth of two of them. |
| Yandex (Mozhi) | 2026-12-22T12:53:38Z | All 13 cases of Chittagong ' টির ' have been investigated and two have been found to be true. |
| Fresh model A (run 4e108f77) | 2026-12-22T12:42:34Z | Samakal investigated all 13 incidents in Chattogram and found two of them to be substantiated. |
| Fresh model B (run 38f79b8d) | 2026-12-22T12:42:45Z | Samakal investigated all 13 incidents in Chattogram and found two of them substantiated. |

#### P2-ctx (input #6, S-156; sha256 of sent string `5df95e296924bf91…`)

- **Bengali sent:** সাম্প্রদায়িক সহিংসতার ব্যাখ্যা কী, তা ঐক্য পরিষদের তথ্য সংগ্রহ ও মনিটরিং সেলের সদস্য সচিব [নাম]-এর কাছে জানতে চেয়েছিল সমকাল।

| tool | UTC | output |
|---|---|---|
| Google (clients5) | 2026-12-22T12:53:40Z | Samakal sought to know the explanation of the communal violence from the Member Secretary [Name] of the Information Collection and Monitoring Cell of Oikya Parishad. |
| MyMemory | 2026-12-22T12:53:41Z | Samakal sought to know from [Name], Member Secretary of the Information Collection and Monitoring Cell of the Unity Council, what the explanation for the communal violence was. |
| DuckDuckGo (Mozhi) | 2026-12-22T12:53:44Z | The Samakal wanted to know from the member secretary of the Oikya Parishad's data collection and monitoring cell [name] about the explanation of the communal violence. |
| Yandex (Mozhi) | 2026-12-22T12:53:46Z | Samakal asked the Member Secretary of Ekta Parishad's information collection and monitoring cell [name] to explain the communal violence. |
| Fresh model A (run 4e108f77) | 2026-12-22T12:42:34Z | Samakal asked [name], member-secretary of the Oikya Parishad's data-collection and monitoring cell, what the definition/explanation of communal violence is. |
| Fresh model B (run 38f79b8d) | 2026-12-22T12:42:45Z | Samakal asked [name], member secretary of the Oikya Parishad's data-collection and monitoring cell, what the definition of communal violence is. |

#### P2 (input #7, S-156; sha256 of sent string `20a4025fc8d23f0d…`)

- **Bengali sent:** আওয়ামী লীগের আক্রান্ত মুসলমান নেতাকর্মীর নাম তালিকায় নেই কেন? হিন্দু নেতাকর্মী আক্রান্ত হওয়াই কী সংখ্যালঘু নির্যাতন– এসব প্রশ্নে [নাম] বলেন, ‘সরকার তদন্ত করুক। একটি সাম্প্রদায়িক সহিংসতাও তো গ্রহণযোগ্য নয়।’

| tool | UTC | output |
|---|---|---|
| Google (clients5) | 2026-12-22T12:53:48Z | Why is the name of Awami League Muslim leaders and activists not in the list? [Name] said, 'Let the government investigate,' to these questions, is the attack on Hindu activists an act of minority persecution? Even a communal violence is not acceptable. |
| MyMemory | 2026-12-22T12:53:53Z | Why are the names of the Muslim leaders and activists of the Awami League who were attacked not included in the list? When asked whether the attacks on Hindu leaders constitute persecution of minorities, [name] said, "Let the government investigate." Even a single instance of communal violence is unacceptable." |
| DuckDuckGo (Mozhi) | 2026-12-22T12:53:55Z | Why is the name of the Muslim leader and activist of the Awami League not on the list? Asked if the attack on Hindu leaders and activists is a minority persecution, [name] said, "Let the government investigate. Even a single communal violence is not acceptable. ' |
| Yandex (Mozhi) | 2026-12-22T12:53:57Z | Why is the name of the Muslim leader of the Awami League not on the list? The Hindu leader asked the government to investigate the matter. Communal violence is unacceptable.’ |
| Fresh model A (run 4e108f77) | 2026-12-22T12:42:34Z | Why are the names of attacked Muslim leaders and activists of the Awami League not on the list? Is it only an attack on Hindu leaders and activists that counts as minority persecution? In response to these questions, [name] said, 'Let the government investigate. Not even a single act of communal violence is acceptable.' |
| Fresh model B (run 38f79b8d) | 2026-12-22T12:42:45Z | Why are the names of Awami League Muslim leaders and activists who were attacked not on the list? Is the mere fact that Hindu leaders and activists were attacked [itself] minority persecution? In response to these questions, [name] said, 'Let the government investigate. Not even a single [incident of] communal violence is acceptable.' |

#### Q1 (input #8, S-156; sha256 of sent string `7487ba3c9cc9ef6e…`)

- **Bengali sent:** সরকার তদন্ত করুক

| tool | UTC | output |
|---|---|---|
| Google (clients5) | 2026-12-22T12:53:59Z | Let the government investigate |
| MyMemory | 2026-12-22T12:54:01Z | The government should investigate |
| DuckDuckGo (Mozhi) | 2026-12-22T12:54:03Z | Let the government investigate |
| Yandex (Mozhi) | 2026-12-22T12:54:04Z | The government should investigate |
| Fresh model A (run 4e108f77) | 2026-12-22T12:42:34Z | Let the government investigate. |
| Fresh model B (run 38f79b8d) | 2026-12-22T12:42:45Z | Let the government investigate. |

#### Q2 (input #9, S-183; sha256 of sent string `4cca26a01d8e78cc…`)

- **Bengali sent:** কেউ যদি আমাদের উৎখাত করে শান্তিতে থাকার চেষ্টা করেন, তাহলে এ ভূমি আফগানিস্তান হবে, সিরিয়া হবে।

| tool | UTC | output |
|---|---|---|
| Google (clients5) | 2026-12-22T12:54:06Z | If someone tries to overthrow us and live in peace, then this land will become Afghanistan, Syria. |
| MyMemory | 2026-12-22T12:54:08Z | If anyone tries to overthrow us and live in peace, this land will become Afghanistan, it will become Syria. |
| DuckDuckGo (Mozhi) | 2026-12-22T12:54:10Z | If anyone tries to overthrow us and live in peace, this land will be Afghanistan, it will be Syria. |
| Yandex (Mozhi) | 2026-12-22T12:54:12Z | If anyone tries to overthrow us and live in peace, this land will be Afghanistan, Syria. |
| Fresh model A (run 4e108f77) | 2026-12-22T12:42:34Z | If anyone tries to live in peace by uprooting/driving us out, then this land will become Afghanistan, will become Syria. |
| Fresh model B (run 38f79b8d) | 2026-12-22T12:42:45Z | If anyone tries to live in peace after driving us out, then this land will become Afghanistan, it will become Syria. |

#### Q3 (input #10, S-189; sha256 of sent string `95e9ca0c7ae61dad…`)

- **Bengali sent:** ঘটনার উসকানিদাতা হিসেবে

| tool | UTC | output |
|---|---|---|
| Google (clients5) | 2026-12-22T12:54:14Z | As the instigator of the incident |
| MyMemory | 2026-12-22T12:54:15Z | As the instigator of the incident |
| DuckDuckGo (Mozhi) | 2026-12-22T12:54:18Z | As the instigator of the incident |
| Yandex (Mozhi) | 2026-12-22T12:54:19Z | As the instigator of the incident |
| Fresh model A (run 4e108f77) | 2026-12-22T12:42:34Z | As the instigator of the incident |
| Fresh model B (run 38f79b8d) | 2026-12-22T12:42:45Z | as the instigator of the incident |

#### Q3-sent (input #11, S-189; sha256 of sent string `aa5a28a809b398f2…`)

- **Bengali sent:** ঘটনার উসকানিদাতা হিসেবে চিন্ময়কে এই মামলার আসামি করা হয়।

| tool | UTC | output |
|---|---|---|
| Google (clients5) | 2026-12-22T12:54:21Z | Chinmoy was accused in this case as the instigator of the incident. |
| MyMemory | 2026-12-22T12:54:24Z | Chinmoy was named as an accused in this case as the instigator of the incident. |
| DuckDuckGo (Mozhi) | 2026-12-22T12:54:26Z | Chinmoy was made an accused in the case as an instigator of the incident. |
| Yandex (Mozhi) | 2026-12-22T12:54:28Z | Chinmay was accused in the case as the instigator of the incident. |
| Fresh model A (run 4e108f77) | 2026-12-22T12:42:34Z | Chinmoy was made an accused in this case as the instigator of the incident. |
| Fresh model B (run 38f79b8d) | 2026-12-22T12:42:45Z | Chinmoy was made an accused in this case as the instigator of the incident. |

#### Q3-ctx (input #12, S-189; sha256 of sent string `3c06ce42552a0491…`)

- **Bengali sent:** আদালত সূত্র জানায়, সাইফুল হত্যার আসামিদের মধ্যে [নাম ১], [নাম ২] ও [নাম ৩] আদালতে স্বীকারোক্তিমূলক জবানবন্দি দিয়েছেন।

| tool | UTC | output |
|---|---|---|
| Google (clients5) | 2026-12-22T12:54:30Z | According to court sources, [name 1], [name 2] and [name 3] among the accused in Saiful's murder have given a confessional statement in the court. |
| MyMemory | 2026-12-22T12:54:31Z | According to court sources, [Name 1], [Name 2] and [Name 3], among the accused in the murder of Saifullah, have given confessional statements in court. |
| DuckDuckGo (Mozhi) | 2026-12-22T12:54:34Z | According to court sources, Saiful gave confessional statements to the court among the murder accused. |
| Yandex (Mozhi) | 2026-12-22T12:54:35Z | According to the court sources, Saiful [name 1], [Name 2] and [name 3] of the accused in the murder have given confessional testimony in the court. |
| Fresh model A (run 4e108f77) | 2026-12-22T12:42:34Z | Court sources said that among the accused in the Saiful murder case, [name 1], [name 2] and [name 3] have given confessional statements in court. |
| Fresh model B (run 38f79b8d) | 2026-12-22T12:42:45Z | Court sources said that among the accused in the Saiful murder, [name 1], [name 2] and [name 3] have given confessional statements in court. |

## Text for Supplementary File S3 (append)

> **S3.x Second Bengali translation check (22 December 2026).** The two Samakal passages paraphrased in Section 4 and the three Bengali quotations (Samakal, Prothom Alo 2024a and 2026a) were checked a second time against the archived source copies, whose SHA-256 checksums were re-computed on 22 December 2026 and match the evidence log. For each item we give a word-by-word gloss; two independent translations by fresh-context AI model runs (Claude Opus 5.5) that saw only the Bengali; a back-translation of our English into Bengali by a third fresh run; and four machine translation services (Google Translate, MyMemory, DuckDuckGo and Yandex), with exact inputs, endpoints and UTC times. Names of people were replaced by [নাম] before any text was sent out. All three quotations and the Samakal figures, including '38 unsubstantiated' ('সত্যতা মেলেনি'), agree with our English. Two minor points were noted: our phrase that Samakal chose its cases 'rather than at random' is an inference from its district sub-counts, not Samakal's words; and Prothom Alo attributes the confessional statements, but not the sentence on Das's role as alleged instigator, to court sources. No item disagreed. No human reader of Bengali has checked these items, and the author does not read Bengali. Full record: TRANSLATION-CHECK-2.md and translation-check/raw2/ in the repository.

(If fixes 1–2 are applied, replace "Two minor points were noted: … court sources." with "Two minor wording points were corrected before posting.")

## Files

`translation-check/raw2/`: `fresh-input-bn-only.txt` (12 strings sent to A and B), `fresh-A-output.json`, `fresh-B-output.json`, `backtrans-input-en-only.txt`, `backtrans-C-output.json`, `fresh-runs-meta.json` (model id, run ids, times, prompt disclosure), `mt-all-services.json` (48 MT calls: request URL, UTC, HTTP status, raw response, parsed output), `items-and-source-hashes.json` (source URLs, archive URLs, SHA-256 now vs record, each string as sent and its hash), `build_items.py` (names replaced; unredacted copy in `record-support/translation-check-2-build_items.PRIVATE.py`), `mt2.py`. The unredacted source copies are not included (third-party pages); re-fetch them from the listed URLs and check the hashes. Before the public repo: run `repo_scripts/redact_public.py` over `raw2/` (the files hold only already-redacted strings, but keep the rule).
