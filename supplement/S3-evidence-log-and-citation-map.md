---
title: 'Supplementary File S3. Evidence log, citation map and Bengali translation check'
lang: en-GB
---

Supplementary material to Robin Dey, 'Process as Punishment: Sedition, Abetment Liability and the Detention of Chinmoy Krishna Das in Bangladesh, 2024–2026' (preprint, December 2026). OpenKalki, Kolkata, India. Licence: CC BY 4.0 (our text and data; quoted third-party text remains its owners').

The evidence log (`S3-evidence-log.tsv`, 327 sources, public copy) gives every source in the research record with its URL, archived snapshot, access time (UTC), the SHA-256 checksum of the copy read and its archive status (289 rows with status OK). The citation map below (also `S3-citation-map.tsv`) links each news and web citation in the paper to its evidence-log row. Scholarly works, statutes, treaties and UN documents are cited in full in the paper's reference list; their audit rows are in the reference audit (REF-AUDIT.tsv) in the open record.

## Evidence-log codebook

| column | meaning |
|---|---|
| src_id | S-001 … S-284. Stable id used in the paper's record and in the other files. (S-243–S-248: literature records; S-249–S-267: added at RECORD v1.1; S-268–S-283 at v1.2; S-284 at v1.3.) |
| source_type | Our classification of the publisher (primary document, UN, government, reputable outlet, advocacy NGO, wire reprint, fact-checker, scholarly metadata, etc.). |
| publisher, title | As shown on the page (title blank where the page had none we could read). |
| url | The page we read. One URL is withheld because its address repeats an unproven allegation about a living person; it is not used in the paper. |
| archive_url | Internet Archive (Wayback Machine) snapshot. Made with Save Page Now where possible; otherwise the closest existing snapshot. |
| access_date_utc | When we archived/downloaded it. |
| sha256_of_copy_read | sha256 of the bytes we downloaded and read. Where the live site blocked automated download, the hash is of the Wayback raw copy (`…/web/<timestamp>id_/<url>`); `archive_status` says so. Hashes of dynamic web pages identify our copy; a later download may differ. |
| archive_status | `OK`; `OK (hash = Wayback raw copy)`; `BOT-PAGE` (the snapshot exists but replays a bot-check page, so it does not preserve the text; no hash); `FAILED` (no snapshot could be made from our environment); `INVALID` (the snapshot captured a different page); `OK (hash = reader-proxy text copy)` (live page blocked; the text copy read through a reader proxy was hashed); `OK (snapshot = search form only; results not archivable)` (database searches whose results are not addressable; the search terms are in `title`); `FAILED (no snapshot); copy obtained manually and hashed` (the page blocks automated access and archiving; a copy was saved by the author in a normal browser and hashed). For FAILED and BOT-PAGE rows, the facts are also supported by other archived sources, or are marked as needing a human check. |
| facts_supported | Record fact ids (F-…) this source is used for. |
| notes | How the copy was obtained. |
For scholarly works behind publisher bot-walls, the Crossref metadata record (`api.crossref.org/works/<DOI>`) is archived and hashed as open proof of the work's existence and metadata. We did not store or redistribute any paywalled text.

## Citation map (news and web sources cited in the paper)

**Abrar and Islam 2026** — S-033. en.dismislab.com: How political attacks in Narail portrayed as widespread communal violence

- URL: <https://en.dismislab.com/attacks-in-narail/>
- Snapshot: <https://web.archive.org/web/20261217233419/https://en.dismislab.com/attacks-in-narail/>
- Accessed: 2026-12-17T23:34Z; SHA-256: `244fb9909b6435cc245067b72c68019804f5491ab5facc54ad531a138041f8e0`; status: OK

**Al Jazeera 2024** — S-107. aljazeera.com: Muhammad Yunus takes oath as head of Bangladesh’s interim government

- URL: <https://www.aljazeera.com/news/2024/8/8/muhammad-yunus-takes-oath-as-head-of-bangladeshs-interim-government>
- Snapshot: <https://web.archive.org/web/20261218002727/https://www.aljazeera.com/news/2024/8/8/muhammad-yunus-takes-oath-as-head-of-bangladeshs-interim-government>
- Accessed: 2026-12-18T00:25Z; SHA-256: `21c902805dc3dfc00f74b43b2e6d4a0b89f2af4780cca14d379a64a2451d594a`; status: OK

**Al Jazeera 2026** — S-223. Al Jazeera: Bangladesh’s BNP claims landslide win in first election since 2024 uprising / Bangladesh Election 2026 News /

- URL: <https://www.aljazeera.com/news/2026/2/13/bangladeshs-bnp-claims-landslide-win-in-first-election-since-2024-uprising>
- Snapshot: <https://web.archive.org/web/20261218002114/https://www.aljazeera.com/news/2026/2/13/bangladeshs-bnp-claims-landslide-win-in-first-election-since-2024-uprising>
- Accessed: 2026-12-18T00:21Z; SHA-256: `6c36d38869c2e46b1e46567fb09fec53050f9746a4fa2663710e2884e77dd557`; status: OK

**Amnesty International 2013** — S-018. amnesty.org: amnesty.org/en/latest/press-release/2013/03/bangladesh-wave-violent-attacks-against-hindu-

- URL: <https://www.amnesty.org/en/latest/press-release/2013/03/bangladesh-wave-violent-attacks-against-hindu-minority/>
- Snapshot: <https://web.archive.org/web/20261217232613/https://www.amnesty.org/en/latest/press-release/2013/03/bangladesh-wave-violent-attacks-against-hindu-minority/>
- Accessed: 2026-12-17T23:26Z; SHA-256: `b652bff35193574a23375ffe44a4c979d9e0af5b094290d27e290e73a4a49691`; status: OK (hash = Wayback raw copy)

**Amnesty International 2021** — S-019. amnesty.org: amnesty.org/en/latest/news/2021/10/bangladesh-protection-of-hindus-and-others-must-be-ensu

- URL: <https://www.amnesty.org/en/latest/news/2021/10/bangladesh-protection-of-hindus-and-others-must-be-ensured-amid-ongoing-violence/>
- Snapshot: <https://web.archive.org/web/20261217232632/https://www.amnesty.org/en/latest/news/2021/10/bangladesh-protection-of-hindus-and-others-must-be-ensured-amid-ongoing-violence/>
- Accessed: 2026-12-17T23:26Z; SHA-256: `604d7be9579aa5c58fc9ff38e65173b25ff44e1a0f688a3dc8dd1598752d6d34`; status: OK (hash = Wayback raw copy)

**ANI 2026** — S-095. aninews.in: Bangladesh: Chinmoy Krishna Das shifted to Dhaka Central Jail amid tight security&#160;

- URL: <https://aninews.in/news/world/asia/bangladesh-chinmoy-krishna-das-shifted-to-dhaka-central-jail-amid-tight-security16020261116194018/>
- Snapshot: <https://web.archive.org/web/20261217232921/https://aninews.in/news/world/asia/bangladesh-chinmoy-krishna-das-shifted-to-dhaka-central-jail-amid-tight-security16020261116194018/>
- Accessed: 2026-12-18T00:15Z; SHA-256: `02559a1ab4e5f429beb5bf36c39bc62e172cec6da581e8e90419ea43d2258674`; status: OK (hash = Wayback raw copy)

**Arora 2026** — S-102. thestatesman.com: Chinmoy Krishna Das Shifted to Dhaka Jail, Lawyer Raises Health Concerns - The Statesman

- URL: <https://www.thestatesman.com/world/chinmoy-krishna-das-shifted-to-dhaka-jail-lawyer-raises-health-concerns-1503663428.html>
- Snapshot: <https://web.archive.org/web/20261218002128/https://www.thestatesman.com/world/chinmoy-krishna-das-shifted-to-dhaka-jail-lawyer-raises-health-concerns-1503663428.html>
- Accessed: 2026-12-18T00:21Z; SHA-256: `b97f9f41f9947ecf586d89d14ba63439471aae3a700d60a8968f2a5273190361`; status: OK (hash = Wayback raw copy)

**bdnews24.com 2024a** — S-185. bdnews24.com: পতাকাকাণ্ড: সনাতন জাগরণ মঞ্চের মুখপাত্রসহ ১৯ জনের বিরুদ্ধে রাষ্ট্

- URL: <https://bangla.bdnews24.com/ctg/fabcf4fdaea5>
- Snapshot: <https://web.archive.org/web/20261218000512/https://bangla.bdnews24.com/ctg/fabcf4fdaea5>
- Accessed: 2026-12-18T00:05Z; SHA-256: `3f8ca3c6850ed0123977e61ea014cc0195dd3da065b904d5cdbf45aa1186ff00`; status: OK

**bdnews24.com 2024b** — S-091. bdnews24.com: Ctg court denies Dhaka lawyer's bid to represent Chinmoy. Both sides weigh in

- URL: <https://bdnews24.com/bangladesh/b5152e63db59>
- Snapshot: <https://web.archive.org/web/20261217232419/https://bdnews24.com/bangladesh/b5152e63db59>
- Accessed: 2026-12-18T00:12Z; SHA-256: `24e8141e160efcfaa6f4df508d9883cf6b32da2320f415b4708bb98b8f7bb850`; status: OK

**bdnews24.com 2025a** — S-198. bdnews24.com: রাষ্ট্রদ্রোহ মামলায় চিন্ময় দাসের জামিন স্থগিত

- URL: <https://bangla.bdnews24.com/bangladesh/0529143207d3>
- Snapshot: <https://web.archive.org/web/20261218000453/https://bangla.bdnews24.com/bangladesh/0529143207d3>
- Accessed: 2026-12-18T00:03Z; SHA-256: `6985132f956c23790d1b4f7a048479b53138a65071d985f81a805807f3536ab2`; status: OK

**bdnews24.com 2025b** — S-313. bdnews24.com: Ctg court rejects Chinmoy's bail plea in five cases

- URL: <https://bdnews24.com/bangladesh/325a7a00ec7a>
- Snapshot: <https://web.archive.org/web/20261222142352/https://bdnews24.com/bangladesh/325a7a00ec7a>
- Accessed: 2026-12-22T14:24Z; SHA-256: `16393b98f3eac9943e5c6babcb88c05dcfb4df872024aa595f4539177918cd9f`; status: OK

**bdnews24.com 2025c** — S-249. bangla.bdnews24.com: আইনজীবী আলিফ হত্যার অভিযোগপত্রে প্রধান আসামি চিন্ময়

- URL: <https://bangla.bdnews24.com/ctg/29fa976cf433>
- Snapshot: <https://web.archive.org/web/20261218020036/https://bangla.bdnews24.com/ctg/29fa976cf433>
- Accessed: 2026-12-18T02:00Z; SHA-256: `3bdc216aaaa24c1285a285e1c578156db81dce70142f86f8f28e7afb62ce2f0a`; status: OK

**bdnews24.com 2026a** — S-202. bdnews24.com: Chinmoy Das's bail rejected in lawyer Alif murder case

- URL: <https://bdnews24.com/bangladesh/bd7d11f5dd7e>
- Snapshot: <https://web.archive.org/web/20261218001801/https://bdnews24.com/bangladesh/bd7d11f5dd7e>
- Accessed: 2026-12-18T00:17Z; SHA-256: `851539bdf77390d3fa7f9d006cfb05b5a46b7b9916b5d899b213ec3687659435`; status: OK

**bdnews24.com 2026b** — S-306. bdnews24.com (Bangla): আলিফ হত্যা মামলা: আরেক প্রত্যক্ষদর্শীর সাক্ষ্যগ্রহণ

- URL: <https://bangla.bdnews24.com/ctg/eqywq6kcjd>
- Snapshot: <https://web.archive.org/web/20261222141910/https://bangla.bdnews24.com/ctg/eqywq6kcjd>
- Accessed: 2026-12-22T14:19Z; SHA-256: `682603e90ec7265f9b7b334da7e667c04a8c576e890ef5ed89987f68029f6386`; status: OK

**bdnews24.com 2026c** — S-191. bdnews24.com: চিন্ময় কৃষ্ণকে চট্টগ্রাম কারাগার থেকে কেরাণীগঞ্জে স্থানান্তর

- URL: <https://bangla.bdnews24.com/ctg/isoctbn4bv>
- Snapshot: <https://web.archive.org/web/20261218000334/https://bangla.bdnews24.com/ctg/isoctbn4bv>
- Accessed: 2026-12-18T00:03Z; SHA-256: `cddf9714c0c2216f37019575de6a1bae23632b27a6190301c05e65fe1262bc13`; status: OK

**Bergman 2026** — S-320. The Daily Star (opinion, David Bergman): Continued use of post-bail 'shown arrested' cases risks repeating past abuses

- URL: <https://www.thedailystar.net/opinion/news/continued-use-post-bail-shown-arrested-cases-risks-repeating-past-abuses-4128791>
- Snapshot: <https://web.archive.org/web/20261222142712/https://www.thedailystar.net/opinion/news/continued-use-post-bail-shown-arrested-cases-risks-repeating-past-abuses-4128791>
- Accessed: 2026-12-22T14:27Z; SHA-256: `62916184a95f84b3a24a9a2fd9c99f4b6ca8aac5503071157a1aa77a038fcf07`; status: OK

**Billah 2026** — S-322. Al Jazeera: 'Deeply insecure': Why Bangladeshi minorities are scared ahead of elections

- URL: <https://www.aljazeera.com/features/2026/2/1/deeply-insecure-why-bangladeshi-minorities-are-scared-ahead-of-elections>
- Snapshot: <https://web.archive.org/web/20261222142804/https://www.aljazeera.com/features/2026/2/1/deeply-insecure-why-bangladeshi-minorities-are-scared-ahead-of-elections>
- Accessed: 2026-12-22T14:28Z; SHA-256: `82cb8cedd39daefda6c12108ad8a37d59e12f6a51d71b6730dd4f1051b614224`; status: OK

**Biswas 2026** — S-008. bbc.com: Dipu Das: The lynching of a Hindu man in Bangladesh that shocked the world

- URL: <https://www.bbc.com/news/articles/cj3vve6v17xo>
- Snapshot: <https://web.archive.org/web/20261217232114/https://www.bbc.com/news/articles/cj3vve6v17xo>
- Accessed: 2026-12-17T23:21Z; SHA-256: `6f8e5103135e35506067179900e3781033f0935c717f4994afcb3896250d9b54`; status: OK

**BSS 2025** — S-176. BSS (state news agency, Bangladesh): Lawyer Alif Murder Case sent to trial court

- URL: <https://www.bssnews.net/others/344519>
- Snapshot: <https://web.archive.org/web/20260214215819/https://www.bssnews.net/others/344519>
- Accessed: 2026-12-18T02:00Z; SHA-256: `639582622124a0c43fb9e4b995f4fecec120f8ac17c2a83e2e24683e3451ff10`; status: OK (hash = Wayback raw copy)

**Business Recorder 2023** — S-304. Business Recorder: Sedition law's Section 124-A: Bill proposing revocation approved by Senate panel

- URL: <https://www.brecorder.com/news/40278707>
- Snapshot: <https://web.archive.org/web/20240501235245/https://www.brecorder.com/news/40278707/sedition-laws-section-124-a-bill-proposing-revocation-approved-by-senate-panel>
- Accessed: 2026-12-22T14:22Z (via r.jina.ai; direct fetch 403); SHA-256: `d5682cf3e602b6ff873c57ae9b26e19b594e4d2251fff6c40b544b1d0039a7c1`; status: OK

**Business Standard 2024** — S-093. tbsnews.net: Injured Ramen Roy isn’t Chinmoy’s lawyer, Jagaran Jote debunks Iskcon Kolkata claim

- URL: <https://www.tbsnews.net/bangladesh/injured-ramen-roy-isnt-chinmoys-lawyer-jagaran-jote-debunks-iskcon-kolkata-claim-1009181>
- Snapshot: <https://web.archive.org/web/20261217232712/https://www.tbsnews.net/bangladesh/injured-ramen-roy-isnt-chinmoys-lawyer-jagaran-jote-debunks-iskcon-kolkata-claim-1009181>
- Accessed: 2026-12-18T00:14Z; SHA-256: `b70d96996db2867897d0c6539baaf5fa885ec45e482317058e4a000eb429fc8c`; status: OK

**Business Standard 2025** — S-025. tbsnews.net: 76.74% of minority attacks political in nature, 1.24% communal: Police report

- URL: <https://www.tbsnews.net/bangladesh/7674-minority-attacks-political-nature-124-communal-police-report-1040601>
- Snapshot: <https://web.archive.org/web/20261217232815/https://www.tbsnews.net/bangladesh/7674-minority-attacks-political-nature-124-communal-police-report-1040601>
- Accessed: 2026-12-17T23:28Z; SHA-256: `5eb299bf494d491aa6c9cb0a049382f19fedce243da195e6d3180bbea183b361`; status: OK

**Business Standard 2026a** — S-028. tbsnews.net: Most of 645 incidents involving minorities in 2025 criminal in nature, not communal: CA Press Wing

- URL: <https://www.tbsnews.net/bangladesh/crime/most-645-incidents-involving-minorities-last-year-were-criminal-nature-not-communal>
- Snapshot: <https://web.archive.org/web/20261217233113/https://www.tbsnews.net/bangladesh/crime/most-645-incidents-involving-minorities-last-year-were-criminal-nature-not-communal>
- Accessed: 2026-12-17T23:30Z; SHA-256: `67843e1a68412d26218a97431cf78f017520f4ea1eadb97b83fdc13659d5e42f`; status: OK

**Business Standard 2026b** — S-097. tbsnews.net: Lawyer Alif murder: Charges framed against 39, including Chinmoy Das

- URL: <https://www.tbsnews.net/bangladesh/court/lawyer-alif-murder-charges-framed-against-39-including-chinmoy-das-1338121>
- Snapshot: <https://web.archive.org/web/20261217233039/https://www.tbsnews.net/bangladesh/court/lawyer-alif-murder-charges-framed-against-39-including-chinmoy-das-1338121>
- Accessed: 2026-12-18T00:15Z; SHA-256: `11a48c8547a8793a13696cc127a1b55e5a18cdefaa07bb97cc5120796e9401c5`; status: OK

**Business Standard 2026c** — S-222. The Business Standard (Dhaka): BNP clocks landslide victory as Jamaat's religion card fails / The Business Standard

- URL: <https://www.tbsnews.net/bangladesh-election-2026/bangladesh-goes-polls-1359001>
- Snapshot: <https://web.archive.org/web/20261218002024/https://www.tbsnews.net/bangladesh-election-2026/bangladesh-goes-polls-1359001>
- Accessed: 2026-12-18T00:20Z; SHA-256: `d124855805bde5dd5f8eef165c7e48fb5f5694ee8073fb21991ef02de84fb141`; status: OK

**Business Standard 2026d** — S-098. tbsnews.net: HC denies bail to Chinmoy Krishna Das in lawyer Alif murder case

- URL: <https://www.tbsnews.net/bangladesh/court/hc-denies-bail-chinmoy-krishna-das-lawyer-alif-murder-case-1434806>
- Snapshot: <https://web.archive.org/web/20261217233129/https://www.tbsnews.net/bangladesh/court/hc-denies-bail-chinmoy-krishna-das-lawyer-alif-murder-case-1434806>
- Accessed: 2026-12-18T00:17Z; SHA-256: `678c3c40b45511f250ca8ee3619c2ec2968c68519ab07a1a514ac70ff2885cc0`; status: OK

**Business Standard 2026e** — S-205. The Business Standard (Dhaka): Chinmoy Krishna Das granted bail in 2 cases, remains behind bars / The Business Standard

- URL: <https://www.tbsnews.net/bangladesh/court/chinmoy-krishna-das-granted-bail-2-cases-remains-behind-bars-1534881>
- Snapshot: <https://web.archive.org/web/20261218001455/https://www.tbsnews.net/bangladesh/court/chinmoy-krishna-das-granted-bail-2-cases-remains-behind-bars-1534881>
- Accessed: 2026-12-18T00:14Z; SHA-256: `df0b5385573678474010b56d5189968e44becc0192bd52899ee0627c4bfd706e`; status: OK

**Chowdhury 2026** — S-088. bdnews24.com: Four witnesses in two years: How long will the Alif murder trial take?

- URL: <https://bdnews24.com/bangladesh/qm6f8j849o>
- Snapshot: <https://web.archive.org/web/20261217232220/https://bdnews24.com/bangladesh/qm6f8j849o>
- Accessed: 2026-12-18T00:11Z; SHA-256: `440bc6cf963ca06caa8dccdb639bdd9b0fd83dc3b9ed0cbb0ef549885bc23ae6`; status: OK

**Dacca 2026** — S-003. thedacca.com: The Misleading Numbers Behind Bangladesh’s Minority Violence

- URL: <https://thedacca.com/misleading-numbers/>
- Snapshot: <https://web.archive.org/web/20261222121644/https://thedacca.com/misleading-numbers/>
- Accessed: 2026-12-17T23:19Z; SHA-256: `8ddaba8f80eee0ea027ae2ccf524368fb5def59f48542adcbe1312780d558480`; status: OK (re-archived 2026-12-22; live-copy hash as logged)

**Daily Karatoa 2026** — S-286. Daily Karatoa (দৈনিক করতোয়া): চিন্ময় কৃষ্ণের মুক্তির পথ সুগম করতে ব্যবস্থা নেব: সংস্কৃতিমন্ত্রী

- URL: <https://karatoa.com.bd/article/165454>
- Snapshot: <http://web.archive.org/web/20260417144502/https://karatoa.com.bd/article/165454>
- Accessed: 2026-12-22T12:33Z; SHA-256: `5ebecd90ee6634387ded86b838eec2e47d0b4966be05655d6faec98d07c5aa15`; status: OK (existing capture 2026-04-17; hash = Wayback raw copy, live site behind Cloudflare challenge)

**Daily Star 2024a** — S-071. thedailystar.net: Hindus announce march to Dhaka with 8 demands

- URL: <https://www.thedailystar.net/news/bangladesh/news/hindus-announce-march-dhaka-8-demands-3736671>
- Snapshot: <https://web.archive.org/web/20261218000339/https://www.thedailystar.net/news/bangladesh/news/hindus-announce-march-dhaka-8-demands-3736671>
- Accessed: 2026-12-18T00:03Z; SHA-256: `87e2224906b4068c34a4797e44ef0882275ab673347eb6177f5aa9d3188ab15e`; status: OK

**Daily Star 2024b** — S-106. thedailystar.net: India's statement 'contrary to spirit of friendship'

- URL: <https://www.thedailystar.net/news/bangladesh/diplomacy/news/indias-statement-contrary-spirit-friendship-3762346>
- Snapshot: <https://web.archive.org/web/20261218002537/https://www.thedailystar.net/news/bangladesh/diplomacy/news/indias-statement-contrary-spirit-friendship-3762346>
- Accessed: 2026-12-18T00:25Z; SHA-256: `c30af60b9aca24a255417bd7ff9cc05d98cd681e0976b0f46b371433f51e59b8`; status: OK

**Daily Star 2024c** — S-190. The Daily Star (Dhaka): Ex-ISKCON leader arrested at HSIA / The Daily Star

- URL: <https://www.thedailystar.net/news/bangladesh/crime-justice/news/ex-iskcon-leader-arrested-hsia-3761491>
- Snapshot: <https://web.archive.org/web/20251226223700/https://www.thedailystar.net/news/bangladesh/crime-justice/news/ex-iskcon-leader-arrested-hsia-3761491>
- Accessed: 2026-12-18T00:08Z; SHA-256: `c2210c2dee7d2083cc740349e036418d5e2730eb0878e820f2cc8eb423e3bd93`; status: OK

**Daily Star 2024d** — S-075. thedailystar.net: Arrest of Chinmoy: Lawyer killed amid clashes in Chattogram

- URL: <https://www.thedailystar.net/news/bangladesh/news/arrest-chinmoy-lawyer-killed-amid-clashes-chattogram-3762226>
- Snapshot: <https://web.archive.org/web/20261217232113/https://www.thedailystar.net/news/bangladesh/news/arrest-chinmoy-lawyer-killed-amid-clashes-chattogram-3762226>
- Accessed: 2026-12-18T00:09Z; SHA-256: `208011c0dbe9c4a5cd61504724df1a7cc91acfee8ddf85bc47d7930e0a4c088a`; status: OK

**Daily Star 2024e** — S-326. The Daily Star: ISKCON denies involvement in lawyer's murder

- URL: <https://www.thedailystar.net/news/bangladesh/news/iskcon-denies-involvement-lawyers-murder-3763676>
- Snapshot: <https://web.archive.org/web/20261222143246/https://www.thedailystar.net/news/bangladesh/news/iskcon-denies-involvement-lawyers-murder-3763676>
- Accessed: 2026-12-22T14:33Z; SHA-256: `300fdf978816c879cd0cbde12be9b99559239b8abb64e3f354afd5c3c6837b34`; status: OK

**Daily Star 2024f** — S-193. The Daily Star (Dhaka): Bring local counsel to defend Chinmoy / The Daily Star

- URL: <https://www.thedailystar.net/news/bangladesh/crime-justice/news/court-asks-hc-lawyer-bring-local-counsel-ctg-defend-chinmoy-3774546>
- Snapshot: <https://web.archive.org/web/20261218001217/https://www.thedailystar.net/news/bangladesh/crime-justice/news/court-asks-hc-lawyer-bring-local-counsel-ctg-defend-chinmoy-3774546>
- Accessed: 2026-12-18T00:11Z; SHA-256: `28f3206fcd265fdbfe983831a35e3da3b1a11f1aab51a0e8b3564737aceecfab`; status: OK

**Daily Star 2025a** — S-092. thedailystar.net: Ctg court denies bail to Chinmoy

- URL: <https://www.thedailystar.net/news/bangladesh/crime-justice/news/ctg-court-denies-bail-chinmoy-3790036>
- Snapshot: <https://web.archive.org/web/20261218001428/https://www.thedailystar.net/news/bangladesh/crime-justice/news/ctg-court-denies-bail-chinmoy-3790036>
- Accessed: 2026-12-18T00:14Z; SHA-256: `4d413949f047eb91f57cbeda7cdd2d957fe1a2d9e328f7873d85cb8aa2986bd6`; status: OK

**Daily Star 2025b** — S-073. thedailystar.net: Sedition case: HC rejects Chinmoy’s bail petition

- URL: <https://www.thedailystar.net/news/bangladesh/crime-justice/news/hc-rejects-chinmoys-bail-petition-3815896>
- Snapshot: <https://web.archive.org/web/20261218000811/https://www.thedailystar.net/news/bangladesh/crime-justice/news/hc-rejects-chinmoys-bail-petition-3815896>
- Accessed: 2026-12-18T00:05Z; SHA-256: `f326e4158c4eb3df1e648e31c4044a4926855dd7a2deeca68764bd3b3d56b7f2`; status: OK

**Daily Star 2025c** — S-074. thedailystar.net: Chinmoy Das granted bail

- URL: <https://www.thedailystar.net/news/bangladesh/crime-justice/news/chinmoy-das-granted-bail-3883906>
- Snapshot: <https://web.archive.org/web/20261218000854/https://www.thedailystar.net/news/bangladesh/crime-justice/news/chinmoy-das-granted-bail-3883906>
- Accessed: 2026-12-18T00:08Z; SHA-256: `f3df688c22c85105701c35f71625ae33098fe206984b057232d14c689387fb4f`; status: OK

**Daily Star 2025d** — S-089. thedailystar.net: Chinmoy shown arrested in Saiful murder case

- URL: <https://thedailystar.net/news/bangladesh/crime-justice/news/chinmoy-das-shown-arrested-advocate-alif-murder-case-3887151>
- Snapshot: <https://web.archive.org/web/20261218001157/https://www.thedailystar.net/news/bangladesh/crime-justice/news/chinmoy-das-shown-arrested-advocate-alif-murder-case-3887151>
- Accessed: 2026-12-18T00:11Z; SHA-256: `65ca3b97393f25afc8836a3c154eeb3dac2945ee753a5796421bd57de4609bc9`; status: OK

**Daily Star 2025e** — S-094. thedailystar.net: SC stays HC bail order for Chinmoy

- URL: <https://www.thedailystar.net/news/bangladesh/news/sc-stays-hc-bail-order-chinmoy-3888201>
- Snapshot: <https://web.archive.org/web/20261218001459/https://www.thedailystar.net/news/bangladesh/news/sc-stays-hc-bail-order-chinmoy-3888201>
- Accessed: 2026-12-18T00:14Z; SHA-256: `304bf7ce4eb7ddb32bee325301390c70f7ebc6df5fc7ec610507529c6db8d828`; status: OK

**Daily Star 2025f** — S-027. thedailystar.net: ‘No proof of communal violence’ Police reject minority groups’ claims

- URL: <https://www.thedailystar.net/news/bangladesh/news/no-proof-communal-violence-police-reject-minority-groups-claims-3940441>
- Snapshot: <https://web.archive.org/web/20250909090515/https://www.thedailystar.net/news/bangladesh/news/no-proof-communal-violence-police-reject-minority-groups-claims-3940441>
- Accessed: 2026-12-17T23:30Z; SHA-256: `e1984ee56b847aed6113dfb23c46249ce4956e51357c960fd5085fcb2352f779`; status: OK

**Daily Star 2026a** — S-096. thedailystar.net: Chinmoy, 38 others indicted in Ctg lawyer killing case

- URL: <https://www.thedailystar.net/news/bangladesh/crime-justice/news/chinmoy-krishna-das-38-others-indicted-ctg-lawyer-killing-case-4084756>
- Snapshot: <https://web.archive.org/web/20261217233013/https://www.thedailystar.net/news/bangladesh/crime-justice/news/chinmoy-krishna-das-38-others-indicted-ctg-lawyer-killing-case-4084756>
- Accessed: 2026-12-18T00:15Z; SHA-256: `858f3bb2cddcffc2a683b0c09edca355416992e6920db377d739c160a771eb6a`; status: OK

**Daily Star 2026b** — S-203. The Daily Star (Dhaka): Chattogram court grants bail to Chinmoy Krishna Das in one case / The Daily Star

- URL: <https://www.thedailystar.net/news/crime-justice/news/chattogram-court-grants-bail-chinmoy-krishna-das-one-case-4153341>
- Snapshot: <https://web.archive.org/web/20261218001824/https://www.thedailystar.net/news/crime-justice/news/chattogram-court-grants-bail-chinmoy-krishna-das-one-case-4153341>
- Accessed: 2026-12-18T00:18Z; SHA-256: `5a3660e93ae677eb58444b29fef626675c85d6c583d2d42ef0c2012dc3a63366`; status: OK

**Daily Star 2026c** — S-204. The Daily Star (Dhaka): Chinmoy Krishna Das Granted Bail / HC grants bail to Chinmoy Krishna Das; release stalled by other cases / The

- URL: <https://www.thedailystar.net/news/crime-justice/news/hc-grants-bail-chinmoy-krishna-das-release-stalled-other-cases-4238451>
- Snapshot: <https://web.archive.org/web/20261218001401/https://www.thedailystar.net/news/crime-justice/news/hc-grants-bail-chinmoy-krishna-das-release-stalled-other-cases-4238451>
- Accessed: 2026-12-18T00:13Z; SHA-256: `9ea4b87bc250f326a62234dce9340a9f438ed1806b72232530f9f907d25a833d`; status: OK

**Daily Star 2026d** — S-100. thedailystar.net: Chinmoy Krishna Das gets 5-hour parole to attend mother’s cremation

- URL: <https://www.thedailystar.net/news/news/chinmoy-krishna-das-gets-5-hour-parole-attend-mothers-cremation-4269481>
- Snapshot: <https://web.archive.org/web/20261218001930/https://www.thedailystar.net/news/news/chinmoy-krishna-das-gets-5-hour-parole-attend-mothers-cremation-4269481>
- Accessed: 2026-12-18T00:17Z; SHA-256: `5ac27a9692b9fc2cb9415126c690365e994ef3115cb8db4fd882975498e7d95c`; status: OK

**Daily Star 2026e** — S-101. thedailystar.net: Chinmoy Krishna Das moved to Dhaka Central Jail under heavy security

- URL: <https://www.thedailystar.net/news/news/chinmoy-krishna-das-moved-dhaka-central-jail-under-heavy-security-4325476>
- Snapshot: <https://web.archive.org/web/20261217233420/https://www.thedailystar.net/news/news/chinmoy-krishna-das-moved-dhaka-central-jail-under-heavy-security-4325476>
- Accessed: 2026-12-18T00:19Z; SHA-256: `fc8e48f76bbcdefedda145aa235426629f0ca072f5eae1dd03573286e1016f60`; status: OK

**Dissent 2026** — S-030. thedissent.news: No Defined Criteria for ‘Communal Violence’ as Unity Council List Includes Unrelated Incidents / The Dissent

- URL: <https://thedissent.news/current-affairs/no-defined-criteria-for-communal-violence-as-unity-council-list-includes-unrelated-incidents>
- Snapshot: <https://web.archive.org/web/20261217233210/https://thedissent.news/current-affairs/no-defined-criteria-for-communal-violence-as-unity-council-list-includes-unrelated-incidents>
- Accessed: 2026-12-17T23:33Z; SHA-256: `55b9105a44258dd1df4592cc01031d5801bd40712130a6b1d76da467c7a4fc0f`; status: OK

**Ethirajan 2024** — S-238. BBC: Chinmoy Krishna Das: India-Bangladesh tensions soar amid protests

- URL: <https://www.bbc.com/news/articles/ceql54yxy89o>
- Snapshot: <https://web.archive.org/web/20261218004829/https://www.bbc.com/news/articles/ceql54yxy89o>
- Accessed: 2026-12-18T00:48Z; SHA-256: `75d693d88ccc1522cc827064d9a9881b2a5ed580e94132fcce29c8b093b396d8`; status: OK

**Hansard 2026** — S-318. UK Parliament (Hansard): Business of the House (Hansard, House of Commons)

- URL: <https://hansard.parliament.uk/Commons/2026-11-26/debates/0DC7DE1A-BBFD-4701-A89B-70BB574BA117/BusinessOfTheHouse>
- Snapshot: <https://web.archive.org/web/20261222142636/https://hansard.parliament.uk/Commons/2026-11-26/debates/0DC7DE1A-BBFD-4701-A89B-70BB574BA117/BusinessOfTheHouse>
- Accessed: 2026-12-22T14:26Z; SHA-256: `984bfab3f98d53c3f5b2b446365c68a309c86b174cdace429c5bfb59793f1df8`; status: OK

**Hussain 2024** — S-215. BBC: Muhammad Yunus lands in Bangladesh to lead interim government

- URL: <https://www.bbc.com/news/articles/clyg7we8xvno>
- Snapshot: <https://web.archive.org/web/20261218002434/https://www.bbc.com/news/articles/clyg7we8xvno>
- Accessed: 2026-12-18T00:24Z; SHA-256: `d4ab537aeaf8de610a6d4878fd7368a4d5f2a643d4457c2506ee763c8c2ca457`; status: OK

**Indian Express 2025** — S-026. indianexpress.com: indianexpress.com/article/news-today/most-of-attacks-on-minorities-political-bangladesh-po

- URL: <https://indianexpress.com/article/news-today/most-of-attacks-on-minorities-political-bangladesh-police-9773911/>
- Snapshot: <https://web.archive.org/web/20261217233010/https://indianexpress.com/article/news-today/most-of-attacks-on-minorities-political-bangladesh-police-9773911/>
- Accessed: 2026-12-17T23:30Z; SHA-256: `370e3974d30e0d37ff413db8f692db7a52b120507e6c9fafdf290be1e854a899`; status: OK (hash = Wayback raw copy)

**Indian Express 2026** — S-224. The Indian Express: indianexpress.com/article/world/tarique-rahman-sworn-in-bangladesh-prime-minister-bnp-vict

- URL: <https://indianexpress.com/article/world/tarique-rahman-sworn-in-bangladesh-prime-minister-bnp-victory-13th-parliament-10536076/>
- Snapshot: <https://web.archive.org/web/20261218002135/https://indianexpress.com/article/world/tarique-rahman-sworn-in-bangladesh-prime-minister-bnp-victory-13th-parliament-10536076/>
- Accessed: 2026-12-18T00:21Z; SHA-256: `0f7acd42d44f997e4b47e51f3d588b043c9778c5bee6bd561a4fc9b8904d040a`; status: OK (hash = Wayback raw copy)

**Ittefaq 2026** — S-310. The Daily Ittefaq: আলিফ হত্যা মামলা: তৃতীয় সাক্ষীর সাক্ষ্য, চিন্ময়ের জামিন নামঞ্জুর

- URL: <https://www.ittefaq.com.bd/805257/%E0%A6%86%E0%A6%B2%E0%A6%BF%E0%A6%AB-%E0%A6%B9%E0%A6%A4%E0%A7%8D%E0%A6%AF%E0%A6%BE-%E0%A6%AE%E0%A6%BE%E0%A6%AE%E0%A6%B2%E0%A6%BE-%E0%A6%A4%E0%A7%83%E0%A6%A4%E0%A7%80%E0%A7%9F-%E0%A6%B8%E0%A6%BE%E0%A6%95%E0%A7%8D%E0%A6%B7%E0%A7%80%E0%A6%B0-%E0%A6%B8%E0%A6%BE%E0%A6%95%E0%A7%8D%E0%A6%B7%E0%A7%8D%E0%A6%AF-%E0%A6%9A%E0%A6%BF%E0%A6%A8%E0%A7%8D%E0%A6%AE%E0%A7%9F%E0%A7%87%E0%A6%B0>
- Snapshot: <https://web.archive.org/web/20260821081221/https://www.ittefaq.com.bd/805257/%E0%A6%86%E0%A6%B2%E0%A6%BF%E0%A6%AB-%E0%A6%B9%E0%A6%A4%E0%A7%8D%E0%A6%AF%E0%A6%BE-%E0%A6%AE%E0%A6%BE%E0%A6%AE%E0%A6%B2%E0%A6%BE-%E0%A6%A4%E0%A7%83%E0%A6%A4%E0%A7%80%E0%A7%9F-%E0%A6%B8%E0%A6%BE%E0%A6%95%E0%A7%8D%E0%A6%B7%E0%A7%80%E0%A6%B0-%E0%A6%B8%E0%A6%BE%E0%A6%95%E0%A7%8D%E0%A6%B7%E0%A7%8D%E0%A6%AF-%E0%A6%9A%E0%A6%BF%E0%A6%A8%E0%A7%8D%E0%A6%AE%E0%A7%9F%E0%A7%87%E0%A6%B0>
- Accessed: 2026-12-22T14:23Z; SHA-256: `ce85a3239f59f105772d6f822659fb286715db88136c9f2821dff3980b2f45cb`; status: OK

**Jugantor 2024** — S-187. Jugantor: jugantor.com/country-news/872526

- URL: <https://www.jugantor.com/country-news/872526>
- Snapshot: <https://web.archive.org/web/20250306180505/https://www.jugantor.com/country-news/872526>
- Accessed: 2026-12-18T00:07Z; SHA-256: `08591d2e1ce0b8915684f166ce2a8378f0a676873b1af7fab07790a27769a47a`; status: OK (hash = Wayback raw copy)

**Netra News 2024** — S-029. netra.news: netra.news/2024/little-evidence-of-communal-motives-in-9-hindu-mens-deaths/

- URL: <https://netra.news/2024/little-evidence-of-communal-motives-in-9-hindu-mens-deaths/>
- Snapshot: <https://web.archive.org/web/20261202221240/https://netra.news/2024/little-evidence-of-communal-motives-in-9-hindu-mens-deaths/>
- Accessed: 2026-12-17T23:32Z; SHA-256: `d5ea9f00029e6c8c373f528f373a3bf1c24769dd012fa2f247690e2db70716f6`; status: OK (hash = Wayback raw copy)

**NTV Online 2026** — S-309. NTV Online (national TV broadcaster): আইনজীবী আলিফ হত্যা : চিন্ময় দাসের জামিন নামঞ্জুর

- URL: <https://www.ntvbd.com/bangladesh/news-1774669>
- Snapshot: <https://web.archive.org/web/20261222142325/https://www.ntvbd.com/bangladesh/news-1774669>
- Accessed: 2026-12-22T14:23Z; SHA-256: `ab992c88041bb4b0be12ec5bf795d854f22551ac9ffb934844c6f3cc1d34e1a4`; status: OK

**Pioneer 2026** — S-316. The Pioneer (PTI): Bangladesh's High Court rejects detained Hindu monk's bail petition

- URL: <https://dailypioneer.com/news/bangladeshs-high-court-rejects-detained-hindu-monks-bail-petition>
- Snapshot: <https://web.archive.org/web/20261222142527/https://dailypioneer.com/news/bangladeshs-high-court-rejects-detained-hindu-monks-bail-petition>
- Accessed: 2026-12-22T14:25Z; SHA-256: `2ffc614f5bb2b141f847f2fc37d95e2c19b508602852078aa4b256afc2e7676b`; status: OK

**Prothom Alo 2024a** — S-321. Prothom Alo (English): Communal violence: 1068 houses and business establishments attacked

- URL: <https://en.prothomalo.com/bangladesh/97chuvmupe>
- Snapshot: <https://web.archive.org/web/20261204120530/https://en.prothomalo.com/bangladesh/97chuvmupe>
- Accessed: 2026-12-22T14:27Z; SHA-256: `e7d40e94d47b028f5ab21961c1e146717fe8e3b06dbce77a9fa92bd60d028e1f`; status: OK

**Prothom Alo 2024b** — S-183. Prothom Alo: চট্টগ্রামে ৮ দফা দাবিতে হিন্দু সম্প্রদায়ের গণসমাবেশ, ঢাকা অভিমুখে লংমার্চের ঘোষণা / প্রথম আলো

- URL: <https://www.prothomalo.com/bangladesh/district/jp9q1zmewi>
- Snapshot: <https://web.archive.org/web/20261218000531/https://www.prothomalo.com/bangladesh/district/jp9q1zmewi>
- Accessed: 2026-12-18T00:05Z; SHA-256: `22560f70216a220eb006c2cb7478743a66e1bdb6da550aa01037fd2997482857`; status: OK

**Prothom Alo 2024c** — S-186. Prothom Alo: জাতীয় পতাকা অবমাননার অভিযোগে চট্টগ্রামে ১৯ জনের বিরুদ্ধে রাষ্ট্রদ্রোহের মামলা / প্রথম আলো

- URL: <https://www.prothomalo.com/bangladesh/district/nm4ac0ctts>
- Snapshot: <https://web.archive.org/web/20261218000651/https://www.prothomalo.com/bangladesh/district/nm4ac0ctts>
- Accessed: 2026-12-18T00:05Z; SHA-256: `28250fb1248ed80e478e718faebd517664d0d90d44f1248567aa057f05e8d126`; status: OK

**Prothom Alo 2024d** — S-069. en.prothomalo.com: Sammilita Sanatan Jagaran Jote spokesperson Chinmay Krishna Das arrested

- URL: <https://en.prothomalo.com/bangladesh/zoo5awlmfd>
- Snapshot: <https://web.archive.org/web/20261218000305/https://en.prothomalo.com/bangladesh/zoo5awlmfd>
- Accessed: 2026-12-18T00:03Z; SHA-256: `da7c00c2d58e08dba4c5c67385124b8841f6847ddde553a32fed359085378ae1`; status: OK

**Prothom Alo 2024e** — S-087. en.prothomalo.com: Lawyer killed as Chinmoy followers clash with cops in Chattogram

- URL: <https://en.prothomalo.com/bangladesh/local-news/0x3gwj9u4m>
- Snapshot: <https://web.archive.org/web/20261218001126/https://en.prothomalo.com/bangladesh/local-news/0x3gwj9u4m>
- Accessed: 2026-12-18T00:09Z; SHA-256: `8251d63de94df92d7d9f434aa4b152ae72f9f750d243effddb3ddbc013dcfa6a`; status: OK

**Prothom Alo 2024f** — S-067. en.prothomalo.com: ISKCON: Chinmoy expelled, his activities don’t reflect organisation’s stance

- URL: <https://en.prothomalo.com/bangladesh/bc6rml14ek>
- Snapshot: <https://web.archive.org/web/20261217231816/https://en.prothomalo.com/bangladesh/bc6rml14ek>
- Accessed: 2026-12-18T00:02Z; SHA-256: `ceae8d6cdcbfe502c0daff750e239a7209b5bf3328ea9d5d151be2bb9aea651b`; status: OK

**Prothom Alo 2024g** — S-317. Prothom Alo (English): US stresses fundamental freedom, basic human rights: Vedant Patel

- URL: <https://en.prothomalo.com/bangladesh/rrra33185f>
- Snapshot: <https://web.archive.org/web/20261222142604/https://en.prothomalo.com/bangladesh/rrra33185f>
- Accessed: 2026-12-22T14:26Z; SHA-256: `ec9474039b6b46eb8ab01e4c097572031ed5ded569af33239ef8c5675475e9be`; status: OK

**Prothom Alo 2025a** — S-116. en.prothomalo.com: Secularism, 2 other principles to be dropped, 4 new ones to be added in constitution

- URL: <https://en.prothomalo.com/bangladesh/afple57ubu>
- Snapshot: <https://web.archive.org/web/20261217235329/https://en.prothomalo.com/bangladesh/afple57ubu>
- Accessed: 2026-12-18T00:34Z; SHA-256: `82bd838ffe6f8b6c5b82d9b299efa20a70043f5a3e34b3aa9011e623a4f4cccc`; status: OK

**Prothom Alo 2025b** — S-109. en.prothomalo.com: Ban on Awami League’s activities, gazette notification issued

- URL: <https://en.prothomalo.com/bangladesh/politics/vs4jx9zvmc>
- Snapshot: <https://web.archive.org/web/20261218002926/https://en.prothomalo.com/bangladesh/politics/vs4jx9zvmc>
- Accessed: 2026-12-18T00:27Z; SHA-256: `b40cc64b46ec230dce974d466786a7fa986f2db5048acb566c65058be7f22c26`; status: OK

**Prothom Alo 2025c** — S-327. Prothom Alo: চট্টগ্রামে আইনজীবী হত্যাসহ পাঁচ মামলায় চিন্ময়ের জামিন নামঞ্জুর

- URL: <https://www.prothomalo.com/bangladesh/district/6s848b2pe5>
- Snapshot: <https://web.archive.org/web/20261222152712/https://www.prothomalo.com/bangladesh/district/6s848b2pe5>
- Accessed: 2026-12-22T15:27Z; SHA-256: `ce0a4f5c06e29e4ebb6a7a80da5d94ccfa88238f92658494339c044469784ddd`; status: OK

**Prothom Alo 2025d** — S-284. en.prothomalo.com: Violence against Hindus not increased, crime under control: Chief Adviser

- URL: <https://en.prothomalo.com/opinion/interview/38bg69srfz>
- Snapshot: <http://web.archive.org/web/20260618021008/https://en.prothomalo.com/opinion/interview/38bg69srfz>
- Accessed: 2026-12-18T05:10Z; SHA-256: `79368f2967c500311dc51f2c0bfc7bac5bf319b3808b6a42db51bc365fca0e6a`; status: OK (existing capture; SPN returned HTTP 520)

**Prothom Alo 2026a** — S-189. Prothom Alo: চট্টগ্রামে আইনজীবী আলিফ হত্যা, চিন্ময়সহ ৩৯ জনের বিরুদ্ধে বিচার শুরুর আদেশ / প্রথম আলো

- URL: <https://www.prothomalo.com/bangladesh/district/yo1e860cwt>
- Snapshot: <https://web.archive.org/web/20261218000409/https://www.prothomalo.com/bangladesh/district/yo1e860cwt>
- Accessed: 2026-12-18T00:01Z; SHA-256: `49905cb1180755e76289eb67c2f4946658fe45c5c0ee8547e59aae6b94291761`; status: OK

**Prothom Alo 2026b** — S-111. en.prothomalo.com: Election Commission revises referendum results again

- URL: <https://en.prothomalo.com/bangladesh/p5gtakduhu>
- Snapshot: <https://web.archive.org/web/20261218003151/https://en.prothomalo.com/bangladesh/p5gtakduhu>
- Accessed: 2026-12-18T00:31Z; SHA-256: `73c4d6e331b14eb2ce7919e0e03c12df95d41ce1ef0a2c97299cf3b6b968ec68`; status: OK

**Prothom Alo 2026c** — S-299. Prothom Alo: বাক্‌স্বাধীনতা ক্ষুণ্নের সুনির্দিষ্ট অভিযোগ নেই, রাষ্ট্রদ্রোহিতার বিধান নিয়ে রিট খারিজ (হাইকোর্টের পূর্ণাঙ্গ আদেশ)

- URL: <https://www.prothomalo.com/bangladesh/bw400x1p3q>
- Snapshot: <https://web.archive.org/web/20261222142922/https://www.prothomalo.com/bangladesh/bw400x1p3q>
- Accessed: 2026-12-22T14:20Z; SHA-256: `ac8d9034d677687c2d9e7bb749974976f27f17c9062696629c31c392cb7b79ae`; status: OK

**Roy 2024** — S-214. The Indian Express: indianexpress.com/article/india/bangladesh-chinmoy-krishna-das-arrest-mea-reaction-9691221

- URL: <https://indianexpress.com/article/india/bangladesh-chinmoy-krishna-das-arrest-mea-reaction-9691221/>
- Snapshot: <https://web.archive.org/web/20261218003112/https://indianexpress.com/article/india/bangladesh-chinmoy-krishna-das-arrest-mea-reaction-9691221/>
- Accessed: 2026-12-18T00:31Z; SHA-256: `f8bf95e89d6079c7f2cad51e0fbf25f31441eeb3ad491bdd2de9a5a1561acb25`; status: OK (hash = Wayback raw copy)

**Samakal 2024** — S-156. samakal.com: সাম্প্রদায়িক সহিংসতার সত্যতা ১৩৫টিতে

- URL: <https://samakal.com/bangladesh/article/269971/>
- Snapshot: <https://web.archive.org/web/20260924234314/https://samakal.com/bangladesh/article/269971>
- Accessed: 2026-12-18T02:00Z; SHA-256: `70e63dc43f66ab61b122dcf39553383aedbb2f9b5c3d06544acbd2e6e6f7c7af`; status: OK (hash = Wayback raw copy)

**Tanvi 2024** — S-076. bbc.com: চট্টগ্রামে নিহত আইনজীবী সাইফুল ইসলাম আলিফের পরিচয় ও ঘটনা সম্পর্কে যা জানা যাচ্ছে - BBC News বাংলা

- URL: <https://www.bbc.com/bengali/articles/ckglqk5zpyeo>
- Snapshot: <https://web.archive.org/web/20261218000936/https://www.bbc.com/bengali/articles/ckglqk5zpyeo>
- Accessed: 2026-12-18T00:09Z; SHA-256: `33876be2cdfb733248e5ff67b29bf22e29df98744eac1a5ecd7794c173b7cfb2`; status: OK

**Tasnim 2026** — S-285. Times of India: Taking steps to free Hindu monk Chinmoy Das: Bangladesh minister

- URL: <https://timesofindia.indiatimes.com/world/south-asia/taking-steps-to-free-hindu-monk-chinmoy-das-bangladesh-minister/articleshow/130345930.cms>
- Snapshot: <http://web.archive.org/web/20260419042655/https://timesofindia.indiatimes.com/world/south-asia/taking-steps-to-free-hindu-monk-chinmoy-das-bangladesh-minister/articleshow/130345930.cms>
- Accessed: 2026-12-22T12:31Z; SHA-256: `18f0ca89a59afd765fb0b59f29abfd844196b7d893519e570a6feb3404177b2d`; status: OK (existing capture 2026-04-19; SPN returned HTTP 520; hash = Wayback raw copy, live site 403 to scripted fetch)

**Wakefield 2024** — S-031. bbc.com: Far-right spreads false claims about Muslim attacks in Bangladesh

- URL: <https://www.bbc.com/news/articles/cx2n8pzk7gzo>
- Snapshot: <https://web.archive.org/web/20261217233303/https://www.bbc.com/news/articles/cx2n8pzk7gzo>
- Accessed: 2026-12-17T23:33Z; SHA-256: `1d53e36f543468e5516d506c1606ff188d01ccb4944bb9aa5435a16a5a359cbb`; status: OK


## Part 2. Bengali translation check

Every Bengali passage the paper quotes or paraphrases, checked against four machine-translation services, a fresh-context AI translation and literal glosses. The raw outputs (tool, endpoint, UTC time, exact input, full response) are in `S3-translation-check-raw.zip` (public copies; names of private persons were never sent to any service). File names below refer to that archive.


Prepared by PRESS on 22 Dec 2026 (04:05–04:20 UTC) for manuscript v06 / RECORD v1.5. **Record-first: the paper has not been changed.** This file is the proposed content for Supplementary File S3 (the evidence-log bundle), together with `translation-check/raw/`.

> **Resolution (22 Dec 2026, manuscript v07 / RECORD v1.6).** P1a → Option A: the paper now says '38 unsubstantiated' (and §4's 'incidents that did not happen' became 'unsubstantiated allegations'). P2 → Option A: 'why attacked Muslim Awami League activists were absent from the list'. P1b → Option A: kept, recorded in RECORD F-DC13 as an inference from the district sub-counts. Q1-ctx → Option A: no text change; the officer's full reply is recorded in RECORD F-DC13 and in S1 row C17. The stale 'Samakal: 8 of 9 deaths' was removed from S1/CSV row C01. Methods sentence: the recommended 29-word version. This file and `raw/` are part of Supplementary File S3 (names of public office-holders kept, as in the record; private names were never sent to any service).

### Summary

| | count |
|---|---|
| Items checked (3 in-text quotes, 9 reference headlines, 14 paraphrase items from Bengali-only sources, 5 romanisations) | 31 scored |
| AGREE | **28** |
| MINOR | **2** (P1b inference "rather than at random"; Q1-ctx partial quotation) |
| DISAGREE | **2** (P1a "38 not true"; P2 "in the same incidents") |

All three in-text Bengali quotations (Q1–Q3) and all nine translated headlines (H1–H9) **AGREE**. Both disagreements are in our English *paraphrase* of the Samakal report (§3, paper.md line 83), not in quoted text, and both make our sentence say slightly more than Samakal does.

### What was done

1. **Inventory.** Every passage in paper.md v06 containing Bengali script (3 in-text quotes, 9 reference headlines) was extracted by script; every body sentence citing a Bengali-only source (bdnews24.com 2024a/2025a/2025b/2026b, Jugantor 2024, Prothom Alo 2024a/2026a, Samakal 2024, Tanvi 2024) was read and the Bengali sentence it renders was located in the source (14 paraphrase items P1–P13 + context P2b); romanised Bengali terms and the byline were listed (R1–R5).
2. **Source copies.** Each source was re-fetched on 22 Dec 2026 (live and/or the Wayback raw `id_` capture recorded in the evidence log). SHA-256 re-matched the record for Prothom Alo 2024a and 2026a (live), Jugantor 2024 (Wayback raw) and Samakal 2024 (Wayback raw 20260924234314). bdnews24 and BBC pages carry rotating page furniture, so their live hashes differ from the record; for those the exact Bengali strings were matched in the re-fetched live page **and** in the 18 Dec 2026 Wayback capture (bdnews24 2025b: live only). Every input string below is a verbatim substring of its source copy (NFC); names of private persons were replaced by [নাম] before any string was sent to a third-party service (P5, P9, P10). Details: `raw/source-verification.json`.
3. **Machine translation, four services, no login** (`raw/mt-*.json`: endpoint, UTC time, exact input, full raw response): Google Translate via the public Chrome-dictionary endpoint `clients5.google.com/translate_a/t` (translate.googleapis.com blocks this IP); MyMemory API `api.mymemory.translated.net/get`; DuckDuckGo translation and Yandex Translate via the open-source Mozhi front-end (`mozhi.aryak.me`, `mozhi.pussthecat.org`). Tried and unavailable: Lingva (lingva.ml, garudalinux: Cloudflare challenge; others dead), LibreTranslate (libretranslate.com needs a key; .de/argosopentech/terraprint/fedilab dead or 403), Bing (edge auth empty; bing.com/ttranslatev3 demands captcha), Yandex direct (session invalid), Apertium (no Bengali pair).
4. **Fresh-context model translation.** A new Claude Opus 5.5 Subrun with only Read/Write tools received **only** the 26 Bengali strings (no English, no paper, no record) and returned translations, word-by-word glosses and ambiguity notes (`raw/fresh-model-input.txt`, `raw/fresh-model-output.json`, `raw/fresh-model-meta.json`). Limitation: it is the same model family as the drafting agents, so it is independent of our English but not of the model's own biases; the four commercial MT systems are the independent check.
5. **Literal gloss.** PRESS wrote its own dictionary-style breakdown for the quotes, headlines and every item not scored AGREE outright (below, "PRESS literal gloss"); the fresh model's gloss is given for every item.
6. **Scoring** against our English, on meaning: AGREE = same meaning; MINOR = nuance or framing a careful reader might query, claim unchanged; DISAGREE = our English adds, removes or changes something the Bengali does not say. MT garbles that are plainly machine errors (e.g. Yandex 'flag hoax', 'assistant strategist') were not counted against our English when the other services and the fresh model agree.
7. **Byline / romanisations** checked against BBC's own English-language bylines and Bangladeshi English-language press (`raw/byline-check.json`).

Nobody who reads Bengali natively has checked these items. **Robin has not checked them** (if he reads Bengali, a 5-minute spot check of Q1–Q3 and P1–P2 against the screenshots would strengthen this; optional).

### Inventory and scores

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
### Romanisations and byline (R1–R5)

| id | Bengali (source) | paper | check | score |
|---|---|---|---|---|
| R1 | জান্নাতুল তানভী (BBC Bangla byline, JSON-LD author and visible byline of the cited article) | Tanvi, Jannatul | BBC's own English bylines: "Jannatul Tanvi, BBC News Bangla" (BBC Somali 13 Jun 2024, BBC Afrique 16 Jun 2024, fetched 04:08Z; BBC Yoruba 14 Jun 2024 by search snippet); "Jannatul Tanvee, BBC Bangla in Dhaka" (BBC News 24 Jul 2025, fetched). Both forms are BBC usage; "Tanvi" is the 2024 form, the cited article's year. | **AGREE** (no change; optional: none) |
| R2 | নারাজি (Prothom Alo 2026a) | *naraji* (no-confidence) | Daily Star standard: "naraji (no-confidence) petition", "no-confidence (naraji) petition" (≥10 Daily Star pages). MT/fresh: "objection". | **AGREE** |
| R3 | ব্রহ্মচারী (bdnews24, Prothom Alo) | *brahmachari* (celibate monk) | Standard romanisation; bdnews24 English and TBS use "Brahmachari". Gloss correct (celibate religious student/monk). | **AGREE** |
| R4 | ওকালতনামা (Bengali press) | *vakalatnama* (power of attorney) | Standard South Asian legal-English term for the same instrument; the paper uses the English-law form, not a romanisation of the Bengali. | **AGREE** |
| R5 | সনাতন জাগরণ মঞ্চ; সম্মিলিত সনাতনী জাগরণ জোট; পুণ্ডরীক ধাম | Sanatan Jagaran Mancha; Sammilito Sanatani Jagaran Jote; Pundarik Dham | bdnews24.com English ("Sammilito Sanatani Jagaran Jote", "Pundarik Dham"), TBS and The Hindu use the same forms. MT gives "Manch" (Hindi-style); "Mancha" matches Bangladeshi English usage. | **AGREE** |

### DISAGREE and MINOR items — options (record-first: RECORD v1.6 note, then paper)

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

### Proposed Methods sentence (replaces paper.md l.41 clause)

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

### Provenance and privacy

- Scripts: `translation-check/mt.py` (MT runner). Scratch copies of the pages: `[internal path]` (PRESS private; not public).
- Raw files contain only published Bengali news text. Private persons' names (complainant, co-accused) were replaced by [নাম] before sending to any service. Two named people remain in raw inputs: the Public Prosecutor/District Bar general secretary (P13, public office-holder) and a BHBCUC officer (P2, named in Samakal) — run `repo_scripts/redact_public.py` over `translation-check/` before it enters the public repo, consistent with the paper's naming-by-role rule.
- Third-party services received only published headline/news sentences.

### Per-item outputs

#### Q1 — in-text quote (S-156 Samakal 2024)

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

#### Q2 — in-text quote (S-183 Prothom Alo 2024a)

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

#### Q3 — in-text quote (S-189 Prothom Alo 2026a)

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

#### H1 — reference headline (S-185)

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

#### H2 — reference headline (S-198)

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

#### H3 — reference headline (S-249)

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

#### H4 — reference headline (S-191)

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

#### H5 — reference headline (CL-SRC-012)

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

#### H6 — reference headline (S-183)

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

#### H7 — reference headline (S-189)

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

#### H8 — reference headline (S-156)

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

#### H9 — reference headline (S-076)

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

#### P1 — paraphrase of Bengali source (S-156)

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

#### P2 — paraphrase of Bengali source (S-156)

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

#### P2b — context for P2 (S-156)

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

#### P3 — paraphrase of Bengali source (S-183)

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

#### P4 — paraphrase of Bengali source (S-183)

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

#### P5 — paraphrase of Bengali source (S-185 bdnews24 2024a (Jugantor 2024 identical sections))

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

#### P6 — paraphrase of Bengali source (S-191 bdnews24 2026b)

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

#### P7 — paraphrase of Bengali source (S-191 bdnews24 2026b)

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

#### P8 — paraphrase of Bengali source (S-249 bdnews24 2025b)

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

#### P9 — paraphrase of Bengali source (S-189 Prothom Alo 2026a)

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

#### P10 — paraphrase of Bengali source (S-189 Prothom Alo 2026a)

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

#### P11 — paraphrase of Bengali source (S-189 Prothom Alo 2026a)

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

#### P12 — paraphrase of Bengali source (S-198 bdnews24 2025a)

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

#### P13 — paraphrase of Bengali source (S-076 Tanvi 2024 (BBC Bangla))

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


## Part 3. Second Bengali check (22 Dec 2026): two independent fresh-context AI translations, back-translation, four web MT services

No human Bengali reader has checked these items; the author does not read Bengali. Raw outputs are under `raw2/` in `S3-translation-check-raw.zip`.


Prepared by PRESS on 22 Dec 2026, 12:40–13:10 UTC, against manuscript **v07d** (`manuscript/v07d/paper.src.md`; the checked sentences are identical in v07e). **Record-first: the manuscript was not edited.** This is a second, independent check of the items most exposed to translation error. It adds to the first check (`TRANSLATION-CHECK.md`, 22 Dec 04:05–04:20 UTC, v06). Raw files: `translation-check/raw2/`.

**Who checked.** Machine translation services and fresh-context AI model runs only. **No human reader of Bengali has checked these items. The author does not read Bengali and has not checked them.**

### Verdicts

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

### Proposed fixes (optional, conservative; not applied)

1. **P1b** (l.85). Replace "chosen by the paper rather than at random" with "**chosen by the paper, which does not say how**". Word delta **+1** (8 → 9). Reason: Samakal reports district sub-counts (10 of 87 in Panchagarh, 10 of 44 in Lalmonirhat, all 42 in Bogura, all 13 in Chattogram), which show the paper chose which allegations to check, but it never states a selection method, and no Samakal sentence says "not at random"; the back-translation C turned our phrase into an explicit source claim ('দৈবচয়নের ভিত্তিতে নয়', 'not on a random basis') that has no counterpart in the source. If kept, RECORD F-DC13 already marks it as an inference (check 1, P1b).
2. **Q3-attr** (l.126). Replace "describing the attack and that Das was made an accused" with "describing the attack, and **states** that Das was made an accused". Word delta **+1**. Reason: in Prothom Alo, 'আদালত সূত্র জানায়' ('court sources said') introduces the confessions sentence; the sentence 'ঘটনার উসকানিদাতা হিসেবে চিন্ময়কে এই মামলার আসামি করা হয়।' is a separate, unattributed passive sentence (agent not stated) after the description of the attack. Our "citing court sources, that … and that …" lets a reader take the court-sources attribution over both. The back-translation C kept that wider attribution ('আদালত সূত্রের বরাত দিয়ে … এবং দাসকে … আসামি করা হয়েছে'). The quote itself is exact.

Neither fix changes a finding. Net effect if both applied: +2 words.

### Method (so anyone can re-run it)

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

### Literal glosses (PRESS) and reasoning per item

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

### Back-translation comparison (C)

| # | our English (v07d) | C's Bengali | compared with source | result |
|---|---|---|---|---|
| 1 | Samakal investigated 296 of 981 listed allegations in 21 districts, chosen by the paper rather than at random, and found communal violence in 135, political disputes whose victims were Awami League office-holders in 123, and 38 unsubstantiated. | সমকাল ২১টি জেলায় তালিকাভুক্ত ৯৮১টি অভিযোগের মধ্যে ২৯৬টি অনুসন্ধান করে—যেগুলো দৈবচয়নের ভিত্তিতে নয়, পত্রিকাটি নিজেই বাছাই করেছিল—এবং দেখতে পায়, ১৩৫টিতে সাম্প্রদায়িক সহিংসতা ঘটেছে, ১২৩টি ছিল রাজনৈতিক বিরোধ, যার ভুক্তভোগীরা আওয়ামী লীগের পদধারী, আর ৩৮টির সত্যতা মেলেনি। | Numbers, 'সত্যতা মেলেনি', 'রাজনৈতিক বিরোধ', 'পদধারী' match the source. The clause 'দৈবচয়নের ভিত্তিতে নয়, পত্রিকাটি নিজেই বাছাই করেছিল' has no source counterpart. | AGREE except P1b (MINOR) |
| 2 | Samakal also asked why attacked Muslim Awami League activists were absent from the list; the council's officer replied 'let the government investigate'. | সমকাল আরও জানতে চায়, হামলার শিকার মুসলিম আওয়ামী লীগ কর্মীরা কেন তালিকায় নেই; এর জবাবে পরিষদের এক কর্মকর্তা বলেন, 'সরকার তদন্ত করুক'। | Source: 'আওয়ামী লীগের আক্রান্ত মুসলমান নেতাকর্মীর নাম তালিকায় নেই কেন? … এসব প্রশ্নে [নাম] বলেন, ‘সরকার তদন্ত করুক।…’' — same question and reply; source has 'নেতাকর্মী' (leaders and activists) and a second question. | AGREE |
| 3 | let the government investigate | সরকার তদন্ত করুক | identical to source | AGREE |
| 4 | If anyone tries to live in peace by uprooting us, this land will become Afghanistan, will become Syria | আমাদের উচ্ছেদ করে কেউ যদি শান্তিতে থাকতে চায়, তাহলে এই দেশ আফগানিস্তান হবে, সিরিয়া হবে। | same meaning; synonyms উচ্ছেদ/উৎখাত, দেশ/ভূমি, চায়/চেষ্টা করেন | AGREE |
| 5 | Prothom Alo reports, citing court sources, that three co-accused made confessional statements describing the attack and that Das was made an accused 'as the instigator of the incident'. | আদালত সূত্রের বরাত দিয়ে প্রথম আলো জানিয়েছে, তিনজন সহ-আসামি হামলার বর্ণনা দিয়ে স্বীকারোক্তিমূলক জবানবন্দি দিয়েছেন এবং দাসকে 'ঘটনার উসকানিদাতা হিসেবে' আসামি করা হয়েছে। | content matches; attribution 'আদালত সূত্রের বরাত দিয়ে' spans both clauses, whereas the source attaches 'আদালত সূত্র জানায়' only to the confessions | AGREE, attribution MINOR |
| 6 | as the instigator of the incident | ঘটনার উসকানিদাতা হিসেবে | identical to source | AGREE |

### All outputs (forward translations)

##### P1 (input #1, S-156; sha256 of sent string `01e65a696891c830…`)

- **Bengali sent:** সমকাল ২১ জেলার ৯৮১ অভিযোগের ২৯৬টির তথ্যানুসন্ধান কর ১৩৫টিতে সাম্প্রদায়িক সহিংসতার সত্যতা পেয়েছে। মন্দির দখল, হামলাসহ ৩৮ অভিযোগের সত্যতা মেলেনি। বাকি ১২৩ ঘটনা রাজনৈতিক বিরোধে হয়েছে। আক্রান্তরা আওয়ামী লীগের পদধারী নেতা।

| tool | UTC | output |
|---|---|---|
| Google (clients5) | 2026-12-22T12:53:01Z | Samakal's investigation of 296 out of 981 complaints in 21 districts found evidence of communal violence in 135 cases. The truth of 38 allegations including temple encroachment and attack was not found. The remaining 123 incidents were due to political disputes. The victims are incumbent leaders of Awami League. |
| MyMemory | 2026-12-22T12:53:02Z | Samakal investigated 296 out of 981 complaints from 21 districts and found evidence of communal violence in 135 cases. 38 allegations, including temple takeovers and attacks, could not be verified. The remaining 123 incidents were due to political rivalry. The victims were leaders holding positions in the Awami League. |
| DuckDuckGo (Mozhi) | 2026-12-22T12:53:05Z | Of the 981 complaints in 21 districts, 296 were found to be of communal violence. The truth of 38 allegations, including temple grabbing and attacks, was not found. The remaining 123 incidents were related to political disputes. The victims are Awami League office-bearers. |
| Yandex (Mozhi) | 2026-12-22T12:53:07Z | Out of 981 allegations of communal violence in 21 districts, 296 were investigated and 135 were found to be true. 38 charges, including Temple seizure, assault, have not been substantiated. The remaining 123 cases were in political disputes. The victims are Awami League leaders. |
| Fresh model A (run 4e108f77) | 2026-12-22T12:42:34Z | Samakal investigated 296 of 981 allegations from 21 districts and found communal violence to be substantiated in 135. Allegations in 38 cases, including temple occupation/seizure and attacks, were not substantiated. The remaining 123 incidents occurred due to political disputes. The victims are office-holding leaders of the Awami League. |
| Fresh model B (run 38f79b8d) | 2026-12-22T12:42:45Z | Samakal fact-checked 296 of 981 allegations from 21 districts and found communal violence substantiated in 135. In 38 allegations, including temple seizure and attacks, the allegations could not be substantiated. The remaining 123 incidents arose from political disputes. The victims are office-holding leaders of the Awami League. |

##### P1-sel-a (input #2, S-156; sha256 of sent string `33da5aa33eea57d7…`)

- **Bengali sent:** ঐক্য পরিষদের পরিসংখ্যান অনুযায়ী, পঞ্চগড়ে ৮৭টি সাম্প্রদায়িক সহিংসতার ঘটনা ঘটেছে। সমকাল ১০টি ঘটনার অনুসন্ধান করেছে।

| tool | UTC | output |
|---|---|---|
| Google (clients5) | 2026-12-22T12:53:09Z | According to Oikya Parishad statistics, there have been 87 incidents of communal violence in Panchagarh. Samakal investigated 10 incidents. |
| MyMemory | 2026-12-22T12:53:10Z | According to the statistics of the Unity Council, 87 incidents of communal violence occurred in Panchagarh. Samakal investigated 10 of these incidents. |
| DuckDuckGo (Mozhi) | 2026-12-22T12:53:12Z | According to the statistics of the Oikya Parishad, there were 87 incidents of communal violence in Panchagarh. Samakal investigated 10 incidents. |
| Yandex (Mozhi) | 2026-12-22T12:53:14Z | According to Ekta Parishad statistics, there were 87 incidents of communal violence in Panchagarh. Samakal investigated 10 cases. |
| Fresh model A (run 4e108f77) | 2026-12-22T12:42:34Z | According to the Oikya Parishad's statistics, 87 incidents of communal violence took place in Panchagarh. Samakal investigated 10 incidents. |
| Fresh model B (run 38f79b8d) | 2026-12-22T12:42:45Z | According to the Oikya Parishad's statistics, 87 incidents of communal violence took place in Panchagarh. Samakal investigated 10 of the incidents. |

##### P1-sel-b (input #3, S-156; sha256 of sent string `d0d6892248e10b27…`)

- **Bengali sent:** ঐক্য পরিষদের তালিকা অনুযায়ী লালমনিরহাটে ৪৪টি হামলা হয়েছে। সমকাল ১০টি ঘটনা অনুসন্ধান করেছে।

| tool | UTC | output |
|---|---|---|
| Google (clients5) | 2026-12-22T12:53:17Z | According to the list of Oikya Parishad, there have been 44 attacks in Lalmonirhat. Samakal investigated 10 incidents. |
| MyMemory | 2026-12-22T12:53:19Z | According to the list of the Unity Council, 44 attacks took place in Lalmonirhat. Samakal investigated 10 of these incidents. |
| DuckDuckGo (Mozhi) | 2026-12-22T12:53:21Z | According to the list of the Oikya Parishad, there were 44 attacks in Lalmonirhat. The Samakal investigated 10 incidents. |
| Yandex (Mozhi) | 2026-12-22T12:53:23Z | According to the Ekta Parishad list, there were 44 attacks in Lalmonirhat. Samakal explored 10 phenomena. |
| Fresh model A (run 4e108f77) | 2026-12-22T12:42:34Z | According to the Oikya Parishad's list, 44 attacks took place in Lalmonirhat. Samakal investigated 10 incidents. |
| Fresh model B (run 38f79b8d) | 2026-12-22T12:42:45Z | According to the Oikya Parishad's list, 44 attacks took place in Lalmonirhat. Samakal investigated 10 incidents. |

##### P1-sel-c (input #4, S-156; sha256 of sent string `d9a1d78bc8b3e0cc…`)

- **Bengali sent:** বগুড়ায় ৪২টি ঘটনা রয়েছে তালিকায়। সমকাল সব অনুসন্ধান করে ২৯ ঘটনার সত্যতা পেয়েছে।

| tool | UTC | output |
|---|---|---|
| Google (clients5) | 2026-12-22T12:53:25Z | Bogra has 42 incidents in the list. Samakal found 29 facts after investigating all. |
| MyMemory | 2026-12-22T12:53:26Z | The list includes 42 incidents in Bogura. After thorough investigation, Samakal confirmed the authenticity of 29 incidents. |
| DuckDuckGo (Mozhi) | 2026-12-22T12:53:29Z | There are 42 incidents in Bogra in the list. The Samakal has found the truth of 29 incidents after investigating everything. |
| Yandex (Mozhi) | 2026-12-22T12:53:30Z | There are 42 cases in the list. A total of 29 cases have been confirmed. |
| Fresh model A (run 4e108f77) | 2026-12-22T12:42:34Z | There are 42 incidents on the list in Bogura. Samakal investigated all of them and found 29 incidents to be substantiated. |
| Fresh model B (run 38f79b8d) | 2026-12-22T12:42:45Z | There are 42 incidents from Bogura on the list. Samakal investigated all of them and found 29 incidents to be substantiated. |

##### P1-sel-d (input #5, S-156; sha256 of sent string `541faf608a6b2801…`)

- **Bengali sent:** চট্টগ্রামের ১৩ ঘটনার সবক’টির অনুসন্ধান করে দুটির সত্যতা পেয়েছে সমকাল।

| tool | UTC | output |
|---|---|---|
| Google (clients5) | 2026-12-22T12:53:32Z | Samakal found two of the 13 incidents in Chittagong to be true. |
| MyMemory | 2026-12-22T12:53:34Z | Samakal investigated all 13 incidents in Chittagong and found two of them to be true. |
| DuckDuckGo (Mozhi) | 2026-12-22T12:53:36Z | Samakal has investigated all the 13 incidents in Chittagong and found the truth of two of them. |
| Yandex (Mozhi) | 2026-12-22T12:53:38Z | All 13 cases of Chittagong ' টির ' have been investigated and two have been found to be true. |
| Fresh model A (run 4e108f77) | 2026-12-22T12:42:34Z | Samakal investigated all 13 incidents in Chattogram and found two of them to be substantiated. |
| Fresh model B (run 38f79b8d) | 2026-12-22T12:42:45Z | Samakal investigated all 13 incidents in Chattogram and found two of them substantiated. |

##### P2-ctx (input #6, S-156; sha256 of sent string `5df95e296924bf91…`)

- **Bengali sent:** সাম্প্রদায়িক সহিংসতার ব্যাখ্যা কী, তা ঐক্য পরিষদের তথ্য সংগ্রহ ও মনিটরিং সেলের সদস্য সচিব [নাম]-এর কাছে জানতে চেয়েছিল সমকাল।

| tool | UTC | output |
|---|---|---|
| Google (clients5) | 2026-12-22T12:53:40Z | Samakal sought to know the explanation of the communal violence from the Member Secretary [Name] of the Information Collection and Monitoring Cell of Oikya Parishad. |
| MyMemory | 2026-12-22T12:53:41Z | Samakal sought to know from [Name], Member Secretary of the Information Collection and Monitoring Cell of the Unity Council, what the explanation for the communal violence was. |
| DuckDuckGo (Mozhi) | 2026-12-22T12:53:44Z | The Samakal wanted to know from the member secretary of the Oikya Parishad's data collection and monitoring cell [name] about the explanation of the communal violence. |
| Yandex (Mozhi) | 2026-12-22T12:53:46Z | Samakal asked the Member Secretary of Ekta Parishad's information collection and monitoring cell [name] to explain the communal violence. |
| Fresh model A (run 4e108f77) | 2026-12-22T12:42:34Z | Samakal asked [name], member-secretary of the Oikya Parishad's data-collection and monitoring cell, what the definition/explanation of communal violence is. |
| Fresh model B (run 38f79b8d) | 2026-12-22T12:42:45Z | Samakal asked [name], member secretary of the Oikya Parishad's data-collection and monitoring cell, what the definition of communal violence is. |

##### P2 (input #7, S-156; sha256 of sent string `20a4025fc8d23f0d…`)

- **Bengali sent:** আওয়ামী লীগের আক্রান্ত মুসলমান নেতাকর্মীর নাম তালিকায় নেই কেন? হিন্দু নেতাকর্মী আক্রান্ত হওয়াই কী সংখ্যালঘু নির্যাতন– এসব প্রশ্নে [নাম] বলেন, ‘সরকার তদন্ত করুক। একটি সাম্প্রদায়িক সহিংসতাও তো গ্রহণযোগ্য নয়।’

| tool | UTC | output |
|---|---|---|
| Google (clients5) | 2026-12-22T12:53:48Z | Why is the name of Awami League Muslim leaders and activists not in the list? [Name] said, 'Let the government investigate,' to these questions, is the attack on Hindu activists an act of minority persecution? Even a communal violence is not acceptable. |
| MyMemory | 2026-12-22T12:53:53Z | Why are the names of the Muslim leaders and activists of the Awami League who were attacked not included in the list? When asked whether the attacks on Hindu leaders constitute persecution of minorities, [name] said, "Let the government investigate." Even a single instance of communal violence is unacceptable." |
| DuckDuckGo (Mozhi) | 2026-12-22T12:53:55Z | Why is the name of the Muslim leader and activist of the Awami League not on the list? Asked if the attack on Hindu leaders and activists is a minority persecution, [name] said, "Let the government investigate. Even a single communal violence is not acceptable. ' |
| Yandex (Mozhi) | 2026-12-22T12:53:57Z | Why is the name of the Muslim leader of the Awami League not on the list? The Hindu leader asked the government to investigate the matter. Communal violence is unacceptable.’ |
| Fresh model A (run 4e108f77) | 2026-12-22T12:42:34Z | Why are the names of attacked Muslim leaders and activists of the Awami League not on the list? Is it only an attack on Hindu leaders and activists that counts as minority persecution? In response to these questions, [name] said, 'Let the government investigate. Not even a single act of communal violence is acceptable.' |
| Fresh model B (run 38f79b8d) | 2026-12-22T12:42:45Z | Why are the names of Awami League Muslim leaders and activists who were attacked not on the list? Is the mere fact that Hindu leaders and activists were attacked [itself] minority persecution? In response to these questions, [name] said, 'Let the government investigate. Not even a single [incident of] communal violence is acceptable.' |

##### Q1 (input #8, S-156; sha256 of sent string `7487ba3c9cc9ef6e…`)

- **Bengali sent:** সরকার তদন্ত করুক

| tool | UTC | output |
|---|---|---|
| Google (clients5) | 2026-12-22T12:53:59Z | Let the government investigate |
| MyMemory | 2026-12-22T12:54:01Z | The government should investigate |
| DuckDuckGo (Mozhi) | 2026-12-22T12:54:03Z | Let the government investigate |
| Yandex (Mozhi) | 2026-12-22T12:54:04Z | The government should investigate |
| Fresh model A (run 4e108f77) | 2026-12-22T12:42:34Z | Let the government investigate. |
| Fresh model B (run 38f79b8d) | 2026-12-22T12:42:45Z | Let the government investigate. |

##### Q2 (input #9, S-183; sha256 of sent string `4cca26a01d8e78cc…`)

- **Bengali sent:** কেউ যদি আমাদের উৎখাত করে শান্তিতে থাকার চেষ্টা করেন, তাহলে এ ভূমি আফগানিস্তান হবে, সিরিয়া হবে।

| tool | UTC | output |
|---|---|---|
| Google (clients5) | 2026-12-22T12:54:06Z | If someone tries to overthrow us and live in peace, then this land will become Afghanistan, Syria. |
| MyMemory | 2026-12-22T12:54:08Z | If anyone tries to overthrow us and live in peace, this land will become Afghanistan, it will become Syria. |
| DuckDuckGo (Mozhi) | 2026-12-22T12:54:10Z | If anyone tries to overthrow us and live in peace, this land will be Afghanistan, it will be Syria. |
| Yandex (Mozhi) | 2026-12-22T12:54:12Z | If anyone tries to overthrow us and live in peace, this land will be Afghanistan, Syria. |
| Fresh model A (run 4e108f77) | 2026-12-22T12:42:34Z | If anyone tries to live in peace by uprooting/driving us out, then this land will become Afghanistan, will become Syria. |
| Fresh model B (run 38f79b8d) | 2026-12-22T12:42:45Z | If anyone tries to live in peace after driving us out, then this land will become Afghanistan, it will become Syria. |

##### Q3 (input #10, S-189; sha256 of sent string `95e9ca0c7ae61dad…`)

- **Bengali sent:** ঘটনার উসকানিদাতা হিসেবে

| tool | UTC | output |
|---|---|---|
| Google (clients5) | 2026-12-22T12:54:14Z | As the instigator of the incident |
| MyMemory | 2026-12-22T12:54:15Z | As the instigator of the incident |
| DuckDuckGo (Mozhi) | 2026-12-22T12:54:18Z | As the instigator of the incident |
| Yandex (Mozhi) | 2026-12-22T12:54:19Z | As the instigator of the incident |
| Fresh model A (run 4e108f77) | 2026-12-22T12:42:34Z | As the instigator of the incident |
| Fresh model B (run 38f79b8d) | 2026-12-22T12:42:45Z | as the instigator of the incident |

##### Q3-sent (input #11, S-189; sha256 of sent string `aa5a28a809b398f2…`)

- **Bengali sent:** ঘটনার উসকানিদাতা হিসেবে চিন্ময়কে এই মামলার আসামি করা হয়।

| tool | UTC | output |
|---|---|---|
| Google (clients5) | 2026-12-22T12:54:21Z | Chinmoy was accused in this case as the instigator of the incident. |
| MyMemory | 2026-12-22T12:54:24Z | Chinmoy was named as an accused in this case as the instigator of the incident. |
| DuckDuckGo (Mozhi) | 2026-12-22T12:54:26Z | Chinmoy was made an accused in the case as an instigator of the incident. |
| Yandex (Mozhi) | 2026-12-22T12:54:28Z | Chinmay was accused in the case as the instigator of the incident. |
| Fresh model A (run 4e108f77) | 2026-12-22T12:42:34Z | Chinmoy was made an accused in this case as the instigator of the incident. |
| Fresh model B (run 38f79b8d) | 2026-12-22T12:42:45Z | Chinmoy was made an accused in this case as the instigator of the incident. |

##### Q3-ctx (input #12, S-189; sha256 of sent string `3c06ce42552a0491…`)

- **Bengali sent:** আদালত সূত্র জানায়, সাইফুল হত্যার আসামিদের মধ্যে [নাম ১], [নাম ২] ও [নাম ৩] আদালতে স্বীকারোক্তিমূলক জবানবন্দি দিয়েছেন।

| tool | UTC | output |
|---|---|---|
| Google (clients5) | 2026-12-22T12:54:30Z | According to court sources, [name 1], [name 2] and [name 3] among the accused in Saiful's murder have given a confessional statement in the court. |
| MyMemory | 2026-12-22T12:54:31Z | According to court sources, [Name 1], [Name 2] and [Name 3], among the accused in the murder of Saifullah, have given confessional statements in court. |
| DuckDuckGo (Mozhi) | 2026-12-22T12:54:34Z | According to court sources, Saiful gave confessional statements to the court among the murder accused. |
| Yandex (Mozhi) | 2026-12-22T12:54:35Z | According to the court sources, Saiful [name 1], [Name 2] and [name 3] of the accused in the murder have given confessional testimony in the court. |
| Fresh model A (run 4e108f77) | 2026-12-22T12:42:34Z | Court sources said that among the accused in the Saiful murder case, [name 1], [name 2] and [name 3] have given confessional statements in court. |
| Fresh model B (run 38f79b8d) | 2026-12-22T12:42:45Z | Court sources said that among the accused in the Saiful murder, [name 1], [name 2] and [name 3] have given confessional statements in court. |

### Text for Supplementary File S3 (append)

> **S3.x Second Bengali translation check (22 December 2026).** The two Samakal passages paraphrased in Section 4 and the three Bengali quotations (Samakal, Prothom Alo 2024a and 2026a) were checked a second time against the archived source copies, whose SHA-256 checksums were re-computed on 22 December 2026 and match the evidence log. For each item we give a word-by-word gloss; two independent translations by fresh-context AI model runs (Claude Opus 5.5) that saw only the Bengali; a back-translation of our English into Bengali by a third fresh run; and four machine translation services (Google Translate, MyMemory, DuckDuckGo and Yandex), with exact inputs, endpoints and UTC times. Names of people were replaced by [নাম] before any text was sent out. All three quotations and the Samakal figures, including '38 unsubstantiated' ('সত্যতা মেলেনি'), agree with our English. Two minor points were noted: our phrase that Samakal chose its cases 'rather than at random' is an inference from its district sub-counts, not Samakal's words; and Prothom Alo attributes the confessional statements, but not the sentence on Das's role as alleged instigator, to court sources. No item disagreed. No human reader of Bengali has checked these items, and the author does not read Bengali. Full record: TRANSLATION-CHECK-2.md and translation-check/raw2/ in the repository.

(If fixes 1–2 are applied, replace "Two minor points were noted: … court sources." with "Two minor wording points were corrected before posting.")

### Files

`translation-check/raw2/`: `fresh-input-bn-only.txt` (12 strings sent to A and B), `fresh-A-output.json`, `fresh-B-output.json`, `backtrans-input-en-only.txt`, `backtrans-C-output.json`, `fresh-runs-meta.json` (model id, run ids, times, prompt disclosure), `mt-all-services.json` (48 MT calls: request URL, UTC, HTTP status, raw response, parsed output), `items-and-source-hashes.json` (source URLs, archive URLs, SHA-256 now vs record, each string as sent and its hash), `build_items.py` (names replaced; unredacted copy in `record-support/translation-check-2-build_items.PRIVATE.py`), `mt2.py`. The unredacted source copies are not included (third-party pages); re-fetch them from the listed URLs and check the hashes. Before the public repo: run `repo_scripts/redact_public.py` over `raw2/` (the files hold only already-redacted strings, but keep the rule).


## Part 4. Open-source machine-translation ensemble (22 Dec 2026)

Five local open-source models (one gated model could not be used; see below) translated all 33 Bengali items; verdicts against the paper's English: AGREE 30, MINOR 3. No human Bengali reader has checked these items. Files are under `oss-mt/` in `S3-translation-check-raw.zip`.


Run by Kenny (AI agent, for Robin Dey / OpenKalki) on **22 Dec 2026, 13:15:49–13:21:16 UTC**.
This is the **local open-source** part of the translation check. PRESS covers web MT, LLM and gloss.

### What was run
- **Input:** `ITEMS.tsv` (PRESS, 33 items), sha256 `834d5bd1bdf3daa790519b8bc6c03e2c53d35a838053880e4149a6b842a04049`. The Bengali was read from the file exactly as stored. Nothing was retyped.
- **Script:** `run_oss_mt.py`, sha256 `1c4dec3e56a25f46259686a81627eab4e6ac82108e831300f697c045f22a4b6d`. The exact command is in `run.sh` and the full console output is in `run.log`.
- **Models:** pinned by Hugging Face commit in `revisions.json`. Weight and tokenizer sha256 hashes are in `MODELS.tsv`.

| key | model | status |
|---|---|---|
| opus | Helsinki-NLP/opus-mt-bn-en @098d4270 | OK |
| nllb | facebook/nllb-200-distilled-600M @f8d333a0 (src `ben_Beng` → `eng_Latn`) | OK |
| indictrans2 | ai4bharat/indictrans2-indic-en-dist-200M @d66a2122 | **FAILED: gated repo on HF (401).** It needs an HF account that has accepted AI4Bharat's terms, and none was available. |
| indictrans2rot | prajdabre/rotary-indictrans2-indic-en-dist-200M @00213ee8 (MIT) | OK. This is the ungated stand-in: the IndicTrans2 indic-en 200M model with rotary position embeddings, published by IndicTrans2 co-author Raj Dabre, run with IndicTransToolkit 1.1.1 preprocessing. **It is not the gated ai4bharat checkpoint.** |
| m2m100 | facebook/m2m100_418M @55c2e61b (src `bn`) | OK |
| argos | Argos Translate package translate-bn_en 1.9 (CTranslate2) | OK |

- **Decoding (HF models):** greedy (`do_sample=False, num_beams=1, max_new_tokens=256`), `torch.manual_seed(0)`, 6 threads, fp32 on CPU. Argos uses its packaged default decoding, with `ARGOS_CHUNK_TYPE=MINISBD` because its default Stanza splitter crashes for `bn`.
- **Segmentation:** each item is NFC-normalised and split at `।`, `?` and `!`. Each segment is translated on its own and the results are joined with a space. Per-segment pairs are in `outputs.jsonl`.
- **Determinism:** a trial run and the final run produced **identical** outputs (132/132 item×model pairs compared).
- **Known deviation:** `opus-mt-bn-en` ships only a pre-PyTorch-1.6 pickle, so it is loaded with `torch.load(weights_only=False)` from the official repo. Its sha256 is recorded in `MODELS.tsv`.

### Machine
A separate CPU machine: Intel Xeon E5-2699 v4 @ 2.20 GHz, 8 vCPU, 11 GiB RAM, no GPU, Ubuntu 24.04.5 LTS, kernel 6.8.0-155, Python 3.12.3. Exact package versions are in `requirements.lock.txt` (key ones: torch 2.16.0+cpu, transformers 4.51.3, IndicTransToolkit 1.1.1, argostranslate 1.11.0, ctranslate2 4.9.4). transformers 5.x is not used because IndicTransToolkit 1.1.1 fails to import with it.

### Reproduce
```bash
python3 -m venv venv && source venv/bin/activate
pip install torch==2.16.0 --index-url https://download.pytorch.org/whl/cpu
pip install -r requirements.lock.txt   # (drop the torch line if it conflicts with the CPU wheel)
./run.sh                               # = python run_oss_mt.py ITEMS.tsv --revisions revisions.json ...
```
`outputs.jsonl` is appended to and `MODELS.tsv` is rewritten, so start from an empty directory. Under these conditions a rerun should give byte-identical outputs.

### Files
- `outputs.jsonl`: one record per item × model, with output, segments, revision, decoding and UTC time.
- `MODELS.tsv`: model, revision, weight sha256, decoding, status and timings.
- `SUMMARY.tsv`: our English next to each model's output, plus Kenny's verdict (AGREE / MINOR / DISAGREE) with a one-line reason.

### How to read the verdicts
The verdicts are about **meaning**. The small models (opus-mt, m2m100, Argos) often garble names and drop clauses on news Bengali. NLLB and IndicTrans2 are the reliable systems here. A verdict is DISAGREE only when a reliable output conflicts in meaning with our English **and** the Bengali supports that output. A garbled small-model output alone does not count. Kenny also read every Bengali sentence directly. This is a machine check, not a certified translation.

