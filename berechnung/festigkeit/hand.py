# Handrechnung Schalenbeulen: orthotrope Platte, Lagerung gelenkig an Gurt und Nase/Scharnier; Druck aus Biegedehnung
import sys,numpy as np; sys.path.insert(0,"/home/claude/formen-a68b")
from flaeche import *
E1=14000.;G12=26000.;nu=.75; Q11=E1/(1-nu*nu); 
for x in (30,100,200,300,400,500,600,700):
    t=(.095+(.22 if x<600 else .12)+(.22 if x<120 else 0)); D11=Q11*t**3/12;D12=nu*D11;D66=G12*t**3/12
    capw=np.interp(x,[0,800],[20,6]); A=max(3.3,40*(1-x/800)**1.35); r=np.linspace(0,1,200); zu,zl=wing(x,r); h=(zu-zl).max()
    s=np.linspace(x,800,200); q=(np.array([chord(float(v)) for v in s])); 
    X=np.linspace(0,800,400);C=chord(X);el=np.sqrt(1-(X/800)**2);Q=(C/np.trapezoid(C,X)+el/np.trapezoid(el,X))/2*438; M=np.trapezoid(np.where(X>=x,Q*(X-x),0),X)
    skinw=chord(x)*.6; zc=(h-t*2-A/capw)/2; EI=2*105000*A*zc**2+2*E1*t*skinw*(.35*h)**2*1.2; eps=M*zc/EI
    lv=(le(x)); b=max(-capw/2-lv,np.interp(x,[32,735],[45,30])*.6); hh=np.interp(x,[32,735],[1,1])
    Ncr=2*np.pi**2/b**2*(np.sqrt(D11*D11)+D12+2*D66)
    # Kruemmung hilft: Radius aus dem Profil
    y=chord(x)*r; k=np.abs(np.gradient(np.gradient(zu,y),y)); R=1/np.median(k[30:120]); Nk=.3*E1*t*t/R*1.0
    N=E1*t*eps*.8
    print("x %3d M %5.1f Nm Dehnung %.2f %% Feld %2.0f mm t %.2f: Beulsicherheit Platte %.1f, mit Kruemmung %.1f"%(x,M/1e3,eps*100,b,t,Ncr/N,(Ncr+Nk)/N))
