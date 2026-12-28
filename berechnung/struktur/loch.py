import re,sys,numpy as np; import flh
def aus(l):
    flh.LOCH=l; d,xs,nid,m,jc,lay,N,sets=flh.run("st%d"%l); assert "displacements" in d,d[-300:]
    y=flh.GEO[1](110.); print("Knoten y bei x=110",np.round(y,1)) if l else None
    blk=re.split(r"\n\s*(?=displacements|stresses)",d); U=None; o={}
    xe={}
    for b in blk:
        if b.startswith("displacements") and U is None: U={int(q.split()[0]):list(map(float,q.split()[1:])) for q in b.splitlines()[1:] if len(q.split())==4}
        if b.startswith("stresses"):
            k=re.search(r"set (\S+)",b.splitlines()[0]).group(1); v=np.array([[float(z) for z in q.split()[2:8]] for q in b.splitlines()[1:] if len(q.split())>=8])
            if len(v): t="Gurt" if k[0]=="C" else "Schale" if k[0]=="S" else "Steg"; f=105000/flh.EX[k] if t=="Gurt" else 1; o.setdefault(t,[]).append([abs(v[:,0]).max()*f,abs(v[:,1]).max(),abs(v[:,3]).max()])
    i=len(xs)-1; print("Loch" if l else "ohne","Durchbiegung %.1f mm"%U[nid[(i,jc,"o")]][2],{k:np.max(v,0).round().tolist() for k,v in o.items()},"(laengs, quer, Schub MPa)")
    d=flh.run("be%d"%l,step="buck")[0]; print("  Beulfaktoren",[float(q.split()[1]) for q in d.splitlines() if re.match(r"\s+\d+\s+[-\d.E+]+\s*$",q)][:4])
    d=flh.run("fq%d"%l,step="f")[0]; print("  Hz",[round(float(q.split()[3])) for q in d.splitlines() if re.match(r"\s+\d+\s+[\d.E+-]+\s+[\d.E+-]+\s+[\d.E+-]+",q)][:6],flush=True)
aus(False); aus(True)
