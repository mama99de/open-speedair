# Alternativer Rumpf fuer 6 x 21700: kleinster Querschnitt, der die Zellen mit gleicher Luft umschliesst wie der 18650-Rumpf
import json,numpy as np,sys; from scipy.optimize import minimize
from scipy.interpolate import PchipInterpolator as P
G=json.load(open("geometrie.json")); R0=np.array([[r["y"],r["breite"],r["hoehe"],r["z"]] for r in G["rumpf"]],float)
nf=lambda y:np.interp(y,[-182,-172,-120,100,190,640],[2.0,2.0,2.5,2.5,2.1,2.0])
def kontur(w,h,z,n,t=.55): q=np.linspace(0,2*np.pi,721); return np.c_[(w/2-t)*np.sign(np.cos(q))*abs(np.cos(q))**(2/n),z+(h/2-t)*np.sign(np.sin(q))*abs(np.sin(q))**(2/n)]
def luft(w,h,z,n,Z,d): K=kontur(w,h,z,n); return min(np.hypot(*(K-np.array(c)).T).min()-d/2 for c in Z)
Z18=[(9.5,-16.3),(-9.5,-16.3),(0,.2)]; a=luft(47.8,52,-3.7,2.5,Z18,18.5); print("Luft 18650: %.2f mm"%a)
d=21.4; p=22.0; zo=.4; zu=zo-np.sqrt(p*p-(p/2)**2); Z21=[(p/2,zu),(-p/2,zu),(0,zo)]; print("Zellen",Z21,"Unterkante %.1f Oberkante %.1f"%(zu-d/2,zo+d/2))
top=-3.7+26; best=None
xz=lambda w,h,z,Z,n=2.5,t=.55:(w/2-t)*(1-min(abs(Z-z)/(h/2-t),1)**n)**(1/n)
print('18650 Oeffnung innen %.1f mm, Akkublock 37,5'%(2*xz(47.8,52,-3.7,14.)))
B_=2*(p/2+d/2)+.8   # Block mit Schrumpfschlauch muss durch die Oeffnung bei z=14

for w in np.arange(51,62,.1):
    for h in np.arange(52,60,.1):
        if xz(w,h,top-h/2,14.)*2>=B_ and luft(w,h,top-h/2,2.5,Z21,d)>=a-.01:
            u=np.pi*(3*(w+h)/2-np.sqrt((3*w+h)*(w+3*h)/4))
            if best is None or u<best[0]: best=(u,w,h)
            break
print("bester Querschnitt",best); u,w,h=best; w,h=round(w,1),round(h,1); zc=round(top-h/2,2)
f=lambda y,i:float(P(R0[:,0],R0[:,i])(y))
dw,dh=w-47.8,h-52.
def st(y,k): # k = Anteil der Aufdickung; Oberkante bleibt
    b,hh,z=(f(y,i) for i in(1,2,3)); return dict(y=y,breite=round(b+dw*k,2),hoehe=round(hh+dh*k,2),z=round(z-dh*k/2,2))
V_=lambda y:dict(y=y,breite=w,hoehe=h,z=zc)
S=[st(-182,0),st(-170,.06),st(-145,.45),st(-126,.80),V_(-106),V_(-50),V_(44),st(85,.72),st(125,.3),st(165,.06),st(190,0),st(212,0),st(229,0),st(245,0),st(270,0),st(300,0),st(420,0),st(540,0),st(640,0)]
G["rumpf"]=S; G["status"]="Variante 21700"; json.dump(G,open("geometrie_21700.json","w"),indent=1,ensure_ascii=False)
fw,fh,fz=[P([q["y"] for q in S],[q[k] for q in S]) for k in("breite","hoehe","z")]
for y in(-99.5,-60,0,43.5): print("y",y,"Luft %.2f"%luft(float(fw(y)),float(fh(y)),float(fz(y)),float(nf(y)),Z21,d), "Oberkante %.2f alt %.2f"%(fz(y)+fh(y)/2,f(y,3)+f(y,2)/2))
print('Oeffnung neu bei y=-38,0,44,58:',[round(2*xz(float(fw(y)),float(fh(y)),float(fz(y)),14.),1) for y in(-38,0,44,58)],'Block',round(B_,1))
print([tuple(q.values()) for q in S])
