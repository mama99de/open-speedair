# Schleife 54: Motortemperatur, eng eingebaut gegen frei im Luftstrom. Grobe Zwei-Koerper-Rechnung (Staender mit Wicklung / Glocke), +-40 % unsicher
from stroeme import *
from scipy.integrate import solve_ivp
def temp(Vkmh,lim,frei,tmax,ocv=3.7,T0=25.,kf=1.):
    V=max(Vkmh/3.6,.5); d,z=begrenzt(V,lim,ocv=ocv); Cs=75e-3*450;Cb=50e-3*460   # J/K
    vA=V*1.05 if frei else V*.17      # Anstroemung der Glocke: frei bzw. durch 2 Schlitze 15x7 mm im Ringspalt
    vi=max(.30*vA,.10*z["n"]*2*np.pi/60*.0186)  # Durchstroemung innen: Fahrt und eigene Drehung
    if not frei: vi=min(vi,V*.15+.5)
    h=lambda v,L:max(.037*(v*L/1.5e-5)**.8*.9,.664*(v*L/1.5e-5)**.5)*.026/L
    Go=h(np.hypot(vA,.5*z["n"]*2*np.pi/60*.0186 if frei else 3),.032)*.0037*kf; Gi=h(vi,.02)*.0075*kf; Gs=.026*.0026/.0003*2.5   # Luftspalt, durch Drehung erhoeht
    Tl=T0 if frei else T0+15
    def f(t,y):
        s,b=y; Pcu=z["Pcu"]*(1+.0039*(s-25)); return [(Pcu+z["Pfe"]*.85-Gi*(s-Tl)-Gs*(s-b))/Cs,(z["Pfe"]*.15+Gs*(s-b)-Go*(b-Tl))/Cb]
    r=solve_ivp(f,(0,tmax),[T0+5,T0+5],max_step=1.); return r.t,r.y,Gi,Go
if __name__=="__main__":
    for n,v,l in (("Vollgas 325 km/h, 55 A",335,55),("Beschleunigen 200 km/h, 55 A",200,55),("Dauer 290 km/h, 45 A",290,45),("Standlauf",0,55)):
        for fr in (False,True):
            o=[]
            for k in (.6,1.,1.4): t,y,Gi,Go=temp(v,l,fr,300,kf=k); s=y[0]; o.append((np.interp(30,t,s),np.interp(60,t,s),s[-1]))
            print(n,"frei" if fr else "eng ","30 s: %.0f (%.0f..%.0f)  60 s: %.0f  dauernd: %.0f (%.0f..%.0f) Grad C"%(o[1][0],o[2][0],o[0][0],o[1][1],o[1][2],o[2][2],o[0][2]))
