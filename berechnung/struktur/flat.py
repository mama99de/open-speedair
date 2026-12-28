import re,sys,numpy as np
from scipy.special import kv
sys.path.insert(0,"/home/claude/formen-a68b"); src=open('fl.py').read(); rho=1.2
AUX=[('for j,k in ((jc,"W"),(m-1,"H")): add(','for j,k in ((jc,"W"),(m-1,"H"))+(tuple((q,"A") for q in (jc+4,jc-3)) if xm<620 else ()): add('),("w(f\"*SHELL SECTION,ELSET=W,","w('*SHELL SECTION,ELSET=A,MATERIAL=ASA\\n1.2\\n'); w(f\"*SHELL SECTION,ELSET=W,")]
ANTI=[("n},1,1\\n{n},5,6\\n","n},2,4\\n")]
def modes(repl,nm="fr"):
    s=src
    for a,b in repl: assert a in s,a; s=s.replace(a,b)
    g={"__name__":"v"}; exec(compile(s,"v","exec"),g); g["__dict__"]=g
    d,xs,nid,m,jc,lay,N,sets=g["run"](nm,step="f"); f=[float(l.split()[3]) for l in d.splitlines() if re.match(r"\s+\d+\s+[\d.E+-]+\s+[\d.E+-]+\s+[\d.E+-]+",l)][:6]
    U=[];cur=None
    for l in open(nm+".frd"):
        if l.startswith(" -4"): cur={} if "DISP" in l else None
        elif l.startswith(" -3") and cur is not None: 
            if cur: U.append(cur)
            cur=None
        elif l.startswith(" -1") and cur is not None: cur[int(l[3:13])]=[float(l[13+12*i:25+12*i]) for i in range(3)]
    X={};on=False
    for l in open(nm+".frd"):
        if l.startswith("    2C"): on=True
        elif on and l.startswith(" -3"): break
        elif on and l.startswith(" -1"): X[int(l[3:13])]=[float(l[13+12*i:25+12*i]) for i in range(3)]
    k=np.array(list(X)); P=np.array([X[i] for i in k]); out=[]
    for M in U[:6]:
        D=np.array([M.get(i,[0,0,0]) for i in k]); H=[];A=[]
        for x in xs:
            q=abs(P[:,0]-x)<.5; c=np.polyfit(P[q,1],D[q,2],1); H.append(c[1]);A.append(-c[0]) # h nach unten = -z; alpha Nase hoch: dz/dy negativ
        out.append((np.array(H)*1.,np.array(A)))
    return f,xs,out
def flutter(repl,Kq,Kk,anti=False,servo=True,nm="fr",label="",verbose=True):
    from flaeche import chord,le
    f,xs,Md=modes(AUX+repl+([("w(\"*BOUNDARY\\n\"+\"\".join(f\"{n},1,1\\n{n},5,6\\n\"","w(\"*BOUNDARY\\n\"+\"\".join(f\"{n},2,4\\n\"")] if anti else []),nm)
    # ccx: massennormiert in t,mm,s -> eta in SI: Phi[mm]/sqrt(t)= Phi*1e-3/sqrt(1e3) m/sqrt(kg); alpha 1/sqrt(t)
    X=np.linspace(xs[0],xs[-1],80); dx=np.gradient(X)/1e3; n=len(Md); s3=np.sqrt(1e3)
    H=np.array([np.interp(X,xs,-m[0])/s3 for m in Md]); A=np.array([np.interp(X,xs,m[1])*1e3/s3 for m in Md]) # h an y=0
    N=n+2; W2=np.array([(2*np.pi*v)**2 for v in f]); Ms=np.zeros((N,N));Ms[:n,:n]=np.eye(n); Ks=np.zeros((N,N));Ks[:n,:n]=np.diag(W2)
    qon=(X>403)&(X<728); kon=(X>32)&(X<400); pi=np.pi; ST=[]
    for i,x in enumerate(X):
        ch=chord(float(x))/1e3;b=ch/2; yl=le(float(x))/1e3; a=-(yl+b)/b; c=.54 # EA bei y=0
        Phi=np.zeros((3,N)); Phi[0,:n]=H[:,i];Phi[1,:n]=A[:,i];Phi[2,n]=qon[i];Phi[2,n+1]=kon[i]
        mr=1500*2*.32e-3*.23*ch*1.25; xr=.42*.23*ch; Sb=mr*xr;Ib=mr*(1.25*xr)**2; e=b*(c-a)
        Mst=np.array([[0,0,Sb],[0,0,Ib+e*Sb],[Sb,Ib+e*Sb,Ib]]); Ms+=Phi.T@Mst@Phi*dx[i]
        s=np.sqrt(1-c*c);th=np.arccos(c)
        T1=-s*(2+c*c)/3+c*th;T3=-(1/8+c*c)*th**2+c*s*th*(7+2*c*c)/4-(1-c*c)*(5*c*c+4)/8;T4=-th+c*s;T5=-(1-c*c)-th**2+2*c*s*th;T7=-(1/8+c*c)*th+c*s*(7+2*c*c)/8;T8=-s*(2*c*c+1)/3+c*th;T9=.5*(s**3/3+a*T4);T10=s+th;T11=th*(1-2*c)+s*(2-c);T12=s*(2+c)-th*(2*c+1);T13=.5*(-T7-(c-a)*T1)
        Ma=rho*b*b*np.array([[pi,-pi*b*a,-T1*b],[-a*pi*b,pi*b*b*(1/8+a*a),-(T7+(c-a)*T1)*b*b],[-T1*b,2*T13*b*b,-T3*b*b/pi]])
        D1=rho*b*b*np.array([[0,pi,-T4],[0,pi*(.5-a)*b,(T1-T8-(c-a)*T4+T11/2)*b],[0,(-2*T9-T1+T4*(a-.5))*b,-b*T4*T11/2/pi]]); K1=rho*b*b*np.array([[0,0,0],[0,0,T4+T10],[0,0,(T5-T4*T10)/pi]])
        q0=np.array([0,1,T10/pi]);q1=np.array([1,b*(.5-a),b*T11/2/pi]);lf=np.array([2*pi*rho*b,-2*rho*b*b*pi*(a+.5),rho*b*b*T12])
        ST.append((b,Phi.T@Ma@Phi*dx[i],Phi.T@D1@Phi*dx[i],Phi.T@K1@Phi*dx[i],np.outer(Phi.T@lf,q1@Phi)*dx[i],np.outer(Phi.T@lf,q0@Phi)*dx[i]))
        # Massenkopplung Servo Wölbklappe/Querruder (9 g/6 g), rund 16 mm hinter Achse
    Mv=np.zeros((N,N))
    if servo:
        for x,mm in ((232,.014),(385,.010)):
            i=np.argmin(abs(X-x)); r=.016; v=np.zeros(N); v[:n]=H[:,i]+r*A[:,i]; Mv+=mm*np.outer(v,v)
    Ks[n,n]=Kq;Ks[n+1,n+1]=Kk; Ma=sum(t[1] for t in ST);Da=sum(t[2] for t in ST);Ka=sum(t[3] for t in ST); bs=np.array([t[0] for t in ST]);LD=np.array([t[4] for t in ST]);LK=np.array([t[5] for t in ST])
    M=Ms+Mv+Ma; w0=np.sqrt(np.abs(np.linalg.eigvals(np.linalg.solve(Ms+Mv,Ks)))); w0=np.sort(w0.real); Mi=np.linalg.inv(M); Dst=.02*np.diag(np.r_[np.sqrt(W2),0,0]) # 1 % Daempfung
    P=[1j*w for w in np.sort(np.sqrt(np.abs(np.linalg.eigvals(Mi@Ks).real)))]; vf=None
    for V in np.arange(20,262,3.):
        for j in range(N):
            p=P[j]
            for _ in range(30):
                k=np.maximum(abs(p.imag)*bs/V,2e-3);C=kv(1,1j*k)/(kv(0,1j*k)+kv(1,1j*k))
                D=Dst+V*Da+V*np.tensordot(C,LD,1);K=Ks+V*V*Ka+V*V*np.tensordot(C,LK,1)
                ev=np.linalg.eigvals(np.block([[np.zeros((N,N)),np.eye(N)],[-Mi@K,-Mi@D]])); ev=ev[ev.imag>-1e-6]
                nw=ev[np.argmin(abs(ev-p))]
                if abs(nw-p)<.05: p=nw;break
                p=.5*p+.5*nw
            P[j]=p
            if p.real>.5 and vf is None: vf=(V,p.imag/2/pi)
        if vf: break
    if verbose: print(label,"Eigen",[round(v) for v in f],"Ruder %.0f/%.0f Hz"%(np.sqrt(Kq/Ms[n,n])/2/pi,np.sqrt(Kk/Ms[n+1,n+1])/2/pi),"->","kein Flattern bis 260 m/s" if vf is None else "ab %.0f m/s = %.0f km/h, %.0f Hz"%(vf[0],vf[0]*3.6,vf[1]),flush=True)
    return vf
if __name__=="__main__":
    f,xs,Md=modes(AUX)
    for i,(h,a) in enumerate(Md): print("Mode",i+1,"%.0f Hz"%f[i],"z an Spitze %.3g, Verdrehung*50mm %.3g"%(h[-1],a[-1]*50))
    for K in ((.5,1),(1.,2),(2,3),(4,6),(1000,1000)):
        flutter([],*K,label=f"symm. Anlenkung quer/klappe {K}")
    for K in ((1.,2),(4,6)): flutter([],*K,anti=True,label=f"antisymm. {K}")
