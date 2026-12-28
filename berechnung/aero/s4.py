from system import *; import itertools,cma,time
def lk(K):
    d=json.load(open(f"erg/profil_{K}.json")); v=np.array(d["v"]); return asb.KulfanAirfoil(name=K,upper_weights=v[:8],lower_weights=v[8:16],leading_edge_weight=v[16],TE_thickness=d["TE"])
FO={"w":lk("wurzel"),"a":lk("aussen")}
FUS=[(-330,42,42),(-290,46,47),(-120,47,52),(0,47,52),(80,46,50),(160,40,43),(300,28,30),(450,21,22),(560,18,19),(690,12,14)]
def secs(b,S,k1,k2,tip=.62):
    """Tiefe relativ zur Wurzel: Knick bei .55, Aussen bei .87, Spitze"""
    h=b/2; X=[0,28,.55*h,.87*h,.97*h,h]; r=[1,1,k1,k2,k2*.82,k2*tip]
    c=S/(2*np.trapezoid(r,X)); return [(x,c*q,"w" if i<2 else "a") for i,(x,q) in enumerate(zip(X,r))]
def mass(S,b,nS,cell,mot=.23):
    m=.18+.045+.09+.12+.09+mot+nS*CELL[cell]["m"]*1.08+1.2*S+.09*(b/1.6)**2*1.0; return m
TAIL=lambda S,b:dict(b=205,ci=95,ca=62)
def pl(b,S,k1,k2,nS=9,cell="P30",fus=FUS,tail=None,mot=.23,tip=.62): return Plane(secs(b*1e3,S*1e6,k1,k2,tip),FO,tail or TAIL(S,b),fus,mass(S,b,nS,cell,mot))
if __name__=="__main__":
    t=time.time()
    print("Schleife 4: Spannweite/Flaeche bei 90 m/s und VL")
    for b in (1.5,1.6,1.7,1.8,2.0):
        for S in (.16,.18,.20,.22,.25):
            p=pl(b,S,.84,.58); V,cl=p.vlande(); print(b,S,"m=%.2f D90=%.2f D(20g,70)=%.1f VL=%.1f AR=%.1f Wurzel=%.0f"%(p.m,p.drag(90),p.drag(70,20),V,p.AR,p.secs[0][1]))
    print("Schleife 5: Zuspitzung"); 
    for k1,k2 in itertools.product((.75,.84,.92),(.45,.55,.65)):
        p=pl(1.6,.2,k1,k2); print(k1,k2,"D90 %.2f D(20g) %.1f"%(p.drag(90),p.drag(70,20)))
    print(time.time()-t)
