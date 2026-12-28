from vlm import *; from scipy.optimize import brentq
N=Netz(nx=(5,18,18,10),nc=(12,4),tx=20,tc=(8,4)); ST=N.str; iw=np.array([t["k"]==0 for t in ST]); xs=np.array([t["x"] for t in ST]); cs=np.array([t["c"] for t in ST]); bs=np.array([t["b"] for t in ST]); ss=np.array([t["s"] for t in ST]); g=9.81
# Rumpfmoment nach Munk
y=np.linspace(-188,640,400); Vr=np.trapezoid(np.pi/4*F.fw(y)*F.fh(y),y)*1e-9+np.pi/4*.037**2*.05; Cma_R=2*Vr*.92/(S*MAC); print("Rumpfvolumen %.2f l, Moment %.3f je rad"%(Vr*1e3,Cma_R))
# Profilpolaren: Stuetzstellen in x, Re, Klappe
AL=np.arange(-8,18.01,.5); RE=np.geomspace(1.5e4,1.1e6,15); XS=[0,31.9,32.1,200,338.4,338.6,460,600,734.9,735.1,770]; r=(1-np.cos(np.linspace(0,np.pi,81)))/2
def prof(x):
    zu,zl=F.wing(x,r); c=F.chord(x); m=(zu[0]+zl[0])/2; return np.r_[np.c_[r,(zu-m)/c][::-1],np.c_[r,(zl-m)/c][1:]]
def knick(P,d,h):
    P=P.copy(); q=P[:,0]>h; zc=0.; d=np.radians(d); x,z=P[q,0]-h,P[q,1]-zc; P[q,0]=h+x*np.cos(d)+z*np.sin(d); P[q,1]=zc-x*np.sin(d)+z*np.cos(d); return P
def polare(P,nc=7):
    A,B=np.meshgrid(AL,RE); a=nf.get_aero_from_coordinates(P,A.ravel(),B.ravel(),n_crit=nc,model_size="xlarge"); return a["CL"].reshape(A.shape),a["CD"].reshape(A.shape),a["CM"].reshape(A.shape)
_C={}
def satz(kl,qu,nc=7):
    if (kl,qu,nc) not in _C: _C[kl,qu,nc]=[polare(knick(prof(x),kl if 32<x<338.5 else (qu if 338.5<x<735 else 0),(hy(x)-F.le(x))/F.chord(x)),nc) for x in XS]
    return _C[kl,qu,nc]
u,l=F.F["leitwerk"](r); LW=np.r_[np.c_[r,u][::-1],np.c_[r,l][1:]]; LP=polare(LW)
def cdcl(sz,cl,Re):
    """Profilwiderstand und groesster ca je Streifen"""
    a=np.log(np.clip(Re,RE[0],RE[-1])); LR=np.log(RE); o=[];mx=[]
    for c_,re_,x,k in zip(cl,a,xs,iw):
        def eins(p,c_):
            i=min(max(np.searchsorted(LR,re_)-1,0),len(LR)-2); t=(re_-LR[i])/(LR[i+1]-LR[i]); v=[];m_=[]
            for j in(i,i+1):
                CLj=p[0][j]; lo=AL>=-6; im=np.argmax(np.where((AL>=0)&(AL<=14),CLj,-9)); i0=np.argmin(CLj[:im+1]); m_.append(CLj[im]); v.append(np.interp(c_,CLj[i0:im+1],p[1][j][i0:im+1]))
            return v[0]*(1-t)+v[1]*t,m_[0]*(1-t)+m_[1]*t
        if not k: q=eins(LP,abs(c_))
        else:
            z=min(max(np.searchsorted(XS,x)-1,0),len(XS)-2); t=(x-XS[z])/(XS[z+1]-XS[z]); 
            q1,q2=eins(sz[z],c_),eins(sz[z+1],c_); q=(q1[0]*(1-t)+q2[0]*t,q1[1]*(1-t)+q2[1]*t)
        o.append(q[0]);mx.append(q[1])
    return np.array(o),np.array(mx)
def cdr(V): return 1.5/(.5*rho*89**2*S)*(89/V)**.18
def trimm(CL,kl=0,qu=0,cg=None):
    al,h=2.,0.
    for _ in range(12):
        f=lambda a,h:(lambda R:np.array([R["CL"]-CL,R["Cm"]+Cma_R*np.radians(a)]))(N.loese(a,kl,qu,h)); f0=f(al,h); J=np.c_[(f(al+.1,h)-f0)/.1,(f(al,h+.1)-f0)/.1]; d=np.linalg.solve(J,-f0); al+=d[0]; h+=d[1]
        if abs(d).max()<1e-4: break
    return al,h,N.loese(al,kl,qu,h)
def punkt(m,V,kl=0,qu=0,nc=7):
    CL=m*g/(.5*rho*V*V*S); al,h,R=trimm(CL,kl,qu); cd,mx=cdcl(satz(kl,qu,nc),R["cl"],V*cs/nu); w=2*(cd*cs*bs)/S; CD=R["CDi"]+w.sum()+cdr(V)
    return dict(V=V,CL=CL,al=al,h=h,R=R,cd=cd,mx=mx,CD=CD,CDi=R["CDi"],CDf=w[iw].sum(),CDl=w[~iw].sum(),CDr=cdr(V),E=CL/CD,sink=V*CD/CL,ausl=(R["cl"][iw]/mx[iw]).max(),wo=xs[iw][(R["cl"][iw]/mx[iw]).argmax()],W=CD*.5*rho*V*V*S)
def abriss(m,kl=0,qu=0):
    V=brentq(lambda V:punkt(m,V,kl,qu)["ausl"]-1,7,25,xtol=.02); return punkt(m,V,kl,qu)
if __name__=="__main__":
    R1,R2=N.loese(0),N.loese(1); dc=(R2["CL"]-R1["CL"]); sm=-(R2["Cm"]-R1["Cm"])/dc; smr=sm-Cma_R*np.radians(1)/dc; print("dCA/da %.4f/Grad, STM ohne Rumpf %.1f %%, mit Rumpf %.1f %%"%(dc,sm*100,smr*100),"Neutralpunkt y=%.1f mm"%(CG[1]*1e3+smr*MAC*1e3))
    Nw=Netz(leitwerk=False); a,b_=Nw.loese(0),Nw.loese(1); print("NP Fluegel y=%.1f"%(CG[1]*1e3-(b_["Cm"]-a["Cm"])/(b_["CL"]-a["CL"])*MAC*1e3))
    D=dict(sm=sm,smr=smr,dc=dc)
    for m in(1.172,1.316):
        for kl,qu in((0,0),(10,4)): p=abriss(m,kl,qu); print("Abriss m",m,"Klappe",kl,"V %.2f m/s CA %.2f al %.1f HR %.1f bei x=%.0f"%(p["V"],p["CL"],p["al"],p["h"],p["wo"])); D["ab",m,kl]=p
        D["pol",m]=[punkt(m,V) for V in np.r_[12.7,13,14,15,16,17,18,19,20,22,24,27,30,35,40,45,50,60,70,80,89]]
        for p in D["pol",m]: print("V %3.0f km/h CA %.3f al %.2f HR %.2f CDi %.5f Fl %.5f LW %.5f R %.5f E %.1f Sink %.2f W %.2f N Ausl %.2f@%.0f"%(p["V"]*3.6,p["CL"],p["al"],p["h"],p["CDi"],p["CDf"],p["CDl"],p["CDr"],p["E"],p["sink"],p["W"],p["ausl"],p["wo"]))
    pickle.dump(D,open("erg.pkl","wb"))
