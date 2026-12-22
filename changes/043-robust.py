import json,sys
N=json.load(open(sys.argv[1])); fs=sorted(N); h=len(fs)//2
for m in ("simH","thru_penH"):
  for k in ("ao","base","champ","nla"):
    for v in ("d03","d02"):
      n=f"{k}_{v}"; c=f"{k}_ctl"; row=[]
      for lab,F in (("TRAIN",fs[:h]),("TEST",fs[h:]),("T1",fs[:12]),("T2",fs[12:24]),("T3",fs[24:])):
        d={}
        for f in F:
          for mk in set(N[f][m][n]['per'])|set(N[f][m][c]['per']):
            d[(f,mk)]=N[f][m][n]['per'].get(mk,0)-N[f][m][c]['per'].get(mk,0)
        tot=sum(d.values()); top=sorted(d.values(),reverse=True)
        row.append(f"{lab} units{len(d)} diff{tot:+.1f} ex-top1 {tot-top[0]:+.1f} ex-top3 {tot-sum(top[:3]):+.1f}")
      print(m,n," | ".join(row))
