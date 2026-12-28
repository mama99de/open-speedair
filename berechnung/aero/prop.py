import numpy as np
rho=1.2; a0=340.; nu=1.5e-5
def bemt(D_in,P_in,rpm,V,B=2,cmax=.024,Dhub=.042,camber_a0=-3.5,N=30,roughness=1.0):
    """Blattelement/Goldstein-Prandtl nach Betz (Newton-frei, Bisektion ueber phi); D,P in Zoll. Rueckgabe T,Q,P,eta"""
    R=D_in*.0254/2; r=np.linspace(Dhub/2*1.02,R*.995,N); om=rpm*2*np.pi/60
    x=r/R; c=cmax*np.interp(x,[0,.2,.4,.6,.8,.92,1],[.55,.7,.97,1,.82,.6,.25])
    beta=np.arctan(P_in*.0254/(2*np.pi*r))     # geometrische Steigung auf Unterseite
    T=Q=0; sig=B*c/(2*np.pi*r)
    def sec(al,M,Re):
        b=np.sqrt(1-np.minimum(M,.8)**2); cl=2*np.pi*.92*(al-np.radians(camber_a0))/b
        clm=1.15; cls=np.where(cl>clm,clm-.35*(1-np.exp(-(cl-clm))),np.where(cl<-.5,-.5,cl))
        cd=.0085*roughness*(3e5/np.maximum(Re,3e4))**.25+.008*(cls-.35)**2+np.where(cl>clm,.35*np.sin(np.clip(al,0,1.2))**2+.02*(cl-clm),0)+20*np.maximum(0,M-.76)**3*4
        return cls,cd
    lo=np.full(N,1e-3); hi=np.full(N,np.pi/2-.001)
    def res(phi):
        s,cphi=np.sin(phi),np.cos(phi); W=om*r/np.maximum(cphi,1e-3)*1.0; W=np.sqrt((om*r)**2+V**2)*np.ones(N)
        cl,cd=sec(beta-phi,W/a0,W*c/nu); cn=cl*cphi-cd*s; ct=cl*s+cd*cphi
        f=B/2*(R-r)/(r*np.maximum(s,1e-3)); F=np.maximum(2/np.pi*np.arccos(np.clip(np.exp(-f),0,1)),1e-3)
        # Residuum in der Form von Ning: ohne Induktionsdivision
        k=sig*cn/(4*F*s*s); kp=sig*ct/(4*F*s*cphi)
        return s/(1+0*k)-0, k,kp,cl,cd,cn,ct,F,W
    def G(phi):
        _,k,kp,*_=res(phi); # V*(1+a)=W sin, om r(1-a')=W cos ; a=k/(1-k), a'=kp/(1+kp)
        return V*np.cos(phi)*(1+kp)-om*r*np.sin(phi)*(1-k)   # =0
    # bei phi->0: k gross -> G>0 ; phi gross: negativ
    for _ in range(50):
        m=(lo+hi)/2; g=G(m); lo=np.where(g>0,m,lo); hi=np.where(g>0,hi,m)
    phi=(lo+hi)/2; _,k,kp,cl,cd,cn,ct,F,W=res(phi)
    ap=kp/(1+kp); W=om*r*(1-ap)/np.maximum(np.cos(phi),1e-3); 
    cl,cd=sec(beta-phi,W/a0,W*c/nu); cn=cl*np.cos(phi)-cd*np.sin(phi); ct=cl*np.sin(phi)+cd*np.cos(phi)
    T=np.trapezoid(.5*rho*W**2*c*cn*B,r); Q=np.trapezoid(.5*rho*W**2*c*ct*r*B,r)
    P=Q*om; return T,Q,P,(T*V/P if P>0 else 0),float(np.interp(.75,x,cl))
CELL=dict(P30=dict(R=.0065,m=.046,cap=3.0,Imax=60),P50=dict(R=.0040,m=.072,cap=5.0,Imax=100),P40=dict(R=.0045,m=.070,cap=4.0,Imax=70))
def drive(V,nS,cell,kv,Rm,I0,V0,Dp,Pp,ocv=3.75,Rextra=.006,thr=1.0,cmax=.024,rpmmax=None):
    """Gleichgewicht Motor-Prop; I0 waechst mit Drehzahl (linear)"""
    C=CELL[cell]; Rb=nS*C["R"]+Rextra; U0=ocv*nS*thr
    lo,hi=500.,U0*kv
    for _ in range(40):
        n=(lo+hi)/2; T,Q,P,eta,cl=bemt(Dp,Pp,n,V,cmax=cmax)
        kt=60/(2*np.pi*kv); Io=I0*(.4+.6*n/(V0*kv)); I=Q/kt+Io; U=U0-I*Rb-n/kv-I*Rm
        if U>0: lo=n
        else: hi=n
    if rpmmax and n>rpmmax: n=rpmmax; T,Q,P,eta,cl=bemt(Dp,Pp,n,V,cmax=cmax); I=Q/(60/(2*np.pi*kv))+I0
    Ub=U0-I*Rb
    return dict(rpm=n,T=T,I=I,Pel=Ub*I,Psh=P,etaP=eta,etaM=P/(Ub*I),Ub=Ub,cl=cl)
if __name__=="__main__":
    for V in (0,10,20,40,60,80,90,100): print(V,{k:round(float(v),3) for k,v in drive(V,8,"P30",700,.035,1.8,10,10,16).items()})
