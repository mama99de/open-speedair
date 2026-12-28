import numpy as np
from foil2d import surface
def omesh(xy,out,n=150,h0=8e-6,ratio=1.13,R=40.,nj=None):
    """O-Netz: Normale -> radial, Hinterkante abgerundet"""
    xy=np.array(xy,float); gap=np.hypot(*(xy[0]-xy[-1]))
    if gap<8e-4: # kleine stumpfe Kante erzeugen
        t=np.clip(xy[:,0],0,1)**3*(8e-4-gap)/2; i=xy[:,0].argmin(); s=np.r_[np.ones(i),0,-np.ones(len(xy)-i-1)]; xy=np.c_[xy[:,0],xy[:,1]+s*t]; gap=8e-4
    S=surface(xy,n,le=1.0e-3,te=gap/5); S=np.array(S); a,b=S[0],S[-1]; c=(a+b)/2; r=gap/2
    d=(a-b)/np.hypot(*(a-b)); e=np.array([d[1],-d[0]]); e=e if e[0]>0 else -e
    th=np.linspace(0,np.pi,11)[1:-1]; arc=[c-r*np.cos(q)*d+r*np.sin(q)*e for q in th]  # b->a
    P=np.vstack([S,arc]); m=len(P)
    area=.5*np.sum(P[:,0]*np.roll(P[:,1],-1)-P[:,1]*np.roll(P[:,0],-1)); 
    if area<0: P=P[::-1]
    T=np.roll(P,-1,0)-np.roll(P,1,0); N=np.c_[T[:,1],-T[:,0]]; N/=np.hypot(*N.T)[:,None]
    y=[0.];h=h0
    while y[-1]<R: y.append(y[-1]+h); h*=ratio if y[-1]<.05 else 1.16
    layers=[P]; X=P.copy(); D=N.copy()
    for j in range(1,len(y)):
        dy=y[j]-y[j-1]; it=int(min(80,3+y[j]/.0008))
        ds=np.hypot(*(np.roll(X,-1,0)-X).T); w=np.minimum(1,dy/np.minimum(ds,np.roll(ds,1)))
        T=np.roll(X,-1,0)-np.roll(X,1,0); D=np.c_[T[:,1],-T[:,0]]; D/=np.hypot(*D.T)[:,None]
        for _ in range(it): D=D+.25*(np.roll(D,1,0)+np.roll(D,-1,0)-2*D); D/=np.hypot(*D.T)[:,None]
        f=min(1,(y[j]/1.5)**1); X=X+dy*D
        if y[j]>.02: # tangential ausgleichen
            k=.12*min(1,y[j]/.3); X=X+k*(np.roll(X,1,0)+np.roll(X,-1,0)-2*X)
        layers.append(X.copy())
    L=np.array(layers); nj=len(L); idx=lambda j,i:j*m+i%m
    E=[(idx(j,i),idx(j,i+1),idx(j+1,i+1),idx(j+1,i)) for j in range(nj-1) for i in range(m)]
    Q=L.reshape(-1,2); v=Q[np.array(E)]; x,yv=v[...,0],v[...,1]; ar=.5*np.sum(x*np.roll(yv,-1,1)-yv*np.roll(x,-1,1),1); sg=np.sign(np.median(ar)); bad=int((ar*sg<=0).sum())
    if sg<0: E=[e[::-1] for e in E]
    with open(out,"w") as f:
        f.write(f"NDIME= 2\nNELEM= {len(E)}\n"+"".join("9 %d %d %d %d\n"%e for e in E)+f"NPOIN= {len(Q)}\n"+"".join("%.12g %.12g\n"%tuple(p) for p in Q))
        f.write(f"NMARK= 2\nMARKER_TAG= airfoil\nMARKER_ELEMS= {m}\n"+"".join(f"3 {idx(0,i)} {idx(0,i+1)}\n" for i in range(m))+f"MARKER_TAG= farfield\nMARKER_ELEMS= {m}\n"+"".join(f"3 {idx(nj-1,i)} {idx(nj-1,i+1)}\n" for i in range(m)))
    B=np.array(E)[(ar*sg<=0)] if bad else []
    print('schlechte bei',[(int(e[0]//m),(Q[e[0]].round(4)).tolist()) for e in B[:8]],'m',m)
    return len(E),bad,L
