"""Rebuilds ../site/states.json and court/cabinet rosters from raw files in a folder (argv[1])."""
import re,json,sys,yaml
D=sys.argv[1]+'/'
OUT=sys.argv[2]
rd=lambda n:open(D+n,encoding='utf8').read()
ST="Alabama AL,Alaska AK,Arizona AZ,Arkansas AR,California CA,Colorado CO,Connecticut CT,Delaware DE,Florida FL,Georgia GA,Hawaii HI,Idaho ID,Illinois IL,Indiana IN,Iowa IA,Kansas KS,Kentucky KY,Louisiana LA,Maine ME,Maryland MD,Massachusetts MA,Michigan MI,Minnesota MN,Mississippi MS,Missouri MO,Montana MT,Nebraska NE,Nevada NV,New Hampshire NH,New Jersey NJ,New Mexico NM,New York NY,North Carolina NC,North Dakota ND,Ohio OH,Oklahoma OK,Oregon OR,Pennsylvania PA,Rhode Island RI,South Carolina SC,South Dakota SD,Tennessee TN,Texas TX,Utah UT,Vermont VT,Virginia VA,Washington WA,West Virginia WV,Wisconsin WI,Wyoming WY"
S={x.rsplit(' ',1)[0]:x.rsplit(' ',1)[1] for x in ST.split(',')}
def clean(t):
    t=re.sub(r'<!--.*?-->','',t,flags=re.S)
    t=re.sub(r'<ref[^>]*/>','',t);t=re.sub(r'<ref.*?</ref>','',t,flags=re.S)
    return t
def link(t): return re.sub(r'\[\[(?:[^|\]]*\|)?([^\]]*)\]\]',r'\1',t)
def name(t):
    m=re.search(r'\{\{sortname\|([^}]*)\}\}',t,re.I)
    if m:
        p=[x.strip() for x in m.group(1).split('|') if '=' not in x]
        return (p[0]+' '+p[1]).strip()
    return re.sub(r"\{\{.*?\}\}|'''?|<br.*",'',link(t)).strip()
def party(t):
    for k,v in (('Republican','R'),('Democrat','D'),('Independent','I'),('Forward','I'),('Nonpartisan','NP')):
        if k in t: return v
    return '?'
def rows(t,start=0): return re.split(r'\n\|-[^\n]*',t[start:])
def cells(r): return [c.strip() for c in re.split(r'\n[|!]',r)[1:]]
res={s:{'abbr':a,'gov':None,'offices':[],'senate':[],'house':[],'leaving':[]} for s,a in S.items()}
def state_in(t):
    t=link(t)
    for s in sorted(S,key=len,reverse=True):
        if re.search(r'\b'+s+r'\b',t): return s
g=clean(rd('gov.wiki'));g=g[g.index('Incumbent state governors'):];g=g[:g.index('\n|}')]
for r in rows(g):
    c=cells(r)
    if len(c)<8: continue
    s=state_in(c[0].split('(')[0])
    if s and not res[s]['gov']:
        i=next(i for i,x in enumerate(c) if 'sortname' in x.lower() or 'scope="row"' in x)
        d=re.search(r'\{\{dts\|(\d+)\|(\d+)\|(\d+)',r)
        res[s]['gov']={'name':name(c[i].split('|',1)[1] if 'scope' in c[i] else c[i]),'party':party(' '.join(c[i+1:i+3])),'since':'%s-%02d-%02d'%(d[1],int(d[2]),int(d[3])) if d else None,'end':link(re.sub(r'\{\{.*?\}\}','',c[-1] if re.match(r'\d{4}',c[-1]) else c[-2])).strip()}
def office(fn,label,title_col=None):
    t=clean(rd(fn));t=t[t.index('{|class='):]; t=t[:t.index('\n|}')]
    for r in rows(t):
        c=cells(r)
        if len(c)<5: continue
        txt=link(re.sub(r"''",'',r))
        if 'American Samoa' in txt or 'Guam' in txt or 'Puerto' in txt or 'Virgin Islands' in txt or 'Mariana' in txt or 'District of Columbia' in txt: continue
        s=state_in(c[0].split('(')[0]) if label=='Lieutenant governor' else state_in(c[1])
        if not s: continue
        n=next((x for x in c if 'sortname' in x.lower()),c[2] if label=='Lieutenant governor' else c[0])
        n=n.split('|',1)[1] if 'scope' in n else n
        nm=name(n)
        if not nm or nm.lower() in('vacant','none','office does not exist'): continue
        lab=label
        if title_col is not None:
            lab=re.sub(r"''",'',link(c[title_col])).strip() or label
            if 'Lieutenant' in lab: continue
        if any(o['office']==lab for o in res[s]['offices']): continue
        res[s]['offices'].append({'office':lab,'name':nm,'party':party(r)})
office('ltg.wiki','Lieutenant governor');office('ag.wiki','Attorney general');office('sos.wiki','Secretary of state',4)
cur={}
AB={a:s for s,a in S.items()}
for m in yaml.load(rd('leg.yaml'),Loader=getattr(yaml,'CSafeLoader',yaml.SafeLoader)):
    t=m['terms'][-1]
    if t['state'] in AB:
        n=m['name'];cur.setdefault(AB[t['state']],[]).append((n.get('official_full') or n['first']+' '+n['last'],n['last'],t['type'],t.get('party','?')[0],t.get('district')))
c=clean(rd('c120.wiki'))
sen=c[c.index('=== Senate ==='):c.index('===Representatives===')]
hou=c[c.index('===Representatives==='):c.index('===Non-voting members')]
import unicodedata
fold=lambda s:unicodedata.normalize('NFKD',s).encode('ascii','ignore').decode().lower()
def blocks(t):
    for m in re.finditer(r'^====+ ?\[\[[^|\]]*\|([^\]]*)\]\] ?====+\n(.*?)(?=^====|\Z)',t,flags=re.S|re.M): yield m[1],m[2]
for s,b in blocks(sen):
    for l in b.split('\n'):
        m=re.search(r"^:+ ?\{\{Party stripe\|([^}]*)\}\}\s*(?:(\d)\.)?\s*(\[\[.*?\]\]|[^({]*)\s*\((\w+)\)(.*)",l)
        if m:
            note=re.search(r'\{\{small\|\((.*?)\)\}\}',m[5]); nm=link(m[3]).strip()
            res[s]['senate'].append({'name':nm,'party':'D' if m[4]=='DFL' else m[4],'note':note[1] if note else ''})
for s,b in blocks(hou):
    for l in b.split('\n'):
        m=re.search(r"\{\{ushr\|[^|]*\|(\w+)\|\w\}\}\.?\s*(.*?)\s*\((\w+)\)",link(l))
        if m: res[s]['house'].append({'name':link(m[2]).strip(),'party':'D' if m[3]=='DFL' else m[3],'district':m[1]})
for s,v in res.items():
    for typ,key in(('sen','senate'),('rep','house')):
        now=[x for x in cur.get(s,[]) if x[2]==typ]
        inc=[fold(x['name']) for x in v[key]]
        lasts={fold(x[1]) for x in now}
        for x in v[key]:
            if not any(re.search(r'\b'+re.escape(l)+r'\b',fold(x['name'])) for l in lasts): x['new']=True
        for x in now:
            if not any(re.search(r'\b'+re.escape(fold(x[1]))+r'\b',i) for i in inc): v['leaving'].append({'name':x[0],'party':x[3],'office':'Senate' if typ=='sen' else 'House'})
# 2026 governor races
ge=clean(rd('ge.wiki'));ge=ge[ge.index('=== States ==='):ge.index('=== Territories')]
for r in rows(ge):
    m=re.search(r'\[\[2026 [^|\]]*\|([^\]]*)\]\]',r)
    if not m or m[1] not in res: continue
    cand=[]
    for l in re.sub(r'\|\s*\*','|\n*',r).split('\n'):
        k=re.search(r"^\*\s*(.*?)\s*\((\w[\w –-]*)\)\s*([\d.]+)%",link(re.sub(r"'''",'',re.sub(r'\{\{Party stripe[^}]*\}\}','',l,flags=re.I))))
        if k: cand.append({'name':re.sub(r'\{\{.*?\}\}','',k[1]).strip(),'party':k[2],'pct':float(k[3]),'won':'{{aye}}' in l.lower()})
    res[m[1]]['gov2026']=cand
json.dump(res,open(OUT+'/states.json','w'),ensure_ascii=False,indent=0)
cab=clean(rd('cab.wiki'));i=cab.index('|+Cabinet\n');cab=cab[i:]
out=[]
for r in rows(cab):
    m=re.search(r'\{\{sortname\|',r,re.I)
    if m:
        c=cells(r);off=link(re.split('<br',c[1])[0]);d=[x for x in c if re.search(r'\d{4}$',x)]
        j=next(i for i,x in enumerate(c) if 'sortname' in x.lower())
        out.append({'office':off.strip(),'name':name(c[j]),'since':re.sub(r'\{\{dts\|([^}]*)\}\}',r'\1',re.split('<br',d[-1])[0]) if d else '','acting':'cting' in c[j]})
json.dump(out,open('rosters/_cab.json','w'),ensure_ascii=False)
sc=clean(rd('sc.wiki'));sc=sc[sc.index('Current justices of the Supreme Court'):];sc=sc[:sc.index('\n|}')]
J=[]
for r in rows(sc):
    m=re.findall(r'\{\{sortname\|([^}]*)\}\}',r,re.I)
    if len(m)>=2 and not (len(J)>8):
        a=[x for x in m[0].split('|')];d=re.search(r'\{\{dts\|(\d+)\|',r);v=re.search(r'(\d+[–-]\d+)\]\]',r)
        J.append({'name':(a[0]+' '+a[1]).strip(),'by':m[1].split('|')[2] if len(m[1].split('|'))>2 else m[1].replace('|',' '),'party':'R' if 'Republican' in r else 'D','vote':v[1] if v else '','since':d[1]})
json.dump(J,open('rosters/_court.json','w'),ensure_ascii=False)
print('gov',sum(1 for v in res.values() if v['gov']),'sen',sum(len(v['senate']) for v in res.values()),'house',sum(len(v['house']) for v in res.values()),'parties',{p:sum(1 for v in res.values() for x in v['house'] if x['party']==p) for p in 'DRI'})
print({p:sum(1 for v in res.values() for x in v['senate'] if x['party']==p) for p in 'DRI'}, 'govs',{p:sum(1 for v in res.values() if v['gov'] and v['gov']['party']==p) for p in 'DRI?'})
from collections import Counter
print(Counter(o['office'] for v in res.values() for o in v['offices']));print('2026 races',sum(1 for v in res.values() if v.get('gov2026')), [s for s,v in res.items() if v.get('gov2026') and sum(c['won'] for c in v['gov2026'])!=1])
print(out);print(J)
for s in('Texas','Minnesota','Alaska'):print(s,json.dumps(res[s],ensure_ascii=False)[:1500])
print('new',sum(1 for v in res.values() for x in v['house']+v['senate'] if x.get('new')),'leaving',sum(len(v['leaving']) for v in res.values()))
print([ (s,o) for s,v in res.items() for o in v['offices'] if o['party'] in '?' or len(o['name'])<5 or len(o['name'])>30])
print([(s,v['gov']) for s,v in res.items() if not v['gov'] or v['gov']['party']=='?'])
