# Schleife 50: Flattern des ganzen Fliegers. Fluegelmoden (FEM, Wurzel gehalten) + Starrkoerper + Rumpfbiegung/-torsion + V-Leitwerk mit Rudern
from flat import *; import json
from flaeche import chord,le,G,TS
H_=[("*SHELL SECTION,ELSET=H,MATERIAL=PM45,ORIENTATION=OX\\n0.25","*SHELL SECTION,ELSET=H,MATERIAL=ASA\\n1.2")]
V_=[("mix(26000,3000):.0f","mix(26000,3000)*.6:.0f"),("105000)","85000)")]
R=G["rumpf"]; ry=np.array([r["y"] for r in R]);rr=np.array([(r["breite"]+r["hoehe"])/4 for r in R])/1e3; pi=np.pi
ML=json.load(open("/home/claude/aero-a68b/erg/massen_v1.json"))
def Tf(a,c=.54):
    s=np.sqrt(1-c*c);th=np.arccos(c); T1=-s*(2+c*c)/3+c*th;T3=-(1/8+c*c)*th**2+c*s*th*(7+2*c*c)/4-(1-c*c)*(5*c*c+4)/8;T4=-th+c*s;T5=-(1-c*c)-th**2+2*c*s*th;T7=-(1/8+c*c)*th+c*s*(7+2*c*c)/8;T8=-s*(2*c*c+1)/3+c*th;T9=.5*(s**3/3+a*T4);T10=s+th;T11=th*(1-2*c)+s*(2-c);T12=s*(2+c)-th*(2*c+1);T13=.5*(-T7-(c-a)*T1); return T1,T3,T4,T5,T7,T8,T9,T10,T11,T12,T13
def strip(Phi,b,a,dx,c,f3d):
    T1,T3,T4,T5,T7,T8,T9,T10,T11,T12,T13=Tf(a,c)
    Ma=rho*b*b*np.array([[pi,-pi*b*a,-T1*b],[-a*pi*b,pi*b*b*(1/8+a*a),-(T7+(c-a)*T1)*b*b],[-T1*b,2*T13*b*b,-T3*b*b/pi]])
    D1=rho*b*b*np.array([[0,pi,-T4],[0,pi*(.5-a)*b,(T1-T8-(c-a)*T4+T11/2)*b],[0,(-2*T9-T1+T4*(a-.5))*b,-b*T4*T11/2/pi]]);K1=rho*b*b*np.array([[0,0,0],[0,0,T4+T10],[0,0,(T5-T4*T10)/pi]])
    q0=np.array([0,1,T10/pi]);q1=np.array([1,b*(.5-a),b*T11/2/pi]);lf=np.array([2*pi*rho*b,-2*rho*b*b*pi*(a+.5),rho*b*b*T12])*f3d
    return b,Phi.T@Ma@Phi*dx,Phi.T@D1@Phi*dx,Phi.T@K1@Phi*dx,np.outer(Phi.T@lf,q1@Phi)*dx,np.outer(Phi.T@lf,q0@Phi)*dx
_c={}
def ganz(repl,Kq,Kk,Kv,anti=False,E=45e9,t=.55e-3,Vmax=200,verbose=True,label="",mtail=.036,zeta=.01):
    # halber Flieger. Freiheitsgrade: 6 Fluegelmoden, quer, klappe, Hub/Roll, Nick/Gier-0, Rumpf(1), Leitwerksruder
    key=(str(repl),anti)
    if key not in _c: _c[key]=modes(AUX+repl+([("w(\"*BOUNDARY\\n\"+\"\".join(f\"{n},1,1\\n{n},5,6\\n\"","w(\"*BOUNDARY\\n\"+\"\".join(f\"{n},2,4\\n\"")] if anti else []))
    f,xs,Md=_c[key]; keep=[i for i,v in enumerate(f) if v>10]; f=[f[i] for i in keep];Md=[Md[i] for i in keep]; s3=np.sqrt(1e3); n=len(f)
    X=np.linspace(xs[0],xs[-1],80);dx=np.gradient(X)/1e3; Hm=np.array([np.interp(X,xs,-m[0])/s3 for m in Md]);Am=np.array([np.interp(X,xs,m[1])*1e3/s3 for m in Md])
    iq,ik,ih,ip,ib,iv=range(n,n+6); N=n+6; M=np.zeros((N,N));K=np.zeros((N,N));Z=np.zeros(N)
    M[:n,:n]=np.eye(n); W2=(2*pi*np.array(f))**2; K[:n,:n]=np.diag(W2); ST=[]; c=.54
    C=np.array([chord(float(x)) for x in X])/1e3; mw=(.270+.030)/2*C/np.trapezoid(C,X/1e3)
    for i,x in enumerate(X):
        ch=C[i];b=ch/2;yl=le(float(x))/1e3;a=-(yl+b)/b; P=np.zeros((3,N)); P[0,:n]=Hm[:,i];P[1,:n]=Am[:,i]
        # Starrkoerper: symm: h=Hub, alpha=Nick (h an y: h - alpha*y -> an Achse y=0: h); anti: Rollen h = x*phi
        if not anti: P[0,ih]=1;P[1,ip]=1
        else: P[0,ih]=x/1e3
        P[2,iq]=340<x<728;P[2,ik]=32<x<337
        xs_=.010; r2=(.27*ch)**2; Mi=mw[i]*np.array([[1,xs_],[xs_,r2]])   # Schwerpunkt 10 mm hinter Achse
        B=P[:2]; full=B.T@Mi@B*dx[i]; full[:n,:n]=0; M+=full
        mr=1500*2*.32e-3*.23*ch*1.25;xr=.42*.23*ch;Sb=mr*xr;Ib=mr*(1.25*xr)**2;e=b*(c-a); M+=P.T@np.array([[0,0,Sb],[0,0,Ib+e*Sb],[Sb,Ib+e*Sb,Ib]])@P*dx[i]
        ST.append(strip(P,b,a,dx[i],c,.9))
    for x,mm in ((110,.014),(356,.010)):
        i=np.argmin(abs(X-x)); v=np.zeros(N);v[:n]=Hm[:,i]+.016*Am[:,i]; v[ih]=1 if not anti else x/1e3; v[ip]=0 if anti else .016; full=mm*np.outer(v,v); M+=full
    # Rumpf: Massen halb; Rumpfrohr ab y=85
    Y=np.linspace(85,580,120);r=np.interp(Y,ry,rr);EI=E*pi*r**3*t;GJ=14e9*2*pi*r**3*t; L=.495
    z=(Y-85)/1e3; w=np.array([np.trapezoid(((zz-z[:k+1])*(L-z[:k+1])/EI[:k+1]),z[:k+1]) if k else 0 for k,zz in enumerate(z)]); sl=np.array([np.trapezoid((L-z[:k+1])/EI[:k+1],z[:k+1]) if k else 0 for k in range(len(z))]); kb=1/w[-1]; w/=w[-1]; se=sl[-1]*kb
    if not anti:
        for nm,m,y in ML:
            if "gel" in nm and "servo" not in nm or "Leitwerk" in nm and "servo" not in nm.lower() or "Hilfs" in nm or "Fl\u00fcgelservos" in nm: continue
            v=np.zeros(N);v[ih]=1;v[ip]=y/1e3
            if y>85: v[ib]=np.interp(y,Y,w)
            M+=m/2e3*np.outer(v,v)
        for zz,ww,rad in zip(Y,w,r): v=np.zeros(N);v[ih]=1;v[ip]=zz/1e3;v[ib]=ww; M+=.5*1500*2*pi*rad*t*(z[1]-z[0])*np.outer(v,v)
        K[ib,ib]=.5*kb
    else:
        # seitlich starr angenommen; Rumpfdrehung als Freiheitsgrad: Winkel am Leitwerk relativ zum Fluegel
        kt=1/np.trapezoid(1/GJ,z); K[ib,ib]=.5*kt; M[ih,ih]+=.5*.00025; M[ip,ip]+=1e-3;K[ip,ip]+=1e6
    g=np.radians(42); cv=1-2*(1-.70); 
    s_=np.linspace(0,165,34); ds=np.gradient(s_)/1e3; cc=np.interp(s_,TS[:,0],TS[:,1])/1e3; tl=np.interp(s_,TS[:,0],TS[:,2])/1e3; At=np.trapezoid(cc,s_/1e3)
    for s,d,ch,l in zip(s_,ds,cc,tl):
        b=max(ch/2,.004);y0=.580; a=-(l+b)/b; a=np.clip(a,-1.5,.0); P=np.zeros((3,N))
        if not anti:  # Auf-/Abbewegung -> Normalenrichtung cos g
            P[0,ih]=np.cos(g);P[0,ip]=y0*np.cos(g);P[0,ib]=np.cos(g);P[1,ip]=np.cos(g);P[1,ib]=-0+se*np.cos(g)
        else: rad=.008*np.cos(g)+s/1e3; P[0,ih]=rad;P[0,ib]=rad
        P[2,iv]=s<140
        m=mtail/2*ch/At; B=P[:2]; M+=B.T@(m*np.array([[1,.008],[.008,(.27*ch)**2+.008**2]]))@B*d
        mr=1500*2*.19e-3*.30*ch*1.25;xr=.42*.30*ch;Sb=mr*xr;Ib=mr*(1.25*xr)**2;e=b*(cv-a); M+=P.T@np.array([[0,0,Sb],[0,0,Ib+e*Sb],[Sb,Ib+e*Sb,Ib]])@P*d
        ST.append(strip(P,b,a,d,cv,.62))
    K[iq,iq]=Kq;K[ik,ik]=Kk;K[iv,iv]=Kv
    Ma=sum(q[1] for q in ST);Da=sum(q[2] for q in ST);Ka=sum(q[3] for q in ST);bs=np.array([q[0] for q in ST]);LD=np.array([q[4] for q in ST]);LK=np.array([q[5] for q in ST])
    MM=M+Ma;Mi=np.linalg.inv(MM); dg=np.zeros(N); 
    for i in range(N): dg[i]=2*zeta*np.sqrt(max(K[i,i],0)*M[i,i])
    Dst=np.diag(dg); eig=np.sort(np.sqrt(np.abs(np.linalg.eigvals(np.linalg.solve(M,K)).real)))/2/pi
    vf=None; P_=[1j*max(v*2*pi,1.) for v in np.sort(np.sqrt(np.abs(np.linalg.eigvals(Mi@K).real)))/2/pi]
    for V in np.arange(20,Vmax,3.):
        for w0 in np.r_[np.arange(6,420,9)]*2*pi:
            p=1j*w0
            for _ in range(12):
                k=np.maximum(abs(p.imag)*bs/V,2e-3);Cc=kv(1,1j*k)/(kv(0,1j*k)+kv(1,1j*k)); D=Dst+V*Da+V*np.tensordot(Cc,LD,1);Kt=K+V*V*Ka+V*V*np.tensordot(Cc,LK,1)
                ev=np.linalg.eigvals(np.block([[np.zeros((N,N)),np.eye(N)],[-Mi@Kt,-Mi@D]]));ev=ev[ev.imag>12.]
                if len(ev)==0: break
                nw=ev[np.argmin(abs(ev.imag-p.imag)+.2*abs(ev.real))]
                if abs(nw-p)<.3: p=nw; 
                if abs(nw-p)<.3 and p.real>.5: vf=(V,p.imag/2/pi); break
                p=.5*p+.5*nw if abs(nw-p)>.3 else nw
            if vf: break
        if vf: break
    if verbose: print(label,"anti" if anti else "symm","Eigen",[round(float(v)) for v in eig],"->","kein Flattern bis %.0f km/h"%(Vmax*3.6) if vf is None else "ab %.0f km/h, %.0f Hz"%(vf[0]*3.6,vf[1]),flush=True)
    return vf
if __name__=="__main__":
    for lab,rp,kw in (("Nennwerte",H_,{}),("vorsichtig",H_+V_,dict(E=36e9))):
        for K_ in ((1,2,1),(2,4,1),(1.5,3,2)):
            for an in (False,True): ganz(rp,*K_,anti=an,label=f"{lab} {K_}",**kw)
    for K_ in ((1,2,.05),(1,2,.2),(1,2,.5)): ganz(H_+V_,*K_,E=36e9,label=f"Leitwerksanlenkung weich {K_}"); ganz(H_+V_,*K_,E=36e9,anti=True,label=f"Leitwerksanlenkung weich {K_}")
    ganz(H_+V_,1,2,1,E=4e9,label="Gegenprobe weiches Rumpfrohr"); ganz(H_+V_,1,2,1,E=36e9,mtail=.09,label="schweres Leitwerk 90 g")
