# Leitwerksprofile im Vergleich, alle mit gleicher Hinterkante 0,6 %
import numpy as np,json,aerosandbox as asb
from xf import polar
from multiprocessing.pool import ThreadPool
r=(1-np.cos(np.linspace(0,np.pi,81)))/2
def halb(A):
    A=np.asarray(A,float); A=A-[A[:,0].min(),0]; A=A/A[:,0].max(); i=A[:,0].argmin(); o,u=A[:i+1][::-1],A[i:]
    from scipy.interpolate import PchipInterpolator as P
    f=lambda q:P(*(lambda s,y:(s[np.r_[True,np.diff(s)>1e-9]],y[np.r_[True,np.diff(s)>1e-9]]))(np.sqrt(np.clip(q[:,0],0,1)),q[:,1]))(np.sqrt(r))
    a,b=f(o),f(u); return (a-b)/2,np.abs(a+b).max()/2
def voll(t,te=.006,dick=None):
    t=t-r*t[-1]
    if dick: t=t*dick/(2*t.max())
    t=t+r*te/2; return np.r_[np.c_[r,t][::-1],np.c_[r,-t][1:]]
def lade(n):
    p="/home/claude/jx/Airfoils/JX-Fe/%s.dat"%n
    if n.startswith("JX"): return np.array([list(map(float,l.split())) for l in open(p).read().splitlines()[1:] if len(l.split())==2])
    return asb.Airfoil(n).coordinates
if __name__=="__main__":
    N=["naca0008","JX-Fe-250","JX-Fe-150","ht08","ht12","ht13","ht14","ht21","sd8020"]; H={}
    for n in N:
        t,m=halb(lade(n)); v=voll(t); H[n]=v; d=2*np.interp(np.linspace(0,1,1001),r,(v[:81][::-1,1])); print("%-10s Dicke %.2f %% bei %.0f %%, original TE %.2f, Woelbung %.3f, Dicke bei 70 %%: %.2f"%(n,d.max()*100,d.argmax()/10,t[-1]*200,m*100,d[700]*100))
    def job(a):
        n,Re,M,nc,al,fl=a; p=polar(H[n],Re,alphas=al,M=M,ncrit=nc,flap=fl); return a,p
    J=[(n,Re,M,nc,(0,3,.5),None) for n in N for Re,M,nc in((400e3,.26,9),(400e3,.26,5),(270e3,.26,9),(270e3,.26,5),(45e3,0,9))]
    R=ThreadPool(2).map(job,J); print("cd*1e4 bei alpha 0 / 1 / 2, cl(1) cl(2)")
    for a,p in R:
        g=lambda al,c:(p[np.isclose(p[:,0],al),c]*(1e4 if c==2 else 1)).round(3).tolist(); print(a[0],int(a[1]),a[3],g(0,2),g(1,2),g(2,2),"cl",g(.5,1),g(1,1),g(2,1),"xtr",g(0,5))
