# Schleife 27: Kreuz-, T- und V-Leitwerk bei GLEICHER Hoehen- und Seitenstabilitaet
from n3 import *
import freeze2; from freeze2 import Hh,FO,DRB
from n4 import shape,foilof
q=lambda V:.5*rho*V*V; xc,cc,yl=shape("schwung"); S=.16; mac=2*np.trapezoid(cc**2,xc)/S/1e9
F=[(a,b,c) for a,b,c,_ in Hh]
wing=[asb.WingXSec(xyz_le=[y/1e3,a/1e3,.018+max(a-30,0)*np.tan(np.radians(2))/1e3],chord=b/1e3,airfoil=FO[foilof(a)].to_airfoil()) for a,b,y in list(zip(xc,cc,yl))[::2]+[(xc[-1],cc[-1],yl[-1])]]
T8=asb.Airfoil("naca0008"); xcg=-.008; lt=.580
def surf(name,b,ci,ca,ang,x0=0,z0=.012,sym=True):
    g=np.radians(ang); X=[asb.WingXSec(xyz_le=[lt-.25*c,x0+s*np.cos(g),z0+s*np.sin(g)],chord=c,airfoil=T8) for s,c in ((0,ci),(b/2,(ci+ca)/2),(b,ca))]; return asb.Wing(name=name,symmetric=sym,xsecs=X)
def deriv(tails):
    A=asb.Airplane(wings=[asb.Wing(name="W",symmetric=True,xsecs=wing)]+tails,s_ref=S,c_ref=mac,b_ref=1.6,xyz_ref=[xcg,0,0]); o=[]
    for a,b in ((0,0),(2,0),(0,3)): d=asb.VortexLatticeMethod(A,asb.OperatingPoint(velocity=60,alpha=a,beta=b),spanwise_resolution=3,chordwise_resolution=4,xyz_ref=[xcg,0,0]).run(); o.append(d)
    f=lambda k,i:float(np.ravel(o[i][k])[0]); return -(f("Cm",1)-f("Cm",0))/(f("CL",1)-f("CL",0)),(f("Cn",2)-f("Cn",0))/np.radians(3)
def panels(ps,V,nj): # ps [(b,ci,ca,anzahl)], nj Zahl der Uebergaenge zum Rumpf/zwischen Flossen
    D=0; Sg=0
    for b,ci,ca,n in ps:
        s=np.linspace(0,1,9); c=ci+(ca-ci)*s; cd=np.array([cdat8(ck,V) for ck in c]); D+=n*np.trapezoid(cd*c,s*b)*q(V); Sg+=n*b*(ci+ca)/2
    t=.08*ps[0][1]; Dj=nj*q(V)*t*t*(17*.08**2-.05+.35)   # Hoerner, Eckenwiderstand; +0,35 fuer Fugen/Ruderhebel
    return D+Dj,Dj,Sg
K8=T8.to_kulfan_airfoil().set_TE_thickness(.006); _c={}
def cdat8(c,V):
    k=(round(c,4),V)
    if k not in _c: _c[k]=float(cdat(K8,0.0,V*c/nu,V/a0,hinge=.7))
    return _c[k]
from scipy.optimize import brentq
V0=95.; soll=deriv([surf("V",.155,.069,.045,42,.006)]); print("Zielwerte aus V-Leitwerk: SM(ohne Rumpf) %.3f Cn_beta %.4f"%soll)
def kreuz(z0,x0=.006,T_=False):
    # Hoehenflosse: Streckung wie V-Panel; Seitenflosse einseitig nach oben
    bh,bv=.11,.11
    for _ in range(7):
        def tl(bh,bv): 
            ch=(.52*bh,.34*bh) if False else (.058*(bh/.115)**.5,.040*(bh/.115)**.5); cv=(.078*(bv/.12)**.5,.052*(bv/.12)**.5)
            return [surf("H",bh,ch[0],ch[1],0,0.0 if T_ else x0,(.012+bv) if T_ else z0),surf("S",bv,cv[0],cv[1],90,0,.016,False)],ch,cv
        bh=brentq(lambda b:deriv(tl(b,bv)[0])[0]-soll[0],.05,.22,xtol=1e-3); bv=brentq(lambda b:deriv(tl(bh,b)[0])[1]-soll[1],.05,.25,xtol=1e-3)
        if _>2: break
    return tl(bh,bv),bh,bv
res={}; ps=[(.155,.069,.045,2)]; D,Dj,A=panels(ps,V0,2); res["V-Leitwerk 42 Grad"]=(D,Dj,A)
for nm,z0,T_,nj in (("Kreuzleitwerk",.012,False,3),("T-Leitwerk",.012,True,3)):
    (w,ch,cv),bh,bv=kreuz(z0,T_=T_); ps=[(bh,ch[0],ch[1],2),(bv,cv[0],cv[1],1)]; D,Dj,A=panels(ps,V0,nj); res[nm]=(D,Dj,A); print(nm,"Hoehenflosse 2x%.0f mm (%.0f/%.0f), Seitenflosse %.0f mm (%.0f/%.0f)"%(bh*1e3,ch[0]*1e3,ch[1]*1e3,bv*1e3,cv[0]*1e3,cv[1]*1e3),"erreicht",[round(float(v),4) for v in deriv(w)])
for g in (36,39,45):
    pass
base=Plane([(a,b,foilof(a)) for a,b in zip(xc,cc)],FO,dict(b=155,ci=69,ca=45),F,1.09); Vg=np.linspace(60,120,7)
Dg=np.array([base.drag(v) for v in Vg]); DV=np.array([panels([(.155,.069,.045,2)],float(v),2)[0] for v in Vg]); T0=base.drag(95,detail=True)[1]["Leitwerk"]
d=dict(DRB,Dp=7,Pp=12.5,cmax=.021)
for n,(D,Dj,A) in res.items():
    extra=(D-res["V-Leitwerk 42 Grad"][0])/q(V0); lo,hi=40,120
    for _ in range(14):
        V=(lo+hi)/2;r=drive(V,**d); lo,hi=(V,hi) if r["T"]>np.interp(V,Vg,Dg)+extra*q(V) else (lo,V)
    print(n,"Flaeche %.0f cm2 Widerstand bei 342 km/h %.3f N (davon Ecken %.3f) -> Vmax %.1f km/h"%(A*1e4,D,Dj,V*3.6))
