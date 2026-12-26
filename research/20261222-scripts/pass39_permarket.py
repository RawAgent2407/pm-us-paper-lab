import sys, json, gzip, glob
sys.path.insert(0,'/home/user/pm-us-paper-lab')
import bot
exec(open('/home/user/pm-us-paper-lab/databranch/research/20261222-scripts/pass39_fillfeat.py').read().split("arm=sys.argv")[0].split("import bot")[1])
arm=sys.argv[1]; ov=json.loads(sys.argv[2]) if len(sys.argv)>2 else {}
files=sorted(glob.glob('/home/user/pm-us-paper-lab/databranch/rec/*.gz')); res=[]
for fi,f in enumerate(files):
    a=dict(ALL[arm]); a['params']={**a['params'],**ov}; eng=None; last=0
    try:
        for line in gzip.open(f,'rt'):
            e=json.loads(line)
            if e['k']=='meta': eng=bot.Engine([a],e['m'])
            elif e['k']=='b':
                eng.snap(bot.Snap(e['s'],e['b'],e['a']),e['t'])
                if e['t']-last>=30: eng.tick(); last=e['t']
            elif e['k']=='t': eng.trade(e['s'],e['p'],e['q'],e['t'])
    except EOFError: pass
    r=eng.results()[arm]; res.append(dict(f=fi,pnl=r['pnl'],fees=r['fees'],fills=r['fills'],vol=r['volume'],pm=r['per_market'],halted=r['halted']))
json.dump(res,open(sys.argv[3] if len(sys.argv)>3 else sys.stdout.name,'w'))
h=len(res)//2; P=[r['pnl'] for r in res]
print(arm,ov,f"TRAIN {sum(P[:h]):+.1f} TEST {sum(P[h:]):+.1f} worst {min(P):+.1f} fills {sum(r['fills'] for r in res)} fees {sum(r['fees'] for r in res):.1f}")
