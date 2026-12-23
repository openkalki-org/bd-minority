#!/usr/bin/env python3
"""Build the PUBLIC copies of the record files from the private (frozen) originals.

Usage:
  python3 -I scripts/redact_public.py RULES.tsv PRIVATE_DIR REPO_DIR [--show-s043]

  RULES.tsv    private redaction rules (rule_id, category, type=literal|regex, pattern, replacement).
               The rules file itself names the people being protected, so it is NOT published;
               record/REDACTIONS.md lists every rule id, category, replacement and hit count.
  PRIVATE_DIR  folder holding the private RECORD.md, REF-AUDIT.tsv, data/evidence-log.tsv, data/README.md
  REPO_DIR     release repository root (extra files: review reports -> reviews/; TRANSLATION-CHECK.md and translation-check/raw/* -> translation-check/); writes record/RECORD.md, record/RECORD.sha256,
               record/REF-AUDIT.tsv, record/REDACTIONS.md, data/evidence-log.tsv, data/README.md
  --show-s043  keep the S-043 headline/URL (only if the author decides so; default: withheld)

What it does: replaces the personal names (and age/address details) of private individuals by
their role, following the privacy pass (PRIVACY-PASS.md, 18 Dec 2026). Public office-holders,
lawyers on record, the accused and the victim are kept, as are people named in UN documents.
Nothing else is changed, so every claim id, source id, URL (except the withheld ones), archive
link and sha256 in the public copy is identical to the frozen record.
Licence: MIT.
"""
import csv, hashlib, os, re, sys
csv.field_size_limit(10**9)

def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    extra = args[3:]  # optional extra files (e.g. review reports), written to REPO_DIR/reviews/<name>
    args = args[:3]
    show43 = '--show-s043' in sys.argv
    rules_f, priv, repo = args
    rules = list(csv.DictReader(open(rules_f, encoding='utf8'), delimiter='\t'))
    if show43:
        rules = [r for r in rules if not r['rule_id'].startswith('R-21')]
    files = {  # (private path, public path)
        'RECORD.md': (os.path.join(priv, 'RECORD.md'), os.path.join(repo, 'record', 'RECORD.md')),
        'REF-AUDIT.tsv': (os.path.join(priv, 'REF-AUDIT.tsv'), os.path.join(repo, 'record', 'REF-AUDIT.tsv')),
        'evidence-log.tsv': (os.path.join(priv, 'data', 'evidence-log.tsv'), os.path.join(repo, 'data', 'evidence-log.tsv')),
        'README.md (data)': (os.path.join(priv, 'data', 'README.md'), os.path.join(repo, 'data', 'README.md')),
    }
    for x in extra:
        if 'translation-check' in x.replace(os.sep, '/') or os.path.basename(x) == 'TRANSLATION-CHECK.md':
            sub = 'translation-check/raw' if '/raw/' in x.replace(os.sep, '/') else 'translation-check'
            os.makedirs(os.path.join(repo, sub), exist_ok=True)
            files[sub + '/' + os.path.basename(x)] = (x, os.path.join(repo, sub, os.path.basename(x)))
        else:
            files['reviews/' + os.path.basename(x)] = (x, os.path.join(repo, 'reviews', os.path.basename(x)))
    os.makedirs(os.path.join(repo, 'reviews'), exist_ok=True)
    # clarity rules for the review record (internal agent names and paths), applied after the privacy rules
    rules = rules + [
        {'rule_id': 'C-01', 'category': 'internal agent name (coordinator) in review files', 'type': 'regex',
         'pattern': r"(?<!Emma )\bKenny\b(?! 2026|, Emma|'s blog| byline|' from the page|'$| \(IDEA| only for| for \"no amendment)", 'replacement': 'the coordinating agent'},
        {'rule_id': 'C-02', 'category': 'internal file-system paths', 'type': 'regex',
         'pattern': r'(?<![\w.\-/:])/(?:workspace|shared|tmp|provider)/[^\s)`\'"|,]*', 'replacement': '[internal path]'},
        # v08 (22 Dec 2026): no journal has been chosen; the journal and publisher considered during drafting are not named
        # in the public copies. Bibliographic citations of articles in that journal (followed by volume/issue, 'online' or
        # 'Advance online publication') and source URLs are left unchanged.
        {'rule_id': 'V-01', 'category': 'venue considered during drafting (journal name), not bibliographic', 'type': 'regex',
         'pattern': r'Contemporary\ South\ Asia(?![\u201d"*]*[\s,.]*(?:\d|Advance|online))', 'replacement': '[journal]'},
        {'rule_id': 'V-02', 'category': 'venue considered during drafting (abbreviation)', 'type': 'regex',
         'pattern': r'\bC?C[S]A\b', 'replacement': '[journal]'},
        {'rule_id': 'V-03', 'category': 'publisher of the venue considered during drafting (name in prose; URLs unchanged)', 'type': 'regex',
         'pattern': r'T[a]ylor\ (?:&|and)\ Francis|\bT[&]F\b|\bT[&]amp;F\b', 'replacement': '[publisher]'},
        {'rule_id': 'V-04', 'category': 'old file name of the word-count script (renamed wordcount.py in this repository)', 'type': 'regex',
         'pattern': r'c[c]sa_wordcount\.py', 'replacement': 'wordcount.py'},
    ]
    counts = {r['rule_id']: {} for r in rules}
    os.makedirs(os.path.join(repo, 'record'), exist_ok=True); os.makedirs(os.path.join(repo, 'data'), exist_ok=True)
    priv_sha = hashlib.sha256(open(files['RECORD.md'][0], 'rb').read()).hexdigest()
    for name, (src, dst) in files.items():
        t = open(src, encoding='utf8').read()
        for r in rules:  # literal rules first (in file order), then regex fallbacks
            if r['type'] != 'literal': continue
            n = t.count(r['pattern']); t = t.replace(r['pattern'], r['replacement']); counts[r['rule_id']][name] = n
        for r in rules:
            if r['type'] != 'regex': continue
            t, n = re.subn(r['pattern'], r['replacement'], t); counts[r['rule_id']][name] = n
        if name == 'README.md (data)' and not show43:
            t = t.replace('One URL is withheld because its address repeats an unproven allegation about a living person; it is not used in the paper.',
                          'Two URLs are withheld (S-239, S-043) because their addresses repeat an allegation about a living person; neither is used in the paper. Reviewers may ask for them.')
        if name == 'RECORD.md':
            t = re.sub(r'\*\*RECORD (v\d+\.\d+)([^*]*?)\.\*\*', lambda m: '**RECORD %s%s — PUBLIC COPY** (personal names of private individuals replaced by roles, and the journal considered during drafting not named; see `REDACTIONS.md`; the frozen original\'s sha256 is %s).' % (m.group(1), m.group(2), priv_sha), t, count=1)  # v08: header now carries addenda
        open(dst, 'w', encoding='utf8').write(t)
    pub_sha = hashlib.sha256(open(files['RECORD.md'][1], 'rb').read()).hexdigest()
    open(os.path.join(repo, 'record', 'RECORD.sha256'), 'w').write(
        f'{pub_sha}  RECORD.md   (this public copy)\n{priv_sha}  RECORD.md   (frozen original, private; differs only by the redactions in REDACTIONS.md)\n')
    total = sum(sum(v.values()) for v in counts.values())
    L = ['# REDACTIONS — public copy of the bd-minority record', '',
         'The public files in `record/`, `data/`, `reviews/` and `translation-check/` are the frozen record and review files with the personal names (and ages and addresses) of **private individuals** replaced by their role. '
         'Rules come from the privacy pass of 18 Dec 2026: keep the accused, the victim, judges, officials, lawyers on record, NGO office-holders, scholars and people named in UN documents; '
         'replace by role the complainants, co-accused, relatives, a private lawyer not needed by name, an alleged offender outside the case and a person accused of blasphemy; '
         'never publish anything that hints at the content of the internal ISKCON allegation.', '',
         'Rules V-01 to V-03 (22 Dec 2026): no journal has yet been chosen for the journal version, so the journal and publisher considered during drafting are written as `[journal]` and `[publisher]` in prose. Bibliographic citations of articles published in that journal, and source URLs, are unchanged.', '',
         f'- Frozen original RECORD.md sha256: `{priv_sha}` (private).',
         f'- This public RECORD.md sha256: `{pub_sha}`.',
         f'- S-043 headline and URL: {"shown (author decision)" if show43 else "**withheld** (default; author decision pending). The fact it supports (F-DC21) also rests on Amnesty S-019."}',
         '- Every claim id, source id, archive link and sha256 is unchanged. Hashes in the evidence log refer to the original source pages, which may themselves name these people; we do not.',
         '- The rules file names the people it protects, so it is not published. Reviewers can ask the author to see it.', '',
         f'Total replacements: **{total}**.', '',
         '| rule | category | replacement | RECORD.md | REF-AUDIT.tsv | evidence-log.tsv | data README | review files | translation check |', '|---|---|---|---|---|---|---|---|---|']
    for r in rules:
        c = counts[r['rule_id']]
        L.append(f"| {r['rule_id']} | {r['category']} | `{r['replacement']}` | {c.get('RECORD.md', 0)} | {c.get('REF-AUDIT.tsv', 0)} | {c.get('evidence-log.tsv', 0)} | {c.get('README.md (data)', 0)} | {sum(v for k, v in c.items() if k.startswith('reviews/'))} | {sum(v for k, v in c.items() if k.startswith('translation-check'))} |")
    open(os.path.join(repo, 'record', 'REDACTIONS.md'), 'w', encoding='utf8').write('\n'.join(L) + '\n')
    print('public copies written; replacements:', total, '; public RECORD sha256', pub_sha)

if __name__ == '__main__':
    main()
