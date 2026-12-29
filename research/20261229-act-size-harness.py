import sys,gzip,json,glob,statistics as st
sys.path.insert(0,'.')
import bot
files=sorted(glob.glob('/home/user/pm-us-paper-lab/databranch/rec/*.gz'))
arms=[{"name":"ao","params":{"min_recent_trades":3}},{"name":"ao_a15","params":{"min_recent_trades":3,"act_n0":15}},{"name":"ao_a30","params":{"min_recent_trades":3,"act_n0":30}},{"name":"ao_a60","params":{"min_recent_trades":3,"act_n0":60}},
{"name":"ch","params":{"skip_live":True,"min_spread":0.02}},{"name":"ch_m3","params":{"skip_live":True,"min_spread":0.02,"min_recent_trades":3}},{"name":"ch_a15","params":{"skip_live":True,"min_spread":0.02,"min_recent_trades":3,"act_n0":15}},{"name":"ch_a30","params":{"skip_live":True,"min_spread":0.02,"min_recent_trades":3,"act_n0":30}}]
def lines(f):
    try:
        for l in gzip.open(f,'rt'): yield l
    except EOFError: pass
res={}
for f in files:
    eng=None
    for l in lines(f):
        try: e=json.loads(l)
        except Exception: continue
        if e['k']=='meta':
            if eng is None: eng=bot.Engine(arms,e['m'])
            else: eng.meta.update(e['m'])
        elif eng is None: continue
        elif e['k']=='b': eng.snap(bot.Snap(e['s'],e['b'],e['a']),e['t']); 
        elif e['k']=='t': eng.trade(e['s'],e['p'],e['q'],e['t'])
        if e['k']=='b' and int(e['t'])%30==0: eng.tick()
    if eng: res[f.split('/')[-1][:10]]={n:(round(r['pnl'],3),r['fills']) for n,r in eng.results().items()}
json.dump(res,open('res3_'+__import__('os').environ.get('QC','1')+'.json','w'))
