import json,sys,time,urllib.parse,urllib.request,datetime
I=[{'id':i['id'],'bn':i['bn_sent']} for i in json.load(open('items2.json'))['items']]
UA={'User-Agent':'Mozilla/5.0'}
def get(url):
    r=urllib.request.Request(url,headers=UA)
    with urllib.request.urlopen(r,timeout=40) as f: return f.status,f.read().decode('utf-8','replace')
svc={
 'google_clients5':lambda q:'https://clients5.google.com/translate_a/t?client=dict-chrome-ex&sl=bn&tl=en&q='+urllib.parse.quote(q),
 'mymemory':lambda q:'https://api.mymemory.translated.net/get?langpair=bn|en&q='+urllib.parse.quote(q),
 'duckduckgo_via_mozhi':lambda q:'https://mozhi.pussthecat.org/api/translate?engine=duckduckgo&from=bn&to=en&text='+urllib.parse.quote(q),
 'yandex_via_mozhi':lambda q:'https://mozhi.pussthecat.org/api/translate?engine=yandex&from=bn&to=en&text='+urllib.parse.quote(q),
}
def parse(s,raw):
    try: j=json.loads(raw)
    except Exception: return None
    if s=='google_clients5': return j[0] if isinstance(j[0],str) else j[0][0]
    if s=='mymemory': return j['responseData']['translatedText']
    return j.get('translated-text')
out=[]
for it in I:
    for s,f in svc.items():
        url=f(it['bn']); t=datetime.datetime.utcnow().strftime('%Y-%m-%dT%H:%M:%SZ')
        for attempt in range(3):
            try: st,raw=get(url); break
            except Exception as e: st,raw=getattr(e,'code',None),str(e); time.sleep(5)
        rec={'id':it['id'],'service':s,'endpoint':url.split('?')[0],'utc':t,'http':st,'input':it['bn'],'raw':raw,'output':parse(s,raw)}
        out.append(rec); print(it['id'],s,st,rec['output'],flush=True)
        time.sleep(1.5)
json.dump(out,open('mt_raw2.json','w'),ensure_ascii=False,indent=1)
