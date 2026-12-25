# usage: python3 060-ml-spread-consistency.py databranch_dir  (counts moneyline vs spread monotonicity violations)
import sys,gzip,json,glob,collections,re
def events(files):
    for f in sorted(files):
        try:
            for l in gzip.open(f,'rt'): yield json.loads(l)
        except EOFError: print("truncated",f)
book={};c=collections.Counter()
for e in events(glob.glob(sys.argv[1]+'/rec/*.gz')):
    if e['k']!='b': continue
    s=e['s'];book[s]=(e['b'],e['a'],e['t'])
    if not s.startswith('asc-'): continue
    m=re.match(r'asc-(\w+)-(\w+)-(\w+)-(\d{4}-\d\d-\d\d)-(\w+)-(.*)',s)
    if not m: continue
    lg,a,b,d,side,line=m.groups(); k=f'aec-{lg}-{a}-{b}-{d}'
    if k not in book or abs(book[s][2]-book[k][2])>600: continue
    mb=book[k]; sb=book[s]; c['n']+=1
    # team a = ML yes side (orientation confirmed: b-orientation violates 40% of snapshots, a only ~0)
    if side=='pos' and sb[1]<mb[0]: c['pos_viol(spread ask < ML bid)']+=1
    if side=='neg' and sb[0]>mb[1]: c['neg_viol(spread bid > ML ask)']+=1
print(dict(c))
