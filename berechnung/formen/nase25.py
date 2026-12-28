from formen import *
U=lambda s:np.array([[0,1,0],[0,0,1 if s=="rechts" else -1],[1,0,0]])
for side in("rechts","links"):
    for k in((0,1) if VARIANTE else (0,)):
        M=fusseg(k,side); n=("rumpf21_" if VARIANTE else "rumpf_")+f"{side}_{k+1}"; old=trimesh.load("stl/"+n+".stl"); t=save(M,n,U(side)); rep(n,None); print(n,REP[-1],"alt cm3 %.1f"%(old.volume/1e3),"Teile",len(t.split()))
