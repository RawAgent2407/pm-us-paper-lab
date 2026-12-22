import json,random
O=json.load(open('o_orig.json'));N=json.load(open('o_new.json'))
fs=sorted(N);h=len(fs)//2
# identity check
ok=all(O[f][m][k+'_ctl']==N[f][m][k+'_ctl'] for f in fs for m in('nohalt','halt') for k in('ao','base','nla','champ'))
print("files",len(fs),"controls byte-identical orig vs patched:",ok)
random.seed(1)
def boot(d):
    xs=[random.choice(d) for _ in range(2000)] if False else None
    ms=sorted(sum(random.choices(d,k=len(d)))/len(d)*len(d) for _ in range(2000)); return ms[100],ms[1900]
for m in('nohalt','halt'):
  print('==',m)
  for k in('ao','base','nla','champ'):
    for t in ['ctl']+[f'd{d}_w{w}' for d in (0.02,0.03,0.05) for w in (10,30)]:
      n=f"{k}_{t}";r=f"{n:12s}"
      for lab,F in(("TRAIN",fs[:h]),("TEST",fs[h:])):
        p=sum(N[f][m][n]['pnl'] for f in F);fl=sum(N[f][m][n]['fills'] for f in F);w=min(N[f][m][n]['pnl'] for f in F)
        r+=f" {lab} {p:+8.2f} f{fl:5d} w{w:+7.2f}"
        if t!='ctl':
          d=[N[f][m][n]['pnl']-N[f][m][k+'_ctl']['pnl'] for f in F];lo,hi=boot(d);r+=f" d{sum(d):+7.2f}[{lo:+.1f},{hi:+.1f}] |"
      print(r)
