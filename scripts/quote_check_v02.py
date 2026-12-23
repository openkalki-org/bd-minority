#!/usr/bin/env python3
"""Check every quotation in a manuscript that uses single quotation marks against RECORD.md §3.

Usage: python3 -I scripts/quote_check_v02.py MANUSCRIPT.md RECORD.md

RECORD §3 holds only quotations already verified verbatim against the hashed copy of their source
(§3a primary documents, §3b fact-table quotes that passed the check, §3c v1.1 list). A quotation in the
manuscript passes if its normalised text (case, whitespace, curly quotes, dashes, ellipses) is a substring of
one §3 row. Short scare quotes and terms (<= 3 words) pass if they occur anywhere in RECORD.md, and are listed
separately as TERM. Rows marked PARAPHRASE-ONLY in §3b never count as a match.
Exit 1 if any quotation fails. Licence: MIT.
"""
import re, sys, unicodedata


def norm(s):
    s = unicodedata.normalize("NFC", s)
    for a, b in (("’", "'"), ("‘", "'"), ("“", '"'), ("”", '"'), ("–", "-"), ("—", "-"), ("\xa0", " "), ("…", "...")):
        s = s.replace(a, b)
    s = re.sub(r"\s+", " ", s).strip().lower()
    return s


def main():
    ms, rec = open(sys.argv[1], encoding="utf-8").read(), open(sys.argv[2], encoding="utf-8").read()
    ms = re.sub(r"^---\n.*?\n---\n", "", ms, flags=re.S)
    ms = re.sub(r"<!--.*?-->", "", ms, flags=re.S)
    body = ms.split("\n## References")[0]
    sec3 = rec[rec.index("## 3 Quotations"):rec.index("## 4 Numbers")]
    rows = [ln for ln in sec3.split("\n") if ln.startswith("| Q-") and "PARAPHRASE-ONLY" not in ln]
    nrows = [(ln.split("|")[1].strip(), norm(ln)) for ln in rows]
    nrec = norm(rec)
    text = body.replace("‘", "'").replace("’", "'")
    quotes = re.findall(r"(?<![\w'])'(?=\S)(.+?)(?<=\S)'(?![\w])", text, flags=re.S)
    bad = 0
    for q in quotes:
        nq = norm(q).rstrip(".,;:")
        nq = re.sub(r"\s*\.\.\.\s*", " ... ", nq)
        parts = [p.strip() for p in nq.split(" ... ") if p.strip()]
        hits = [qid for qid, row in nrows if all(p in row for p in parts)]
        if not hits:  # spacing artefacts in the source text (e.g. 'punishmentof'): compare with spaces removed
            hits = [qid + "(nospace)" for qid, row in nrows if all(p.replace(" ", "") in row.replace(" ", "") for p in parts)]
        if hits:
            print(f"OK\t{','.join(hits[:3])}\t{q[:90]}")
        elif len(nq.split()) <= 3 and nq in nrec:
            print(f"TERM\t(in RECORD)\t{q[:90]}")
        else:
            bad += 1
            print(f"FAIL\t-\t{q[:120]}")
    print(f"# {len(quotes)} quotations, {bad} not found in RECORD §3 -> {'FAIL' if bad else 'PASS'}")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
