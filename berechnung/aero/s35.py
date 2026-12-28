from leitwerk import *
def Vm(F2,ps,m,extra=0,k=1.,ro=.5,nj=2,T=None):
    global K8,_c
    p=Plane([(a,b,foilof(a)) for a,b in zip(xc,cc)],FO,dict(b=ps[0]*1e3,ci=ps[1]*1e3,ca=ps[2]*1e3),F2,m); D=[]
    for v in Vg:
        d=p.drag(float(v),rough=ro,detail=True); L0=d[1]["Leitwerk"]; D.append(d[0]*k-L0*k+panels([(*ps,2)],float(v),nj)[0]*k)
    D=np.array(D)+extra*np.array([q(v) for v in Vg]); lo,hi=40,120
    for _ in range(14):
        V=(lo+hi)/2;r=drive(V,**d0); lo,hi=(V,hi) if r["T"]>np.interp(V,Vg,D) else (lo,V)
    return V*3.6
d0=dict(DRB,Dp=7,Pp=12.5,cmax=.021)
ref=(.155,.069,.045); print("== Aufteilung bei 342 km/h",{a:round(float(b),2) for a,b in base.drag(95,detail=True)[1].items()})
v0=Vm(F,ref,1.115); print("Bezug %.1f km/h"%v0)
print("== 35 Leitwerkshebel (gleiche Stabilitaet: Flaeche*Hebel konstant fuer Hoehe; Rohr laenger/kuerzer)")
for y4 in (480,530,580,630,680,730):
    s=(588/(y4+8))**.5; ps=tuple(v*s for v in ref); F2=[(a if a<100 else 100+(a-100)*(y4+60-100)/540,b,c) for a,b,c in F]; print(y4,"Panel %.0f mm"%(ps[0]*1e3),"%.1f km/h, dazu Seitenwirkung %.0f %%"%(Vm(F2,ps,1.115+(y4-580)*.07e-3+(ps[0]/.155)**2*.032-.032),100*(s*s*(y4+8)/588)))
print("== 36 Leitwerksdicke")
for t in ("0006","0007","0008","0009"):
    K8=asb.Airfoil("naca"+t).to_kulfan_airfoil().set_TE_thickness(.006); import leitwerk; leitwerk.K8=K8; leitwerk._c.clear(); print(t,"%.1f km/h, Dicke innen %.1f mm"%(Vm(F,ref,1.115),69*int(t)/100))
leitwerk.K8=asb.Airfoil("naca0008").to_kulfan_airfoil().set_TE_thickness(.006); leitwerk._c.clear()
print("== 37 Rumpf"); 
for n,f in (("Heckrohr 15 % duenner",lambda a,b,c:(a,b*(1-.15*(a>120)),c*(1-.15*(a>120)))),("ganzer Rumpf 2 mm schlanker (nur ohne Akkuluft)",lambda a,b,c:(a,b-2,c-2)),("ganzer Rumpf 2 mm dicker",lambda a,b,c:(a,b+2,c+2)),("Heckrohr 15 % dicker",lambda a,b,c:(a,b*(1+.15*(a>120)),c*(1+.15*(a>120))))): print(n,"%.1f km/h"%Vm([f(*x) for x in F],ref,1.115))
print("== 38 Stoerwiderstaende (CdA mm2)")
for n,A in (("Ruderspalte ungedichtet, 2 x 0,7 m",2*.7*.0004*.35*2),("aussenliegende Gestaenge 4 x 8 mm hoch, 1,5 mm dick",4*.008*.0015*1.1+4*.006*.004*.5),("Kuehlluft 8x13 mm Einlass ungeregelt",.0001*.6),("Schraubenkoepfe M4 aufgesetzt",2*7.6e-3*2.2e-3*.9)): print(n,"%.0f mm2 -> -%.1f km/h"%(A*1e6,v0-Vm(F,ref,1.115,extra=A)))
print("== 39 Oberflaeche"); 
for ro in (.2,.35,.5,.65,.8,1.): print("Rauheitsanteil",ro,"%.0f km/h"%Vm(F,ref,1.115,ro=ro))
