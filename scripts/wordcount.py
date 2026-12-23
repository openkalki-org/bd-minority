#!/usr/bin/env python3
"""Word count (journal rule): abstract + main text + notes + tables (references excluded).
Usage: python3 -I wordcount.py paper.md [--paras]
Words = whitespace tokens containing at least one letter or digit (Word-like count).
Markdown markup, HTML comments, table pipes/separator rows are stripped.
"""
import re, sys
src = open(sys.argv[1], encoding='utf8').read()
src = re.sub(r'^---\n.*?\n---\n', '', src, flags=re.S)           # YAML
src = re.sub(r'<!--.*?-->', '', src, flags=re.S)                  # comments / ANON markers
def words(t):
    t = re.sub(r'\[\^[^\]]+\]', '', t)                           # footnote refs
    t = re.sub(r'[*_`#>|]', ' ', t)
    return [w for w in t.split() if re.search(r'\w', w)]
# split into sections on '## '
parts = re.split(r'^## ', src, flags=re.M)
head = parts[0]; secs = {}
order = []
for p in parts[1:]:
    title, _, body = p.partition('\n'); secs[title.strip()] = body; order.append(title.strip())
notes, tables, main, abstract, decl, kw = [], [], [], [], [], []
paras = []
for t in order:
    body = secs[t]
    if t.startswith('References') or t.startswith('Sources cited'):
        continue
    lines = body.split('\n')
    cur = []
    for ln in lines:
        if re.match(r'^\[\^[^\]]+\]:', ln):
            notes.append(ln.split(':',1)[1]); paras.append(('note '+ln.split(']')[0][2:], len(words(ln.split(':',1)[1])), ln[:60])); continue
        if ln.startswith('|'):
            if re.match(r'^\|[\s|:-]+\|$', ln.strip()): continue
            tables.append(ln); continue
        if ln.startswith('**Table'):
            tables.append(ln); continue
        if ln.startswith('**Keywords'):
            kw.append(ln); continue
        if t.startswith('Abstract'): abstract.append(ln)
        elif re.match(r'^\d', t): main.append(ln)
        else: decl.append(ln)
        if ln.strip() and (re.match(r'^\d', t) or t.startswith('Abstract')):
            paras.append((t.split()[0], len(words(ln)), ln[:60]))
    if re.match(r'^\d', t): main.append(t)   # heading words
c = lambda L: len(words('\n'.join(L)))
A, M, N, T, D, K = c(abstract), c(main), c(notes), c(tables), c(decl), c(kw)
print(f"abstract {A}\nkeywords {K}\nmain text (§1–9 incl. headings, in-text citations) {M}\nnotes {N}\ntables (captions+cells) {T}\nback matter declarations (data, funding, ack, licence, COI) {D}")
print(f"WORD COUNT (abstract+main+notes+tables) = {A+M+N+T}")
print(f"conservative (+keywords +declarations) = {A+M+N+T+K+D}")
if '--paras' in sys.argv:
    sec=None; i=0
    for s,n,first in paras:
        if s!=sec: sec=s; i=0
        i+=1
        print(f"{s}\tP{i}\t{n}\t{first}")
