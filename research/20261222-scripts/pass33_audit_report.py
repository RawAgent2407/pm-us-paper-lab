# Researcher pass 33: read pickles from pass33_audit_proto.py; per-run sign, ex-top-k markets, event concentration
import pickle,sys,collections,re
for tag,fn in (('qc1.0',sys.argv[1]),('qc0.25',sys.argv[2])):
    res=pickle.load(open(fn,'rb')); n=len(res); h=n//2
    P=[r['pnl'] for _,r in res]
    print(f"== {tag} runs={n} total {sum(P):+.1f} TRAIN {sum(P[:h]):+.1f} TEST {sum(P[h:]):+.1f} pos runs {sum(p>0.05 for p in P)} neg {sum(p<-0.05 for p in P)} flat {sum(abs(p)<=0.05 for p in P)}")
    srt=sorted(P,reverse=True); print(" top3 runs",[round(x,1) for x in srt[:3]],"share of total",round(sum(srt[:3])/sum(P),2),"ex-top3 runs total",round(sum(P)-sum(srt[:3]),1))
    M=collections.defaultdict(float); E=collections.defaultdict(float); Mt=collections.defaultdict(float)
    def ev(s):
        m=re.search(r'(\d{4}-\d{2}-\d{2})',s); return (m.group(1) if m else 'nodate')+'|'+s.split('-')[0]+'-'+(s.split('-')[1] if '-' in s else '')
    for i,(f,r) in enumerate(res):
        for s,v in r['per_market'].items():
            v=v if isinstance(v,(int,float)) else v.get('pnl',0)
            k=(f,s); M[k]+=v; E[ev(s)]+=v
            if i>=h: Mt[(f,s)]+=v
    def exk(d,k): 
        top=sorted(d.values(),reverse=True)[:k]; return sum(d.values())-sum(top)
    print(" markets",len(M),"total",round(sum(M.values()),1),"ex-top1/3/10",[round(exk(M,k),1) for k in (1,3,10)],"| TEST-only ex-top1/3/10",[round(exk(Mt,k),1) for k in (1,3,10)])
    print(" top5 markets",[(k[1][:40],round(v,1)) for k,v in sorted(M.items(),key=lambda x:-x[1])[:5]])
    print(" bottom3 markets",[(k[1][:40],round(v,1)) for k,v in sorted(M.items(),key=lambda x:x[1])[:3]])
    print(" events",len(E),"ex-top1/3 event",[round(exk(E,k),1) for k in (1,3)]," top3 events",[(k,round(v,1)) for k,v in sorted(E.items(),key=lambda x:-x[1])[:3]])
    pos=sum(v>0 for v in M.values()); print(" market win rate",round(pos/len(M),2),"median market pnl",sorted(M.values())[len(M)//2])
