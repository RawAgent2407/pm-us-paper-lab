import gzip,json,glob,pickle,collections,sys
sys.path.insert(0,'.')
import bot
files=sorted(glob.glob('databranch/rec/*.jsonl.gz'))
meta={}; ser=collections.defaultdict(list); last={}
for f in files:
    try:
        with gzip.open(f,'rt') as fh:
            for line in fh:
                e=json.loads(line)
                if e['k']=='meta': meta.update(e['m'])
                elif e['k']=='b': ser[e['s']].append((e['t'],e['b'],e['a']))
    except EOFError: print('trunc',f)
pickle.dump((meta,dict(ser)),open('/tmp/ser.pk','wb'))
print(len(meta),len(ser),sum(1 for s in ser if s.startswith('aec-')))
