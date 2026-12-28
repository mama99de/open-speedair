# Schleife 14: Schale beult/atmet? -> Aufbau mit vorhandenem Material; danach Geometrie einfrieren
import holm; from holm import *
def T(x): return .315 if x<600 else .215           # 80 ST + 200 Biax innen, 80 ST + 100 ST aussen
class W2(W):
    pass
def build(A0,tf,Gf=1.):
    holm.lay=lambda nb:(nb,26e3*Gf,14e3); return W(A0,tf)
if __name__=="__main__":
    def panel(t,b,p): D=45e3*t**3/12; return p*b**4/384/D
    q=.5*1.2*98**2*1e-6
    for nm,t in (("2x80 g",.19),("3x80 g",.285),("80 ST + 200 Biax",.315),("80 ST + 100 ST",.215)):
        print(nm,"t",t,"Durchbiegung ebenes Feld, dCp 0,3: 48 mm %.2f mm, 34 mm %.2f mm"%(panel(t,48,.3*q),panel(t,34,.3*q)))
    for A0 in (34,38,42,46):
        w=build(A0,T); r=w.stress(958); f=w.flutter(); w2=build(A0,T,.7); w2.xcg=w2.xcg+.05; f2=w2.flutter(); print(A0,"Fluegel roh %.0f g"%(2*np.sum(w.m)*20),{k:round(float(v),1) for k,v in r.items()},"Flattern",f[1],"vorsichtig",f2[1],"Div",f[2],f2[2])
    w=build(42,T); print("x  c  h  Gurtflaeche  Rovings je Gurt(1,1 mm2)  Gurtbreite")
    for i in range(0,40,4): print(round(w.x[i]),round(w.c[i],1),round(w.h[i],2),round(w.A[i],1),int(np.ceil(w.A[i]/1.1)),round(np.interp(w.x[i],[0,800],[22,6]),1))
