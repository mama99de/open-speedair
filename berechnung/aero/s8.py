from s7 import *; import sys
# reale Motoren (Herstellerdaten): kv,Rm,I0@10V,Masse,D,L,Imax
MOT={"HK-3226-900":dict(kv=900,Rm=.019,I0=2.21,V0=10,m=.239,Imax=60)}
PR=[(7,10),(7.5,10),(8,8),(8,10),(8,12),(8.5,11),(9,9),(9,10),(9,12),(9,13),(10,10),(10,12),(10,14),(11,12)]
def run(a):
    nS,cell,D,Pp,Dv,k=a; Df=lambda v:np.interp(v,np.linspace(50,130,9),Dv)*k; M=MOT["HK-3226-900"]
    d=dict(nS=nS,cell=cell,kv=900,Rm=M["Rm"],I0=M["I0"],V0=10,Dp=D,Pp=Pp,ocv=3.7,Rextra=.004,cmax=.022)
    lo,hi=30.,130.
    for _ in range(11):
        V=(lo+hi)/2; r=drive(V,**d); lo,hi=(V,hi) if r["T"]>Df(V) else (lo,V)
    s=drive(12.,**d); return nS,cell,D,Pp,k,V*3.6,r["rpm"],r["I"],r["Psh"],r["etaP"],s["I"],s["T"]
if __name__=="__main__":
    J=[]
    for nS,cell in ((6,"P40"),(7,"P30"),(8,"P30"),(8,"P40")):
        p=pl(1.6,.17,.84,.58,nS,cell,fus(cell),mot=.239); Dv=[p.drag(v) for v in np.linspace(50,130,9)]
        for D,Pp in PR: J.append((nS,cell,D,Pp,Dv,1.0))
    with Pool(2) as P:
        for r in P.imap(run,J): print(r[0],r[1],"%gx%g"%r[2:4],"V=%.0f rpm=%.0f I=%.0f Psh=%.0f eta=%.2f | 12 m/s: I=%.0f T=%.0f N"%r[5:],flush=True)
