import sys,glob,json,gzip,random
sys.path.insert(0,'/home/user/pm-us-paper-lab')
import bot, replay
files=[f for f in sorted(glob.glob('/home/user/pm-us-paper-lab/databranch/rec/*.jsonl.gz')) if '1797504921' not in f]
orig=bot.strategy
def mk(N):
    def strat(cfg,s,pos,expo,allowed):
        out=orig(cfg,s,pos,expo,allowed)
        if N<=0 or not allowed: return out
        wide = (s.ask-s.bid)>=N*0.01-1e-9
        r=[]
        for o in out:
            if not wide:
                if o.side=="BUY_LONG":
                    o=bot.Order(o.slug,o.side,round(s.bid,3),max(1,int(o.qty*o.price/max(s.bid,0.001))) if False else o.qty)
                elif o.side=="SELL_LONG": o=bot.Order(o.slug,o.side,round(s.ask,3),o.qty)
            r.append(o)
        return r
    return strat
def run(fs,N):
    bot.strategy=mk(N)
    e=replay.replay(fs,'/home/user/pm-us-paper-lab/arms.json'); res=e.results(); bot.strategy=orig
    return {k:(v['pnl'],v['fills']) for k,v in res.items()}
def perfile(N):
    out=[]
    for f in files:
        out.append(run([f],N))
    return out
if __name__=="__main__":
    h=len(files)//2
    res={}
    for N in (0,2,4,6):
        pf=perfile(N); res[N]=pf
        for arm in ('x_ao_sz2','active_only','champion','x_fav80'):
            a=[p[arm][0] for p in pf]
            print(N,arm,'TRAIN %.1f TEST %.1f worstTEST %.1f'%(sum(a[:h]),sum(a[h:]),min(a[h:])),flush=True)
    json.dump({str(k):v for k,v in res.items()},open('/tmp/claude-0/s/imt.json','w'))
