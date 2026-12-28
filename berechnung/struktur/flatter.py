"""Flattern und statische Aeroelastik des ganzen Fliegers v2.6. Luftkraefte Theodorsen mit Jones-Naeherung (Nachlaufzustaende je Streifen),
Freiheitsgrade: 6 Fluegelformen (Schalen-FEM), Ruder, Starrkoerper, Rumpfrohr (Biegung hoch/seitlich, Drehung), Flosse (Verbinder, Biegung, Drehung), Leitwerksruder"""
from flat import *; import json,pickle,os
from flaeche import chord,le,G,TS,F as FO
pi=np.pi; s3=np.sqrt(1e3); R=G["rumpf"]; ry=np.array([r["y"] for r in R]); rb=np.array([r["breite"]/2 for r in R])/1e3; rh=np.array([r["hoehe"]/2 for r in R])/1e3
C_=[("*SHELL SECTION,ELSET=H,MATERIAL=PM45,ORIENTATION=OX\\n0.25","*SHELL SECTION,ELSET=H,MATERIAL=PM45,ORIENTATION=OX\\n0.19")]; V_=[("mix(26000,3000):.0f","mix(26000,3000)*.6:.0f"),("105000)","85000)")]
def Tf(a,c):
    s=np.sqrt(1-c*c);th=np.arccos(c); T1=-s*(2+c*c)/3+c*th;T3=-(1/8+c*c)*th**2+c*s*th*(7+2*c*c)/4-(1-c*c)*(5*c*c+4)/8;T4=-th+c*s;T5=-(1-c*c)-th**2+2*c*s*th;T7=-(1/8+c*c)*th+c*s*(7+2*c*c)/8;T8=-s*(2*c*c+1)/3+c*th;T9=.5*(s**3/3+a*T4);T10=s+th;T11=th*(1-2*c)+s*(2-c);T12=s*(2+c)-th*(2*c+1);T13=.5*(-T7-(c-a)*T1); return T1,T3,T4,T5,T7,T8,T9,T10,T11,T12,T13
def strip(P,b,a,dx,c,f3):
    T1,T3,T4,T5,T7,T8,T9,T10,T11,T12,T13=Tf(a,c); Ma=rho*b*b*np.array([[pi,-pi*b*a,-T1*b],[-a*pi*b,pi*b*b*(1/8+a*a),-(T7+(c-a)*T1)*b*b],[-T1*b,2*T13*b*b,-T3*b*b/pi]])
    D=rho*b*b*np.array([[0,pi,-T4],[0,pi*(.5-a)*b,(T1-T8-(c-a)*T4+T11/2)*b],[0,(-2*T9-T1+T4*(a-.5))*b,-b*T4*T11/2/pi]]);K=rho*b*b*np.array([[0,0,0],[0,0,T4+T10],[0,0,(T5-T4*T10)/pi]])
    return dict(b=b,Ma=P.T@Ma@P*dx,Da=P.T@D@P*dx,Ka=P.T@K@P*dx,l=P.T@(np.array([2*pi*rho*b,-2*rho*b*b*pi*(a+.5),rho*b*b*T12])*f3)*dx,q0=np.array([0,1,T10/pi])@P,q1=np.array([1,b*(.5-a),b*T11/2/pi])@P)
def fmoden(repl,anti):
    n=f"cache_{abs(hash((str(repl),anti)))%10**9}.pkl"; import hashlib; n="cache_"+hashlib.md5((str(repl)+str(anti)).encode()).hexdigest()[:8]+".pkl"
    if not os.path.exists(n): pickle.dump(modes(AUX+repl+([("w(\"*BOUNDARY\\n\"+\"\".join(f\"{n},1,1\\n{n},5,6\\n\"","w(\"*BOUNDARY\\n\"+\"\".join(f\"{n},2,4\\n\"")] if anti else []),nm="fr%d"%anti),open(n,"wb"))
    return pickle.load(open(n,"rb"))
g_=np.radians(42)
def _mv(X): X=np.asarray(X,float); C=chord(X)/1e3; ti=(.095+np.where(X<600,.22,.12)+np.where(X<120,.22,0))*1e-3; return 2*C*ti*1520+2*np.maximum(3.3,40*(1-X/800)**1.35)*1e-6*1550+(6e-3+4.8e-3)*.06*C*1070
def mwing(X): return .150*_mv(X)/np.trapezoid(_mv(xf),xf/1e3)
xf=np.linspace(0,800,801); _r=np.linspace(0,1,120)
def quer(x):
    zu,zl=wing_(x,_r); h=zu-zl; c=chord(x); k=_r<.77; A=np.trapezoid(h[k],_r[k])*c; U=2*.77*c+h[k][-1]; return h.max()/1e3,A*1e-6,U/1e3,h
from flaeche import wing as wing_
_H=np.array([quer(x)[:3] for x in xf])
def steif(p):
    ti=(.095+np.where(xf<600,.22,.12)+np.where(xf<120,.22,0))*1e-3; cap=np.maximum(3.3,40*(1-xf/800)**1.35)*1e-6; h,A,U=_H.T; c=chord(xf)/1e3
    return 2*cap*p["Eu"]*((h-2*ti)/2*.93)**2+2*c*ti*p["Es"]*(.33*h)**2,4*A*A*ti/U*p["Gs"]
def balken(p,X,nb=5,nt=3,kb=1.,kt=1.):
    """Ritz-Ansatz: Biegung (eingespannt) und Drehung um die Holmachse"""
    EI,GJ=steif(p); EI=EI*p.get("fb",1)*kb; GJ=GJ*p.get("ft",1)*kt; x=xf/1e3; L=.8; u=x/L; ux=X/1e3/L; N=nb+nt; H=np.zeros((N,len(X)));A=np.zeros((N,len(X)));K=np.zeros((N,N))
    from numpy.polynomial import legendre as Lg
    d2=[Lg.Legendre.basis(i)(2*u-1)*(1-u)**1 for i in range(nb)]; ci=lambda v:np.r_[0,np.cumsum((v[1:]+v[:-1])/2*np.diff(x))]
    w=[ci(ci(q)) for q in d2]; d1=[Lg.Legendre.basis(i)(2*u-1) for i in range(nt)]; th=[ci(q) for q in d1]
    for i in range(nb): H[i]=np.interp(X/1e3,x,w[i])
    for i in range(nt): A[nb+i]=np.interp(X/1e3,x,th[i])
    for i in range(nb):
        for j in range(nb): K[i,j]=np.trapezoid(EI*d2[i]*d2[j],x)
    for i in range(nt):
        for j in range(nt): K[nb+i,nb+j]=np.trapezoid(GJ*d1[i]*d1[j],x)
    m=mwing(X); C=chord(X)/1e3; dx=np.gradient(X)/1e3; M=sum(np.array([H[:,i],A[:,i]]).T@(m[i]*np.array([[1,.010],[.010,(.23*C[i])**2]]))@np.array([H[:,i],A[:,i]])*dx[i] for i in range(len(X)))
    import scipy.linalg as sl; w2,V=sl.eigh(K,M); return V.T@H,V.T@A,np.diag(w2),np.sqrt(w2)/2/pi
def massen(akku=(305,-49.2),mehr=0):
    M=[r for r in json.load(open("/home/claude/aero-a68b/erg/massen_v2.json")) if not r[0].startswith(("Akku","Scharf","Motortr","Regler"))]
    M+=[["Regler",26,-152],["Spant",5,-183],["Nase",2,-184],["Anschlag v",8,-117],["Anschlag h",5,20],["Verbinder u. Horn",12,592],["Akku",*akku],["Rumpf mehr",mehr,-20]]; return M
NOM=dict(fb=1.33,ft=.9,repl=C_,Es=14e9,Gs=26e9,Eu=105e9,kc=120.,EIf=1.,kt=30.)
VOR=dict(fb=1.33,ft=.9,repl=C_+V_,Es=14e9,Gs=26e9*.6,Eu=85e9,kc=50.,EIf=.8,kt=15.)
def rohr(p,naht=1.):
    Y=np.linspace(85,580,160); a=np.interp(Y,ry,rb); h=np.interp(Y,ry,rh); r=(a+h)/2; t=.315e-3; AU=24e-3*.30e-3; w=.024/r/2; ms=.5+np.sin(2*w)/(4*w)
    EIv=pi*r**3*t*p["Es"]+2*AU*h**2*ms*p["Eu"]; EIl=pi*r**3*t*p["Es"]+2*AU*a**2*(1-ms)*p["Eu"]; GJ=2*pi*r**3*t*p["Gs"]*naht; return Y,r,EIv,EIl,GJ,2*pi*r*t*1500+2*AU*1550
def bau(p,Kq=3,Kk=6,Kv=2,anti=False,mt=.032,M_=None,zeta=.01,f3t=.62,rohrf=1.,nw=6,dw=1.):
    M_=M_ or massen(); X=np.linspace(6,795,64); dx=np.gradient(X)/1e3; Hm,Am,Kw,f=balken(p,X); n=len(Hm)
    nam=[f"w{i}" for i in range(n)]+["quer","klappe"]+(["roll","gier","schieb","seit1","seit2","dreh"] if anti else ["hub","nick","hoch1","hoch2"])+["verb","fbieg","fdreh","lwr"]; I={k:i for i,k in enumerate(nam)}; N=len(nam)
    M=np.zeros((N,N));K=np.zeros((N,N)); ST=[]; c=.54; C=np.array([chord(float(x)) for x in X])/1e3; mw=.150*C/np.trapezoid(C,X/1e3); tt=(.095+np.where(X<600,.22,.12)+np.where(X<120,.22,0))*1e-3; mw=mwing(X)+0*(2*C*tt*1520+2*np.maximum(3.3,40*(1-X/800)**1.35)*1e-6*1550+(6e-3+2.4e-3+1.2e-3)*.06*C*1070)
    add=lambda m,v:np.outer(v,v)*m
    for i,x in enumerate(X):
        ch=C[i];b=ch/2;yl=le(float(x))/1e3;a=-(yl+b)/b; P=np.zeros((3,N));P[0,:n]=Hm[:,i];P[1,:n]=Am[:,i]
        if anti: P[0,I["roll"]]=x/1e3
        else: P[0,I["hub"]]=1;P[1,I["nick"]]=1
        P[2,I["quer"]]=340<x<728;P[2,I["klappe"]]=32<x<337; B=P[:2]; Q=B.T@(mw[i]*np.array([[1,.010],[.010,(.23*ch)**2]]))@B*dx[i]; M+=Q
        if anti: M[I["gier"],I["gier"]]+=mw[i]*(x/1e3)**2*dx[i]; v=np.zeros(N); v[I["schieb"]]=1; M+=add(mw[i]*dx[i],v)
        mr=1500*2*.32e-3*.23*ch*1.25;xr=.42*.23*ch;Sb=mr*xr;Ib=mr*(1.25*xr)**2;e=b*(c-a); M+=P.T@np.array([[0,0,Sb],[0,0,Ib+e*Sb],[Sb,Ib+e*Sb,Ib]])@P*dx[i]; q=strip(P,b,a,dx[i],c,.9); q["t"]=0; ST.append(q)
    K[:n,:n]=Kw
    for x,mm in((110,.014),(356,.010)):
        i=np.argmin(abs(X-x)); v=np.zeros(N);v[:n]=Hm[:,i]+.016*Am[:,i]
        if anti:v[I["roll"]]=x/1e3
        else: v[I["hub"]]=1;v[I["nick"]]=.016
        M+=add(mm,v)
    Y,r,EIv,EIl,GJ,mu=rohr(p); EIv,EIl,GJ=EIv*rohrf,EIl*rohrf,GJ*rohrf; z=(Y-85)/1e3; L=z[-1]; dz=np.gradient(z); cum=lambda v:np.r_[0,np.cumsum((v[1:]+v[:-1])/2*np.diff(z))]
    def shape(EI):
        o=[]
        for m in((L-z),np.ones_like(z)): k=m/EI; s=cum(k); w=cum(s); o.append((w/w[-1],s/w[-1],k/w[-1]))
        return o,np.array([[np.trapezoid(EI*o[i][2]*o[j][2],z) for j in(0,1)] for i in(0,1)])
    W,Kb=shape(EIl if anti else EIv); b1,b2=(I["seit1"],I["seit2"]) if anti else (I["hoch1"],I["hoch2"]); K[np.ix_([b1,b2],[b1,b2])]+=Kb/2
    if anti: K[I["dreh"],I["dreh"]]+=.5/np.trapezoid(1/GJ,z); M[I["roll"],I["roll"]]+=.5*.00025; M[I["dreh"],I["dreh"]]+=.5*np.trapezoid(mu*r**2*(z/L)**2,z)
    def rumpfv(y):  # Bewegung der Rumpfmitte (nach unten bzw. zur Seite) bei y mm
        v=np.zeros(N); q=y/1e3
        if anti: v[I["schieb"]]=1; v[I["gier"]]=q
        else: v[I["hub"]]=1; v[I["nick"]]=q
        if y>85: v[b1]=np.interp(min(y,580),Y,W[0][0])+max(y-580,0)/1e3*W[0][1][-1]; v[b2]=np.interp(min(y,580),Y,W[1][0])+max(y-580,0)/1e3*W[1][1][-1]
        return v
    for nm,m,y in M_:
        if ("lügel" in nm) or nm.startswith(("V-Leitwerk","Hilfs","UD")): continue
        if nm.startswith("Rumpf mit"): m,y=m-.0*m-1e3*np.trapezoid(mu,z),-20
        M+=add(m/2e3,rumpfv(y))
    for k in range(len(Y)): M+=add(.5*mu[k]*dz[k],rumpfv(Y[k]))
    s_=np.linspace(0,164,30); ds=np.gradient(s_)/1e3; cc=np.interp(s_,TS[:,0],TS[:,1])/1e3; tl=np.interp(s_,TS[:,0],TS[:,2])/1e3; A_=np.trapezoid(cc,s_/1e3); S=s_/1e3
    EIf=p["EIf"]*(2*10e-3*.15e-3*p["Eu"]*(.074*cc/2*.92)**2+2*.19e-3*p["Es"]*cc*.6*(.074*cc/2*.7)**2)+1e-4; cumS=lambda v:np.r_[0,np.cumsum((v[1:]+v[:-1])/2*np.diff(S))]; kf=(S[-1]-S)**2/EIf; sf=cumS(kf); wf=cumS(sf); nr=wf[-1]; kf/=nr; wf/=nr
    K[I["verb"],I["verb"]]=p["kc"]; K[I["fbieg"],I["fbieg"]]=np.trapezoid(EIf*kf**2,S); K[I["fdreh"],I["fdreh"]]=p["kt"]
    vR=rumpfv(580.); e1=np.zeros(N)
    for j,(s,d,ch,l) in enumerate(zip(S,ds,cc,tl)):
        b=max(ch/2,.004); a=np.clip(-(l+b)/b,-1.5,0); P=np.zeros((3,N)); y0=.580
        # Normalbewegung der Flosse h und Neigung dh/dy
        if anti:
            P[0]+=-np.sin(g_)*vR; P[1,I["gier"]]=-np.sin(g_); P[1,b1]=-np.sin(g_)*W[0][1][-1]; P[1,b2]=-np.sin(g_)*W[1][1][-1]; ra=.008*np.cos(g_)+s; P[0,I["roll"]]+=ra; P[0,I["dreh"]]+=ra
        else: P[0]+=np.cos(g_)*vR; P[1,I["nick"]]=np.cos(g_); P[1,b1]=np.cos(g_)*W[0][1][-1]; P[1,b2]=np.cos(g_)*W[1][1][-1]
        P[0,I["verb"]]=s; P[0,I["fbieg"]]=wf[j]; P[1,I["fdreh"]]=1; P[2,I["lwr"]]=s<.140
        m=mt/2*ch/A_; B=P[:2]; M+=B.T@(m*np.array([[1,.008],[.008,(.27*ch)**2+.008**2]]))@B*d
        cv=.4; mr=1500*2*.19e-3*.30*ch*1.25;xr=.42*.30*ch;Sb=mr*xr;Ib=mr*(1.25*xr)**2;e=b*(cv-a); M+=P.T@np.array([[0,0,Sb],[0,0,Ib+e*Sb],[Sb,Ib+e*Sb,Ib]])@P*d; q=strip(P,b,a,d,cv,f3t)
        # quer zur Flosse (in Spannrichtung) mitbewegte Masse
        v=vR*(np.cos(g_) if anti else np.sin(g_)); M+=add(m*d,v)
        if dw!=1.: q["q0"]=q["q0"].copy(); q["q0"][I["nick"]]*=dw
        q["t"]=1; ST.append(q)
    K[I["quer"],I["quer"]]=Kq;K[I["klappe"],I["klappe"]]=Kk;K[I["lwr"],I["lwr"]]=Kv
    return dict(M=M,K=K,ST=ST,I=I,nam=nam,N=N,zeta=zeta,f=f)
def eig0(D):
    w,v=np.linalg.eig(np.linalg.solve(D["M"],D["K"])); i=np.argsort(w.real); return [(np.sqrt(max(w[k].real,0))/2/pi,D["nam"][np.argmax(abs(v[:,k])*np.sqrt(np.diag(D["M"])))]) for k in i]
def roots(D,V):
    N,ST=D["N"],D["ST"]; Ma=D["M"]+sum(q["Ma"] for q in ST); Lm=np.array([q["l"] for q in ST]).T; Q0=np.array([q["q0"] for q in ST]); Q1=np.array([q["q1"] for q in ST]); bs=np.array([q["b"] for q in ST]); ns=len(ST)
    if "Ds" not in D:
        w,v=np.linalg.eigh(np.linalg.solve(np.linalg.cholesky(D["M"]),np.linalg.solve(np.linalg.cholesky(D["M"]),D["K"]).T).T); Lc=np.linalg.cholesky(D["M"]); T=Lc@v; D["Ds"]=T@np.diag(2*D["zeta"]*np.sqrt(np.maximum(w,0)))@T.T
    Dm=D["Ds"]+V*sum(q["Da"] for q in ST)+V*.5*Lm@Q1; Km=D["K"]+V*V*sum(q["Ka"] for q in ST)+V*V*.5*Lm@Q0; Mi=np.linalg.inv(Ma); b1,b2=.0455*V/bs,.3*V/bs
    A=np.zeros((2*N+2*ns,)*2); A[:N,N:2*N]=np.eye(N); A[N:2*N,:N]=-Mi@Km; A[N:2*N,N:2*N]=-Mi@Dm; A[N:2*N,2*N:2*N+ns]=-V*Mi@Lm*(.165*b1); A[N:2*N,2*N+ns:]=-V*Mi@Lm*(.335*b2)
    for k,b in((0,b1),(1,b2)): s=slice(2*N+k*ns,2*N+(k+1)*ns); A[s,:N]=V*Q0; A[s,N:2*N]=Q1; A[s,s]=-np.diag(b)
    return A
def flatter(D,Vmax=165.,Vs=np.arange(20,166,5.),fmin=3.):
    def mx(V):
        w,v=np.linalg.eig(roots(D,V)); k=w.imag>2*pi*fmin; i=np.where(k)[0][np.argmax(w[k].real/abs(w[k]))]; return w[i].real/abs(w[i]),w[i],v[:,i]
    prev=None
    for V in Vs:
        r=mx(V)
        if r[0]>0:
            if prev is None: return V,r[1].imag/2/pi,"?"
            a,b=prev,V
            for _ in range(6):
                m=(a+b)/2
                if mx(m)[0]>0:b=m
                else:a=m
            r=mx(b); e=abs(r[2][:D["N"]])*np.sqrt(np.diag(D["M"])); o=np.argsort(e)[::-1][:3]; return b,r[1].imag/2/pi,"+".join(D["nam"][k] for k in o)
        prev=V
    return None
z=lambda r:">590" if r is None else "%.0f (%.0f Hz, %s)"%(r[0]*3.6,r[1],r[2])
if __name__=="__main__":
    Y,r,a,b,c,mu=rohr(VOR); print("Rohr bei y=100/300/560: EI hoch",np.interp([100,300,560],Y,a).round(),"seitlich",np.interp([100,300,560],Y,b).round(),"GJ",np.interp([100,300,560],Y,c).round(),"Masse %.0f g"%(1e3*np.trapezoid(mu,Y/1e3)))
    for lab,p in(("Nennwerte",NOM),("vorsichtig",VOR)):
        for anti in(False,True):
            D=bau(p,anti=anti); print(lab,"anti" if anti else "symm",[("%.0f"%a,b) for a,b in eig0(D)]); 
            for K_ in((1.5,3,2),(3,6,2),(5,10,4)): print("   ",K_,z(flatter(bau(p,*K_,anti=anti))),flush=True)
