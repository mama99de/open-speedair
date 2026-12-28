# Schleife 53: Antriebsstroeme. Akkustrom Ib = d*Im (d = Tastgrad), Verluste, Erwaermung
from n4 import *; from prop import bemt,CELL; from scipy.optimize import brentq
import json
KV=1050;RM=.031;RE=.0035;KT=60/(2*np.pi*KV);NS=6
def zustand(V,d,ocv=3.7,Rc=.0065,Rk=.004,cmax=.021):
    """d Tastgrad 0..1; ocv Leerlaufspannung je Zelle; Rc Zelle warm; Rk Kabel/Stecker"""
    Rb=NS*Rc+Rk; lo,hi=500.,NS*ocv*KV
    for _ in range(45):
        n=(lo+hi)/2;T,Q,P,eta,cl=bemt(7,12.5,n,V,cmax=cmax); I0=2.8*(.4+.6*n/(24*KV)); Im=Q/KT+I0
        if d*(NS*ocv-d*Im*Rb)-Im*(RM+RE)-n/KV>0: lo=n
        else: hi=n
    Ib=d*Im;Ub=NS*ocv-Ib*Rb
    return dict(n=n,T=T,Ib=Ib,Im=Im,Ub=Ub,Pel=Ub*Ib,Pw=P,Pcu=Im**2*RM,Pfe=max(I0*n/KV,0),Pesc=Im**2*RE+.012*Ub*Im*.35+1.5,Pz=Ib**2*Rc,eta=T*V/(Ub*Ib) if V else 0)
def begrenzt(V,lim,**k):
    f=lambda d:zustand(V,d,**k)["Ib"]-lim
    d=1. if f(1.)<=0 else brentq(f,.15,1.,xtol=1e-3); return d,zustand(V,d,**k)
if __name__=="__main__":
    print("V km/h | ohne Grenze: Ib rpm T | 60-A-Grenze: Tastgrad Ib Im Ub Pel T Pcu+Pfe Pesc Pz")
    out=[]
    for kmh in (0,40,80,120,160,200,240,280,300,320,335,350):
        V=max(kmh/3.6,.5);a=zustand(V,1.);d,b=begrenzt(V,60); out.append((kmh,a,d,b))
        print(f"{kmh:3d} | {a['Ib']:.0f} {a['n']:.0f} {a['T']:.1f} | {d*100:.0f}% {b['Ib']:.0f} {b['Im']:.0f} {b['Ub']:.1f}V {b['Pel']:.0f}W {b['T']:.1f}N {b['Pcu']+b['Pfe']:.0f}W {b['Pesc']:.0f}W {b['Pz']:.0f}W")
    print("voller Akku 4,1 V, 200 km/h:",{k:round(float(v),1) for k,v in zustand(55.6,1.,ocv=4.1).items()}); print("voll, 335:",{k:round(float(v),1) for k,v in zustand(93,1.,ocv=4.1).items()}); print("leer 3,3, 335:",{k:round(float(v),1) for k,v in zustand(93,1.,ocv=3.3).items()})
