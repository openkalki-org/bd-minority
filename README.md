# Process as Punishment — open record and data

This repository holds everything behind the paper **"Process as Punishment: Sedition, Abetment Liability and the Detention of Chinmoy Krishna Das in Bangladesh, 2024–2026"** by Robin Dey (OpenKalki, Kolkata, India; ORCID [0009-0008-5169-2461](https://orcid.org/0009-0008-5169-2461)).

The point of the repository is that you should not have to trust me. Every factual sentence in the paper rests on a claim in a frozen record, every claim rests on named sources, and every source has an archived snapshot and the sha256 hash of the exact copy that was read. The sources were found, read, archived and hashed by AI agents working under my direction (see *Use of AI* below); I set and approved the question and title, decided the open points, read every word of the paper and am responsible for the text. You can follow any sentence back to its evidence and decide for yourself.

> **Status: first release, v1.0 (record v1.6 with addenda v1.7–v1.14).** Repository: [https://github.com/openkalki-org/bd-minority](https://github.com/openkalki-org/bd-minority). Archived release and DOI: [https://doi.org/10.5281/zenodo.25553591](https://doi.org/10.5281/zenodo.25553591) (all versions: [https://doi.org/10.5281/zenodo.25553590](https://doi.org/10.5281/zenodo.25553590)). Preprint: forthcoming on Preprints.org (its DOI is added in release v1.1).
>
> **The paper itself is not in this first release.** Preprint servers decline papers already posted elsewhere, so this repository is released ahead of the preprint; the manuscript and the preprint DOI are added in release v1.1. Everything needed to check the paper's claims (record, data, evidence log, reference audit, reviews, translation check, scripts) is here now.

## What is here

| folder / file | what it is |
|---|---|
| `record/RECORD.md` | The frozen scientific record (v1.6 with dated addenda to v1.12), **public copy**: every fact (F-ids), number and date (N-ids), quotation (Q-ids), disputed item (D-ids), withdrawn claim (W-ids) and open item the paper may rely on. Nothing enters the paper that is not here. |
| `record/RECORD.sha256` | sha256 of this public copy and of the frozen private original. |
| `record/REDACTIONS.md` | How the public copy differs from the original: names of private individuals replaced by their role, and the journal considered during drafting not named (counts per rule). |
| `record/REF-AUDIT.tsv` | Reference audit: one row per (source × claim) and per scholarly work, saying whether the source exists, whether its metadata is right, and whether it supports the claim it is cited for. |
| `data/evidence-log.tsv` | One row per source (S-001 onward; rows of type `own publication` are archived copies of this project's own preprint, repository and Zenodo pages): URL, Wayback snapshot, access time (UTC), sha256 of the copy read, archive status. |
| `data/case-timeline.csv` | The case chronology, 43 events, with status and both versions for disputed events. |
| `data/incident-data-comparison.csv` | "Who counts what as communal": 20 sources of figures on violence against minorities, side by side. **Never add these figures together.** |
| `data/README.md` | Codebook for the three data files. |
| `scripts/` | The scripts used to build the tables and check the record (see below). |
| `manuscript/` | *Not in the first release, v1.0* (see Status); added in v1.1: the paper's source (`paper.src.md`, with evidence-log tokens), the built preprint text (`paper.md`), the citation map, the preprint PDF and the separate journal title page. |
| `reviews/` | Every referee report from the three simulated review rounds, the editor's decisions, the point-by-point responses, and the final error check with its triage (public copies; see `record/REDACTIONS.md`). |
| `supplement/` | Supplementary Files S1 (full comparison of counts), S2 (full case chronology) and S3 (evidence log, citation map and Bengali translation check), as PDF, Markdown and CSV/TSV/zip. |
| `translation-check/` | The Bengali translation cross-check (22 Dec 2026): every Bengali passage the paper quotes or paraphrases, its renderings by four machine-translation services, five open-source translation models (`oss-mt/`, with pinned versions and raw outputs), a fresh-context AI translation and literal glosses, the scores (AGREE / MINOR / DISAGREE) and how each disagreement was resolved; `raw/` holds the raw outputs with tool, endpoint, UTC time and input (public copies; see `record/REDACTIONS.md`). |
| `LICENSE`, `LICENSE-CODE` | CC BY 4.0 for text and data; MIT for the scripts. |

## How to check a claim, end to end

Take any sentence in the paper. It cites a source as `(Author or outlet year)`; the record tells you which claim it rests on.

1. **Find the claim in the record.** Open `record/RECORD.md` and search for the claim id, e.g. `F-CL22`. You get the statement, its strength and its sources:
   > **F-CL22** — On 19 Jan 2026 … the Chattogram Divisional Speedy Trial Tribunal framed charges against 39 accused (Das plus 38). Das was charged under ss.302 and 109 of the Penal Code (abetment of murder) … **Strength:** CONFIRMED … **Sources:** S-096, S-097, S-189
2. **Read the strength.** CONFIRMED = two independent reputable sources or one primary document; REPORTED = one reputable source; CLAIMED = a party speaking for itself; DISPUTED = sources disagree (both versions are in §2b); ABSENCE = a dated search found nothing; INTERPRETATION = my argument. The paper may not state a claim more strongly than its strength.
3. **Look up each source** in `data/evidence-log.tsv`. For `S-096`:
   - url `https://www.thedailystar.net/news/bangladesh/crime-justice/news/chinmoy-krishna-das-38-others-indicted-ctg-lawyer-killing-case-4084756`
   - snapshot `https://web.archive.org/web/20261217233013/https://www.thedailystar.net/news/bangladesh/crime-justice/news/chinmoy-krishna-das-38-others-indicted-ctg-lawyer-killing-case-4084756`
   - accessed `2026-12-18T00:15Z`, sha256 `858f3bb2…a771eb6a`, status `OK`
4. **Open the snapshot** and read it. To compare hashes, download the raw capture (insert `id_` after the timestamp: `…/web/20261217233013id_/https://…`) and run `sha256sum`. If the status says the hash is of the Wayback raw copy, it should match exactly (decompress first if the file is gzip). Live news pages change, so a fresh download of the live page usually will **not** match; that is expected, and it is why the snapshot is there.
5. **Check quotations.** Only text in RECORD §3 may appear in quotation marks in the paper. Each §3 row gives the source id and the result of the automatic and hand checks. `scripts/quotecheck_gz.py` re-runs the check on your own copies.
6. **Check withdrawn and corrected claims.** RECORD §7 lists every claim from the AI-generated starting material that was false, unverified or corrected, and errors found in sources we otherwise use. If you see one of them in the paper as fact, that is a bug: please report it.

Or let a script print the chain for you:

```bash
python3 -I scripts/verify_sample.py 20            # 20 random claims, full trace chain each
python3 -I scripts/verify_sample.py --ids F-CL22  # one claim
python3 -I scripts/verify_sample.py --n 20 --seed 7 --fetch      # also download the snapshots into ./copies and compare hashes and quotes
python3 -I scripts/quotecheck_gz.py record/RECORD.md data/evidence-log.tsv copies/ --fetch --out quotecheck.tsv
```
Requirements: Python 3.9+, `curl`, `pdftotext` (poppler-utils); optional `brotli` module. The `--fetch` options download from the Internet Archive at one request every 3 seconds; `verify_sample.py --fetch` needs about 50–100 MB of free disk space for a 20-claim sample (the full `quotecheck_gz.py --fetch` run needs a few hundred MB).

## Scripts

| script | what it does |
|---|---|
| `verify_sample.py` | Picks N random claims (or the ids you give) and prints claim → statement/strength → sources → evidence-log row → quotations; with `--fetch` downloads the snapshots and compares hashes. |
| `quotecheck_gz.py` | Checks every quotation in RECORD §3 against copies of its cited sources (handles gzip, double gzip, brotli and PDF). |
| `make_refs_v06.py` | (Used with `manuscript/`, from the second release.) Builds the preprint text and reference list from `manuscript/paper.src.md`: evidence-log tokens become author-date keys (personal bylines where the page shows one). |
| `make_supplement.py` | Builds Supplementary Files S1–S3 from the data files. |
| `make_tables.py` | Builds the paper's Table 1 (who counts what) and Table 2 (case timeline) from the CSVs, verbatim, with no totals. |
| `wordcount.py` | Word count by the journal rule (abstract, text, notes and tables; references excluded). |
| `make_anon.py` | Makes the anonymised journal copy from the preprint source and reports any identifying string left. |
| `redact_public.py` | Builds the public record files from the frozen private originals by applying the privacy rules (the rules file itself names the people it protects and is not published). |

## How the record was made, and its limits

- **Sources.** Court-reported orders, statutes, treaties, UN and government documents first; then reputable Bangladeshi and international outlets (Bangla and English); NGO and advocacy material only as the organisation's own claim. Indian outlets carrying the same wire count as one source.
- **Archiving.** Each source was submitted by the agents to the Wayback Machine (Save Page Now) or matched to an existing capture, and the copy read was hashed. Where a site blocked automated access, the log says so (`BOT-PAGE`, `FAILED`); in one case (WGAD Opinion 47/2026, not yet on UN ODS and blocked to automated download) the copy was downloaded by the author from the OHCHR website on 18 Dec 2026 (confirmed 22 Dec 2026) and hashed; the PDF itself is deposited at `record/primary/A-HRC-WGAD-2026-47.pdf` (a public UN document; sha256 e0598f5d310ecdb13705416f821713aeef9920d009c01e246709daf7665c1510).
- **What a hash match means.** The checksum identifies the copy that was read. Where `archive_status` says `hash = Wayback raw copy`, your download of the raw capture should match exactly. Otherwise the hash is of the live page as it was read; a Wayback replay of a dynamic news page will usually differ byte for byte (scripts, ads, timestamps) even when the article text is identical, so compare the text (the `--fetch` quotation check does this). `verify_sample.py` detects Wayback error and rate-limit (HTTP 429) pages, retries, and reports them as "no copy" rather than hashing them.
- **No fieldwork and no court files.** I had no access to the case files; legal sections and orders rest on the press quoting the courts and the prosecution. Charges are charges, not findings: everyone accused is presumed innocent.
- **Language.** Bengali sources were read with AI translation; translations are labelled as such in the paper. Every Bengali passage the paper quotes or paraphrases was cross-checked with four machine-translation services, five open-source translation models, a fresh-context AI translation and literal glosses (`translation-check/`); two paraphrases that said more than the source were corrected (record v1.6). No Bengali reader checked these translations; I do not read Bengali.
- **Use of AI.** The starting outline and a background brief were generated with Claude Opus 5.5 (Anthropic) on the Taurus platform; neither is cited, and every claim in them was verified or withdrawn (RECORD §7). The agents proposed the analytical frame; I set and approved the research question and the title and decided the open points. The searches, archiving, reference audit, fact and quotation checks, translations, drafting from the record and simulated peer review were done by Claude Opus 5.5 agents on Taurus under my direction; Claude Sonnet 5.5 and Claude Fable 5.1 carried out adversarial reviews on 22 Dec 2026. Where the paper says 'I found' or 'I searched', the searches were run by the agents. A script matched every quotation of more than three words against RECORD §3 (ignoring case, spacing, quotation marks and dashes); the agents had checked §3 against stored copies of the sources. I read every word of the paper and skimmed most of the sources for the relevant parts; I did not check every quotation or source myself. I am responsible for every sentence.
- **Funding and interests.** This research received no external funding, apart from the subsidised platform use declared here. I founded OpenKalki, a self-funded independent research initiative, and am an unpaid adviser to Taurus, the multi-agent AI platform used to prepare this work; I hold no equity or other financial interest in Taurus. Part of the platform use for this study was subsidised by Taurus and part I paid for myself. Neither OpenKalki nor Taurus had any role in the choice of case or the conclusions. I declare no other competing interests. I have no ties to ISKCON, the Sammilito Sanatani Jagaran Jote or any community organisation, no position in or affiliation with any political party or government body, and have had no contact with Das, his lawyers, supporters or followers, or with the complainants or prosecution.
- **Privacy.** Only people already named in reputable reporting in a public role are named (the accused, the victim, judges, officials, lawyers on record, NGO office-holders). Complainants, co-accused, relatives and other private individuals appear by role. See `record/REDACTIONS.md`.

## Excluded from this release, and why

Everything needed to check the paper is here. These files are not, for the reasons given:

| not included | why |
|---|---|
| Internal decision log and project boards (`DECISIONS.md`, `STATE.md`, run logs) | Working notes between the author and the AI agents. They record the author's personal views and instructions on matters outside the evidence; every decision that affects the paper is restated, with its source, in `record/RECORD.md` (declarations in §2c and the dated addenda §11–§16). |
| Agent task briefs and the intake notes | Working instructions to the AI agents. What they produced is in the record, the reviews and the scripts. |
| The AI-generated starting documents (publication outline and background brief) | Unverified machine text, some of it about living people. Every claim taken from them was verified or withdrawn, and the withdrawn ones are listed in RECORD §7. |
| The adversarial review reports of 22 Dec 2026 (two further AI models) and their triage | They discuss journal choice, which is still open, and internal process notes. Every factual point they raised was re-verified and recorded in RECORD §15 (F-RT01–F-RT37) with its sources; the resulting text changes are in the paper. They will be added once the venue decision is made. |
| The privacy rules file (`redaction-rules.tsv`) and the unredacted record | They name the private individuals the redactions protect (see `record/REDACTIONS.md`). |
| Copies of third-party web pages and PDFs (except WGAD Opinion 47/2026) | Copyright. Each source has a public archived snapshot and the sha256 of the copy read in `data/evidence-log.tsv`. |
| Submission forms and the author's sign-off pack | Administrative. |

## Corrections

If you find an error, a broken link, or a claim that its source does not support, please open an issue or write to openkalki@proton.me. Corrections will be logged with a new record version; frozen versions are never edited in place.

## Licence and citation

Text, record and data: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) (`LICENSE`). Scripts: MIT (`LICENSE-CODE`). Quotations from third-party sources remain the property of their owners and are reproduced as short quotations for criticism and verification.

Cite as: Dey, Robin. 2026. "Process as Punishment: Sedition, Abetment Liability and the Detention of Chinmoy Krishna Das in Bangladesh, 2024–2026." Preprint, Preprints.org. Forthcoming.. Data and record: [https://doi.org/10.5281/zenodo.25553590](https://doi.org/10.5281/zenodo.25553590).

## Licence carve-out

CC BY 4.0 (text and data) and MIT (scripts) apply to this project's own material only. Third-party documents included for verification — the deposited copy of WGAD Opinion 47/2026 in `record/primary/`, and any UN, government or press texts quoted or excerpted — remain under their owners' terms and are not relicensed.
