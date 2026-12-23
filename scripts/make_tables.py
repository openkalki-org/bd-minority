#!/usr/bin/env python3
"""Build Tables 1 and 2 of the bd-minority paper from the open CSVs and splice them
into a manuscript between <!-- TABLE1:START/END --> and <!-- TABLE2:START/END --> markers.

Usage:  python3 -I scripts/make_tables.py DATA_DIR MANUSCRIPT.md [--compact]
        --compact (v02): short in-text tables; full tables are Supplementary Files S1/S2
        (DATA_DIR = the folder holding incident-data-comparison.csv and case-timeline.csv)

Rules (from the paper's PLAN):
- Table 1 "Who counts what": rows C01-C14 and C16-C19 of incident-data-comparison.csv.
  C15 (Ain o Salish Kendra): full mode leaves it out (not read in the original); compact mode (v04) gives its figures as relayed by BBC News.
  NO totals row and NO sums: figures are copied as each producer gave them.
- Table 2 "Case timeline": the case events listed in TABLE2_EVENTS below, copied from
  case-timeline.csv with their status; for DISPUTED rows both versions are shown.
Text is copied verbatim from the CSVs except: hyphens in ranges become en dashes, and
'>=' becomes the symbol. Licence: MIT (script); the data are CC BY 4.0.
"""
import csv, re, sys
from pathlib import Path

TABLE1_ROWS = ["C01", "C02", "C03", "C04", "C05", "C06", "C07", "C08", "C09", "C10",
               "C11", "C12", "C13", "C14", "C16", "C17", "C18", "C19"]
TABLE2_EVENTS = ["E04", "E06", "E07", "E09", "E10", "E11", "E13", "E15", "E16", "E17",
                 "E18", "E20", "E22", "E23", "E24", "E26", "E27", "E29", "E30", "E33",
                 "E34", "E36", "E37", "E38", "E39", "E40"]
MONTHS = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()


M = "(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)"


def tidy(s):
    s = (s or "").strip().replace("|", "/").replace("\n", " ")
    s = s.replace(">=", "\u2265")
    s = re.sub(r"(?<=\d)-(?=\d)", "\u2013", s)              # 4-20 -> 4–20
    s = re.sub(rf"(?<=\d)-(?={M}\b)", "\u2013", s)          # 2024-Feb (rare)
    s = re.sub(rf"(?<=\b{M})-(?=\d|{M}\b)", "\u2013", s)    # Aug-Dec, Aug-30
    s = re.sub(rf"(?<=\d{{4}})-(?=\d|{M}\b)", "\u2013", s)  # 2024-30 Jun
    return s


def fmt_date(d, prec):
    m = re.fullmatch(r"(\d{4})-(\d{2})-(\d{2})/(\d{2})", d)
    if m:
        return f"night of {int(m.group(3))}–{int(m.group(4))} {MONTHS[int(m.group(2)) - 1]} {m.group(1)}"
    m = re.fullmatch(r"(\d{4})-(\d{2})-(\d{2})", d)
    if m:
        return f"{int(m.group(3))} {MONTHS[int(m.group(2)) - 1]} {m.group(1)}"
    m = re.fullmatch(r"(\d{4})-(\d{2})", d)
    if m:
        pre = "late " if "late" in (prec or "") else ""
        return f"{pre}{MONTHS[int(m.group(2)) - 1]} {m.group(1)}"
    return d


def table1(rows):
    by = {r["row_id"]: r for r in rows}
    out = ["**Table 1.** Who counts what as communal violence in Bangladesh, August 2024 – December 2026. "
           "Figures are given as each producer stated them; they overlap, use different units and windows, "
           "and are **not** added up. Source: `data/incident-data-comparison.csv` (rows C01–C14, C16–C19), "
           "where each row links to its sources and archived snapshots.", "",
           "| Producer | Type | What is counted | Window | Method (as stated) | Headline figure (as claimed) | Independence |",
           "|---|---|---|---|---|---|---|"]
    for rid in TABLE1_ROWS:
        r = by[rid]
        out.append("| " + " | ".join(tidy(r[k]) for k in
                   ["source", "publisher_type", "what_counted", "window", "method", "headline_figure", "independence"]) + " |")
    return "\n".join(out) + "\n"


def table2(rows):
    by = {r["event_id"]: r for r in rows}
    out = ["**Table 2.** Chronology of the case, July 2024 – December 2026. Status follows the triangulation rule "
           "in Section 8 (confirmed / reported / claimed / disputed). Charges are not findings; every accused person is "
           "presumed innocent. Source: `data/case-timeline.csv`, where each event links to its sources and archived snapshots.", "",
           "| Date | Event | Status | Versions (disputed items) |", "|---|---|---|---|"]
    for eid in TABLE2_EVENTS:
        r = by[eid]
        ver = ""
        if r["status"].strip().upper() == "DISPUTED" and (r["version_a"] or r["version_b"]):
            ver = f"(a) {tidy(r['version_a'])}; (b) {tidy(r['version_b'])}"
        out.append(f"| {fmt_date(r['date'], r['date_precision'])} | {tidy(r['event'])} | {r['status'].strip().lower()} | {ver} |")
    return "\n".join(out) + "\n"


# ---- v02: compact tables for the journal-length text (full tables go to Supplementary Files S1/S2) ----
# Short cells are written by hand but checked: every number in a short cell must occur in the
# CSV row it summarises (assert below), so the compact table cannot introduce a figure.
T1_COMPACT = [
    ("C01", "BHBCUC (Bangladeshi minority advocacy NGO)", "Incidents (sum of damage categories)", "2,010 incidents; 1,705 families"),
    ("C02", "BHBCUC", "Incidents of 'communal violence', incl. abnormal deaths of minority members", "2,963 incidents"),
    ("C04", "HRCBM (US-registered advocacy NGO)", "Incidents with a minority victim", "1,445 incidents"),
    ("C05", "DRPW (Australia-based advocacy group)", "Deaths of minority members", "146 deaths (report not read)"),
    ("C06+C07", "Indian MEA, Lok Sabha answers (Dec 2024; Feb 2025)", "Figures relayed ('reports have cited' for deaths and temples)", "2,200 (2024 to 8 Dec); 23 Hindu deaths; 152 attacks on Hindu temples since Aug 2024"),
    # v08: C08 (Rajya Sabha) dropped from the compact table (triage spare cut S1; full row stays in S1/CSV)
    ("C15", "Ain o Salish Kendra, via BBC and Al Jazeera", "Violence against Hindus; communal incidents overall (report not read)", "42 against Hindus (one dead, 15 injured); 221 communal incidents overall"),
    ("C09", "Bangladesh police via Chief Adviser's Press Wing", "Classification of 1,769 BHBCUC allegations", "1,234 political; 20 communal; 161 false"),
    ("C10", "Chief Adviser's Press Wing (Jan 2026)", "Incidents involving minorities in police records", "645, of which 71 with communal elements"),
    ("C20", "Prothom Alo (Bangladeshi daily)", "Own field count", "≥1,068 homes and businesses; 22 places of worship; owners of ≥506 in AL politics"),
    ("C17", "Samakal (Bangladeshi daily)", "Field check of 296 of 981 listed allegations (selection method not stated)", "135 communal; 123 political; 38 unsubstantiated"),
    ("C12", "OHCHR (United Nations)", "Qualitative findings; no own count", "No total; 'different and often intersecting motives'"),
]
T1_WINDOW = {"C20": "5–20 Aug 2024", "C10": "2025", "C06+C07": "2024; since Aug 2024", "C17": "4–20 Aug 2024 list", "C15": "2025"}
T2_COMPACT = [
    ("E09", "Arrested at Dhaka airport in the sedition case"),
    ("E10", "Magistrate refuses bail"),
    ("E11", "Lawyer Saiful Islam Alif killed in clashes near the court; Das in custody"),
    ("E15", "Alif's father files the murder case (31 named)"),
    ("E15a", "Das not named in the father's FIR (bdnews24)"),
    ("E18", "Sessions Judge refuses bail"),
    ("E22", "High Court grants sedition bail; chamber judge stays it, then withdraws the stay"),
    ("E23", "Shown arrested in the murder case"),
    ("E24", "Shown arrested in four more cases; sedition bail stayed pending leave to appeal"),
    ("E25a+E25b", "Magistrate, then Sessions Judge, refuse bail in murder case and four others"),
    ("E26", "Police charge sheet names Das as prime accused"),
    ("E30", "Charges framed against 39 accused; Das under ss. 302 and 109"),
    ("E34", "High Court refuses bail in the murder case"),
    ("E34a", "Speedy Trial Tribunal refuses bail"),
    ("E39", "4 of 49 prosecution witnesses heard; none cross-examined by Das's lawyer"),
]

T2_DATE = {"E34a": "20 Jul and 20 Aug 2026", "E25a+E25b": "3 Jun and 24 Jul 2025"}  # v08: two refusals in one row (both in the CSV event text); v08b: E25a+E25b merged row


def _nums(s):
    return re.findall(r"\d[\d,]*", s.replace("–", "-"))


def _check(short, row):
    hay = " ".join(row.values()).replace(",", "")
    for n in _nums(short):
        assert n.replace(",", "") in hay, f"number {n} not in CSV row {row.get('row_id') or row.get('event_id')}"


def table1_compact(rows):
    by = {r["row_id"]: r for r in rows}
    out = ["**Table 1.** Who counts what as communal violence in Bangladesh, 2024–2026. "
           "Figures as each producer stated them; they overlap, use different units and windows, and are not added up. "
           "Data from the sources cited in Section 4, compiled by the author; full table with methods, ownership and sources: Supplementary File S1.", "",
           "| Producer | What is counted | Window | Headline figure (as stated) |", "|---|---|---|---|"]
    for rid, prod, what, fig in T1_COMPACT:
        if "+" in rid:
            parts = [by[x] for x in rid.split("+")]
            r = {k: " ".join(p.get(k, "") for p in parts) for k in parts[0]}
        else:
            r = by[rid]
        _check(fig, r)
        win = T1_WINDOW.get(rid) or tidy(r["window"]).split(" (")[0]
        out.append(f"| {prod} | {what} | {win} | {fig} |")
    return "\n".join(out) + "\n"


def table2_compact(rows):
    by = {r["event_id"]: r for r in rows}
    out = ["**Table 2.** The detention of Chinmoy Krishna Das: key steps, November 2024 – November 2026. "
           "Charges are not findings; every accused person is presumed innocent. Status follows the rule in Section 2; "
           "'disputed' marks a detail on which reputable sources differ (the bail date). "
           "Data from the sources in Supplementary File S2 (full chronology, both versions of disputed items), compiled by the author.", "",
           "| Date | Step | Status |", "|---|---|---|"]
    for eid, short in T2_COMPACT:
        if "+" in eid:  # v08b: merged row; status = the weakest of the parts
            parts = [by[x] for x in eid.split("+")]
            r = {k: " ".join(p.get(k, "") for p in parts) for k in parts[0]}
            r['status'] = 'REPORTED' if any(p['status'].strip().upper().startswith('REPORTED') for p in parts) else parts[0]['status']
            r['date'], r['date_precision'] = parts[0]['date'], parts[0]['date_precision']
        else:
            r = by[eid]
        _check(short, r)
        # v08b (Sonnet N-4; D-02 is DISPUTED, RECORD §2b): give both versions, neutrally
        st = r['status'].strip().lower().replace("(victim's status disputed, d-02)", "(early reports called Alif a state prosecutor; the Bar's general secretary denied it, n. {note:n4})")
        out.append(f"| {T2_DATE.get(eid) or fmt_date(r['date'], r['date_precision'])} | {short} | {st} |")
    return "\n".join(out) + "\n"


def splice(text, tag, block):
    pat = re.compile(rf"(<!-- {tag}:START -->\n).*?(<!-- {tag}:END -->)", re.S)
    if not pat.search(text):
        sys.exit(f"marker {tag} not found")
    return pat.sub(lambda m: m.group(1) + block + m.group(2), text)


def main():
    data, ms = Path(sys.argv[1]), Path(sys.argv[2])
    compact = "--compact" in sys.argv
    r1 = list(csv.DictReader(open(data / "incident-data-comparison.csv", encoding="utf-8")))
    r2 = list(csv.DictReader(open(data / "case-timeline.csv", encoding="utf-8")))
    t1 = table1_compact(r1) if compact else table1(r1)
    t2 = table2_compact(r2) if compact else table2(r2)
    text = ms.read_text(encoding="utf-8")
    text = splice(splice(text, "TABLE1", t1), "TABLE2", t2)
    # v05 (D-11): resolve {note:nX} cross-references to the printed footnote number (order of first reference)
    body = text.split("\n## References")[0]
    order = []
    for m in re.finditer(r"\[\^(n\d+)\](?!:)", body):
        if m.group(1) not in order:
            order.append(m.group(1))
    def _note(m):
        lab = m.group(1)
        if lab not in order:
            sys.exit(f"note label {lab} not referenced in text")
        return str(order.index(lab) + 1)
    text = re.sub(r"\{note:(n\d+)\}", _note, text)
    ms.write_text(text, encoding="utf-8")
    print(f"tables written ({'compact' if compact else 'full'}) -> {ms}")


if __name__ == "__main__":
    main()
