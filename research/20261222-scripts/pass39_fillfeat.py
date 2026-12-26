# pass39: per-BUY-fill feature dump for one arm (own replay, halting 30s tick, qc haircut like pass38). Output jsonl rows; markout = bid at +1800s (or last bid) - fill price.
import sys, json, gzip, glob, bisect, collections
sys.path.insert(0,'/home/user/pm-us-paper-lab')
import bot
ALL={a['name']:a for a in json.load(open('/home/user/pm-us-paper-lab/arms.json'))}
QC=1.0
def on_trade(s, slug, price, qty):
    for o in list(s.rest):
        if o.slug != slug or qty <= 0: continue
        if o.side=="BUY_LONG" and price<=o.price: take=min(o.qty, qty if price<o.price-0.0015 else qty*QC)
        elif o.side=="SELL_LONG" and price>=o.price: take=min(o.qty, qty if price>o.price+0.0015 else qty*QC, s.pos.get(slug,0))
        else: continue
        if take<=1e-9: continue
        s._fill(o,take); qty-=take; o.qty-=take
        if o.qty<=1e-9: s.rest.remove(o)
bot.Paper.on_trade=on_trade
arm=sys.argv[1]; out=open(sys.argv[2],'w')
files=sorted(glob.glob('/home/user/pm-us-paper-lab/databranch/rec/*.gz'))
for fi,f in enumerate(files):
    a=dict(ALL[arm]); eng=None; last=0; BID=collections.defaultdict(list); first={}; nf=collections.Counter(); rows=[]; cur={'b':None}; lastpx={}
    try:
        for line in gzip.open(f,'rt'):
            e=json.loads(line)
            if e['k']=='meta':
                eng=bot.Engine([a],e['m']); b=eng.b[arm]; meta=e['m']
                def cb(o,q,b=b,eng=eng):
                    if o.side!="BUY_LONG": return
                    sl=o.slug; bk=eng.book.get(sl); nf[sl]+=1
                    rows.append(dict(f=fi,t=eng.now,slug=sl,px=o.price,q=q,spr=(bk[1]-bk[0]) if bk else None,n=nf[sl],held=b.pos.get(sl,0),age=eng.now-first.get(sl,eng.now),lastprint=lastpx.get(sl)))
                    b.__dict__.setdefault('_x',None)
                orig=b.fill_cb
                b.fill_cb=(lambda o,q,orig=orig,cb=cb:(orig(o,q),cb(o,q)))
            elif e['k']=='b':
                sl=e['s']; first.setdefault(sl,e['t']); BID[sl].append((e['t'],e['b']))
                eng.snap(bot.Snap(sl,e['b'],e['a']),e['t'])
                if e['t']-last>=30: eng.tick(); last=e['t']
            elif e['k']=='t':
                lastpx[e['s']]=(e['t'],e['p']); eng.trade(e['s'],e['p'],e['q'],e['t'])
    except EOFError: pass
    for r in rows:
        s=BID[r['slug']]; ts=[x[0] for x in s]
        for h in (300,1800):
            i=bisect.bisect_left(ts,r['t']+h); r[f'mo{h}']=(s[min(i,len(s)-1)][1]-r['px'])
        r['endmo']=s[-1][1]-r['px']; r['cat']=bot.category(r['slug']); r['pre']=r['slug'].split('-')[0]
        r['hr']=int(r['t']//3600%24); r['lp_gap']=(r['t']-r['lastprint'][0]) if r['lastprint'] else None; r['lp_px']=r['lastprint'][1] if r['lastprint'] else None
        del r['lastprint']; out.write(json.dumps(r)+'\n')
    print(fi,len(rows),flush=True)
