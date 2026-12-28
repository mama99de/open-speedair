# Servoauslegung: Scharniermoment nach Duennprofiltheorie (Glauert) mit Kompressibilitaet und Zuschlag 1,3
from n4 import *
x,c,yl=shape("schwung")
def Hm(V,S_f,c_f,d):
    M=V/340; return .0125*d*1.3/np.sqrt(1-M*M)*.5*1.2*V*V*S_f*c_f
def seg(a,b,n=40):
    X=np.linspace(a,b,n); cc=.23*np.interp(X,x,c)/1e3; return np.trapezoid(cc,X/1e3),np.sqrt((cc**2).mean())
R=[("Wölbklappe",*seg(32,337),((95,2),(60,6),(20,45))),("Querruder",*seg(340,727),((95,4),(60,10),(25,20))),("V-Leitwerk",.155*.3*.057,.3*.057,((95,4),(60,12),(25,25)))]
for n,S,cf,F in R:
    m=[(V,d,Hm(V,S,cf,d)) for V,d in F]; mx=max(q[2] for q in m); print(n,"Ruderflaeche %.1f cm2, Tiefe %.0f mm"%(S*1e4,cf*1e3),[(v,d,round(h*100,1)) for v,d,h in m],"Ncm; Bedarf Hebel 1:1 mit Sicherheit 2,5: %.1f Ncm"%(mx*250))
