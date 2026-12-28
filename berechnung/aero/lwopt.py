# Eigenes Leitwerksprofil: symmetrisch, CMA-ES auf XFOIL, robust ueber Re, Turbulenz (Propellerstrahl), Anstellwinkel, Totbereich
import sys,numpy as np,cma,json
from math import comb
from multiprocessing.pool import ThreadPool
from xf import polar
from lwprofil import halb,voll,lade,r
B=np.array([comb(5,i)*r**i*(1-r)**(5-i) for i in range(6)]).T*(np.sqrt(r)*(1-r))[:,None]
def fit(n): t,_=halb(lade(n)); return np.linalg.lstsq(B,t-r*t[-1],rcond=None)[0]
AL=np.array([0,.5,1,1.5,2.]); WA=np.array([.3,.25,.2,.15,.1])
FL=[(410e3,.26,9,.8),(410e3,.26,5,1.2),(410e3,.26,2.5,.8),(270e3,.26,9,.8),(270e3,.26,5,1.2)]
def cdm(v,Re,M,nc):
    p=polar(v,Re,alphas=(0,2,.5),M=M,ncrit=nc,to=5,npan=160)
    if len(p)<4 or p[0,0]>.3 or p[-1,0]<1.7: return np.nan
    return float(WA@np.interp(AL,p[:,0],p[:,2]))*1e4
def tot(v,Re=48e3,fl=3):
    # Ruderwirkung nahe Null: cl bei 3 Grad Ruder, alpha 0
    p=polar(v,Re,alphas=(0,.5,.5),ncrit=9,flap=(.7,fl),to=5,npan=160)
    return float(p[0,1]) if len(p) and p[0,0]<.1 else np.nan
def alles(v): return [cdm(v,*f[:3]) for f in FL]+[tot(v)]
def form(a,dick):
    t=B@a
    if t[1:-1].min()<=0: return None
    return voll(t,dick=dick-.0) # .6 % Hinterkante kommt dazu
if __name__=="__main__":
    dick=float(sys.argv[1]); start=sys.argv[2]; seed=int(sys.argv[3]); a0=fit(start); a0=a0*(dick/2/(B@a0).max())
    w=np.array([f[3] for f in FL]); w/=w.sum()
    def J(a):
        v=form(np.array(a),dick)
        if v is None: return 500
        e=np.array(alles(v)); t=v[:81][::-1,1]; bad=np.isnan(e[:5]).sum()
        if bad>1: return 300+bad
        cd=np.nansum(w*e[:5])/w[~np.isnan(e[:5])].sum()+3*bad
        t7=2*np.interp(.7,r,t); k=np.diff(t,2)[2:]; 
        cl=e[5] if e[5]==e[5] else 0
        rr=np.interp(np.linspace(.1,.98,60),r,t); wob=np.clip(np.diff(rr,2),0,None).sum()*100 # konkave Stellen
        return cd+600*max(0,.040-t7)+60*max(0,.125-cl)+40*max(0,wob-.03)
    es=cma.CMAEvolutionStrategy(a0,.012,dict(seed=seed,popsize=12,maxiter=60,verbose=-9)); P=ThreadPool(1)
    while not es.stop():
        X=es.ask(); es.tell(X,P.map(J,X)); json.dump(form(np.array(es.result.xbest),dick).tolist(),open(f"erg/lw_{start}_{dick}_{seed}.json","w"))
        if es.countiter%5==0: print(start,es.countiter,round(es.result.fbest,2),flush=True)
    a=es.result.xbest; print(start,dick,"J",round(es.result.fbest,2),flush=True); json.dump(form(np.array(a),dick).tolist(),open(f"erg/lw_{start}_{dick}_{seed}.json","w"))
