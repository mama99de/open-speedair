from s11 import *; from scipy.linalg import eigh,eig
SEC=secs2(1600,.175e6); HX=.77
def prof(x):
    X=[q[0] for q in SEC]; c=np.interp(x,X,[q[1] for q in SEC]); f="w" if x<=440 else "a"
    k=FO["w"]; k2=FO["a"]; w=np.clip((x-440)/(696-440),0,1)
    P=k.to_airfoil(n_coordinates_per_side=80).coordinates*(1-w)+k2.to_airfoil(n_coordinates_per_side=80).coordinates*w; return c,P*c
E1=105e3; RHO=1.5e-3   # UD Roving nass handlaminiert MPa, g/mm3
def lay(nb): # nb Lagen 80 g ±45 je Schale
    t=.095*nb; return t,26e3,14e3  # t, G, Ex(±45)
def capA(x,A0,p=1.35): return max(3.3,A0*(1-x/800)**p)
class W:
    def __init__(s,A0=34.,nb=lambda x:3 if x<300 else 2,rip=True):
        s.x=(np.arange(40)+.5)*20.; s.d=20.; s.EI=[];s.GJ=[];s.m=[];s.I=[];s.xcg=[];s.xea=[];s.c=[];s.h=[];s.A=[];s.t=[]
        for x in s.x:
            c,P=prof(x); t,G,Ex=lay(nb(x)); i=P[:,0].argmin(); up=P[:i+1][::-1]; lo=P[i:]
            y=.35*c; h=np.interp(y,up[:,0],up[:,1])-np.interp(y,lo[:,0],lo[:,1])
            A=capA(x,A0); w=np.interp(x,[0,800],[22,6]); tc=A/w; he=h-2*t-tc
            hc=np.array([np.interp(q,up[:,0],up[:,1])-np.interp(q,lo[:,0],lo[:,1]) for q in np.linspace(0,HX*c,40)]); area=np.trapezoid(hc,np.linspace(0,HX*c,40)); per=2*HX*c+hc[-1]
            GJ=4*area**2*t*G/per; skinEI=2*Ex*t*np.trapezoid((hc/2)**2,np.linspace(0,HX*c,40))
            ms=2*t*c*1.03*RHO*1.05+2*A*1.55e-3+.10*4*h*1.1e-3*4+.00015*c # g/mm: Schalen, Gurte, Steg, Kleber
            s.EI.append(2*E1*A*(he/2)**2+skinEI); s.GJ.append(GJ); s.m.append(ms); s.c.append(c); s.h.append(h); s.A.append(A); s.t.append(t)
            xs=.35*c; xk=.5*c; mg=2*A*1.55e-3+.1*4*h*1.1e-3*4; x_=(mg*xs+(ms-mg)*xk)/ms; s.xcg.append(x_/c); s.xea.append(.36); s.I.append(ms*((c**2)/14)*1.0)
        for k in "EI GJ m I xcg xea c h A t".split(): setattr(s,k,np.array(getattr(s,k)))
    def loads(s,L): # Halbflaeche L/2, Verteilung ~ Tiefe/ellipse gemittelt
        q=(s.c/s.c.sum()+np.sqrt(1-(s.x/800)**2)/np.sqrt(1-(s.x/800)**2).sum())/2*L/2; Q=np.cumsum(q[::-1])[::-1]; M=np.array([np.sum(q[i:]*(s.x[i:]-s.x[i]+10)) for i in range(40)]); return q,Q,M
    def stress(s,L):
        q,Q,M=s.loads(L); w=np.interp(s.x,[0,800],[22,6]); he=s.h-2*s.t-s.A/w; F=M*(1-0)/he; sig=F/s.A; th=M/s.EI; phi=np.cumsum(th)*20; defl=np.cumsum(phi)*20; return dict(sig=sig.max(),x=s.x[sig.argmax()],defl=defl[-1],Mroot=M[0]/1e3,Q=Q[0],tau=Q[0]/he[0])
    def flutter(s,aileron=None,mp=None,rho=1.2,Vmax=260):
        """Biegung(3)+Torsion(2), quasistationaer mit Theodorsen C(k) ueber p-k; Einheiten SI"""
        x=s.x/1e3;d=.02;m=s.m;EI=s.EI*1e-6;GJ=s.GJ*1e-6;c=s.c/1e3;I=s.I*1e-6 # m[g/mm]=kg/m ; I g*mm = 1e-6 kg m
        b=c/2; a=(s.xea-.5)*2; L=.8
        def bm(n): 
            bl=[1.8751,4.6941,7.8548][n]; sg=[.7341,1.0185,.9992][n]; z=bl*x/L; return np.cosh(z)-np.cos(z)-sg*(np.sinh(z)-np.sin(z)),(bl/L)**2*(np.cosh(z)+np.cos(z)-sg*(np.sinh(z)+np.sin(z)))
        H=[bm(i) for i in range(3)]; T=[(np.sin((2*i+1)*np.pi*x/2/L),(2*i+1)*np.pi/2/L*np.cos((2*i+1)*np.pi*x/2/L)) for i in range(2)]
        xa=(s.xcg-s.xea)*c; Ia=I+m*xa**2; n=5; M=np.zeros((n,n));K=np.zeros((n,n))
        if mp: 
            m=m.copy(); 
        for i in range(3):
            for j in range(3): M[i,j]=np.sum(m*H[i][0]*H[j][0])*d; K[i,j]=np.sum(EI*H[i][1]*H[j][1])*d
            for j in range(2): M[i,3+j]=M[3+j,i]=np.sum(m*xa*H[i][0]*T[j][0])*d   # h nach unten +, Torsion Nase hoch +
        for i in range(2):
            for j in range(2): M[3+i,3+j]=np.sum(Ia*T[i][0]*T[j][0])*d; K[3+i,3+j]=np.sum(GJ*T[i][1]*T[j][1])*d
        f0=np.sqrt(np.abs(eigh(K,M,eigvals_only=True)))/2/np.pi
        from scipy.special import kv
        def C(k): k=max(k,1e-3); return kv(1,1j*k)/(kv(0,1j*k)+kv(1,1j*k))
        Hh=np.array([h[0] for h in H]);Th=np.array([t[0] for t in T])
        def aero(V,k):
            A0=np.zeros((n,n),complex);A1=A0.copy();A2=A0.copy();Ck=C(k); r=rho; p=np.pi
            L_h1=2*p*r*V*b*Ck; L_a0=2*p*r*V*V*b*Ck; L_a1=2*p*r*V*b*Ck*b*(.5-a)+p*r*b*b*V; L_h2=p*r*b*b; L_a2=-p*r*b**3*a
            M_h1=-2*p*r*V*b*b*(a+.5)*Ck; M_a0=-2*p*r*V*V*b*b*(a+.5)*Ck; M_a1=p*r*b*b*(V*b*(.5-a))-2*p*r*V*b*b*(a+.5)*Ck*b*(.5-a); M_h2=-p*r*b**3*a; M_a2=p*r*b**4*(.125+a*a)
            for i in range(3):
                for j in range(3): A1[i,j]=np.sum(L_h1*Hh[i]*Hh[j])*d;A2[i,j]=np.sum(L_h2*Hh[i]*Hh[j])*d
                for j in range(2): A0[i,3+j]=np.sum(L_a0*Hh[i]*Th[j])*d;A1[i,3+j]=np.sum(L_a1*Hh[i]*Th[j])*d;A2[i,3+j]=np.sum(L_a2*Hh[i]*Th[j])*d
            for i in range(2):
                for j in range(3): A1[3+i,j]=np.sum(M_h1*Th[i]*Hh[j])*d;A2[3+i,j]=np.sum(M_h2*Th[i]*Hh[j])*d
                for j in range(2): A0[3+i,3+j]=np.sum(M_a0*Th[i]*Th[j])*d;A1[3+i,3+j]=np.sum(M_a1*Th[i]*Th[j])*d;A2[3+i,3+j]=np.sum(M_a2*Th[i]*Th[j])*d
            return A0,A1,A2
        om=2*np.pi*f0.copy(); vf=None; vd=None; bref=b.mean()
        for V in np.arange(10,Vmax,2.5):
            for q in range(3):
                w=om[q]
                for _ in range(12):
                    A0,A1,A2=aero(V,w*bref/V); Mi=np.linalg.inv(M+A2.real); S=np.block([[np.zeros((n,n)),np.eye(n)],[-Mi@(K+A0),-Mi@A1]]); lam=np.linalg.eigvals(S); lam=lam[lam.imag>1]
                    if len(lam)==0: break
                    l=lam[np.argmin(abs(lam.imag-w))]; 
                    if abs(l.imag-w)<.01*w: break
                    w=l.imag
                else: pass
                if len(lam)==0: continue
                om[q]=l.imag
                if vf is None and l.real>0: vf=(V,l.imag/2/np.pi)
            A0,_,_=aero(V,1e-3); Kd=K[3:,3:]+A0.real[3:,3:]
            if vd is None and np.linalg.eigvalsh((Kd+Kd.T)/2).min()<0: vd=V
        return f0,vf,vd
if __name__=="__main__":
    q=.5*1.2*98**2; Lmax=q*.175*.95; print("Grenzlast voller Auftrieb bei 98 m/s: %.0f N = %.0f g bei 1,48 kg"%(Lmax,Lmax/1.48/9.81))
    # Kontrolle Goland-Fluegel
    g=W.__new__(W); g.x=(np.arange(40)+.5)*20.
    for A0 in (26,34,42):
        for nm,nb in (("2 Lagen",lambda x:2),("3/2",lambda x:3 if x<300 else 2),("3 Lagen",lambda x:3),("4/3",lambda x:4 if x<300 else 3)):
            w=W(A0,nb); r=w.stress(Lmax); f0,vf,vd=w.flutter(); print(A0,nm,"Fluegel ohne Servo %.0f g"%(2*np.sum(w.m)*20),{k:round(float(v),1) for k,v in r.items()},"f0",np.round(f0,0),"Flattern",vf,"Divergenz",vd,flush=True)
    print("--- Pruefung: Unterschied Flatterpunkt mit SP/EA-Verschiebung, G nur 18 GPa")
    for dx,Gf in ((0,1),(.05,1),(0,.7),(.05,.7)):
        w=W(42,lambda x:3 if x<300 else 2); w.xcg=w.xcg+dx; w.GJ=w.GJ*Gf; print(dx,Gf,w.flutter()[1:])
    # Ruder: Scharniermoment und Ruderflattern-Frequenz
    c=np.interp(570,[q[0] for q in SEC],[q[1] for q in SEC]); cf_=.23*c/1e3; l=.33; 
    for V,d in ((98,4),(60,10),(30,20)): print("Scharniermoment Querruder V",V,"Ausschlag",d,"%.3f Nm"%(.012*d*1.3*.5*1.2*V*V*l*cf_**2))
