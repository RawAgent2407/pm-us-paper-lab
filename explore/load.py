import gzip, json, glob, collections, sys
F=sorted(glob.glob('/home/user/pm-us-paper-lab/databranch/rec/*.jsonl.gz'))
def load():
    meta={}; ev=[]; bad=[]
    for f in F:
        try:
            for l in gzip.open(f,'rt'):
                try: j=json.loads(l)
                except Exception: continue
                if j['k']=='meta': meta.update({k:v for k,v in j['m'].items() if v})
                elif j['k']=='b': ev.append((j['t'],'b',j['s'],j['b'],j['a']))
                elif j['k']=='t': ev.append((j['t'],'t',j['s'],j['p'],j['q']))
        except EOFError: bad.append(f)
    ev.sort(key=lambda x:x[0]); return meta,ev
