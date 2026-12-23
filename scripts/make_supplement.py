#!/usr/bin/env python3
"""Build Supplementary Files S1-S3 for 'Process as Punishment' (bd-minority) from the open data.

Usage: python3 -I make_supplement.py PAPER_DIR PUBLIC_EVLOG OUT_DIR [PUBLIC_TRANSLATION_CHECK_DIR]
  PAPER_DIR     paper folder (data/, manuscript/$MS_VERSION/citation-map.tsv; default v07)
  PUBLIC_TRANSLATION_CHECK_DIR  (optional) the REDACTED public translation-check folder (TRANSLATION-CHECK.md + raw/); appended to S3
  PUBLIC_EVLOG  the REDACTED public evidence log (repo/data/evidence-log.tsv, made by redact_public.py)
  OUT_DIR       where S1/S2/S3 files are written (Markdown sources + CSV/TSV copies; PDFs built separately)

S1  Full comparison of counts (incident-data-comparison.csv): every row, every column.
S2  Full case chronology (case-timeline.csv): every event, both versions of disputed ones, sources.
S3  Evidence log (public copy) + citation map (in-text key -> S-id -> URL -> snapshot -> sha256) + Bengali translation check.
Nothing is computed or summed; cells are copied verbatim. Licence: MIT (script); data CC BY 4.0.
"""
import csv, os, re, shutil, sys, zipfile

MSV = os.environ.get('MS_VERSION', 'v07')  # manuscript version whose citation map is used

TITLE = "Process as Punishment: Sedition, Abetment Liability and the Detention of Chinmoy Krishna Das in Bangladesh, 2024–2026"
HEAD = ("Supplementary material to Robin Dey, '" + TITLE + "' (preprint, December 2026). "
        "OpenKalki, Kolkata, India. Licence: CC BY 4.0 (our text and data; quoted third-party text remains its owners').")


def cell(s):
    s = (s or "").strip()
    return s if s else "—"


def section(readme, name):
    m = re.search(r"## `" + re.escape(name) + r"` codebook\n(.*?)(?=\n## )", readme, re.S)
    return m.group(1).strip() if m else ""


def status_scale(readme):
    m = re.search(r"## Status scale.*?\n(.*?)(?=\n## )", readme, re.S)
    return m.group(1).strip() if m else ""


def main():
    P, evlog, out = sys.argv[1], sys.argv[2], sys.argv[3]
    os.makedirs(out, exist_ok=True)
    readme = open(os.path.join(P, "data", "README.md"), encoding="utf-8").read()

    # ---- S1
    rows = list(csv.DictReader(open(os.path.join(P, "data", "incident-data-comparison.csv"), encoding="utf-8")))
    L = ["---", "title: 'Supplementary File S1. Who counts what: the full comparison of counts of violence against minorities in Bangladesh, 2024–2026'", "lang: en-GB", "---", "", HEAD, "",
         "**Never add these figures together.** The rows count different things (incidents, deaths, entries, classifications) over different windows, and many overlap. "
         "Figures are copied as each producer stated them. Table 1 of the paper is a short extract of this file. Machine-readable copy: `S1-incident-data-comparison.csv`.", "",
         "## Codebook", "", section(readme, "incident-data-comparison.csv"), "", "## Rows", ""]
    for r in rows:
        L += [f"### {r['row_id']}. {r['source']}", ""]
        for k, lab in [("publisher_type", "Publisher type"), ("ownership_affiliation", "Ownership / affiliation"), ("what_counted", "What is counted"),
                       ("window", "Window"), ("method", "Method (as stated)"), ("headline_figure", "Headline figure (as stated)"),
                       ("independence", "Independence"), ("known_critiques", "Known critiques"), ("record_fact_ids", "Record ids"),
                       ("src_ids", "Sources (evidence-log ids; see S3)"), ("archive_urls", "Archived copies")]:
            if k in r:
                v = cell(r[k])
                if k == "archive_urls":
                    v = "; ".join(f"<{u.strip()}>" for u in re.split(r"\s*[|;]\s*", v) if u.strip().startswith("http")) or v
                L.append(f"- **{lab}:** {v}")
        L.append("")
    open(os.path.join(out, "S1-count-comparison.md"), "w", encoding="utf-8").write("\n".join(L) + "\n")
    shutil.copy(os.path.join(P, "data", "incident-data-comparison.csv"), os.path.join(out, "S1-incident-data-comparison.csv"))

    # ---- S2
    ev = list(csv.DictReader(open(os.path.join(P, "data", "case-timeline.csv"), encoding="utf-8")))
    L = ["---", "title: 'Supplementary File S2. The full case chronology: the detention of Chinmoy Krishna Das, 2024–2026'", "lang: en-GB", "---", "", HEAD, "",
         "Charges are charges, not findings: every accused person is presumed innocent. Each event carries its status under the paper's two-source rule "
         "and the sources that decide it; for disputed events both versions are given with their sources. Table 2 of the paper is a short extract. "
         "Machine-readable copy: `S2-case-timeline.csv`.", "", "## Status scale", "", status_scale(readme), "", "## Codebook", "", section(readme, "case-timeline.csv"), "", "## Events", ""]
    for r in ev:
        L += [f"### {r['event_id']}. {r['date']} ({cell(r['date_precision'])})", "", f"{cell(r['event'])}", "",
              f"- **Status:** {cell(r['status'])}"]
        if (r.get("version_a") or "").strip():
            L.append(f"- **Version A:** {cell(r['version_a'])}")
        if (r.get("version_b") or "").strip():
            L.append(f"- **Version B:** {cell(r['version_b'])}")
        L += [f"- **Confirming sources:** {cell(r.get('confirming_src_ids'))}",
              f"- **Independence:** {cell(r.get('independence_note'))}",
              f"- **All sources:** {cell(r['src_ids'])}",
              f"- **Record ids:** {cell(r['record_fact_ids'])}"]
        au = [u.strip() for u in (r.get("archive_urls") or "").split("|") if u.strip().startswith("http")]
        if au:
            L.append("- **Archived copies:** " + "; ".join(f"<{u}>" for u in au))
        L.append("")
    open(os.path.join(out, "S2-case-chronology.md"), "w", encoding="utf-8").write("\n".join(L) + "\n")
    shutil.copy(os.path.join(P, "data", "case-timeline.csv"), os.path.join(out, "S2-case-timeline.csv"))

    # ---- S3
    shutil.copy(evlog, os.path.join(out, "S3-evidence-log.tsv"))
    cm = list(csv.DictReader(open(os.path.join(P, "manuscript", MSV, "citation-map.tsv"), encoding="utf-8"), delimiter="\t"))
    shutil.copy(os.path.join(P, "manuscript", MSV, "citation-map.tsv"), os.path.join(out, "S3-citation-map.tsv"))
    elog = {r["src_id"]: r for r in csv.DictReader(open(evlog, encoding="utf-8"), delimiter="\t")}
    n_ok = sum(1 for r in elog.values() if r["archive_status"].startswith("OK"))
    L = ["---", "title: 'Supplementary File S3. Evidence log, citation map and Bengali translation check'", "lang: en-GB", "---", "", HEAD, "",
         f"The evidence log (`S3-evidence-log.tsv`, {len(elog)} sources, public copy) gives every source in the research record with its URL, archived snapshot, "
         f"access time (UTC), the SHA-256 checksum of the copy read and its archive status ({n_ok} rows with status OK). "
         "The citation map below (also `S3-citation-map.tsv`) links each news and web citation in the paper to its evidence-log row. "
         "Scholarly works, statutes, treaties and UN documents are cited in full in the paper's reference list; their audit rows are in the reference audit (REF-AUDIT.tsv) in the open record.", "",
         "## Evidence-log codebook", "", section(readme, "evidence-log.tsv"), "",
         "## Citation map (news and web sources cited in the paper)", ""]
    for r in sorted(cm, key=lambda r: r["in_text_key"].lower()):
        e = elog.get(r["src_id"], {})
        L += [f"**{r['in_text_key']}** — {r['src_id']}. {cell(e.get('publisher'))}: {cell(e.get('title'))}", "",
              f"- URL: <{r['url']}>", f"- Snapshot: <{r['archive_url']}>" if r["archive_url"].startswith("http") else f"- Snapshot: {cell(r['archive_url'])}",
              f"- Accessed: {r['access_date_utc']}; SHA-256: `{r['sha256_of_copy_read']}`; status: {cell(e.get('archive_status'))}", ""]
    tc = sys.argv[4] if len(sys.argv) > 4 else None
    if tc:
        t = open(os.path.join(tc, "TRANSLATION-CHECK.md"), encoding="utf-8").read()
        t = re.sub(r"\A# .*\n", "", t)                       # drop the file's own H1
        t = re.sub(r"(?m)^(#{2,5}) ", lambda m: "#" + m.group(1) + " ", t)   # demote one level under Part 2
        L += ["", "## Part 2. Bengali translation check", "",
              "Every Bengali passage the paper quotes or paraphrases, checked against four machine-translation services, a fresh-context AI translation "
              "and literal glosses. The raw outputs (tool, endpoint, UTC time, exact input, full response) are in `S3-translation-check-raw.zip` "
              "(public copies; names of private persons were never sent to any service). File names below refer to that archive.", "", t]
        with zipfile.ZipFile(os.path.join(out, "S3-translation-check-raw.zip"), "w", zipfile.ZIP_DEFLATED) as z:
            for f in sorted(os.listdir(os.path.join(tc, "raw"))):
                z.write(os.path.join(tc, "raw", f), "raw/" + f)
        tc2 = os.path.join(tc, "TRANSLATION-CHECK-2.md")
        if not os.path.exists(tc2):
            tc2 = os.path.join(os.path.dirname(tc.rstrip("/")), "TRANSLATION-CHECK-2.md")
        if os.path.exists(tc2):
            t2 = open(tc2, encoding="utf-8").read()
            t2 = re.sub(r"\A# .*\n", "", t2)
            t2 = re.sub(r"(?m)^(#{2,5}) ", lambda m: "#" + m.group(1) + " ", t2)
            L += ["", "## Part 3. Second Bengali check (22 Dec 2026): two independent fresh-context AI translations, back-translation, four web MT services", "",
                  "No human Bengali reader has checked these items; the author does not read Bengali. Raw outputs are under `raw2/` in `S3-translation-check-raw.zip`.", "", t2]
            r2 = os.path.join(tc, "raw2")
            if os.path.isdir(r2):
                with zipfile.ZipFile(os.path.join(out, "S3-translation-check-raw.zip"), "a", zipfile.ZIP_DEFLATED) as z:
                    for f in sorted(os.listdir(r2)):
                        z.write(os.path.join(r2, f), "raw2/" + f)
        om = os.path.join(tc, "oss-mt")
        if os.path.isdir(om) and os.path.exists(os.path.join(om, "README.md")):
            t4 = open(os.path.join(om, "README.md"), encoding="utf-8").read()
            t4 = re.sub(r"\A# .*\n", "", t4)
            t4 = re.sub(r"(?m)^(#{2,5}) ", lambda m: "#" + m.group(1) + " ", t4)
            import csv as _csv
            srows = list(_csv.DictReader(open(os.path.join(om, "SUMMARY.tsv"), encoding="utf-8"), delimiter="\t")) if os.path.exists(os.path.join(om, "SUMMARY.tsv")) else []
            vk = [k for k in (srows[0].keys() if srows else []) if k.lower().startswith("verdict")]
            from collections import Counter as _C
            cnt = _C(r[vk[0]].strip().split()[0] if vk and r[vk[0]].strip() else "?" for r in srows)
            L += ["", "## Part 4. Open-source machine-translation ensemble (22 Dec 2026)", "",
                  f"Five local open-source models (one gated model could not be used; see below) translated all {len(srows)} Bengali items; verdicts against the paper's English: " + ", ".join(f"{k} {v}" for k, v in sorted(cnt.items())) + ". No human Bengali reader has checked these items. Files are under `oss-mt/` in `S3-translation-check-raw.zip`.", "", t4]
            with zipfile.ZipFile(os.path.join(out, "S3-translation-check-raw.zip"), "a", zipfile.ZIP_DEFLATED) as z:
                for f in sorted(os.listdir(om)):
                    z.write(os.path.join(om, f), "oss-mt/" + f)
    open(os.path.join(out, "S3-evidence-log-and-citation-map.md"), "w", encoding="utf-8").write("\n".join(L) + "\n")
    print(f"S1 {len(rows)} rows; S2 {len(ev)} events; S3 {len(elog)} sources, {len(cm)} cited news/web keys -> {out}")


if __name__ == "__main__":
    main()
