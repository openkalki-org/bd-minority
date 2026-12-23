#!/usr/bin/env python3
"""Check every quotation in the record (RECORD.md §3a, §3b, §3c) against copies of the cited sources.

Usage:
  python3 -I scripts/quotecheck_gz.py record/RECORD.md data/evidence-log.tsv COPIES_DIR [--fetch] [--out results.tsv]

  COPIES_DIR  folder of source copies named by source id (e.g. COPIES_DIR/S-067). With --fetch, any missing
              copy is downloaded from its Wayback snapshot in raw form (".../web/<timestamp>id_/<url>"),
              politely (one request every 3 s). Copies are decoded whatever their compression (gzip, possibly
              double, or brotli if the 'brotli' module is installed) and PDFs are read with `pdftotext` (poppler).

For each source the script reports whether the sha256 of your copy equals the sha256 in the evidence log
("sha-match") or not ("hash differs" — normal for dynamic web pages: the page changed or the archive
re-encoded it; the quote check still runs on your copy). Rows that cite only unhashed or bot-blocked
sources cannot be checked automatically; the evidence log says why.

Match rule: the quotation (normalised for case, curly quotes, dashes and whitespace; "…" splits it into
parts) appears verbatim, or at least 60 % of its 4-word shingles appear. Bengali quotations are checked
on the Bengali text only (translations are ours).
Licence: MIT.
"""
import csv, gzip, hashlib, html, os, re, subprocess, sys, time, unicodedata
csv.field_size_limit(10**9)

def dec(b):
    try:
        import brotli
    except ImportError:
        brotli = None
    for _ in range(3):
        if b[:2] == b'\x1f\x8b':
            try: b = gzip.decompress(b); continue
            except Exception: break
        if brotli and b[:1] not in (b'<', b'%', b'{', b'\xef', b' ', b'\n', b'\r', b'\t'):
            try: b = brotli.decompress(b); continue
            except Exception: pass
        break
    return b

def norm(t):
    t = unicodedata.normalize('NFC', t)
    for a, b in (('’', "'"), ('‘', "'"), ('“', '"'), ('”', '"'), ('–', '-'), ('—', '-'), ('\xa0', ' '), ('\\"', '"'), ('\\n', ' '), ('‌', ''), ('‍', '')):
        t = t.replace(a, b)
    return re.sub(r'\s+', ' ', t).lower()

def text_of(raw):
    if raw[:4] == b'%PDF':
        out = ''
        for mode in ('-layout', '-raw'):
            p = subprocess.run(['pdftotext', mode, '-', '-'], input=raw, capture_output=True)
            out += ' \n ' + p.stdout.decode('utf8', 'ignore')
        return norm(out)
    if raw[:2] in (b'\xfe\xff', b'\xff\xfe'):  # UTF-16 pages (e.g. bdlaws.minlaw.gov.bd)
        raw = raw.decode('utf-16', 'ignore').encode('utf8')
    t = raw.decode('utf8', 'ignore')
    t2 = re.sub(r'\\u([0-9a-fA-F]{4})', lambda m: chr(int(m.group(1), 16)), t)
    t = re.sub(r'(?is)<(script|style)[^>]*>.*?</\1>', ' ', t)
    t = html.unescape(html.unescape(re.sub(r'<[^>]+>', ' ', t))) + ' \n ' + html.unescape(re.sub(r'<[^>]+>', ' ', t2))
    return norm(t)

def check(phrase, texts):
    nf = norm(phrase).strip(' .,;:"\'')
    parts = [p.strip(' .,;:"\'') for p in re.split(r'\.\.\.|…|\[[^\]]*\]', nf) if len(p.strip()) > 3]
    best, exact = 0.0, False
    ws = re.findall(r'\w+', nf)
    for t in texts:
        if parts and all(p in t for p in parts): exact = True
        tw = ' '.join(re.findall(r'\w+', t))
        if len(ws) >= 4:
            sh = [' '.join(ws[i:i + 4]) for i in range(len(ws) - 3)]
            best = max(best, sum(1 for x in sh if x in tw) / len(sh))
        elif ws and ' '.join(ws) in tw:
            best = 1.0
    return exact, round(best, 2)

def quotes(rec):
    """yield (section, qid, [S-ids], text) for §3a, §3b, §3c"""
    src = {}
    for m in re.finditer(r'### (F-[A-Z]+\d+)  \[[A-Z-]+\]\n(.*?)(?=\n### |\n## )', rec, re.S):
        s = re.search(r'- \*\*Sources:\*\* ([^\n]*)', m.group(2))
        src[m.group(1)] = re.findall(r'S-\d{3}', s.group(1)) if s else []
    def sec(a, b):
        i = rec.find(a); j = rec.find(b, i + 1) if b else -1
        return rec[i:j] if i >= 0 else ''
    for m in re.finditer(r'^\| (Q-PD\d+) \| (.*?) \| (.*?) \| (.*?) \| (.*?) \|$', sec('### 3a ', '### 3b '), re.M):
        q = re.search(r'"(.+?)"(?=\s*(?:\(|—|$))', m.group(2)); q = q.group(1) if q else m.group(2)
        yield '3a', m.group(1), re.findall(r'S-\d{3}', m.group(3)), re.sub(r'\s*\(table:.*$', '', q)
    NOTE = re.compile(r'\((?:AI )?translation[^)]*\)|\(search[^)]*\)|\(page[^)]*\)|\(art [^)]*\)|\(Wikipedia[^)]*\)|\(PDF printed[^)]*\)?|\(v1\.0 note[^)]*\)?')
    for m in re.finditer(r'^\| (Q-[A-Z]+\d+-\d+) \| (F-[A-Z]+\d+) \| (.*) \| ([^|]*) \|$', sec('### 3b ', '### 3c '), re.M):
        q = NOTE.sub(' ', m.group(3).split(' — EN')[0]).strip()
        if len(m.group(3)) >= 255: q = q.rsplit(' ', 1)[0]
        yield '3b', m.group(1), src.get(m.group(2), []), q.strip().strip("'\"‘’“”")
    for m in re.finditer(r'^\| (Q-[VW]\d+) \| (.*?) \| (S-[\d, S-]+) \| (.*?) \| (.*?) \|$', sec('### 3c ', '## 4 '), re.M):
        yield '3c', m.group(1), re.findall(r'S-\d{3}', m.group(3)), m.group(2)

def main():
    a = [x for x in sys.argv[1:] if not x.startswith('--')]
    fetch = '--fetch' in sys.argv
    out = sys.argv[sys.argv.index('--out') + 1] if '--out' in sys.argv else None
    if out in a: a.remove(out)
    rec_f, log_f, cdir = a[:3]
    rec = open(rec_f, encoding='utf8').read()
    log = {r['src_id']: r for r in csv.DictReader(open(log_f, encoding='utf8'), delimiter='\t')}
    os.makedirs(cdir, exist_ok=True)
    cache = {}
    def copy(sid):
        if sid in cache: return cache[sid]
        f = os.path.join(cdir, sid); r = log.get(sid)
        if not os.path.exists(f) and fetch and r:
            m = re.match(r'https?://web\.archive\.org/web/(\d+)[a-z_]*/(.*)', r.get('archive_url', ''))
            if m:
                subprocess.run(['curl', '-sL', '-m', '300', '-o', f, f'https://web.archive.org/web/{m.group(1)}id_/{m.group(2)}']); time.sleep(3)
        if not os.path.exists(f) or os.path.getsize(f) == 0:
            cache[sid] = (None, 'no copy'); return cache[sid]
        b = open(f, 'rb').read(); raw = dec(b)
        want = (r or {}).get('sha256_of_copy_read', '')
        layers = {hashlib.sha256(b).hexdigest(), hashlib.sha256(raw).hexdigest()}
        if b[:2] == b'\x1f\x8b':
            try: layers.add(hashlib.sha256(gzip.decompress(b)).hexdigest())
            except Exception: pass
        cache[sid] = (text_of(raw), 'sha-match' if want in layers else 'hash differs'); return cache[sid]
    rows = []
    for sec, qid, sids, q in quotes(rec):
        texts, how = [], []
        for s in sids:
            t, h = copy(s); how.append(f'{s}:{h}')
            if t: texts.append(t)
        ex, sc = check(q, texts) if texts else (False, 0.0)
        res = 'MATCH' if ex else ('Y' if sc >= 0.6 else ('NO-COPY' if not texts else 'NOT-FOUND'))
        rows.append([sec, qid, res, sc, ' '.join(how), q[:160]])
    if out:
        with open(out, 'w', newline='', encoding='utf8') as f:
            w = csv.writer(f, delimiter='\t'); w.writerow(['section', 'qid', 'result', 'score', 'copies', 'quote']); w.writerows(rows)
    from collections import Counter
    c = Counter(r[2] for r in rows)
    for r in rows:
        if r[2] not in ('MATCH', 'Y'): print('\t'.join(map(str, r)))
    print(f"{len(rows)} quotations: " + ', '.join(f'{k} {v}' for k, v in sorted(c.items())))
    print('Note: rows marked PARAPHRASE-ONLY or TABLE DATA in RECORD §3b are expected NOT-FOUND (they are never quoted).')

if __name__ == '__main__':
    main()
