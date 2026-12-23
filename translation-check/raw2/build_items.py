# PUBLIC COPY: personal names replaced; the unredacted version (needed for the verbatim-substring check of P2, P2-ctx, Q3-ctx) is kept privately in record-support/.
import json,unicodedata,hashlib,sys,re,html
D='[internal path]'
def txt(fn):
    b=open(D+fn,'rb').read()
    import gzip
    if b[:2]==b'\x1f\x8b': b=gzip.decompress(b)
    return unicodedata.normalize('NFC',html.unescape(b.decode('utf-8','replace')))
src={'S-156':('sam.html','https://samakal.com/bangladesh/article/269971/','https://web.archive.org/web/20260924234314/https://samakal.com/bangladesh/article/269971','https://web.archive.org/web/20260924234314id_/https://samakal.com/bangladesh/article/269971'),
     'S-183':('pa2024a.live.html','https://www.prothomalo.com/bangladesh/district/jp9q1zmewi','https://web.archive.org/web/20261218000531/https://www.prothomalo.com/bangladesh/district/jp9q1zmewi','https://www.prothomalo.com/bangladesh/district/jp9q1zmewi'),
     'S-189':('pa2026a.live.html','https://www.prothomalo.com/bangladesh/district/yo1e860cwt','https://web.archive.org/web/20261218000409/https://www.prothomalo.com/bangladesh/district/yo1e860cwt','https://www.prothomalo.com/bangladesh/district/yo1e860cwt')}
rec={'S-156':'70e63dc43f66ab61b122dcf39553383aedbb2f9b5c3d06544acbd2e6e6f7c7af','S-183':'22560f70216a220eb006c2cb7478743a66e1bdb6da550aa01037fd2997482857','S-189':'49905cb1180755e76289eb67c2f4946658fe45c5c0ee8547e59aae6b94291761'}
items=[
 ('P1','S-156','সমকাল ২১ জেলার ৯৮১ অভিযোগের ২৯৬টির তথ্যানুসন্ধান কর ১৩৫টিতে সাম্প্রদায়িক সহিংসতার সত্যতা পেয়েছে। মন্দির দখল, হামলাসহ ৩৮ অভিযোগের সত্যতা মেলেনি। বাকি ১২৩ ঘটনা রাজনৈতিক বিরোধে হয়েছে। আক্রান্তরা আওয়ামী লীগের পদধারী নেতা।',{}),
 ('P1-sel-a','S-156','ঐক্য পরিষদের পরিসংখ্যান অনুযায়ী, পঞ্চগড়ে ৮৭টি সাম্প্রদায়িক সহিংসতার ঘটনা ঘটেছে। সমকাল ১০টি ঘটনার অনুসন্ধান করেছে।',{}),
 ('P1-sel-b','S-156','ঐক্য পরিষদের তালিকা অনুযায়ী লালমনিরহাটে ৪৪টি হামলা হয়েছে। সমকাল ১০টি ঘটনা অনুসন্ধান করেছে।',{}),
 ('P1-sel-c','S-156','বগুড়ায় ৪২টি ঘটনা রয়েছে তালিকায়। সমকাল সব অনুসন্ধান করে ২৯ ঘটনার সত্যতা পেয়েছে।',{}),
 ('P1-sel-d','S-156','চট্টগ্রামের ১৩ ঘটনার সবক’টির অনুসন্ধান করে দুটির সত্যতা পেয়েছে সমকাল।',{}),
 ('P2-ctx','S-156','সাম্প্রদায়িক সহিংসতার ব্যাখ্যা কী, তা ঐক্য পরিষদের তথ্য সংগ্রহ ও মনিটরিং সেলের সদস্য সচিব [নাম-গ] কাছে জানতে চেয়েছিল সমকাল।',{'[নাম-গ]':'[নাম]-এর'}),
 ('P2','S-156','আওয়ামী লীগের আক্রান্ত মুসলমান নেতাকর্মীর নাম তালিকায় নেই কেন? হিন্দু নেতাকর্মী আক্রান্ত হওয়াই কী সংখ্যালঘু নির্যাতন– এসব প্রশ্নে [নাম] বলেন, ‘সরকার তদন্ত করুক। একটি সাম্প্রদায়িক সহিংসতাও তো গ্রহণযোগ্য নয়।’',{'[নাম]':'[নাম]'}),
 ('Q1','S-156','সরকার তদন্ত করুক',{}),
 ('Q2','S-183','কেউ যদি আমাদের উৎখাত করে শান্তিতে থাকার চেষ্টা করেন, তাহলে এ ভূমি আফগানিস্তান হবে, সিরিয়া হবে।',{}),
 ('Q3','S-189','ঘটনার উসকানিদাতা হিসেবে',{}),
 ('Q3-sent','S-189','ঘটনার উসকানিদাতা হিসেবে চিন্ময়কে এই মামলার আসামি করা হয়।',{}),
 ('Q3-ctx','S-189','আদালত সূত্র জানায়, সাইফুল হত্যার আসামিদের মধ্যে [নাম ১], [নাম ২] ও [নাম ৩] আদালতে স্বীকারোক্তিমূলক জবানবন্দি দিয়েছেন।',{'[নাম ১]':'[নাম ১]','[নাম ২]':'[নাম ২]','[নাম ৩]':'[নাম ৩]'}),
]
out={'built_utc':__import__('datetime').datetime.utcnow().strftime('%Y-%m-%dT%H:%M:%SZ'),'sources':{},'items':[]}
T={}
for k,(fn,url,arch,fetched) in src.items():
    b=open(D+fn,'rb').read(); h=hashlib.sha256(b).hexdigest()
    out['sources'][k]={'record_url':url,'archive_url':arch,'copy_fetched_from':fetched,'file':fn,'bytes':len(b),'sha256_now':h,'sha256_record':rec[k],'match':h==rec[k]}
    T[k]=txt(fn)
for iid,s,bn,red in items:
    bn=unicodedata.normalize('NFC',bn); ok=bn in T[s]
    r=bn
    for a,b in red.items(): r=r.replace(a,b)
    out['items'].append({'id':iid,'source':s,'bn_exact':bn if not red else '(contains private/role-holder names; redacted form sent; exact string verified in copy)','verbatim_in_copy':ok,'bn_sent':r,'bn_sent_sha256':hashlib.sha256(r.encode()).hexdigest(),'redactions':len(red)})
    print(iid,ok)
json.dump(out,open('items2.json','w'),ensure_ascii=False,indent=1)
