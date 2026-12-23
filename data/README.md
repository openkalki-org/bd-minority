# Open data for "Process as Punishment: Sedition, Abetment Liability and the Detention of Chinmoy Krishna Das in Bangladesh, 2024–2026"

Author: Robin Dey (OpenKalki, Kolkata). Licence: **CC BY 4.0** (https://creativecommons.org/licenses/by/4.0/) for these data files and this codebook. Compiled 17–18 Dec 2026 (data version v1.9, matching RECORD v1.9; updated 22 Dec 2026; changes listed in RECORD §9); sources accessed 17–18 Dec 2026 UTC unless the row says otherwise. Every row points to the source it rests on, an archived snapshot of that source, and the sha256 hash of the exact copy we read, so anyone can check our reading. Here "we" means the author and the AI agents (Claude Opus 5.5, Anthropic, on the Taurus platform) that found, archived, downloaded and hashed the sources at his request.

## Files
| file | what it is |
|---|---|
| `evidence-log.tsv` | One row per source (S-id). Tab-separated. Every other file refers to these S-ids. |
| `case-timeline.csv` | The case chronology (41 rows, Jul 2024–Dec 2026) with status, the sources that confirm each event (`confirming_src_ids`) and why they count as independent (`independence_note`), and, for disputed events, both versions. |
| `incident-data-comparison.csv` | Who counts what as "communal": 19 sources of figures on violence against minorities, side by side. **Not a dataset of incidents.** |

## Status scale (same as the paper's Methods)
- **CONFIRMED** — at least two independent reputable sources, or one primary document.
- **REPORTED** — one reputable source.
- **CLAIMED** — a party, advocacy group, official or lawyer speaking for their own side.
- **DISPUTED** — reputable sources disagree; `version_a` and `version_b` give both, with their sources in brackets.
Indian outlets carrying the same ANI/IANS/PTI wire count as one source. A government relaying NGO figures does not make them independent.

## `evidence-log.tsv` codebook
| column | meaning |
|---|---|
| src_id | S-001 … S-284. Stable id used in the paper's record and in the other files. (S-243–S-248: literature records; S-249–S-267: added at RECORD v1.1; S-268–S-283 at v1.2; S-284 at v1.3.) |
| source_type | Our classification of the publisher (primary document, UN, government, reputable outlet, advocacy NGO, wire reprint, fact-checker, scholarly metadata, etc.). |
| publisher, title | As shown on the page (title blank where the page had none we could read). |
| url | The page we read. Two URLs are withheld (S-239, S-043) because their addresses repeat an allegation about a living person; neither is used in the paper. Reviewers may ask for them. |
| archive_url | Internet Archive (Wayback Machine) snapshot. Made with Save Page Now where possible; otherwise the closest existing snapshot. |
| access_date_utc | When we archived/downloaded it. |
| sha256_of_copy_read | sha256 of the bytes we downloaded and read. Where the live site blocked automated download, the hash is of the Wayback raw copy (`…/web/<timestamp>id_/<url>`); `archive_status` says so. Hashes of dynamic web pages identify our copy; a later download may differ. |
| archive_status | `OK`; `OK (hash = Wayback raw copy)`; `BOT-PAGE` (the snapshot exists but replays a bot-check page, so it does not preserve the text; no hash); `FAILED` (no snapshot could be made from our environment); `INVALID` (the snapshot captured a different page); `OK (hash = reader-proxy text copy)` (live page blocked; the text copy read through a reader proxy was hashed); `OK (snapshot = search form only; results not archivable)` (database searches whose results are not addressable; the search terms are in `title`); `FAILED (no snapshot); copy obtained manually and hashed` (the page blocks automated access and archiving; a copy was saved by the author in a normal browser and hashed). For FAILED and BOT-PAGE rows, the facts are also supported by other archived sources, or are marked as needing a human check. |
| facts_supported | Record fact ids (F-…) this source is used for. |
| notes | How the copy was obtained. |
For scholarly works behind publisher bot-walls, the Crossref metadata record (`api.crossref.org/works/<DOI>`) is archived and hashed as open proof of the work's existence and metadata. We did not store or redistribute any paywalled text.

## `case-timeline.csv` codebook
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

## `incident-data-comparison.csv` codebook
| column | meaning |
|---|---|
| row_id | C01 … C19. |
| source | Producer and publication. |
| publisher_type | NGO (advocacy), government, UN, international NGO, journalism, etc. |
| what_counted | The unit actually counted (incidents, deaths, entries, classifications) — read this before comparing numbers. |
| window | Period covered. Windows differ between rows. |
| method | Method as stated by the producer (or "not described"). |
| headline_figure | The producer's own figure(s), in their words. |
| independence | Whether the producer is independent of the parties to the dispute. |
| known_critiques | Documented problems (audits, arithmetic checks, our own checks marked "PRESS arithmetic"). |
| record_fact_ids, src_ids, archive_urls | Links to the record and evidence log. |

**Never add these figures together.** The rows count different things over different windows, and many overlap (the Indian MEA relays NGO counts; some registers re-use each other's cases; the police review re-classifies the BHBCUC list). There is deliberately no total column.

## Known limits
No fieldwork; no access to court files (the charge-framing order was not seen; legal sections rest on press reports quoting the prosecution); Bengali sources were read with AI translation and are being checked by the author; some Bangladeshi sites blocked automated archiving (see `archive_status`). Corrections: please open an issue on the repository or write to openkalki@proton.me.

Licence carve-out: CC BY 4.0 covers our own data and text only; third-party documents and quoted source texts remain under their owners' terms.
