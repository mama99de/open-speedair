import sys
import n2; from n2 import *
DRB=dict(nS=6,cell="P30",kv=1050,Rm=.031,I0=2.8,V0=24,ocv=3.7,Rextra=.004)
F3=[(a,b,c) for a,b,c,_ in hull3(L1=-215)]
SW=.16
def P_(m=1.09,t=None): return Plane(secs2(1600,SW*1e6),FO,t or dict(b=160,ci=70,ca=46),F3,m)
if __name__=="__main__":
    p=P_(); print("Schleife 21 kaufbare Speed-Klappblaetter, Motor mit Herstellerwerten 31 mOhm / 2,8 A")
    Vg=np.linspace(60,120,7);D=[p.drag(v) for v in Vg]
    for Dp,Pp,cm in ((6.8,10.5,.021),(7,12.5,.021),(7,13,.021),(8.2,17,.022),(8,10,.022),(8,12,.022)):
        d=dict(DRB,Dp=Dp,Pp=Pp,cmax=cm); lo,hi=40,120
        for _ in range(12):
            V=(lo+hi)/2;r=drive(V,**d); lo,hi=(V,hi) if r["T"]>np.interp(V,Vg,D) else (lo,V)
        s=drive(12,**d); q=drive(30,**d); print(Dp,Pp,"V %.0f km/h I %.0f rpm %.0f Psh %.0f etaP %.2f etaM %.2f Verlust Motor %.0f W | 12 m/s: I %.0f T %.1f N (T/G %.2f) | 30 m/s T %.1f"%(V*3.6,r["I"],r["rpm"],r["Psh"],r["etaP"],r["etaM"],r["Ub"]*r["I"]-r["Psh"],s["I"],s["T"],s["T"]/p.m/9.81,q["T"]))
    print("Schleife 22 Schwerpunkt/Leitwerk mit kurzer Nase"); 
    s9.secs=lambda b,S,k1,k2,tip=.62: secs2(b,S,k1,k2,tip); s9.hull=lambda: hull3(L1=-215)
    for ym,yb,bt,ci,ca,G_ in ((-225,-55,160,70,46,42),(-225,-45,150,68,44,42),(-215,-40,150,68,44,42),(-215,-35,140,66,42,42),(-215,-45,140,66,42,45)):
        m,x=cg(massen(SW,ym,yb)); A,sc=s9.ap(SW,1.6,.84,.58,ci,ca,bt,G_,580); s=stab(A,x,m=m); print(ym,yb,bt,ci,ca,G_,"m %.3f SP %.1f SM VLM-3 %.1f %% Cnb %.3f"%(m,x,vlm_sm(A,x)*100-3,s[1]))
    print("Schleife 23 Holm/Flattern neuer Fluegel"); holm.SEC=secs2(1600,SW*1e6)
    q=.5*1.2*98**2; L=q*SW*.95
    for A0 in (28,34,40):
        for nm,tf in (("Biax bis 600",lambda x:.315 if x<600 else .215),("Biax bis 700",lambda x:.315 if x<700 else .215)):
            w=build(A0,tf); r=w.stress(L); f=w.flutter(); w2=build(A0,tf,.7); w2.xcg=w2.xcg+.05; f2=w2.flutter(); print(A0,nm,"Grenzlast %.0f N (%.0f g) Fluegel %.0f g"%(L,L/1.09/9.81,2*np.sum(w.m)*20),{k:round(float(v),1) for k,v in r.items()},"Flattern vorsichtig",f2[1],"Div",f2[2])
