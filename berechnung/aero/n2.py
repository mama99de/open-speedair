# Schleife 18-22: Rumpf schlanker, Schwerpunkt, Leitwerk, Flaeche/Spannweite, Profil bei neuer Re-Zahl, alles mit neuem Antrieb
from n1 import *
import s9
CELLN="P30"
def hull3(w=43,h=50,n=40.,L1=-300,Lt=640):
    if L1==-182: return [(-182,40,40,-3),(-170,40.3,40.4,-3),(-145,42.9,43.9,-3),(-118,46,48.6,-3.2),(-92,47.6,51.4,-3.5),(-50,47.8,52,-3.7),(42,47.8,51.9,-3.7),(85,45,44.5,-2.6),(125,39.5,37.5,-.6),(190,30.5,29.5,2.1),(300,21,22,6),(420,17,18,9),(540,14.5,15.5,11),(Lt,10.5,11.5,12.3)]  # v2: Motor frei vor dem Rumpf
    if L1==-215: return [(-215,42,42,-3),(-173,42,42,-3),(-150,45.6,47.5,-2.8),(-108,47.6,51.2,-3.4),(-50,47.8,52,-3.7),(42,47.8,51.9,-3.7),(85,45,44.5,-2.6),(125,39.5,37.5,-.6),(190,30.5,29.5,2.1),(300,21,22,6),(420,17,18,9),(540,14.5,15.5,11),(Lt,10.5,11.5,12.3)]  # v1 nach Sicherheitspruefung: Isolierabstand am Akku, Motorspant hinten
    return [(L1,n,n,-3),(L1+30,n+.5,n+.5,-3),(-150,w+.2,w+1.5,-2),(-108,w+1.3,47.5,-1.5),(-50,w+1.4,48.6,-1.8),(42,w+1.4,48.4,-1.9),(85,w-1,39.5,-1.2),(125,37,34.5,.3),(190,30,29,2.3),(300,21,22,6),(420,17,18,9),(540,14.5,15.5,11),(Lt,10.5,11.5,12.3)]
def massen(S,ym,yb,yt=585): 
    mw=.262*(S/.155)**1.0
    return [("Motor XRotor 3115-1050KV",.126,ym),("Spinner, Mittelstück, Blätter",.038,ym-45),("Akku 6S1P EVE 30PL",.305,yb),("Regler Sequre 28120",.026,ym+47),("Kondensator, Kabel, Stecker",.050,-60),("Flügel roh",round(mw,3),14),("4 Flügelservos",.034,35),("Rumpf mit Deckel",.140,70),("V-Leitwerk",.032,yt+8),("2 Leitwerksservos",.018,190),("Empfänger mit Antenne",.008,160),("Schrauben, Halter, Gestänge",.040,30)]
DR=dict(nS=6,cell="P30",kv=1050,Rm=.024,I0=2.9,V0=10,Dp=8,Pp=12,ocv=3.7,Rextra=.004,cmax=.022)
def vm(p,k=1.,ro=.5,dr=DR):
    Vg=np.linspace(60,120,7);D=[p.drag(v,rough=ro)*k for v in Vg]; lo,hi=40,120
    for _ in range(12):
        V=(lo+hi)/2;r=drive(V,**dr); lo,hi=(V,hi) if r["T"]>np.interp(V,Vg,D) else (lo,V)
    return V,r
if __name__=="__main__":
    print("Schleife 18 Schwerpunkt: Motor-/Akkulage")
    for ym,yb in ((-250,-60),(-270,-70),(-270,-80),(-280,-90),(-200,-40)): print(ym,yb,"m %.3f SP %.1f"%cg(massen(.155,ym,yb)))
    print("Schleife 19 Flaeche x Spannweite")
    F3=[(a,b,c) for a,b,c,_ in hull3()]
    for b in (1500,1600,1700,1800):
        for S in (.14,.155,.17):
            m=cg(massen(S,-270,-75))[0]+.07*((b/1600)**2-1); t=dict(b=165*np.sqrt(S/.165),ci=72*np.sqrt(S/.165),ca=47*np.sqrt(S/.165)); p=Plane(secs2(b,S*1e6),FO,t,F3,m); V,r=vm(p); n=.5*1.2*V*V*S*.95/m/9.81
            print(b,S,"m %.2f V %.0f km/h I %.0f VL %.1f Wurzel %.0f mm, Dicke@395 %.1f, 25-g-Kurve Widerstand 70 m/s %.1f N"%(m,V*3.6,r["I"],p.vlande()[0],p.secs[0][1],np.interp(395,[q[0] for q in p.secs],[q[1] for q in p.secs])*.08,p.drag(70,25)))
    print("Schleife 20 Leitwerk"); x0=cg(massen(.155,-270,-75))[1]
    s9.secs=lambda b,S,k1,k2,tip=.62: secs2(b,S,k1,k2,tip); s9.hull=hull3
    for bt,ci,ca,G_,yq in ((160,70,46,42,580),(150,68,44,42,580),(150,66,44,40,600),(140,66,42,42,580)):
        A,sc=s9.ap(.155,1.6,.84,.58,ci,ca,bt,G_,yq); s=stab(A,x0,m=1.13); p=Plane(sc,FO,dict(b=bt,ci=ci,ca=ca),F3,1.13); V,r=vm(p); print(bt,ci,ca,G_,yq,"SP %.1f SM VLM %.1f %% Cnb %.3f V %.0f"%(x0,vlm_sm(A,x0)*100,s[1],V*3.6))
