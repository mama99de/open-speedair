# Schleife 13: Masse, Schwerpunkt, Laminat zusammen; Festlegung
from holm import *
wing=W(42,lambda x:3 if x<300 else 2)
mw=2*np.sum(wing.m)*20/1e3
M3=[("Motor Scorpion HK-3226-900KV",.239,-192),("Spinner, Mittelstück, Blätter",.045,-250),("Akku 8S1P EVE 30PL",.410,-40),("Regler Flipsky Mini FSESC6.8",.095,100),("Flügel roh",round(mw,3),14),("4 Flügelservos",.034,35),("Rumpf mit Deckel",.170,95),("V-Leitwerk",.036,612),("2 Leitwerksservos",.018,215),("Empfänger mit Antenne",.010,160),("Kabel, Stecker, BEC",.075,30),("Schrauben, Halter, Gestänge",.045,30)]
def dcg(yb): 
    L=[(a,b,yb if a.startswith("Akku") else c) for a,b,c in M3]; return cg(L)
for yb in (-60,-50,-40,-30,-20,-10): print("Akku-Mitte",yb,"-> m %.3f SP %.1f"%dcg(yb))
F=[(a,b,c) for a,b,c,_ in hull2()]
import s4
s4.secs=lambda b,S,k1,k2,tip=.62: secs2(b,S,k1,k2,tip); import s9; s9.secs=s4.secs
m,x0=dcg(-40)
for bt,ci,ca,G in ((160,72,46,42),(170,74,48,42),(175,78,50,40)):
    A,sc=s9.ap(.175,1.6,.84,.58,ci,ca,bt,G,605); mac=A.c_ref*1e3
    for x in (-10,-5,0,5): print(bt,ci,ca,G,"SP",x,"SM VLM %.1f %% (minus Rumpf ca. 3 %%)"%(vlm_sm(A,x)*100),"mac %.1f"%mac)
p=Plane(sc,FO,TL,F,m); print("m",m,"S",p.S,"VL",p.vlande())
for k,ro,t in ((1,.2,"glatt"),(1,.5,"mittel"),(1.25,.8,"vorsichtig")):
    Vg=np.linspace(70,125,6);D=[p.drag(v,rough=ro)*k for v in Vg]; lo,hi=60,130
    for _ in range(12):
        V=(lo+hi)/2;r=drive(V,**M8); lo,hi=(V,hi) if r["T"]>np.interp(V,Vg,D) else (lo,V)
    print(t,"V %.0f km/h I %.0f A Psh %.0f W rpm %.0f T %.1f N"%(V*3.6,r["I"],r["Psh"],r["rpm"],r["T"]))
print("Flaechenlast g/dm2",m*1e3/17.5,"Grenzlast n=",958/m/9.81)
