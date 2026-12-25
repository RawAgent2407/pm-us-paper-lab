# Researcher pass 33: bootstrap CI over EVENTS (date|prefix-teams) for x_ao_sz2; seed fixed
import pickle,sys,re,random,collections
random.seed(7)
for fn in sys.argv[1:]:
    res=pickle.load(open(fn,'rb')); E=collections.defaultdict(float)
    for f,r in res:
        for s,v in r['per_market'].items():
            v=v if isinstance(v,(int,float)) else v.get('pnl',0)
            m=re.search(r'(\d{4}-\d{2}-\d{2})',s); p=s.split('-')
            E[(m.group(1) if m else 'x')+'|'+'-'.join(p[:4])]+=v
    vals=list(E.values()); n=len(vals)
    bs=sorted(sum(random.choice(vals) for _ in range(n)) for _ in range(5000))
    print(fn.split('/')[-1],"events",n,"total",round(sum(vals),1),"90% CI",round(bs[250],1),round(bs[4750],1),"| median-event",round(sorted(vals)[n//2],2),"| trimmed(top5 removed) total",round(sum(sorted(vals)[:-5]),1))
