from dekor import *; import json
for n,d in D.items():
    k=n[0]
    for sd,L in (("oben",teile(d["o"],FL)),("unten",teile(d["u"],FL))):
        f=plt.figure(figsize=(16,1.32),dpi=250); a=f.add_axes([0,0,1,1]); a.set_xlim(-800,800); a.set_ylim(-86,46); a.axis("off")
        for r,c in L: P=np.array(r.buffer(3).exterior.coords if r.bounds[2]>795 or r.bounds[0]<-795 else r.exterior.coords); a.fill(P[:,0],-P[:,1],fc=c,ec="none")
        f.savefig(f"{k}_{sd}.png",transparent=True); plt.close(f)
    T_=[]
    for p,c in d["l"]:
        r=p.intersection(TW)
        if not r.is_empty: T_.append(dict(p=np.array(r.buffer(1.5).exterior.coords).tolist(),c=[NO,NG] if c=="seite" else [c,c]))
    json.dump(T_,open(f"{k}_lw.json","w")); open(f"{k}_sp.txt","w").write(d.get("s",NO))
