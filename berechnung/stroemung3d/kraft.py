"""Kraefte je Bauteil aus den OpenFOAM-Feldern (binaer, zerlegt): Druck + Wandreibung.  python3 kraft.py fall V alpha"""
import sys,os,re,glob,numpy as np
def kopf(b):
    m=re.search(rb"\n\s*(\d+)\s*\n?\(",b[b.index(b"}"):]); o=b.index(b"}")+m.end(); return int(m.group(1)),o
def liste(p,dt,w=1):
    b=open(p,"rb").read(); n,o=kopf(b); return np.frombuffer(b,dt,n*w,o).reshape(-1,w) if w>1 else np.frombuffer(b,dt,n,o)
def faces(p):
    b=open(p,"rb").read(); n,o=kopf(b); i=np.frombuffer(b,"<i4",n,o); o+=4*n; m=re.match(rb"\)\s*(\d+)\s*\n?\(",b[o:o+80]); k=int(m.group(1)); return i,np.frombuffer(b,"<i4",k,o+m.end())
def rand(p):
    t=re.sub(r"FoamFile\s*\{.*?\}","",open(p,encoding="latin1").read(),flags=re.S); return {m[0]:(int(m[1]),int(m[2])) for m in re.findall(r"(\w+)\s*\{[^}]*?nFaces\s+(\d+);\s*startFace\s+(\d+);",t)}
def feld(p,w,patches):
    b=open(p,"rb").read(); D=dict(); i=b.index(b"internalField"); m=re.match(rb"internalField\s+nonuniform List<\w+>\s*(\d+)\s*\(",b[i:i+120])
    if m: n=int(m.group(1)); I=np.frombuffer(b,"<f8",n*w,i+m.end()); bi=b.index(b"boundaryField",i+m.end()+8*n*w)
    else: I=None; bi=b.index(b"boundaryField",i)
    for q,(nf,_) in patches.items():
        j=b.find(b"\n    "+q.encode()+b"\n",bi)
        if j<0 or nf==0 or q.startswith(("proc","fern","sym")): continue
        s=re.search(rb"value\s+(uniform\s+([^;]+);|nonuniform List<\w+>\s*(\d+)\s*\()",b[j:j+900].split(b'}\n')[0] if not re.search(rb'nonuniform List',b[j:j+900].split(b'}\n')[0]) else b[j:j+900])
        if not s: continue
        if s.group(3): D[q]=np.frombuffer(b,"<f8",nf*w,j+s.end())
        else: D[q]=np.tile(np.array(re.findall(rb"[-+\d.e]+",s.group(2)),float),nf)
        if w>1: D[q]=D[q].reshape(-1,w)
    return (I.reshape(-1,w) if w>1 and I is not None else I),D
def netz(P):
    M=P+"/constant/polyMesh/"; X=liste(M+"points","<f8",3); fi,fl=faces(M+"faces"); own=liste(M+"owner","<i4"); nei=liste(M+"neighbour","<i4"); B=rand(M+"boundary")
    n=np.diff(fi); F=len(n); f=np.repeat(np.arange(F),n); ce=np.stack([np.bincount(f,X[fl,k],F)/n for k in range(3)],1)
    nx=np.arange(len(fl))+1; nx[fi[1:]-1]=fi[:-1]; A,Bp=X[fl],X[fl[nx]]; t=np.cross(A-ce[f],Bp-ce[f])/2; S=np.stack([np.bincount(f,t[:,k],F) for k in range(3)],1); sn=S/np.maximum(np.linalg.norm(S,axis=1),1e-30)[:,None]
    aw=(t*sn[f]).sum(1); c3=(A+Bp+ce[f])/3; C=np.stack([np.bincount(f,aw*c3[:,k],F) for k in range(3)],1)/np.maximum(np.bincount(f,aw,F),1e-30)[:,None]
    N=own.max()+1; ni=len(nei); e=np.stack([np.bincount(own,C[:,k],N)+np.bincount(nei,C[:ni,k],N) for k in range(3)],1); z=np.bincount(own,minlength=N)+np.bincount(nei,minlength=N); e/=z[:,None]
    po=(S*(C-e[own])).sum(1); pn=(S[:ni]*(e[nei]-C[:ni])).sum(1); v=np.bincount(own,po,N)+np.bincount(nei,pn,N)
    CC=np.stack([np.bincount(own,po*(.75*C[:,k]+.25*e[own,k]),N)+np.bincount(nei,pn*(.75*C[:ni,k]+.25*e[nei,k]),N) for k in range(3)],1)/v[:,None]
    return dict(X=X,fi=fi,fl=fl,own=own,B=B,S=S,C=C,CC=CC,vol=v/3)
def lade(fall,zeit=None):
    out=[]
    for P in sorted(glob.glob(fall+"/processor[0-9]")):
        m=netz(P); T=zeit or max(int(q) for q in os.listdir(P) if q.isdigit() and int(q)>0); m["T"]=T
        for n,w in(("p",1),("U",3),("nut",1)): m[n],m[n+"_b"]=feld(f"{P}/{T}/{n}",w,m["B"])
        out.append(m)
    return out
nu=1.5e-5; rho=1.2; CG=np.array([0,-.0084,.005])
def auswerten(out,V,al):
    a=np.radians(al); D=np.array([0,np.cos(a),np.sin(a)]); L=np.array([0,-np.sin(a),np.cos(a)]); q=.5*rho*V*V; R={}; W=[]
    for m in out:
        for n,(nf,st) in m["B"].items():
            if nf==0 or not n.startswith(("wing","tail","hull","motor")): continue
            s=slice(st,st+nf); S=m["S"][s]; A=np.linalg.norm(S,axis=1); nn=S/A[:,None]; o=m["own"][s]; d=((m["C"][s]-m["CC"][o])*nn).sum(1); U=m["U"][o]; Ut=U-(U*nn).sum(1)[:,None]*nn
            nt=m["nut_b"].get(n,np.zeros(nf)); tau=(nu+nt)[:,None]*Ut/d[:,None]*rho; p=m["p"][o]*rho; Fp=p[:,None]*S; Fv=tau*A[:,None]
            g={"w":"Flügel","t":"Leitwerk","h":"Rumpf","m":"Motor, Spinner"}[n[0]]; r=R.setdefault(g,np.zeros((3,2)))
            for k,Fk in enumerate((Fp,Fv)): F=Fk.sum(0)*2; r[0,k]+=F@D; r[1,k]+=F@L; r[2,k]+=-np.cross(m["C"][s]-CG,Fk)[:,0].sum()*2
            ut=np.linalg.norm(tau,axis=1)/rho; W.append((n,m["C"][s],p/q,np.linalg.norm(tau,axis=1)/q,np.sqrt(ut)*d/nu,tau[:,1]/q,A))
    return R,W
def zeige(R,W,V):
    q=.5*rho*V*V*.16; T=sum(R.values())
    for k,r in list(R.items())+[("Summe",T)]: print("  %-15s W %.3f N (Druck %.3f, Reibung %.3f)  A %.2f N  cw %.5f ca %.4f cm %.4f"%(k,r[0].sum(),*r[0],r[1].sum(),r[0].sum()/q,r[1].sum()/q,r[2].sum()/q/.108))
    A=np.concatenate([w[6] for w in W]); y=np.concatenate([w[4] for w in W]); r=np.concatenate([w[5] for w in W]); i=np.argsort(y); c=np.cumsum(A[i])/A.sum(); print("  y+ 5/50/95 %%: %.0f %.0f %.0f; rueckstroemend %.2f %% der Flaeche"%(*[y[i][np.searchsorted(c,v)] for v in(.05,.5,.95)],100*A[r<0].sum()/A.sum()))
if __name__=="__main__":
    fall,V,al=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]); o=lade(fall); print(fall,"Schritt",o[0]["T"]); R,W=auswerten(o,V,al); zeige(R,W,V)
