from n4 import *; from scipy.optimize import brentq
x,c,yl=shape("schwung"); F=[(a,b,k) for a,b,k,_ in Hh]; p=Plane([(a,b,foilof(a)) for a,b in zip(x,c)],FO,dict(b=165,ci=69,ca=45),F,1.16)
d0=dict(DRB,Dp=7,Pp=12.5,cmax=.021); Vg=np.linspace(40,120,9); D=[p.drag(v) for v in Vg]
for lim in (30,45,60):
    best=None
    for V in np.linspace(50,100,51):
        # Drossel suchen, bei der Strom = Grenze
        f=lambda t:drive(V,**d0,thr=t)["I"]-lim
        t=1. if f(1.)<0 else brentq(f,.3,1.); r=drive(V,**d0,thr=t)
        if r["T"]>=np.interp(V,Vg,D): best=(V*3.6,r["I"],r["T"],t)
    print("Stromgrenze",lim,"A ->",[round(float(v),2) for v in best])
import json; M=json.load(open("erg/massen_v1.json"))
M=[[n,m,{"Mot":-199,"Spi":-236,"Reg":-143}.get(n[:3],y)] for n,m,y in M]+[["Scharfschaltstecker, Anschläge",14,-85]]
for yb in (-30,-34,-38,-42): N=[(m,yb if "Akku" in n else y) for n,m,y in M]; g=sum(a for a,_ in N); print("Akku",yb,g,"SP %.1f"%(sum(a*b for a,b in N)/g))
json.dump(M,open("erg/massen_v1.json","w"),ensure_ascii=False)
