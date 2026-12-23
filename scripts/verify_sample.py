#!/usr/bin/env python3
"""Pick N random claims from the record and print the full trace chain for each, so anyone can
check them end to end:  claim id -> RECORD statement + strength -> source ids -> evidence-log row
(URL, archive snapshot, access date, sha256, archive status) -> quotations in RECORD §3 for that claim.

Usage (from the repository root or anywhere else):
  python3 -I scripts/verify_sample.py [N | --n N] [--seed S] [--ids F-CL04,F-DC11]
        [--fetch [COPIES_DIR]] [--record record/RECORD.md] [--log data/evidence-log.tsv]

  N, --n     number of claims (default 20), drawn from all F-ids with status OK
  --seed     random seed (default: none, so every run differs; print shows the seed used)
  --ids      trace these claim ids instead of a random draw
  --fetch    download each source's Wayback raw copy into COPIES_DIR (default: ./copies;
             one request / 3 s) and report whether its sha256 equals the logged one; also checks
             the claim's quotations (uses quotecheck_gz.py, same folder).
             Pages that are Wayback error or rate-limit pages ("Too Many Requests", HTTP 429,
             "has not archived that URL") are detected, retried twice with back-off, and then
             reported as "no copy" instead of being hashed.

What a hash match means: the logged sha256 identifies the exact copy that was read. Where
archive_status says "hash = Wayback raw copy", your download of the same raw capture should
match. Otherwise the hash is of the live page; a Wayback replay of a dynamic news page will usually
differ byte for byte (ads, scripts, timestamps) even when the article text is the same. A
mismatch is therefore not evidence of tampering: compare the text (the quotation check does).

The script never decides whether a claim is TRUE: it shows you where to look. Read the archived
source and judge whether it supports the statement at the stated strength.
Licence: MIT.
"""
import csv, os, random, re, sys
csv.field_size_limit(10**9)
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)

def arg(name, default=None):
    if name not in sys.argv:
        return default
    i = sys.argv.index(name)
    nxt = sys.argv[i + 1] if i + 1 < len(sys.argv) else None
    if nxt is None or nxt.startswith('--'):
        return '' if default is None else default   # flag given without a value
    return nxt

BAD_MARKERS = (b'Too Many Requests', b'has not archived that URL', b'429 Too Many', b'Wayback Machine has not archived',
               b'<title>Wayback Machine</title>', b'Hrm.')

def looks_bad(b):
    head = b[:3000]
    return len(b) < 200 or any(x in head for x in BAD_MARKERS)

def main():
    if '--help' in sys.argv or '-h' in sys.argv:
        print(__doc__); return
    root = os.path.dirname(HERE)
    tally = dict(claims=0, sources=0, fetched=0, hash_match=0, hash_differs=0, no_copy=0,
                 q_match=0, q_fuzzy=0, q_notfound=0, q_table=0, q_unchecked=0)
    rec_f = arg('--record', os.path.join(root, 'record', 'RECORD.md'))
    log_f = arg('--log', os.path.join(root, 'data', 'evidence-log.tsv'))
    rec = open(rec_f, encoding='utf8').read()
    log = {r['src_id']: r for r in csv.DictReader(open(log_f, encoding='utf8'), delimiter='\t')}
    F = {}
    for m in re.finditer(r'### (F-[A-Z]+\d+)  \[([A-Z-]+)\]\n(.*?)(?=\n### |\n## )', rec, re.S):
        body = m.group(3)
        g = lambda k: (re.search(r'- \*\*' + k + r':\*\* ([^\n]*)', body) or [None, ''])[1]
        F[m.group(1)] = dict(status=m.group(2), stmt=g('Statement'), strength=g('Strength'), sources=g('Sources'),
                             notes=re.findall(r'- \*\*(?:Freeze note|v1\.[12][^*]*):\*\* ([^\n]*)', body))
    Q = {}
    for m in re.finditer(r'^\| (Q-[A-Z]+\d+-\d+) \| (F-[A-Z]+\d+) \| (.*) \| ([^|]*) \|$', rec, re.M):
        Q.setdefault(m.group(2), []).append((m.group(1), m.group(3), m.group(4)))
    S2Q = {}
    for m in re.finditer(r'^\| (Q-(?:PD|V|W|R)\d+) \| (.*?) \| ([^|]*) \|', rec, re.M):
        for s in re.findall(r'S-\d{3}', m.group(3)):
            S2Q.setdefault(s, []).append((m.group(1), m.group(2), 'section 3a/3c'))
    n = int(arg('--n', '') or next((a for a in sys.argv[1:] if a.isdigit()), 20))
    if arg('--ids'):
        ids = arg('--ids').split(',')
    else:
        seed = int(arg('--seed', random.randrange(10**6)))
        pool = sorted(k for k, v in F.items() if v['status'] == 'OK')
        ids = sorted(random.Random(seed).sample(pool, min(n, len(pool))))
        print(f'# {len(ids)} random claims of {len(pool)} usable (status OK); seed {seed}\n')
    fetch_dir = arg('--fetch')
    if fetch_dir == '':
        fetch_dir = 'copies'
    if fetch_dir:
        import quotecheck_gz as qc
        import hashlib, subprocess, time
        os.makedirs(fetch_dir, exist_ok=True)
    for fid in ids:
        f = F.get(fid)
        if not f: print(f'## {fid}: not in record\n'); continue
        tally['claims'] += 1
        print(f'## {fid}  [{f["status"]}]')
        print(f'- statement: {f["stmt"]}')
        print(f'- strength:  {f["strength"]}')
        for x in f['notes']: print(f'- note:      {x[:400]}')
        sids = re.findall(r'S-\d{3}', f['sources'])
        if not sids: print(f'- sources:   {f["sources"]}  (no S-id: synthesis or author statement)')
        texts = []
        for s in sids:
            r = log.get(s)
            if not r: print(f'  - {s}: NOT IN EVIDENCE LOG'); continue
            tally['sources'] += 1
            print(f'  - {s} | {r["publisher"]} | {r["title"][:90]}')
            print(f'      url:      {r["url"]}')
            print(f'      snapshot: {r["archive_url"] or "(none)"}   status: {r["archive_status"]}')
            print(f'      accessed: {r["access_date_utc"]}   sha256: {r["sha256_of_copy_read"] or "(none)"}')
            if fetch_dir:
                p = os.path.join(fetch_dir, s)
                m = re.match(r'https?://web\.archive\.org/web/(\d+)[a-z_]*/(.*)', r['archive_url'] or '')
                if os.path.exists(p) and looks_bad(open(p, 'rb').read()):
                    os.remove(p)
                for attempt in range(3):
                    if os.path.exists(p) or not m:
                        break
                    subprocess.run(['curl', '-sL', '-m', '300', '-o', p, f'https://web.archive.org/web/{m.group(1)}id_/{m.group(2)}'])
                    time.sleep(3 + 20 * attempt)
                    if os.path.exists(p) and looks_bad(open(p, 'rb').read()):
                        os.remove(p); time.sleep(30 * (attempt + 1))
                if os.path.exists(p) and os.path.getsize(p):
                    b = open(p, 'rb').read(); raw = qc.dec(b)
                    ok = r['sha256_of_copy_read'] in (hashlib.sha256(b).hexdigest(), hashlib.sha256(raw).hexdigest())
                    hashed_raw = 'Wayback raw copy' in (r.get('archive_status') or '')
                    tally['fetched'] += 1; tally['hash_match' if ok else 'hash_differs'] += 1
                    print(f'      fetched:  {"sha256 MATCHES the log" if ok else ("sha256 differs from a logged Wayback-raw hash: re-download, then report it" if hashed_raw else "sha256 differs: expected for a live-page hash vs a Wayback replay; compare the text")}')
                    texts.append(qc.text_of(raw))
                else:
                    tally['no_copy'] += 1
                    print('      fetched:  no copy (no snapshot, download failed, or Wayback returned an error/rate-limit page)')
        extra = [x for s in sids for x in S2Q.get(s, []) if x[0].startswith(('Q-V', 'Q-W', 'Q-R', 'Q-PD'))]
        for qid, q, chk in Q.get(fid, []) + extra[:6]:
            line = f'  - quote {qid}: "{q[:200]}"  [record check: {chk.strip()[:160]}]'
            is_table = ('TABLE DATA' in chk.upper()) or ('Table P' in q)
            if is_table:
                tally['q_table'] += 1
                line += '  -> table data: not checkable by automatic text match (digit grouping differs); compare the cited table by eye'
            elif fetch_dir and texts:
                ex, sc = qc.check(q.split(' — EN')[0], texts)
                tally['q_match' if ex else ('q_fuzzy' if sc >= 0.6 else 'q_notfound')] += 1
                line += f'  -> your copies: {"MATCH" if ex else ("Y %.2f" % sc if sc >= 0.6 else "not found %.2f" % sc)}'
            else:
                tally['q_unchecked'] += 1
            print(line)
        print()
    print('Verdict is yours: open each snapshot and judge whether it supports the statement at the stated strength.')
    print(f"SUMMARY: {tally['claims']} claims; {tally['sources']} source rows; "
          + (f"fetched {tally['fetched']} (sha256 match {tally['hash_match']}, differs {tally['hash_differs']}), no copy {tally['no_copy']}; "
             f"quotes: MATCH {tally['q_match']}, fuzzy {tally['q_fuzzy']}, not found {tally['q_notfound']}, table data {tally['q_table']}"
             if fetch_dir else f"quotes listed {tally['q_unchecked'] + tally['q_table']} (run with --fetch to check them; table-data rows {tally['q_table']})"))

if __name__ == '__main__':
    main()
