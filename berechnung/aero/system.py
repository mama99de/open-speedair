import warnings; warnings.filterwarnings("ignore")
import numpy as np, aerosandbox as asb, json
from prop import drive,CELL
rho=1.2; nu=1.5e-5; a0=340.; g=9.81
A=np.linspace(-6,14,61)
def nf(k,Re,M,flap=0,hinge=.77,xtr=None,size="large"):
    cs=[asb.ControlSurface(hinge_point=hinge,deflection=flap)] if flap else []
    kw=dict(alpha=A,Re=Re,mach=M,model_size=size,control_surfaces=cs,include_360_deg_effects=False)
    if xtr: kw.update(xtr_upper=xtr,xtr_lower=xtr)
    d=k.get_aero_from_neuralfoil(**kw); return np.ravel(d["CL"]),np.ravel(d["CD"]),np.ravel(d["CM"])
def kul(name,te=.0035,t=None):
    k=asb.Airfoil(name).to_kulfan_airfoil().set_TE_thickness(te)
    if t:
        m=(k.upper_weights+k.lower_weights)/2;h=(k.upper_weights-k.lower_weights)/2*t/float(k.max_thickness())
        k=asb.KulfanAirfoil(name=name,upper_weights=m+h,lower_weights=m-h,leading_edge_weight=k.leading_edge_weight,TE_thickness=te)
    return k
def cdat(k,cl,Re,M,flap=0,rough=.5,hinge=.77):
    """Mittel aus glatt und frueh gestoert (Umschlag 15 %) = Formenbau-Abschlag"""
    r=[]
    for x in (None,.15):
        C,D,_=nf(k,Re,M,flap,hinge,x); m=np.argmax(C)+1; r.append(np.interp(cl,C[:m],D[:m]))
    return r[0]*(1-rough)+r[1]*rough
def clmax(k,Re,flap=8,hinge=.77): return nf(k,Re,.05,flap,hinge)[0].max()
def cf(Re,xt=.1): # turbulent mit kurzem laminarem Anfang
    return .455/np.log10(Re)**2.58-xt*(.455/np.log10(Re)**2.58-1.328/np.sqrt(Re))
class Plane:
    def __init__(s,secs,foils,tail,fus,mass,hinge=.77,name=""):
        """secs[(x,c,foilname)] mm; tail dict; fus [(y,w,h)] mm"""
        s.secs=secs;s.F=foils;s.tail=tail;s.fus=fus;s.m=mass;s.hinge=hinge;s.name=name
        x=np.array([q[0] for q in secs])/1e3;c=np.array([q[1] for q in secs])/1e3
        s.X=(np.linspace(0,1,15)[1:]+np.linspace(0,1,15)[:-1])/2*x[-1];s.dx=x[-1]/14
        s.C=np.interp(s.X,x,c);s.S=2*np.trapezoid(c,x);s.b=2*x[-1];s.AR=s.b**2/s.S
        s.fi=[secs[max(0,np.searchsorted(x,q)-1)][2] for q in s.X]
        s.mac=2*np.trapezoid(c**2,x)/s.S
        f=np.array(fus,float)/1e3; per=np.pi*(3*(f[:,1]+f[:,2])/2-np.sqrt((3*f[:,1]+f[:,2])*(f[:,1]+3*f[:,2])/4)); 
        s.Lf=f[-1,0]-f[0,0]; s.Swf=np.trapezoid(per,f[:,0]); s.df=np.sqrt((f[:,1]*f[:,2]).max())
        t=tail; s.St=2*t["b"]*(t["ci"]+t["ca"])/2/1e6; s.ct=(t["ci"]+t["ca"])/2e3
    def drag(s,V,n=1.,detail=False,rough=.5):
        q=.5*rho*V*V; CL=s.m*g*n/(q*s.S); M=V/a0
        Cw=0
        for f in set(s.fi):  # 3 Re-Stuetzen
            idx=[i for i in range(14) if s.fi[i]==f]; cs=s.C[idx]; R=np.unique(np.round([cs.min(),cs.mean(),cs.max()],4))
            cd=[cdat(s.F[f],CL,V*c/nu,M,rough=rough,hinge=s.hinge) for c in R]
            Cw+=2*np.sum(np.interp(cs,R,cd)*cs)*s.dx
        Dw=q*Cw*1.02
        Di=q*s.S*CL**2/(np.pi*s.AR*.93)
        lf=s.Lf/s.df; FF=1+1.5/lf**1.5+7/lf**3
        Df=q*s.Swf*cf(V*s.Lf/nu,.08)*FF*1.12     # 12 % Spalte, Deckel, Antenne
        Dt=q*s.St*2*cf(V*s.ct/nu,.3)*(1+2*.08+60*.08**4)*1.05
        Dx=.06*(Dw+Dt)+q*2.0e-5                 # Interferenz, Ruderhebel, Kuehlluft
        D=Dw+Di+Df+Dt+Dx
        return (D,dict(Fluegel=Dw,induziert=Di,Rumpf=Df,Leitwerk=Dt,Rest=Dx,CL=CL)) if detail else D
    def vlande(s,flap=12):
        i=0; cl=.9*clmax(s.F[s.fi[0]],12*s.mac/nu,flap,s.hinge)*.93; return np.sqrt(2*s.m*g/(rho*s.S*cl)),cl
def vmax(pl,dr,verbose=False):
    lo,hi=40.,150.
    for _ in range(14):
        V=(lo+hi)/2; r=drive(V,**dr)
        if r["T"]>pl.drag(V): lo=V
        else: hi=V
    r=drive(V,**dr); return V,r
