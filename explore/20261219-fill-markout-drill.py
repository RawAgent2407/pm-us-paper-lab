import gzip,json,glob,bisect,collections,random,datetime
# mid series per slug from rec
mid=collections.defaultdict(list)
for f in sorted(glob.glob('rec/*.jsonl.gz')):
    try:
        for l in gzip.open(f,'rt'):
            try:j=json.loads(l)
            except: continue
            if j['k']=='b' and j['b'] and j['a']: mid[j['s']].append((j['t'],(j['b']+j['a'])/2,j['a']-j['b']))
    except EOFError: pass
for s in mid: mid[s].sort()
def look(s,t):
    L=mid.get(s)
    if not L: return None
    i=bisect.bisect_right(L,(t,9,9))-1
    return L[i] if i>=0 and t-L[i][0]<600 else None
rows=[]
H=300
for f in sorted(glob.glob('results/*.log.jsonl')):
    for l in open(f):
        try:j=json.loads(l)
        except: continue
        if j.get('event')!='fill' or j['arm']!='active_only': continue
        s=j['slug']; b=look(s,j['t']); a=look(s,j['t']+H)
        if b is None: b=None
        if a is None or (j['t']+H-0)>0 and a[0]<j['t']+60: continue
        sg=1 if j['side']=='BUY_LONG' else -1
        rows.append(dict(t=j['t'],s=s,p=j['price'],q=j['qty'],mo=sg*(a[1]-j['price']),sp=(b[2] if b else None),hr=datetime.datetime.utcfromtimestamp(j['t']).hour,sg=sg))
print(len(rows),'fills with 5m markout')
rows.sort(key=lambda r:r['t']); cut=rows[int(len(rows)*.6)]['t']
def boot(v,n=2000):
    random.seed(1); m=len(v)
    if m<5:return(0,0)
    b=sorted(sum(random.choice(v) for _ in range(m))/m for _ in range(n)); return round(b[int(.05*n)]*100,2),round(b[int(.95*n)]*100,2)
def rep(name,key):
    g=collections.defaultdict(list)
    for r in rows: g[key(r)].append(r)
    print('==',name)
    for k in sorted(g,key=str):
        out=[]
        for lab,S in(('tr',[r for r in g[k] if r['t']<cut]),('te',[r for r in g[k] if r['t']>=cut])):
            v=[r['mo'] for r in S]
            out.append(f"{lab} n={len(v):4d} mean={100*sum(v)/len(v) if v else 0:6.2f}c CI={boot(v)}")
        print(k,*out)
rep('prefix',lambda r:r['s'].split('-')[0])
rep('price bucket',lambda r:min(int(r['p']*10),9)/10)
rep('hour',lambda r:r['hr']//4*4)
rep('spread at fill',lambda r:None if r['sp'] is None else ('<1.5c' if r['sp']<.015 else '1.5-3c' if r['sp']<.03 else '>=3c'))
rep('side',lambda r:r['sg'])
rep('sport',lambda r:r['s'].split('-')[1] if r['s'].split('-')[0] in('aec','asc','tsc') else 'x')
print('=== $ markout (qty-weighted) by spread filter, cluster bootstrap by slug')
def dollars(S): return sum(r['mo']*r['q'] for r in S)
def cb(S,n=1500):
    g=collections.defaultdict(float)
    for r in S: g[r['s']]+=r['mo']*r['q']
    v=list(g.values()); random.seed(2)
    if len(v)<5: return None
    b=sorted(sum(random.choice(v) for _ in v) for _ in range(n)); return round(b[int(.05*n)],1),round(b[int(.95*n)],1),len(v)
for name,sel in(('all',lambda r:True),('spread<1.5c',lambda r:r['sp'] is not None and r['sp']<.015),('spread>=1.5c',lambda r:r['sp'] is not None and r['sp']>=.015),('spread>=3c',lambda r:r['sp'] is not None and r['sp']>=.03),('no-spread-info',lambda r:r['sp'] is None)):
    for lab,S in(('tr',[r for r in rows if r['t']<cut and sel(r)]),('te',[r for r in rows if r['t']>=cut and sel(r)])):
        print(name,lab,'n',len(S),'$',round(dollars(S),2),'CI90',cb(S))
