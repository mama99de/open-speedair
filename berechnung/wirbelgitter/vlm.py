"""Wirbelgitter (Hufeisen/Ringwirbel) fuer Fluegel + V-Leitwerk des open speedAIr, dazu Profilpolaren je Streifen (NeuralFoil)."""
import sys,json,pickle,os,numpy as np; sys.path.insert(0,"/home/claude/formen-a68b"); import flaeche as F, neuralfoil as nf
from scipy.linalg import lu_factor,lu_solve
S=2*np.trapezoid(F.chord(np.linspace(0,800,4001)),np.linspace(0,800,4001))*1e-6; xx=np.linspace(0,800,4001); MAC=2*np.trapezoid(F.chord(xx)**2,xx)*1e-9/S; b=1.6
CG=np.array([0,-.0084,.0]); rho=1.2; nu=1.5e-5; HK=F.G["scharnierlinie"]
def hy(x): return np.interp(x,[32,337,340,735],[HK["klappe"][0][1],HK["klappe"][1][1],HK["quer"][0][1],HK["quer"][1][1]])
cosr=lambda n,a=0,b_=1:a+(b_-a)*(1-np.cos(np.linspace(0,np.pi,n+1)))/2
class Netz:
    def __init__(s,nx=(4,14,14,8),nc=(9,3),tx=16,tc=(6,3),leitwerk=True):
        # Spannweite: innen, Klappe, Querruder, Randbogen; Tiefe: bis Scharnier, dahinter
        X=np.r_[np.linspace(0,32,nx[0]+1)[:-1],np.linspace(32,338.5,nx[1]+1)[:-1],np.linspace(338.5,735,nx[2]+1)[:-1],735+(795-735)*np.sin(np.linspace(0,np.pi/2,nx[3]+1))]
        def fl(x):
            c=F.chord(x); h=(hy(x)-F.le(x))/c; r=np.r_[cosr(nc[0],0,1)*h,(h+(1-h)*np.linspace(0,1,nc[1]+1))[1:]]; u,l=F.wing(x,r); return np.c_[0*r+x,F.le(x)+r*c,(u+l)/2]
        P=[np.array([fl(x) for x in X])*1e-3]; T=F.TS; s0=np.r_[-F.VX/F.VC*0,cosr(tx,0,1)*161.]; s0=np.unique(np.r_[-6.6,s0])
        def le(v):
            r=np.r_[cosr(tc[0],0,1)*.7,(.7+.3*np.linspace(0,1,tc[1]+1))[1:]]; c=F.tc(max(v,0)); x,z=F.vxz(v,0.); return np.c_[0*r+x,F.VY+F.tl(max(v,0))+r*c,0*r+z]
        if leitwerk: P.append(np.array([le(v) for v in s0])*1e-3)
        A=[];s.str=[];n0=0; s.ist=[]
        for k,p in enumerate(P):
            ns,ncv=p.shape[0]-1,p.shape[1]-1
            q=p.copy(); q[:,:-1]=p[:,:-1]+.25*(p[:,1:]-p[:,:-1])   # Wirbel auf 1/4 des Panels
            for i in range(ns):
                for j in range(ncv):
                    a,b_,c,d=p[i,j],p[i+1,j],p[i+1,j+1],p[i,j+1]; n=np.cross(c-a,b_-d)*1.; n=np.cross(b_-d,c-a) if n[2]<0 else n; n/=np.linalg.norm(n); m=(a+b_)/2*.25+(c+d)/2*.75
                    A.append(dict(q=(q[i,j],q[i+1,j]),n=n,cp=m,k=k,i=n0+i,x=(p[i,0,0]+p[i+1,0,0])/2*1e3,ruder=j>=(nc[0] if k==0 else tc[0]),hint=(p[i,-1],p[i+1,-1])))
                a0,a1=p[i,0],p[i+1,0]; s.str.append(dict(k=k,x=(a0[0]+a1[0])/2*1e3,c=(np.linalg.norm(p[i,-1]-p[i,0])+np.linalg.norm(p[i+1,-1]-p[i+1,0]))/2,b=np.linalg.norm((a1-a0)[[0,2]]),vec=(a1-a0)*[1,0,1],s=(s0[i]+s0[i+1])/2 if k else 0,te=((p[i,-1]+p[i+1,-1])/2),teq=(p[i,-1],p[i+1,-1])))
            n0+=ns
        s.A=A; s.cp=np.array([a["cp"] for a in A]); s.n=np.array([a["n"] for a in A]); s.a=np.array([a["q"][0] for a in A]); s.b=np.array([a["q"][1] for a in A]); s.i=np.array([a["i"] for a in A]); s.k=np.array([a["k"] for a in A]); s.x=np.array([a["x"] for a in A]); s.r=np.array([a["ruder"] for a in A]); s.M=s.wirk(s.cp,s.i*0-1); s.V3=s.M; s.lu=lu_factor(np.einsum("ijk,ik->ij",s.M,s.n)); s.mitte=(s.a+s.b)/2; s.W=s.wirk(s.mitte,None)
    def wirk(s,P,_):
        out=np.zeros((len(P),len(s.a),3)); e=np.array([0,1.,0])
        for sg in(1,-1):
            a,b_=s.a*[sg,1,1],s.b*[sg,1,1]
            if sg<0: a,b_=b_,a
            r1=P[:,None]-a[None]; r2=P[:,None]-b_[None]; R1=np.linalg.norm(r1,axis=2); R2=np.linalg.norm(r2,axis=2); eps=1e-12
            cr=np.cross(r1,r2); den=R1*R2*(R1*R2+(r1*r2).sum(2)); m=np.where((cr**2).sum(2)>eps**1.5,(R1+R2)/np.where(abs(den)>1e-15,den,1e9),0); out+=cr*m[...,None]
            for r,R,g in((r1,R1,1.),(r2,R2,-1.)):   # halbunendliche Wirbel nach hinten
                d=R*(R-r[...,1]); m=np.where(abs(d)>1e-10,1/np.where(abs(d)>1e-10,d,1),0); out+=g*np.cross(r,e)*m[...,None]
        return out/(4*np.pi)
    def loese(s,al,klappe=0,quer=0,hoehe=0,it=0,V=1.):
        al=np.radians(al); U=V*np.array([0,np.cos(al),np.sin(al)]); n=s.n.copy(); d=np.zeros(len(n)); w=(s.k==0)&s.r; d[w&(s.x>32)&(s.x<338.5)]=klappe; d[w&(s.x>338.5)&(s.x<735)]=quer; d[(s.k==1)&s.r]=hoehe; d=np.radians(d)
        # Ruder nach unten: Normale kippt nach hinten
        nh=np.hypot(n[:,0],n[:,2]); m=n.copy(); m[:,1]=n[:,1]*np.cos(d)+nh*np.sin(d); f=(nh*np.cos(d)-n[:,1]*np.sin(d))/nh; m[:,0]*=f; m[:,2]*=f
        if d.any(): G=np.linalg.solve(np.einsum("ijk,ik->ij",s.M,m),-(m@U))
        else: G=lu_solve(s.lu,-(m@U))
        v=U+np.einsum("ijk,j->ik",s.W,G); Fk=rho*G[:,None]*np.cross(v,s.b-s.a); ns=len(s.str); g=np.bincount(s.i,G,ns); q=.5*rho*V*V
        L=np.array([0,-np.sin(al),np.cos(al)]); D=np.array([0,np.cos(al),np.sin(al)]); R=dict(U=U,G=g,F=Fk); R["CL"]=2*(Fk@L).sum()/q/S; R["Cm"]=-2*np.cross(s.mitte-CG,Fk)[:,0].sum()/q/S/MAC
        c=np.array([t["c"] for t in s.str]); R["cl"]=-2*g/V/c; R["CLw"]=2*(Fk[s.k==0]@L).sum()/q/S
        # induzierter Widerstand in der Trefftz-Ebene
        te=np.array([t["te"] for t in s.str]); A=np.array([t["teq"][0] for t in s.str]); B=np.array([t["teq"][1] for t in s.str]); w=np.zeros((ns,3))
        for sg in(1,-1):
            for Q,z in((A*[sg,1,1],-sg),(B*[sg,1,1],sg)):
                r=te[:,None]-Q[None]; r2=r[...,0]**2+r[...,2]**2; w[:,0]+=(z*g*r[...,2]/r2).sum(1)/(2*np.pi); w[:,2]-=(z*g*r[...,0]/r2).sum(1)/(2*np.pi)
        t=B-A; wn=w[:,2]*t[:,0]-w[:,0]*t[:,2]; R["wn"]=wn/np.hypot(t[:,0],t[:,2]); R["CDi"]=rho*(g*wn).sum()/q/S; R["wn"]=-R["wn"]*np.sign(g.sum()); R["wz"]=w[:,2]
        return R
