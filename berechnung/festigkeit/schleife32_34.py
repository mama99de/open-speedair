import json,numpy as np
from scipy.special import kv
G=json.load(open("/home/claude/aero-a68b/geometrie.json")); rho=1.2; q=lambda V:.5*rho*V*V
print("== 32 Lippe und Schrauben (Abfangen 876 N)")
for t in (1.,1.5,2.,2.5):
    m=600*5/38.; s=6*m/t**2; print("Lippe %.1f mm: Biegung %.0f MPa, Sicherheit gegen 350 MPa %.1f"%(t,s,350/s))
print("Schrauben: 130 N je M4; Einsatz M4 in ASA haelt grob 700 N (Annahme) -> %.1f"%(700/130))
print("== 33 V-Leitwerk und Rumpfrohr")
R=G["rumpf"]; y=np.array([r["y"] for r in R]);w=np.array([r["breite"] for r in R]);h=np.array([r["hoehe"] for r in R])
S=.155*.057; F=q(95)*S*.8; print("Kraft je Haelfte bei 342 km/h und CL 0,8: %.0f N"%F)
for t in (.2,.3,.4):
    I=2*t*48*(2.0**2); Mr=F*70; print("Leitwerkschale %.1f mm: Wurzelspannung %.0f MPa"%(t,Mr*2.6/I))
for t,E in ((.55,45e3),(.8,45e3),(.55,70e3)):
    Y=np.linspace(85,580,200);W=np.interp(Y,y,w);H=np.interp(Y,y,h);r=(W+H)/4; EI=E*np.pi*r**3*t; GJ=14e3*2*np.pi*r**3*t
    k=1/np.trapezoid((580-Y)**2/EI,Y); kt=1/np.trapezoid(1/GJ,Y); th=1/np.trapezoid((580-Y)/EI,Y)
    m=.028; mb=1500*np.trapezoid(2*np.pi*r*t,Y)*1e-9; fb=np.sqrt(k*1e3/(m+.23*mb))/2/np.pi; J=.024*(.075)**2/1*1.; ft=np.sqrt(kt*1e-3/J)/2/np.pi
    # Hoehenwirkung V: Kraftanstieg je rad
    L=q(95)*2*S*np.cos(np.radians(42))**2*4.; print("Rohr %.2f mm E %.0f GPa: Biegung %.0f Hz, Drehung %.0f Hz, Nachgiebigkeitsverlust Leitwerk %.1f %%, Masse %.0f g, Spannung %.0f MPa"%(t,E/1e3,fb,ft,100*L/th/1,mb*1e3,max(2*F*np.cos(np.radians(42))*(580-Y)*(H/2)/(np.pi*r**3*t))))
print("== 34 Flattern Schnitt mit Ruder (Theodorsen, drei Freiheitsgrade)")
def crit(b,a,c,m,Sa,Ia,Sb,Ib,wh,wa,wb,zeta=.01,Vm=230):
    s=np.sqrt(1-c*c);th=np.arccos(c);pi=np.pi
    T1=-s*(2+c*c)/3+c*th;T3=-(1/8+c*c)*th**2+c*s*th*(7+2*c*c)/4-(1-c*c)*(5*c*c+4)/8;T4=-th+c*s;T5=-(1-c*c)-th**2+2*c*s*th
    T7=-(1/8+c*c)*th+c*s*(7+2*c*c)/8;T8=-s*(2*c*c+1)/3+c*th;T9=.5*(s**3/3+a*T4);T10=s+th;T11=th*(1-2*c)+s*(2-c);T12=s*(2+c)-th*(2*c+1);T13=.5*(-T7-(c-a)*T1)
    Ms=np.array([[m,Sa,Sb],[Sa,Ia,Ib+b*(c-a)*Sb],[Sb,Ib+b*(c-a)*Sb,Ib]]);Ks=np.diag([m*wh**2,Ia*wa**2,Ib*wb**2])
    Dsd=2*zeta*np.diag([m*wh,Ia*wa,Ib*wb])
    Ma=rho*b*b*np.array([[pi,-pi*b*a,-T1*b],[-a*pi*b,pi*b*b*(1/8+a*a),-(T7+(c-a)*T1)*b*b],[-T1*b,2*T13*b*b,-T3*b*b/pi]])
    for V in np.arange(20,Vm,2.):
        Dn=rho*b*b*np.array([[0,pi*V,-V*T4],[0,pi*(.5-a)*V*b,(T1-T8-(c-a)*T4+T11/2)*V*b],[0,(-2*T9-T1+T4*(a-.5))*V*b,-V*b*T4*T11/2/pi]])
        Kn=rho*b*b*np.array([[0,0,0],[0,0,(T4+T10)*V*V],[0,0,V*V*(T5-T4*T10)/pi]])
        q0=np.array([0,V,T10/pi*V]);q1=np.array([1,b*(.5-a),b*T11/2/pi]); lft=np.array([2*pi*rho*V*b,-2*rho*V*b*b*pi*(a+.5),rho*V*b*b*T12])
        for w0 in (wh,wa,wb):
            p=1j*w0
            for _ in range(25):
                k=max(abs(p.imag)*b/V,1e-3);C=kv(1,1j*k)/(kv(0,1j*k)+kv(1,1j*k))
                M=Ms+Ma;D=Dsd+Dn+C*np.outer(lft,q1);K=Ks+Kn+C*np.outer(lft,q0); Mi=np.linalg.inv(M)
                ev=np.linalg.eigvals(np.block([[np.zeros((3,3)),np.eye(3)],[-Mi@K,-Mi@D]])); ev=ev[ev.imag>1]
                if len(ev)==0: break
                n=ev[np.argmin(abs(ev-p))]; 
                if abs(n-p)<.01: p=n;break
                p=n
            if p.real>.2 and p.imag>1: return V,p.imag/2/pi
    return None,None
def fall(n,ch,m,cr,mr,xr,Kb,wh,wa,bal=0):
    b=ch/2; a=-.25; c=.54; Sb=mr*xr-bal*.006; Ib=mr*(xr*1.25)**2+bal*.006**2; Ia=m*(.27*ch)**2; Sa=m*(.42-.375)*ch
    v,f=crit(b,a,c,m,Sa,Ia,Sb,Ib,wh*2*np.pi,wa*2*np.pi,np.sqrt(Kb/Ib)); print(n,"Rudereigenfrequenz %.0f Hz ->"%(np.sqrt(Kb/Ib)/2/np.pi),"kein Flattern bis 228 m/s" if v is None else "ab %.0f m/s = %.0f km/h (%.0f Hz)"%(v,v*3.6,f))
for K in (.3,1,2,4): fall("Querruder, Anlenkung %.1f Nm/rad"%K,.100,.17,.021,.020,.0085,K/.324,39,140)
for K in (.3,1,2,4): fall("Querruder, 2. Biegung, %.1f Nm/rad"%K,.100,.17,.021,.020,.0085,K/.324,96,140)
for K in (.3,1,2,4): fall("Woelbklappe, %.1f Nm/rad"%K,.124,.27,.028,.027,.0115,K/.368,39,140)
for K in (.3,1): fall("Querruder MIT Ausgleich 20 g/m, %.1f Nm/rad"%K,.100,.17,.021,.020,.0085,K/.324,39,140,bal=.028)
for K in (.1,.3,1): fall("V-Ruder %.1f Nm/rad"%K,.057,.08,.017,.013,.0065,K/.155,120,400)
