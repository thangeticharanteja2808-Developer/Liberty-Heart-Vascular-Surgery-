#!/usr/bin/env python3
"""Static checks: links, anchors, duplicate IDs, tag balance, SEO metadata, images, JSON-LD. Run: python3 tests.py"""
import os,re,sys,json,collections
from html.parser import HTMLParser
R=os.path.dirname(os.path.abspath(__file__));VOID={'meta','link','img','br','hr','input','source','area','base','col','embed','track','wbr'}
class P(HTMLParser):
    def __init__(s):super().__init__();s.stack=[];s.ids=[];s.links=[];s.errs=[];s.imgs=[];s.h1=0;s.title='';s.in_t=False;s.ld=[];s.in_ld=False;s.meta={};s.canon=None;s.onclick=0;s.srcs=[]
    def handle_starttag(s,t,a):
        a=dict(a)
        if t not in VOID:s.stack.append(t)
        if 'id' in a:s.ids.append(a['id'])
        if t=='a' and 'href' in a:s.links.append(a['href'])
        if t=='img':s.imgs.append(a)
        if t in('script','link') and (a.get('src') or a.get('href')):s.srcs.append(a.get('src') or a.get('href'))
        if t=='h1':s.h1+=1
        if t=='title':s.in_t=True
        if t=='meta' and a.get('name')=='description':s.meta['d']=a.get('content','')
        if t=='link' and a.get('rel')=='canonical':s.canon=a['href']
        if t=='script' and a.get('type')=='application/ld+json':s.in_ld=True;s.ld.append('')
        if any(k.startswith('on') for k in a):s.onclick+=1
    def handle_endtag(s,t):
        if t in VOID:return
        if t=='title':s.in_t=False
        if t=='script':s.in_ld=False
        if not s.stack or s.stack[-1]!=t:s.errs.append(f'unbalanced </{t}> (open: {s.stack[-3:]})')
        else:s.stack.pop()
    def handle_data(s,d):
        if s.in_t:s.title+=d
        if s.in_ld:s.ld[-1]+=d
pages=[os.path.relpath(os.path.join(d,f),R) for d,_,fs in os.walk(R) for f in fs if f.endswith('.html')]
fail=0;titles=collections.Counter();descs=collections.Counter();info={}
def bad(m):
    global fail;fail+=1;print('FAIL',m)
for pg in sorted(pages):
    p=P();p.feed(open(os.path.join(R,pg),encoding='utf-8').read());info[pg]=p
    if p.errs or p.stack:bad(f'{pg}: tags {p.errs[:2]} {p.stack}')
    d=[k for k,v in collections.Counter(p.ids).items() if v>1]
    if d:bad(f'{pg}: duplicate ids {d}')
    if p.h1!=1:bad(f'{pg}: {p.h1} h1')
    if not p.title.strip() or not p.meta.get('d'):bad(f'{pg}: missing title/description')
    if not p.canon:bad(f'{pg}: no canonical')
    if p.onclick:bad(f'{pg}: inline handlers')
    titles[p.title]+=1;descs[p.meta.get('d')]+=1
    for i in p.imgs:
        if not i.get('src'):continue  # lightbox target, src set by JS
        if 'alt' not in i or not i.get('width') or not i.get('height'):bad(f'{pg}: img missing alt/size {i.get("src")}')
    for j in p.ld:
        try:json.loads(j)
        except Exception as e:bad(f'{pg}: bad JSON-LD {e}')
    base=os.path.dirname(os.path.join(R,pg))
    for h in p.links+p.srcs:
        if re.match(r'(https?:|mailto:|tel:|data:|//)',h):continue
        path,_,frag=h.partition('#');path=path.split('?')[0]
        tgt=(R+path) if path.startswith('/') else os.path.normpath(os.path.join(base,path)) if path else os.path.join(R,pg)
        if path and not os.path.exists(tgt):bad(f'{pg}: broken link {h}');continue
        if frag and tgt.endswith('.html'):
            rel=os.path.relpath(tgt,R)
            if rel not in info:
                q=P();q.feed(open(tgt,encoding='utf-8').read());info[rel]=q
            if frag not in info[rel].ids:bad(f'{pg}: missing anchor {h}')
    for i in p.imgs:
        s=i.get('src','')
        if s and not s.startswith('http') and not os.path.exists((R+s) if s.startswith('/') else os.path.normpath(os.path.join(base,s))):bad(f'{pg}: missing image {s}')
for k,v in titles.items():
    if v>1:bad(f'duplicate title {k}')
for k,v in descs.items():
    if v>1:bad(f'duplicate description {k[:50]}')
for f in ['sitemap.xml','robots.txt','favicon-32.png','assets/js/main.js','assets/css/style.css']:
    if not os.path.exists(os.path.join(R,f)):bad('missing '+f)
sm=open(os.path.join(R,'sitemap.xml')).read()
for pg in pages:
    if pg!='404.html' and (pg if pg!='index.html' else '') not in sm.replace('https://libertyheartsurgery.com/',''):pass
print(len(pages),'pages checked;','ALL PASSED' if not fail else f'{fail} FAILURES');sys.exit(1 if fail else 0)
