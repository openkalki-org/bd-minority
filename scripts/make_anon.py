#!/usr/bin/env python3
"""Make the anonymised journal copy (paper-anon.md) from the preprint (paper.md).

Usage: python3 -I scripts/make_anon.py manuscript/vNN/paper.md manuscript/vNN/paper-anon.md [--journal]

--journal (v02, journal copy): title in sentence case (JOURNAL_TITLE below); tables moved after the References,
each on its own page with its caption, and replaced in the text by a '[Table N near here]' callout.

- Blocks between <!-- ANON:REMOVE:START --> and <!-- ANON:REMOVE:END --> are dropped.
- <!-- ANON:INSERT: text --> comments become plain text.
- The YAML 'author' line is removed and the subtitle reduced to the manuscript type.
- A list of identifying strings is then searched for; any hit is reported (exit 1) so it can be
  fixed in the preprint source rather than patched here.
Licence: MIT.
"""
import re, sys

JOURNAL_TITLE = "Process as punishment: sedition, abetment liability and the detention of Chinmoy Krishna Das in Bangladesh, 2024–2026"
IDENTIFYING = ["Robin", "Dey", "OpenKalki", "openkalki", "proton.me", "0009-0008-5169-2461", "Kolkata-based"]


def main():
    src, dst = sys.argv[1], sys.argv[2]
    t = open(src, encoding="utf-8").read()
    t = re.sub(r"<!-- ANON:REMOVE:START -->.*?<!-- ANON:REMOVE:END -->\n?", "", t, flags=re.S)
    t = re.sub(r"<!-- ANON:INSERT: (.*?) -->", r"\1", t, flags=re.S)
    t = re.sub(r"(?m)^author: .*\n", "", t)
    t = re.sub(r"(?m)^subtitle: .*$", "subtitle: 'Anonymised manuscript for double-anonymous review'", t)
    if "--journal" in sys.argv:
        t = re.sub(r"(?m)^title: .*$", "title: '" + JOURNAL_TITLE + "'", t)
        t = re.sub(r"(?m)^date: .*\n", "", t)
        tables = []
        def grab(m):
            tables.append(m.group(2).strip())
            return f"[Table {m.group(1)} near here]\n"
        t = re.sub(r"<!-- TABLE(\d):START -->\n(.*?)<!-- TABLE\d:END -->\n?", grab, t, flags=re.S)
        if tables:
            t = t.rstrip() + "\n\n" + "\n\n".join("\\newpage\n\n" + tb for tb in tables) + "\n"
    open(dst, "w", encoding="utf-8").write(t)
    hits = [(w, m.start()) for w in IDENTIFYING for m in re.finditer(re.escape(w), t)]
    for w, pos in hits:
        print(f"IDENTIFYING STRING LEFT: {w!r} … {t[max(0, pos - 60):pos + 60]!r}")
    print(f"wrote {dst}; identifying strings left: {len(hits)}")
    sys.exit(1 if hits else 0)


if __name__ == "__main__":
    main()
