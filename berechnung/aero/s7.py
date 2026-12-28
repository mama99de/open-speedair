from s4 import *; from prop import bemt; from multiprocessing import Pool
def dragfun(p):
    V=np.linspace(50,130,9); D=np.array([p.drag(v) for v in V]); return lambda v:np.interp(v,V,D)
KM=131.; # kv*sqrt(Rm) eines ca. 230-g-Aussenlaeufers
def solve(Dp,Pp,nS,cell,I,Df,ocv=3.7,cmax=.022,rmax=36000):
    """Dauerpunkt bei Strom I: V, n, kv"""
    C=CELL[cell]; Ub=nS*(ocv-I*C["R"])-I*.004
    def Psh(kv): 
        Rm=(KM/kv)**2/1.0; I0=1.6*np.sqrt(kv/700); return (Ub-I*Rm)*(I-I0),Rm
    lo,hi=50.,130.; 
    def nT(V):
        a,b=3000.,60000.
        for _ in range(16):
            n=(a+b)/2
            if bemt(Dp,Pp,n,V,cmax=cmax,N=16,Dhub=.040)[0]<Df(V): a=n
            else: b=n
        return n
    kv=900.; 
    for _ in range(11):
        V=(lo+hi)/2; n=nT(V); T,Q,P,e,cl=bemt(Dp,Pp,n,V,cmax=cmax,N=16,Dhub=.040)
        for _ in range(3): kv=n/max(Ub-I*(KM/kv)**2,1)
        if P<Psh(kv)[0]: lo=V
        else: hi=V
    return V,n,kv,P,e,Ub,cl
def job(a):
    nS,cell,I,Dp,Pp,Dv=a; Df=lambda v:np.interp(v,np.linspace(50,130,9),Dv)
    V,n,kv,P,e,Ub,cl=solve(Dp,Pp,nS,cell,I,Df); return dict(nS=nS,cell=cell,I=I,D=Dp,P=Pp,V=V*3.6,rpm=n,kv=kv,Psh=P,eta=e,Ub=Ub,cl=cl)
def fus(cell):
    k={"P30":0,"P40":6.5,"P50":6.5}[cell]; return [(y-(20 if k else 0)*(y<0),w+k*(w>40),h+k*(h>40)) for y,w,h in FUS]
if __name__=="__main__":
    jobs=[]
    for nS in (6,8,9,10):
        for cell,I in (("P30",45),("P30",60),("P40",80),("P50",70)):
            p=pl(1.6,.17,.84,.58,nS,cell,fus(cell)); Dv=[p.drag(v) for v in np.linspace(50,130,9)]
            VL=p.vlande()[0]
            for D in (7,8,9,10,11):
                for r in (1.0,1.2,1.45): jobs.append((nS,cell,I,D,D*r,Dv))
    t=time.time()
    with Pool(2) as P: R=P.map(job,jobs)
    json.dump(R,open("erg/antrieb1.json","w"),default=float)
    for nS in (6,8,9,10):
        for cell,I in (("P30",45),("P30",60),("P40",80),("P50",70)):
            q=sorted([r for r in R if (r["nS"],r["cell"],r["I"])==(nS,cell,I)],key=lambda r:-r["V"])[:2]
            m=pl(1.6,.17,.84,.58,nS,cell,fus(cell)); print(nS,cell,I,"m=%.2f VL=%.1f"%(m.m,m.vlande()[0]),[{k:(round(float(r[k]),2)) for k in("D","P","V","rpm","kv","Psh","eta")} for r in q],flush=True)
    print(time.time()-t)
