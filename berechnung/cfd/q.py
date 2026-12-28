import meshio,numpy as np,sys
m=meshio.read(sys.argv[1]) if not sys.argv[1].endswith("su2") else None
L=open(sys.argv[1]).read().split("\n"); i=[k for k,l in enumerate(L) if l.startswith("NELEM")][0]; ne=int(L[i].split("=")[1]); E=[list(map(int,l.split())) for l in L[i+1:i+1+ne]]
j=[k for k,l in enumerate(L) if l.startswith("NPOIN")][0]; n=int(L[j].split("=")[1].split()[0]); P=np.array([list(map(float,l.split()[:2])) for l in L[j+1:j+1+n]])
ar=[];ty={}
for e in E:
    v=P[e[1:4] if e[0]==5 else e[1:5]]; x,y=v.T; a=.5*np.sum(x*np.roll(y,-1)-y*np.roll(x,-1)); ar.append(a); ty[e[0]]=ty.get(e[0],0)+1
ar=np.array(ar); print(ty,"neg",(ar<=0).sum(),"min",np.sort(ar)[:5]); 
bad=np.where(ar<=1e-12)[0][:10]; print([P[E[b][1]].round(4).tolist() for b in bad]); print([l for l in L if l.startswith("MARKER")])
used=np.zeros(n,bool); [used.__setitem__(e[1:-1] if len(e) in(5,6) else e[1:],True) for e in E]; print("unbenutzt",(~used).sum())
