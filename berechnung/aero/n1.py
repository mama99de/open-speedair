# Runde 2, Schleife 15-17: guenstiger Motor (Hobbywing XRotor 3115), Zelle, Propeller, Rumpfgroesse
from final import *; import prop, itertools; from multiprocessing import Pool
MOT={900:dict(Rm=.030,I0=2.3),1050:dict(Rm=.024,I0=2.9)}   # Rm, I0: Annahme fuer die Baugroesse 3115, nicht vom Hersteller bestaetigt
prop.CELL["P30"].update(R=.0065,m=.047,Imax=60); prop.CELL["P40"].update(R=.0045,m=.067,Imax=70)
def hullN(cell,Lt=665):
    w,h=(47,54) if cell=="P40" else (42.5,49); n=40.5 if cell=="P40" else 40.
    return [(-262,n,n,-3),(-225,max(n+.5,w-4),max(n+.5,w-4),-3),(-140,w-.5,w+1,-1),(-60,w,h,0),(60,w,h,0),(125,w-3,h-9,2),(200,34,35,6),(310,23.5,24.5,10.5),(430,18,19,13),(560,15,16,15),(Lt,11,12,16)]
def mass2(cell,S,b=1600): return .125+.035+6*prop.CELL[cell]["m"]*1.09+.022+ .310*(S/.175)+.034+(.155 if cell=="P30" else .168)+.036+.018+.010+.065+.045
SMAX=.175
def dragtab(a):
    cell,S,b=a; p=Plane(secs2(b,S*1e6),FO,dict(b=170*np.sqrt(S/.175),ci=74*np.sqrt(S/.175),ca=48*np.sqrt(S/.175)),[(x,y,z) for x,y,z,_ in hullN(cell)],mass2(cell,S)); Vg=np.linspace(60,120,7); return a,[p.drag(v) for v in Vg],p.m,p.vlande()[0]
def solve2(a):
    key,D,m,VL,kv,Dp,Pp=a; cell=key[0]; M=MOT[kv]; d=dict(nS=6,cell=cell,kv=kv,Rm=M["Rm"],I0=M["I0"],V0=10,Dp=Dp,Pp=Pp,ocv=3.7,Rextra=.004,cmax=.022)
    lo,hi=30.,120.
    for _ in range(11):
        V=(lo+hi)/2; r=drive(V,**d); lo,hi=(V,hi) if r["T"]>np.interp(V,np.linspace(60,120,7),D) else (lo,V)
    s=drive(12.,**d); return key,m,VL,kv,Dp,Pp,V*3.6,r["rpm"],r["I"],r["Psh"],r["etaP"],r["etaM"],s["I"],s["T"]
if __name__=="__main__":
    with Pool(2) as P:
        DT=P.map(dragtab,[(c,S,1600) for c in ("P30","P40") for S in (.14,.155,.175)])
        J=[(k,D,m,VL,kv,a,b) for k,D,m,VL in DT if k[1]==.155 for kv in (900,1050) for a,b in ((6.8,10.5),(7,10),(8,8),(8,10),(8,12),(9,10),(9,12),(9,13),(10,12))]
        for k,D,m,VL in DT: print(k,"m %.2f VL %.1f D90 %.2f"%(m,VL,np.interp(90,np.linspace(60,120,7),D)))
        for r in P.imap(solve2,J): 
            lim=60 if r[0][0]=="P30" else 70
            print(r[0][0],r[3],"%gx%g"%r[4:6],"V %.0f rpm %.0f I %.0f Psh %.0f etaP %.2f etaM %.2f | Start I %.0f T %.0f N"%r[6:],"" if max(r[8],r[12])<=lim*1.05 else "  zu viel Strom",flush=True)
