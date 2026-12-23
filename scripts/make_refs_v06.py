#!/usr/bin/env python3
"""Build manuscript/vNN/paper.md from paper.src.md (bd-minority, v06 onward; Chicago author-date).

v06 changes (G8b/G9, 18 Dec 2026): personal news bylines (BYLINE below, read from the hashed copies:
JSON-LD author / meta author / visible byline) replace outlet-as-author keys; desk, staff and wire credits
(e.g. "Staff Correspondent", "TBS Report", "PTI") keep the outlet as author. bdnews24.com key matches
its reference entry. USCIRF 2025b -> USCIRF 2025 (no 2025a cited).

Usage: python3 -I scripts/make_refs_v06.py manuscript/v06/paper.src.md manuscript/v02/paper.md

- News and web sources are cited in the source file as {S-nnn} (evidence-log ids). Each is turned into an
  outlet-as-author key, e.g. 'Daily Star 2024a' (Chicago author-date; letters a, b, c ... by publication date within
  outlet and year), so no evidence-log id appears in the running text.
- Scholarly works and institutional documents are written in the source as author-date keys and listed in REFS.
- The References section lists only keys that occur in the body. Bengali headlines are given in Bengali script
  followed by an English translation in square brackets (AI translation, checked by the author before release).
- Publication dates and headlines were taken from the hashed copies listed in data/evidence-log.tsv
  (JSON-LD datePublished / article:published_time / og:title), 18 Dec 2026.
- Also writes manuscript/vNN/citation-map.tsv (key -> S-id -> URL -> archived copy) for Supplementary File S3.
Licence: MIT.
"""
import csv, re, sys
from pathlib import Path

MONTHS = "January February March April May June July August September October November December".split()

# S-id -> (outlet key, outlet as printed, 'YYYY-MM-DD', headline, English translation or None)
NEWS = {
    "S-002": ("Prothom Alo", "*Prothom Alo*", "2025-07-10", "Bangladesh Sees 2,500 Incidents of Communal Violence in 330 Days", None),
    "S-003": ("Dacca", "*Dacca*", "2026-09-25", "The Misleading Numbers Behind Bangladesh’s Minority Violence", None),
    "S-007": ("Daily Star", "*Daily Star*", "2025-03-26", "Oikya Parishad Report Misleading", None),
    "S-008": ("BBC News", "*BBC News*", "2026-02-16", "Dipu Das: The Lynching of a Hindu Man in Bangladesh That Shocked the World", None),
    "S-018": ("Amnesty International", "Amnesty International", "2013-03-06", "Bangladesh: Wave of Violent Attacks against Hindu Minority", None),
    "S-019": ("Amnesty International", "Amnesty International", "2021-10-18", "Bangladesh: Protection of Hindus and Others Must Be Ensured amid Ongoing Violence", None),
    "S-025": ("Business Standard", "*Business Standard* (Dhaka)", "2025-01-11", "76.74% of Minority Attacks Political in Nature, 1.24% Communal: Police Report", None),
    "S-026": ("Indian Express", "*Indian Express*", "2025-01-12", "Most of Attacks on Minorities ‘Political’: Bangladesh Police", None),
    "S-027": ("Daily Star", "*Daily Star*", "2025-07-16", "‘No Proof of Communal Violence’: Police Reject Minority Groups’ Claims", None),
    "S-028": ("Business Standard", "*Business Standard* (Dhaka)", "2026-01-19", "Most of 645 Incidents Involving Minorities in 2025 Criminal in Nature, Not Communal: CA Press Wing", None),
    "S-029": ("Netra News", "*Netra News*", "2024-10-31", "Claims of Communal Atrocities in 9 Hindu Deaths Falter under Scrutiny", None),
    "S-030": ("Dissent", "*Dissent*", "2026-08-20", "No Defined Criteria for ‘Communal Violence’ as Unity Council List Includes Unrelated Incidents", None),
    "S-031": ("BBC News", "*BBC News*", "2024-08-17", "Far-Right Spreads False Claims about Muslim Attacks in Bangladesh", None),
    "S-033": ("Dismislab", "*Dismislab*", "2026-11-30", "How Political Attacks in Narail Portrayed as Widespread Communal Violence", None),
    "S-039": ("Prothom Alo", "*Prothom Alo*", "2025-12-21", "Dipu Das Forced to Resign and Handed over to Enraged Mob: RAB", None),
    "S-045": ("Prothom Alo", "*Prothom Alo*", "2022-07-27", "Bangladesh Sees Fall in Hindu Population", None),
    "S-067": ("Prothom Alo", "*Prothom Alo*", "2024-11-28", "ISKCON: Chinmoy Expelled, His Activities Don’t Reflect Organisation’s Stance", None),
    "S-069": ("Prothom Alo", "*Prothom Alo*", "2024-11-25", "Sammilita Sanatan Jagaran Jote Spokesperson Chinmay Krishna Das Arrested", None),
    "S-070": ("Diplomat", "*Diplomat*", "2024-12-10", "The Rise of the BJP’s Hindutva Ideology in Bangladesh", None),
    "S-071": ("Daily Star", "*Daily Star*", "2024-10-26", "Hindus Announce March to Dhaka with 8 Demands", None),
    "S-073": ("Daily Star", "*Daily Star*", "2025-02-05", "Sedition Case: HC Rejects Chinmoy’s Bail Petition", None),
    "S-074": ("Daily Star", "*Daily Star*", "2025-05-01", "Chinmoy Das Granted Bail", None),
    "S-075": ("Daily Star", "*Daily Star*", "2024-11-27", "Arrest of Chinmoy: Lawyer Killed amid Clashes in Chattogram", None),
    "S-076": ("BBC Bangla", "*BBC News Bangla*", "2024-11-27", "চট্টগ্রামে নিহত আইনজীবী সাইফুল ইসলাম আলিফের পরিচয় ও ঘটনা সম্পর্কে যা জানা যাচ্ছে", "What is known about the identity of lawyer Saiful Islam Alif, killed in Chattogram, and the incident"),
    "S-087": ("Prothom Alo", "*Prothom Alo*", "2024-11-26", "Lawyer Killed as Chinmoy Followers Clash with Cops in Chattogram", None),
    "S-088": ("bdnews24.com", "*bdnews24.com*", "2026-11-27", "Four Witnesses in Two Years: How Long Will the Alif Murder Trial Take?", None),
    "S-089": ("Daily Star", "*Daily Star*", "2025-05-05", "Chinmoy Shown Arrested in Saiful Murder Case", None),
    "S-090": ("Daily Star", "*Daily Star*", "2024-11-28", "The Harmony among People Here Will Never Be Broken", None),
    "S-091": ("bdnews24.com", "*bdnews24.com*", "2024-12-11", "Ctg Court Denies Dhaka Lawyer’s Bid to Represent Chinmoy. Both Sides Weigh In", None),
    "S-092": ("Daily Star", "*Daily Star*", "2025-01-03", "Ctg Court Denies Bail to Chinmoy", None),
    "S-093": ("Business Standard", "*Business Standard* (Dhaka)", "2024-12-03", "Injured Ramen Roy Isn’t Chinmoy’s Lawyer, Jagaran Jote Debunks Iskcon Kolkata Claim", None),
    "S-094": ("Daily Star", "*Daily Star*", "2025-05-07", "SC Stays HC Bail Order for Chinmoy", None),
    "S-095": ("ANI", "*ANI*", "2026-11-16", "Bangladesh: Chinmoy Krishna Das Shifted to Dhaka Central Jail amid Tight Security", None),
    "S-096": ("Daily Star", "*Daily Star*", "2026-01-19", "Chinmoy, 38 Others Indicted in Ctg Lawyer Killing Case", None),
    "S-097": ("Business Standard", "*Business Standard* (Dhaka)", "2026-01-19", "Lawyer Alif Murder: Charges Framed against 39, Including Chinmoy Das", None),
    "S-098": ("Business Standard", "*Business Standard* (Dhaka)", "2026-05-10", "HC Denies Bail to Chinmoy Krishna Das in Lawyer Alif Murder Case", None),
    "S-100": ("Daily Star", "*Daily Star*", "2026-09-10", "Chinmoy Krishna Das Gets 5-Hour Parole to Attend Mother’s Cremation", None),
    "S-101": ("Daily Star", "*Daily Star*", "2026-11-16", "Chinmoy Krishna Das Moved to Dhaka Central Jail under Heavy Security", None),
    "S-102": ("Statesman", "*Statesman*", "2026-11-17", "Chinmoy Krishna Das Shifted to Dhaka Jail, Lawyer Raises Health Concerns", None),
    "S-106": ("Daily Star", "*Daily Star*", "2024-11-26", "India’s Statement ‘Contrary to Spirit of Friendship’", None),
    "S-107": ("Al Jazeera", "*Al Jazeera*", "2024-08-08", "Muhammad Yunus Takes Oath as Head of Bangladesh’s Interim Government", None),
    "S-284": ("Prothom Alo", "*Prothom Alo*", "2025-10-01", "Violence against Hindus Not Increased, Crime under Control: Chief Adviser", None),
    "S-109": ("Prothom Alo", "*Prothom Alo*", "2025-05-12", "Ban on Awami League’s Activities, Gazette Notification Issued", None),
    "S-111": ("Prothom Alo", "*Prothom Alo*", "2026-02-26", "Election Commission Revises Referendum Results Again", None),
    "S-116": ("Prothom Alo", "*Prothom Alo*", "2025-01-15", "Secularism, 2 Other Principles to Be Dropped, 4 New Ones to Be Added in Constitution", None),
    "S-154": ("South Asia Times", "*South Asia Times* (Melbourne)", "2026-11-17", "146 Minorities Killed in Bangladesh in 2 Years: DRPW", None),
    "S-156": ("Samakal", "*Samakal*", "2024-12-12", "সাম্প্রদায়িক সহিংসতার সত্যতা ১৩৫টিতে", "Communal violence found true in 135 cases"),
    "S-183": ("Prothom Alo", "*Prothom Alo*", "2024-10-25", "চট্টগ্রামে ৮ দফা দাবিতে হিন্দু সম্প্রদায়ের গণসমাবেশ, ঢাকা অভিমুখে লংমার্চের ঘোষণা", "Hindu community rally in Chattogram on eight-point demand; long march to Dhaka announced"),
    "S-185": ("bdnews24.com", "*bdnews24.com*", "2024-10-31", "পতাকাকাণ্ড: সনাতন জাগরণ মঞ্চের মুখপাত্রসহ ১৯ জনের বিরুদ্ধে রাষ্ট্রদোহ মামলা", "Flag incident: sedition case against 19 including the Sanatan Jagaran Mancha spokesperson"),
    "S-187": ("Jugantor", "*Jugantor*", "2024-10-31", "চট্টগ্রামে গেরুয়া পতাকাকাণ্ড: ১৯ জনের বিরুদ্ধে রাষ্ট্রদ্রোহ মামলা", "Saffron flag incident in Chattogram: sedition case against 19"),
    "S-189": ("Prothom Alo", "*Prothom Alo*", "2026-01-19", "চিন্ময়সহ ৩৯ জনের বিচার শুরুর আদেশ", "Trial of 39 including Chinmoy ordered to begin"),
    "S-176": ("BSS", "*BSS* (Bangladesh Sangbad Sangstha)", "2025-12-23", "Lawyer Alif Murder Case Sent to Trial Court", None),
    "S-190": ("Daily Star", "*Daily Star*", "2024-11-26", "Ex-ISKCON Leader Arrested at HSIA", None),
    "S-191": ("bdnews24.com", "*bdnews24.com*", "2026-11-16", "চিন্ময় কৃষ্ণকে চট্টগ্রাম কারাগার থেকে কেরাণীগঞ্জে স্থানান্তর", "Chinmoy Krishna moved from Chattogram jail to Keraniganj"),
    "S-193": ("Daily Star", "*Daily Star*", "2024-12-13", "Bring Local Counsel to Defend Chinmoy", None),
    "S-198": ("bdnews24.com", "*bdnews24.com*", "2025-05-06", "রাষ্ট্রদ্রোহ মামলায় চিন্ময় দাসের জামিন স্থগিত", "Chinmoy Das’s bail stayed in sedition case"),
    "S-202": ("bdnews24.com", "*bdnews24.com*", "2026-05-10", "Chinmoy Das’s Bail Rejected in Lawyer Alif Murder Case, Bail Orders in 4 Other Cases on Monday", None),
    "S-203": ("Daily Star", "*Daily Star*", "2026-04-16", "Chattogram Court Grants Bail to Chinmoy Krishna Das in One Case", None),
    "S-204": ("Daily Star", "*Daily Star*", "2026-08-02", "HC Grants Bail to Chinmoy Krishna Das; Release Stalled by Other Cases", None),
    "S-205": ("Business Standard", "*Business Standard* (Dhaka)", "2026-09-06", "Chinmoy Krishna Das Granted Bail in 2 Cases, Remains behind Bars", None),
    "S-214": ("Indian Express", "*Indian Express*", "2024-11-26", "Monk Arrest: India Flags Safety of Hindus, Dhaka Says It Is Deeply ‘Hurt’", None),
    "S-215": ("BBC News", "*BBC News*", "2024-08-08", "Muhammad Yunus Lands in Bangladesh to Lead Interim Government", None),
    "S-222": ("Business Standard", "*Business Standard* (Dhaka)", "2026-02-12", "BNP Clocks Landslide Victory as Jamaat’s Religion Card Fails", None),
    "S-223": ("Al Jazeera", "*Al Jazeera*", "2026-02-13", "Bangladesh’s BNP Claims Landslide Win in First Election since 2024 Uprising", None),
    "S-224": ("Indian Express", "*Indian Express*", "2026-02-17", "Bangladesh Swearing-In Ceremony 2026: Tarique Rahman, Other Newly Elected MPs Take Oath", None),
    "S-225": ("ETV Bharat", "*ETV Bharat*", "2026-02-18", "PM Tarique Rahman Vows to Turn Bangladesh into Safe Land for People of All Faiths", None),
    "S-226": ("Hindu", "*Hindu*", "2026-10-13", "Bangladesh PM Assures Minorities of Equal Rights, Security", None),
    "S-238": ("BBC News", "*BBC News*", "2024-12-04", "Chinmoy Krishna Das: India-Bangladesh Tensions Soar amid Protests", None),
    "S-249": ("bdnews24.com", "*bdnews24.com*", "2025-07-01", "আইনজীবী আলিফ হত্যার অভিযোগপত্রে প্রধান আসামি চিন্ময়", "Chinmoy prime accused in charge sheet over lawyer Alif’s murder"),
    "S-285": ("Times of India", "*Times of India*", "2026-04-18", "Taking Steps to Free Hindu Monk Chinmoy Das: Bangladesh Minister", None),
    "S-286": ("Daily Karatoa", "*Daily Karatoa*", "2026-04-17", "চিন্ময় কৃষ্ণের মুক্তির পথ সুগম করতে ব্যবস্থা নেব: সংস্কৃতিমন্ত্রী", "I will take steps to ease the way to Chinmoy Krishna’s release: Cultural Affairs Minister"),
    # v08 (22 Dec 2026, red-team triage): dates and headlines from the logged Wayback captures (JSON-LD datePublished / og:title)
    "S-186": ("Prothom Alo", "*Prothom Alo*", "2024-10-31", "জাতীয় পতাকা অবমাননার অভিযোগে চট্টগ্রামে ১৯ জনের বিরুদ্ধে রাষ্ট্রদ্রোহের মামলা", "Sedition case against 19 in Chattogram over alleged insult to the national flag"),
    "S-299": ("Prothom Alo", "*Prothom Alo*", "2026-11-01", "বাক্‌স্বাধীনতা ক্ষুণ্নের সুনির্দিষ্ট অভিযোগ নেই, রাষ্ট্রদ্রোহিতার বিধান নিয়ে রিট খারিজ", "No specific allegation of curtailed free speech: writ on the sedition provision rejected"),
    "S-304": ("Business Recorder", "*Business Recorder*", "2023-12-15", "Sedition Law’s Section 124-A: Bill Proposing Revocation Approved by Senate Panel", None),
    "S-306": ("bdnews24.com", "*bdnews24.com*", "2026-10-29", "আলিফ হত্যা মামলা: আরেক প্রত্যক্ষদর্শীর সাক্ষ্যগ্রহণ", "Alif murder case: another eyewitness gives evidence"),
    "S-309": ("NTV Online", "*NTV Online*", "2026-07-20", "আইনজীবী আলিফ হত্যা : চিন্ময় দাসের জামিন নামঞ্জুর", "Lawyer Alif murder: Chinmoy Das’s bail refused"),
    "S-310": ("Ittefaq", "*Ittefaq* (Dhaka)", "2026-08-20", "আলিফ হত্যা মামলা: তৃতীয় সাক্ষীর সাক্ষ্য, চিন্ময়ের জামিন নামঞ্জুর", "Alif murder case: third witness testifies, Chinmoy’s bail refused"),
    "S-313": ("bdnews24.com", "*bdnews24.com*", "2025-06-03", "Ctg Court Rejects Chinmoy’s Bail Plea in Five Cases", None),
    "S-316": ("Pioneer", "*Pioneer* (PTI)", "2026-05-11", "Bangladesh’s High Court Rejects Detained Hindu Monk’s Bail Petition", None),
    "S-317": ("Prothom Alo", "*Prothom Alo* (English)", "2024-12-04", "US Stresses Fundamental Freedom, Basic Human Rights: Vedant Patel", None),
    "S-318": ("Hansard", "*Hansard* (UK House of Commons)", "2026-11-26", "Business of the House", None),
    "S-320": ("Daily Star", "*Daily Star*", "2026-03-15", "Continued Use of Post-Bail ‘Shown Arrested’ Cases Risks Repeating Past Abuses", None),
    "S-321": ("Prothom Alo", "*Prothom Alo* (English)", "2024-09-12", "Communal Violence: 1068 Houses and Business Establishments Attacked", None),
    "S-322": ("Al Jazeera", "*Al Jazeera*", "2026-02-01", "‘Deeply Insecure’: Why Bangladeshi Minorities Are Scared ahead of Elections", None),
    "S-326": ("Daily Star", "*Daily Star*", "2024-11-28", "ISKCON Denies Involvement in Lawyer’s Murder", None),  # v08b: publication date (page: Published 28 Nov, updated 29 Nov)
    "S-327": ("Prothom Alo", "*Prothom Alo*", "2025-07-24", "চট্টগ্রামে আইনজীবী হত্যাসহ পাঁচ মামলায় চিন্ময়ের জামিন নামঞ্জুর", "Chinmoy’s bail refused in five cases in Chattogram, including the lawyer’s murder"),  # v08b (Fable V8-01)
}

# personal bylines (S-id -> (in-text surname key, reference author string)); v06, from the hashed copies
BYLINE = {
    "S-008": ("Biswas", "Biswas, Soutik"),
    "S-031": ("Wakefield", "Wakefield, Jacqui"),
    "S-033": ("Abrar and Islam", "Abrar, Ahamed Yaseer, and Md. Touhidul Islam"),
    "S-076": ("Tanvi", "Tanvi, Jannatul"),  # byline in Bengali script: জান্নাতুল তানভী (romanised by PRESS; Robin to check)
    "S-088": ("Chowdhury", "Chowdhury, Mitoon"),
    "S-102": ("Arora", "Arora, Kamna"),
    "S-154": ("Nanda", "Nanda, Neeraj"),
    "S-214": ("Roy", "Roy, Shubhajit"),
    "S-215": ("Hussain", "Hussain, Samira"),
    "S-238": ("Ethirajan", "Ethirajan, Anbarasan"),
    "S-285": ("Tasnim", "Tasnim, Ahsan"),  # v07d: TOI byline 'Ahsan Tasnim / TNN', Dhaka
    "S-320": ("Bergman", "Bergman, David"),  # v08: opinion column, JSON-LD author
    "S-322": ("Billah", "Billah, Masum"),  # v08: JSON-LD author
}


def outlet_of(s):
    return BYLINE[s][0] if s in BYLINE else NEWS[s][0]


# stable links for institutional documents (appended from the evidence log when the entry has no URL)
REF_SID = {"OHCHR 2025": "S-055", "Lok Sabha 2024": "S-056", "Lok Sabha 2025": "S-057", "Rajya Sabha 2026": "S-058",
           "BHBCUC 2024": "S-059", "BHBCUC 2026": "S-060", "HRCBM 2026": "S-064", "USCIRF 2025a": "S-066", "USCIRF 2025": "S-022",
           "Human Rights Committee 1993": "S-180", "Human Rights Committee 2007": "S-179", "Human Rights Committee 2011": "S-126",
           "Human Rights Committee 2014": "S-178", "UN General Assembly 2015": "S-129", "WGAD 2025": "S-251", "BBS n.d.": "S-044"}

# in-text key -> (sort string, reference entry)
REFS = {
    "Agathocleous 2021": ("Agathocleous 2021", "Agathocleous, Tanya. 2021. *Disaffected: Emotion, Sedition, and Colonial Law in the Anglosphere*. Ithaca, NY: Cornell University Press. https://doi.org/10.7591/cornell/9781501753879.001.0001."),
    "Amirthalingam 2008": ("Amirthalingam 2008", "Amirthalingam, Kumaralingam. 2008. “Clarifying Common Intention and Interpreting Section 34: Should There Be a Threshold of Blameworthiness for the Death Penalty?” *Singapore Journal of Legal Studies* [2008] (December): 435–445."),
    "Anderson, Cochran, and Montes 2024": ("Anderson 2024", "Anderson, Claudia N., Joshua C. Cochran, and Andrea N. Montes. 2024. “How Punitive Is Pretrial? Measuring the Relative Pains of Pretrial Detention.” *Punishment & Society* 26 (5): 790–812. https://doi.org/10.1177/14624745231218702."),
    "Barkat 2011": ("Barkat 2011", "Barkat, Abul. 2011. “Political Economy of Deprivation of Hindu Minority in Bangladesh: Living with the Vested Property Act.” In *Minorities and the State: Changing Social and Political Landscape of Bengal*, edited by Abhijit Dasgupta, Masahiko Togawa, and Abul Barkat, 91–118. New Delhi: SAGE. https://doi.org/10.4135/9788132107668.n5."),
    "Bangladesh v BLAST 2016": ("Bangladesh v BLAST 2016", "*Bangladesh v Bangladesh Legal Aid and Services Trust (BLAST)*. 2016. Civil Appeal No. 53 of 2004, Appellate Division, judgment of May 24, 2016. 8 SCOB [2016] AD 1 (Bangl.). https://www.supremecourt.gov.bd/resources/bulletin/8_SCOB_AD_1.pdf."),
    "Bhattacharya 2024": ("Bhattacharya 2024", "Bhattacharya, Snigdhendu. 2024. “The Rise of the BJP’s Hindutva Ideology in Bangladesh.” *The Diplomat*, December 10, 2024. https://thediplomat.com/2024/12/the-rise-of-the-bjps-hindutva-ideology-in-bangladesh/."),
    "Human Rights Committee 1995": ("Human Rights Committee 1995", "Human Rights Committee. 1995. *Lubuto v Zambia*. Communication No. 390/1990, Views adopted October 31, 1995. CCPR/C/55/D/390/1990/Rev.1. https://documents.un.org/api/symbol/access?s=CCPR/C/55/D/390/1990/Rev.1&l=en&t=pdf."),
    "Human Rights Committee 2017": ("Human Rights Committee 2017", "Human Rights Committee. 2017. *Concluding Observations on the Initial Report of Bangladesh*. CCPR/C/BGD/CO/1. Geneva: United Nations. https://documents.un.org/api/symbol/access?s=CCPR/C/BGD/CO/1&l=en&t=pdf."),
    "OHCHR 2013": ("OHCHR 2013", "OHCHR (Office of the United Nations High Commissioner for Human Rights). 2013. *Rabat Plan of Action on the Prohibition of Advocacy of National, Racial or Religious Hatred That Constitutes Incitement to Discrimination, Hostility or Violence*. Appendix to A/HRC/22/17/Add.4. Geneva: United Nations. https://documents.un.org/api/symbol/access?s=A/HRC/22/17/Add.4&l=en&t=pdf."),
    "United Nations 1990": ("United Nations 1990", "United Nations. 1990. *Basic Principles on the Role of Lawyers*. Adopted by the Eighth United Nations Congress on the Prevention of Crime and the Treatment of Offenders, Havana. https://www.ohchr.org/en/instruments-mechanisms/instruments/basic-principles-role-lawyers."),
    "WGAD 2025": ("Working Group 2025", "WGAD (Working Group on Arbitrary Detention). 2025. *Opinion No. 40/2025 Concerning Shahriar Kabir (Bangladesh)*. A/HRC/WGAD/2025/40. Geneva: United Nations Human Rights Council."),
    "World Prison Brief 2026": ("World Prison Brief 2026", "World Prison Brief. 2026. “Bangladesh.” Institute for Crime & Justice Policy Research. Accessed December 18, 2026. https://www.prisonstudies.org/country/bangladesh."),
    "BBS n.d.": ("BBS", "BBS (Bangladesh Bureau of Statistics). n.d. *Population and Housing Census 2022: National Report (Volume I)*. Dhaka: BBS. Table P08, Population by Religion, Sex and District, 2022."),
    "BHBCUC 2024": ("Bangladesh Hindu 2024", "BHBCUC (Bangladesh Hindu Buddhist Christian Unity Council). 2024. *Report on Communal Atrocities Committed upon the Religious-Ethnic Minorities in Bangladesh, August 4 to August 20, 2024*. Dhaka: BHBCUC. English edition, launched September 19, 2024."),
    "BHBCUC 2026": ("Bangladesh Hindu 2026", "BHBCUC (Bangladesh Hindu Buddhist Christian Unity Council). 2026. *Report on Communal Atrocities upon Religious and Ethnic Minorities in Bangladesh, January 1 to June 30, 2026*. Report presented at a press conference, National Press Club, Dhaka, July 27, 2026. English edition."),
    "Brown 2018": ("Brown 2018", "Brown, Mark. 2018. “‘An Unqualified Human Good’? On Rule of Law, Globalization, and Imperialism.” *Law & Social Inquiry* 43 (4): 1391–1426. https://doi.org/10.1111/lsi.12302."),
    "Chan 2016": ("Chan 2016", "Chan, Wing-Cheong. 2016. “Abetment, Criminal Conspiracy and Attempt.” In *Codification, Macaulay and the Indian Penal Code: The Legacies and Modern Challenges of Criminal Law Reform*, edited by Wing-Cheong Chan, Barry Wright, and Stanley Yeo, 129–154. London: Routledge. https://doi.org/10.4324/9781315572499-8."),
    "Chattoraj and Ranjan 2026": ("Chattoraj 2026", "Chattoraj, Diotima, and Amit Ranjan. 2026. “Bangla Spring: From Student Protests to Popular Movement.” *Contemporary South Asia*. Advance online publication. https://doi.org/10.1080/09584935.2026.2711129."),
    "Code of Criminal Procedure 1898": ("Code of Criminal Procedure", "Code of Criminal Procedure, 1898 (Act No. V of 1898) (Bangl.), as amended to the Code of Criminal Procedure (Amendment) Act, 2026 (Act No. XI of 2026), whose amendments are recorded in the official text as having effect from August 10, 2025. Text read on December 18, 2026; Schedule II read on December 22, 2026. http://bdlaws.minlaw.gov.bd/act-print-75.html; Schedule II: http://bdlaws.minlaw.gov.bd/upload/act/2026-05-05-10-25-24-Schedule-II_552026.pdf."),
    "Comaroff and Comaroff 2006": ("Comaroff 2006", "Comaroff, Jean, and John L. Comaroff, eds. 2006. *Law and Disorder in the Postcolony*. Chicago: University of Chicago Press. https://doi.org/10.7208/chicago/9780226114101.001.0001."),
    "Constitution of Bangladesh": ("Constitution of Bangladesh", "Constitution of the People’s Republic of Bangladesh, 1972 (as amended) (Bangl.). http://bdlaws.minlaw.gov.bd/act-print-367.html."),
    "Feeley 1979": ("Feeley 1979", "Feeley, Malcolm M. 1979. *The Process Is the Punishment: Handling Cases in a Lower Criminal Court*. New York: Russell Sage Foundation."),
    "Feldman 2016": ("Feldman 2016", "Feldman, Shelley. 2016. “The Hindu as Other: State, Law, and Land Relations in Contemporary Bangladesh.” *South Asia Multidisciplinary Academic Journal* 13. https://doi.org/10.4000/samaj.4111."),
    "Geva 2024": ("Geva 2024", "Geva, Rotem. 2024. “Press Charges: Renegotiating Free Speech and Citizenship in Post-Partition Delhi.” *Contemporary South Asia* 32 (2): 137–150. https://doi.org/10.1080/09584935.2024.2341175."),
    "HRCBM 2026": ("Human Rights Congress 2026", "HRCBM (Human Rights Congress for Bangladesh Minorities). 2026. *The Persecution Continues: Minority Communities under Sustained Attack in Bangladesh, January–October 2026*. San Jose, CA: HRCBM."),
    "Human Rights Committee 1993": ("Human Rights Committee 1993", "Human Rights Committee. 1993. *General Comment No. 22: Article 18 (Freedom of Thought, Conscience or Religion)*. CCPR/C/21/Rev.1/Add.4. Geneva: United Nations."),
    "Human Rights Committee 2007": ("Human Rights Committee 2007", "Human Rights Committee. 2007. *General Comment No. 32: Article 14, Right to Equality before Courts and Tribunals and to a Fair Trial*. CCPR/C/GC/32. Geneva: United Nations."),
    "Human Rights Committee 2011": ("Human Rights Committee 2011", "Human Rights Committee. 2011. *General Comment No. 34: Article 19, Freedoms of Opinion and Expression*. CCPR/C/GC/34. Geneva: United Nations."),
    "Human Rights Committee 2014": ("Human Rights Committee 2014", "Human Rights Committee. 2014. *General Comment No. 35: Article 9 (Liberty and Security of Person)*. CCPR/C/GC/35. Geneva: United Nations."),
    "Hussain 2026": ("Hussain 2026", "Hussain, Delwar. 2026. “Beyond the Rainbow: Queer Activism, Colonial Legacies, and Violence in Bangladesh.” *Contemporary South Asia*. Advance online publication. https://doi.org/10.1080/09584935.2026.2695755."),
    "ICHRRF 2026": ("International Commission 2026", "ICHRRF (International Commission for Human Rights and Religious Freedom). 2026. “ICHRRF Adopts Bangladeshi Political Prisoner Chinmoy Krishna Das Brahmachari as Prisoner of Conscience.” Press release, December 13, 2026. https://www.ichrrf.org/home/publications-media/pr_12-13-2026."),
    "Islam 2019": ("Islam 2019", "Islam, Mohammad Tarikul. 2019. “Rural Dispute Resolution in Bangladesh: How Do Village Courts Safeguard Justice?” *Contemporary South Asia* 27 (1): 58–65. https://doi.org/10.1080/09584935.2019.1573214."),
    "Jackman 2021": ("Jackman 2021", "Jackman, David. 2021. “Students, Movements, and the Threat to Authoritarianism in Bangladesh.” *Contemporary South Asia* 29 (2): 181–197. https://doi.org/10.1080/09584935.2020.1855113."),
    "Jaffrelot 2026": ("Jaffrelot 2026", "Jaffrelot, Christophe. 2026. “Introduction – New Forms of Anti-Muslim Violence in India: Hindu Xenophobia in the Post-Instrumental Era.” *Contemporary South Asia* 34 (2): 219–227. https://doi.org/10.1080/09584935.2026.2675281."),
    "Kaiser 2026": ("Kaiser 2026", "Kaiser, Nidah. 2026. “Anti-Muslim Violence in India’s Religious Ethnocracy.” *Contemporary South Asia* 34 (2): 249–270. https://doi.org/10.1080/09584935.2026.2649748."),
    "Kenny 2026": ("Kenny 2026", "Kenny, Emma. 2026. “Bangladesh’s Constitutional Reforms: Amendments or Structural Change?” *International IDEA* (blog), November 23, 2026. https://www.idea.int/blog/bangladeshs-constitutional-reforms-amendments-or-structural-change."),
    "Lok Sabha 2024": ("Lok Sabha 2024", "Lok Sabha. 2024. *Unstarred Question No. 4366: Violence against Hindus in Bangladesh*. Answered December 20, 2024. New Delhi: Lok Sabha Secretariat."),
    "Lok Sabha 2025": ("Lok Sabha 2025", "Lok Sabha. 2025. *Unstarred Question No. 694: Harassment of Hindus in Bangladesh*. Answered February 7, 2025. New Delhi: Lok Sabha Secretariat."),
    "Mohsin and Rahman 2026": ("Mohsin 2026", "Mohsin, Lamia, and Taiabur Rahman. 2026. “The Crisis of Electoral Democracy: The Surge of Popular Uprising in Bangladesh.” *Contemporary South Asia* 34 (2): 358–381. https://doi.org/10.1080/09584935.2026.2649747."),
    "Mukherjee 2020": ("Mukherjee 2020", "Mukherjee, Aditi. 2020. “Re-thinking Protracted Displacements: Insights from a *Namasudra* Refugee Camp-Site in Suburban Calcutta.” *Contemporary South Asia* 28 (1): 58–73. https://doi.org/10.1080/09584935.2019.1666089."),
    "National Consensus Commission 2025": ("National Consensus Commission 2025", "National Consensus Commission. 2025. *July National Charter 2025*. Dhaka, October 17, 2025. Unofficial English translation commissioned by International IDEA. https://constitutionnet.org/sites/default/files/2025-11/Bangladesh%20July%20National%20Charter%202025%20%28English%20translation%29.pdf."),
    "Obaidullah 2026": ("Obaidullah 2026", "Obaidullah, Md. 2026. “Machiavellian and Hobbesian Foundations of Democratic Decline in Bangladesh.” *Contemporary South Asia* 34 (3): 554–579. https://doi.org/10.1080/09584935.2026.2690148."),
    "OHCHR 2025": ("OHCHR 2025", "OHCHR (Office of the United Nations High Commissioner for Human Rights). 2025. *Human Rights Violations and Abuses Related to the Protests of July and August 2024 in Bangladesh*. Geneva: OHCHR."),
    "Panday 2016": ("Panday 2016", "Panday, Pranab Kumar. 2016. “Politics of Land Grabbing: The Vested Property Act and the Exploitation of Hindu Communities in Bangladesh.” *International Journal on Minority and Group Rights* 23 (3): 382–401. https://doi.org/10.1163/15718115-02303006."),
    "Penal Code 1860": ("Penal Code", "Penal Code, 1860 (Act No. XLV of 1860) (Bangl.). http://bdlaws.minlaw.gov.bd/act-print-11.html."),
    "Rajya Sabha 2026": ("Rajya Sabha 2026", "Rajya Sabha. 2026. *Unstarred Question No. 2313: Violence against Hindus in Bangladesh*. Answered March 12, 2026. New Delhi: Rajya Sabha Secretariat."),
    "Riaz 2020": ("Riaz 2020", "Riaz, Ali. 2020. “Bangladesh.” In *Religion and Politics in South Asia*, 2nd ed., edited by Ali Riaz, 76–100. London: Routledge. https://doi.org/10.4324/9780429356971-4."),
    "RRAG 2024": ("Rights 2024", "RRAG (Rights & Risks Analysis Group). 2024. “Complaint Filed with the UN Working Group on Arbitrary Detention against Arbitrary Detention of ISKCON Leader Chinmoy Brahmachari by Bangladesh Govt.” Press release, November 27, 2024. https://www.rightsrisks.org/press-release/press-release-complaint-filed-with-the-un-working-group-on-arbitrary-detention-against-arbitrary-detention-iskcon-leader-chinmoy-brahmachari-by-bangladesh-govt/."),
    "Shah 2019": ("Shah 2019", "Shah, Svati P. 2019. “Sedition, Sexuality, Gender, and Gender Identity in South Asia.” *South Asia Multidisciplinary Academic Journal* 20. https://doi.org/10.4000/samaj.5163."),
    "Singh 2018": ("Singh 2018", "Singh, Anushka. 2018. *Sedition in Liberal Democracies*. New Delhi: Oxford University Press. https://doi.org/10.1093/oso/9780199481699.001.0001."),
    "Speedy Trial Tribunal Act 2002": ("Speedy Trial", "Speedy Trial Tribunal Act, 2002 (Act No. 28 of 2002) (Bangl.). http://bdlaws.minlaw.gov.bd/act-print-896.html."),
    "Sultana 2026": ("Sultana 2026", "Sultana, Mirza Taslima. 2026. “Trolling and Governance: Cyber Antagonism in Bangladesh.” *Contemporary South Asia*. Advance online publication. https://doi.org/10.1080/09584935.2026.2746693."),
    "Suykens, Bara, and Islam 2026": ("Suykens 2026", "Suykens, Bert, Corinne Bara, and Mohammad Aynul Islam. 2026. “Violent Politics: The Political Violence in Bangladesh Dataset.” *Journal of Peace Research*. Advance online publication. https://doi.org/10.1093/jopres/xjag095."),
    "UN Human Rights Council 2026": ("UN Human Rights Council 2026", "UN Human Rights Council. 2026. *Joint Written Statement Submitted by Human Rights Congress for Bangladesh Minorities (HRCBM), Bangladesh Hindu Buddhist Christian Oikyo Parishad, USA, Inc., Non-Governmental Organizations in Special Consultative Status*. A/HRC/61/NGO/162, March 5, 2026. https://documents.un.org/api/symbol/access?s=A/HRC/61/NGO/162&l=en&t=pdf."),
    "UN General Assembly 2015": ("UN General Assembly 2015", "UN General Assembly. 2015. *United Nations Standard Minimum Rules for the Treatment of Prisoners (the Nelson Mandela Rules)*. A/RES/70/175. New York: United Nations."),
    "ICCPR": ("ICCPR", "ICCPR (International Covenant on Civil and Political Rights). Adopted December 16, 1966; entered into force March 23, 1976. 999 UNTS 171. https://treaties.un.org/doc/Treaties/1976/03/19760323%2006-17%20AM/Ch_IV_04.pdf."),
    "United Nations Treaty Collection n.d.": ("United Nations Treaty Collection", "United Nations Treaty Collection. n.d. “Chapter IV.4: International Covenant on Civil and Political Rights.” Status of treaties. Accessed December 18, 2026. https://treaties.un.org/Pages/ViewDetails.aspx?src=TREATY&mtdsg_no=IV-4&chapter=4&clang=_en."),
    "USCIRF 2025a": ("USCIRF 2025a", "USCIRF (United States Commission on International Religious Freedom). 2025a. *2025 Annual Report*. Washington, DC: USCIRF."),
    "USCIRF 2025": ("USCIRF 2025", "USCIRF (United States Commission on International Religious Freedom). 2025. *Factsheet: Bangladesh*. Washington, DC: USCIRF, July 2025."),
    "WGAD 2026": ("Working Group 2026", "WGAD (Working Group on Arbitrary Detention). 2026. *Opinion No. 47/2026 Concerning Farzana Rupa and Shakil Ahmed (Bangladesh)*. A/HRC/WGAD/2026/47. Advance edited version, October 27, 2026. Geneva: United Nations Human Rights Council. https://www.ohchr.org/sites/default/files/documents/issues/detention-wg/opinions/session106/a-hrc-wgad-2026-47-bangladesh-advance-edite.pdf. Copy read deposited in the open record (record/primary/A-HRC-WGAD-2026-47.pdf)."),
    "Wohab 2023": ("Wohab 2023", "Wohab, Abdul. 2023. “Islam and Secularism? The Role of State, Religion, and Political Parties in Bangladesh.” In *Secularism and Islam in Bangladesh: 50 Years After Independence*, 63–81. London: Routledge. https://doi.org/10.4324/9781003411222-5."),
    "Zuberi 2026": ("Zuberi 2026", "Zuberi, Fahad. 2026. “Punitive Domicide: Bulldozer Justice and Punishment in India.” *Contemporary South Asia* 34 (2): 289–311. https://doi.org/10.1080/09584935.2026.2656215."),
    # v08 legal references (red-team triage; verify-law.md)
    "Nurul Huda v State 2002": ("Nurul Huda", "*Nurul Huda v State* [*Captain (Rtd) Nurul Huda v The State*]. 2002. Criminal Appeal No. 20 of 2002, Appellate Division, judgment of December 1, 2002. I ADC (2004) 58 (Bangl.). Read in a secondary reproduction, not the official report: https://www.lawyersnjurists.com/article/captain-rtd-nurul-huda-vs-the-state/."),
    "Obaidur Rahman v State 2001": ("Obaidur Rahman", "*Obaidur Rahman v State* [*K.M. Obaidur Rahman v The State*]. 2001. Criminal Appeal No. 39 of 2001, Appellate Division, judgment of December 1, 2001. I ADC (2004) 68 (Bangl.). As reported in “Star Law Report,” *Daily Star*, July 20, 2003. https://www.thedailystar.net/law/200307/03/report.htm."),
    "Use of Information Technology by Courts Act 2020": ("Use of Information Technology", "Use of Information Technology by Courts Act, 2020 (Act No. 11 of 2020) (Bangl.). Bengali text. http://bdlaws.minlaw.gov.bd/act-print-1305.html."),
    "S.G. Vombatkere v Union of India 2022": ("SG Vombatkere", "*S.G. Vombatkere v Union of India*. 2022. Writ Petition (Civil) No. 682 of 2021, Supreme Court of India, order of May 11, 2022. https://api.sci.gov.in/supremecourt/2021/14059/14059_2021_1_301_35891_Order_11-May-2022.pdf."),
    "Haroon Farooq v Federation of Pakistan 2023": ("Haroon Farooq", "*Haroon Farooq v Federation of Pakistan*. 2023. W.P. No. 59599 of 2022, Lahore High Court, judgment of March 30, 2023. 2023 LHC 1450. https://sys.lhc.gov.pk/appjudgments/2023LHC1450.pdf."),
}


def news_keys(sids):
    groups = {}
    for s in sids:
        _, _, date, _, _ = NEWS[s]
        outlet = outlet_of(s)
        groups.setdefault((outlet, date[:4]), []).append(s)
    key = {}
    for (outlet, year), lst in groups.items():
        lst.sort(key=lambda s: (NEWS[s][2], s))
        for i, s in enumerate(lst):
            key[s] = f"{outlet} {year}" + ("abcdefghijklmnopqrstuvwxyz"[i] if len(lst) > 1 else "")
    return key


def fmt_date(d):
    y, m, dd = d.split("-")
    return f"{MONTHS[int(m) - 1]} {int(dd)}, {y}"


def main():
    src, dst = Path(sys.argv[1]), Path(sys.argv[2])
    t = src.read_text(encoding="utf-8")
    t = re.sub(r"<!-- SOURCE FILE\..*?-->\n", "<!-- GENERATED from paper.src.md by scripts/make_refs_v06.py; do not edit by hand. -->\n", t, flags=re.S)
    sids = sorted(set(re.findall(r"\{(S-\d{3})\}", t)))
    missing = [s for s in sids if s not in NEWS]
    if missing:
        sys.exit(f"no NEWS entry for {missing}")
    key = news_keys(sids)
    t = re.sub(r"\{(S-\d{3})\}", lambda m: key[m.group(1)], t)
    head, sep, _ = t.partition("\n## References")
    body = head
    log = {r["src_id"]: r for r in csv.DictReader(open(src.parents[2] / "data" / "evidence-log.tsv", encoding="utf-8"), delimiter="\t")}
    entries = []
    for s in sids:
        outlet, printed, date, head_, tr = NEWS[s]
        url = log[s]["url"]
        if tr:
            title = f"“{head_}” [{tr}]."
        else:
            title = f"“{head_}”" if head_.endswith(("?", "!")) else f"“{head_}.”"
        if s in BYLINE:
            sk, auth = BYLINE[s]
            yr = key[s][len(sk) + 1:]
            # Chicago AD with byline: Surname, Given. Year. “Headline.” *Outlet*, Month d, yyyy. URL.
            entries.append((f"{sk} {yr}".lower(), f"{auth}. {yr}. {title} {printed}, {fmt_date(date)}. {url}."))
        else:
            entries.append((f"{outlet} {key[s][len(outlet) + 1:]}".lower(), f"{printed}. {key[s][len(outlet) + 1:]}. {title} {fmt_date(date)}. {url}."))
    unused = []
    plain = body.replace("*", "")
    for k, (sortk, entry) in REFS.items():
        if k in REF_SID and "http" not in entry:
            entry = entry.rstrip() + " " + log[REF_SID[k]]["url"] + "."
        if k in ("ICCPR",):
            (entries.append((sortk.lower(), entry)) if re.search(r"\(ICCPR, art\.", body) else unused.append(k)); continue
        name, year = k.rsplit(" ", 1)
        pat = re.escape(name).replace("\\ and\\ ", ",?\\ and\\ ").replace(",\\ ", ",?\\ ")
        if re.search(rf"{pat}(?:’s|'s)?\s*\(?(?:{re.escape(year)})", plain) or (k == "Constitution of Bangladesh" and k in plain):
            entries.append((sortk.lower(), entry))
        else:
            unused.append(k)
    entries.sort(key=lambda e: e[0])
    refs = "\n## References\n\n" + "\n\n".join(e[1] for e in entries) + "\n"
    dst.write_text(body.rstrip() + "\n" + refs, encoding="utf-8")
    with open(dst.parent / "citation-map.tsv", "w", encoding="utf-8") as f:
        f.write("in_text_key\tsrc_id\turl\tarchive_url\taccess_date_utc\tsha256_of_copy_read\n")
        for s in sids:
            r = log[s]
            f.write(f"{key[s]}\t{s}\t{r['url']}\t{r['archive_url']}\t{r['access_date_utc']}\t{r['sha256_of_copy_read']}\n")
    print(f"wrote {dst}: {len(sids)} news/web sources, {len(entries)} reference entries; REFS keys not cited: {', '.join(unused) or 'none'}")


if __name__ == "__main__":
    main()
