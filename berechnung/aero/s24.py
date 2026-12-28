from system import *; import cma,sys,time
from multiprocessing import Pool
KIND=sys.argv[1]; TM=float(sys.argv[2]); OUT=sys.argv[3]
# (CL,Re,M,Gewicht) je Station
if KIND=="wurzel": PT=[(.02,9e5,.26,1.),(.08,8e5,.24,.5),(.35,6e5,.18,.35),(.6,2.5e5,.08,.15)]; TMIN=TM; CLM=1.17; RL=1.25e5; BASE=["mh54","mh30"]
else: PT=[(.02,5e5,.26,1.),(.08,4.5e5,.24,.5),(.35,3.5e5,.18,.35),(.6,1.5e5,.08,.15)]; TMIN=TM; CLM=1.10; RL=8e4; BASE=["mh54","mh30"]
TE=.0035 if KIND=="wurzel" else .005
def mk(v): return asb.KulfanAirfoil(name=KIND,upper_weights=v[:8],lower_weights=v[8:16],leading_edge_weight=v[16],TE_thickness=TE)
def f(v,full=False,size="large"):
    k=mk(v); J=0; det=[]
    AA=np.linspace(-4,8,33); n=len(AA)
    al=np.concatenate([AA]*(2*len(PT))); Re=np.concatenate([np.full(n,p[1]) for p in PT for _ in (0,1)]); xt=np.concatenate([np.full(n,x) for p in PT for x in (1.,.15)]); M=np.concatenate([np.full(n,p[2]) for p in PT for _ in (0,1)])
    try: d=k.get_aero_from_neuralfoil(alpha=al,Re=Re,mach=M,xtr_upper=xt,xtr_lower=xt,model_size=size,include_360_deg_effects=False)
    except Exception: return 1e4
    C=d["CL"].reshape(-1,n);D=d["CD"].reshape(-1,n);cf=d["analysis_confidence"].reshape(-1,n);cm=d["CM"].reshape(-1,n)
    p=0
    for i,(cl,_,_,w) in enumerate(PT):
        r=0
        for j in (0,1):
            q=2*i+j;m=np.argmax(C[q])+1; o=[np.interp(cl+e,C[q][:m],D[q][:m]) for e in (0,-.04,.04)]; r+=.5*(.5*o[0]+.25*o[1]+.25*o[2]); det.append(o[0]*1e4)
            p+=max(0,.9-np.interp(cl,C[q][:m],cf[q][:m]))*200
        J+=w*r*1e4
    c2=float(np.interp(.02,C[0][:np.argmax(C[0])+1],cm[0][:np.argmax(C[0])+1])); p+=max(0,-.035-c2)*2000
    x=np.array([.2,.3,.35,.6,.77,.9]);t=k.local_thickness(x);need=np.array([.066,TMIN*.975,TMIN*.96,.052 if KIND=="wurzel" else .048,.030,.0135]); p+=np.maximum(0,need-t).sum()*6000
    b=k.get_aero_from_neuralfoil(alpha=np.linspace(4,14,16),Re=RL,mach=.04,model_size=size,include_360_deg_effects=False,control_surfaces=[asb.ControlSurface(hinge_point=.77,deflection=10)])["CL"].max(); p+=max(0,CLM-b)*150
    s=lambda q:np.sum(np.diff(q,2)**2); p+=max(0,s(v[:8])-.10)*300+max(0,s(v[8:16])-.10)*300
    return (J+p,J,p,np.round(det,1),round(c2,4),round(float(b),3),np.round(t,4)) if full else J+p
def run(a):
    n,seed=a; g=kul(n,TE,TMIN*1.01 if KIND!="x" else None); v0=np.r_[g.upper_weights,g.lower_weights,g.leading_edge_weight]
    es=cma.CMAEvolutionStrategy(v0,.018,dict(maxfevals=6000,verbose=-9,seed=seed)); es.optimize(f); return n,v0,es.result.xbest
if __name__=="__main__":
    t=time.time(); out=[]
    with Pool(2) as p:
        for n,v0,v in p.imap_unordered(run,[(b,i+1) for i,b in enumerate(BASE)]):
            a,b=f(v0,True,"large"),f(v,True,"large"); print(n,"vorher",a,"\n    nachher",b,flush=True); out.append((b[0],n,list(map(float,v))))
    out.sort(); json.dump(dict(basis=out[0][1],TE=TE,v=out[0][2],alle=out),open(f"erg/profil_{OUT}.json","w")); print(KIND,"beste Basis",out[0][1],time.time()-t)
