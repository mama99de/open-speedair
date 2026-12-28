from cfg import *
class Hull:
    def __init__(s,secs,n=2.3):
        a=np.array(secs,float);s.y=a[:,0];s.w=P(s.y,a[:,1]);s.h=P(s.y,a[:,2]);s.zc=P(s.y,a[:,3]);s.n=P(s.y,a[:,4]) if a.shape[1]>4 else (lambda q:n)
    def ring(s,y,t=0,m=28,y_at=None):
        a=s.w(y)/2-t;b=s.h(y)/2-t;e=2/float(s.n(y))
        T_=np.linspace(0,2*np.pi,721)+np.pi/2
        px=a*np.sign(np.cos(T_))*abs(np.cos(T_))**e;pz=b*np.sign(np.sin(T_))*abs(np.sin(T_))**e
        L=np.r_[0,np.cumsum(np.hypot(np.diff(px),np.diff(pz)))];q=np.linspace(0,L[-1],m+1)
        X=np.interp(q,L,px);Z=np.interp(q,L,pz)+s.zc(y);X[0]=X[-1]=0;Z[-1]=Z[0]
        return [[a_,y if y_at is None else y_at,b_] for a_,b_ in zip(X,Z)]
    def solid(s,y0,y1,t=0,over=0,step=45):
        ys=np.unique(np.round(np.r_[y0,y1,np.arange(y0+step,y1-step/3,step)],3));r=[s.ring(y,t) for y in ys]
        if over: r=[s.ring(ys[0],t,y_at=ys[0]-over)]+r+[s.ring(ys[-1],t,y_at=ys[-1]+over)]
        return r
