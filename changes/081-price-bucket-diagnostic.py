import sys,glob,json,gzip,collections
sys.path.insert(0,'/home/user/pm-us-paper-lab')
import bot
EDG=[0,.1,.2,.35,.5,.65,.8,.9,1.0001]
def bk(p):
    for i in range(len(EDG)-1):
        if EDG[i]<=p<EDG[i+1]: return i
files=sorted(glob.glob('databranch/rec/*.gz'))
rows=[]  # (fileidx, arm, slug, bucket, cost, pnl_alloc)
used=0
for fi,f in enumerate(files):
    try:
        eng=None;buys={}
        for line in gzip.open(f,'rt'):
            e=json.loads(line)
            if e["k"]=="meta":
                if eng is None:
                    eng=bot.Engine(bot.load_arms('arms.json'),e["m"])
                    for n,b in eng.b.items():
                        b.fill_cb=(lambda o,q,_n=n,_e=eng:(_e._on_fill(_n,o,q), o.side=="BUY_LONG" and buys.setdefault((_n,o.slug),collections.Counter()).update({bk(o.price):q*o.price})))
                else: eng.meta.update(e["m"])
            elif e["k"]=="b": eng.snap(bot.Snap(e["s"],e["b"],e["a"]),e["t"])
            elif e["k"]=="t": eng.trade(e["s"],e["p"],e["q"],e["t"])
        r=eng.results(); used+=1
        for (n,slug),c in buys.items():
            tot=sum(c.values()); pn=r[n]["per_market"].get(slug,0)
            for b_,cost in c.items(): rows.append((used,n,slug,b_,cost,pn*cost/tot))
    except Exception as ex: print("skip",f,ex)
h=used//2
print(used,"files; split",h)
import statistics
for arm in ["base","active_only","x_fav80","champion","no_live","no_live_active"]:
    print("==",arm)
    for nm,sel in (("TRAIN",lambda u:u<=h),("TEST",lambda u:u>h)):
        print(" ",nm)
        for b_ in range(len(EDG)-1):
            R=[x for x in rows if x[1]==arm and x[3]==b_ and sel(x[0])]
            if not R: continue
            cost=sum(x[4] for x in R);pnl=sum(x[5] for x in R)
            bym=collections.Counter()
            for x in R: bym[(x[0],x[2])]+=x[5]
            top=max(bym.values()) if bym else 0; low=min(bym.values())
            exm=pnl-top
            print(f"   [{EDG[b_]:.2f},{min(EDG[b_+1],1):.2f}) mkts={len(bym)} cost={cost:.1f} pnl={pnl:+.2f} pnl/cost={pnl/cost:+.3f} ex_top={exm:+.2f} worst_mkt={low:+.2f}")
