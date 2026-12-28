from s10 import *; import xf, s4
def secs2(b,S,k1=.84,k2=.58,tip=.62):
    h=b/2; X=[0,28,.55*h,.87*h,.97*h,h]; r=[1,1,k1,k2,k2*.82,k2*tip]; c=S/(2*np.trapezoid(r,X)); return [(x,c*q,"w" if i<3 else "a") for i,(x,q) in enumerate(zip(X,r))]
TL=dict(b=160,ci=72,ca=46)
M8=dict(kv=900,Rm=.019,I0=2.21,V0=10,Dp=8,Pp=10,ocv=3.7,Rextra=.006,cmax=.022,nS=8,cell="P30")
def ev(b,S,k=1.,rough=.5,full=False,dr=M8,w=47,h=54):
    F=[(a,x,y) for a,x,y,_ in hull2(w=w,h=h)]; m=1.476+1.2*(S-.17)+.09*((b/1600)**2-1)
    p=Plane(secs2(b,S*1e6),FO,TL,F,m); Vg=np.linspace(70,125,6); D=[p.drag(v,rough=rough)*k for v in Vg]
    lo,hi=60.,130.
    for _ in range(11):
        V=(lo+hi)/2; r=drive(V,**dr); lo,hi=(V,hi) if r["T"]>np.interp(V,Vg,D) else (lo,V)
    return p,V,r,p.vlande()[0]
if __name__=="__main__":
    print("Schleife 10: Formwelligkeit (XFOIL, Re 7e5, cl .03; Amplitude mm bei 125 mm Tiefe)")
    P=FO["w"].to_airfoil(n_coordinates_per_side=120).coordinates; P2=kul("mh54",.0035,.08).to_airfoil(n_coordinates_per_side=120).coordinates
    for nm,Q in (("eigen",P),("mh54",P2)):
        n=np.gradient(Q,axis=0); n=np.c_[n[:,1],-n[:,0]]/np.linalg.norm(n,axis=1)[:,None]; s=np.r_[0,np.cumsum(np.hypot(*np.diff(Q,axis=0).T))]
        for A_ in (0,.05,.1,.2):
            for lam in ((0,) if A_==0 else (15,30)):
                q=Q.copy(); 
                if A_: f=np.minimum(1,np.minimum(s,s[-1]-s)/.1); q=Q+n*(A_/2/125*np.sin(2*np.pi*s/(lam/125))*f)[:,None]
                r=xf.polar(q,7e5,alphas=(-2.5,2.5,.25),M=.25); print(nm,"Hub",A_,"mm Welle",lam,"mm cd %.5f"%(np.interp(.03,r[:,1],r[:,2]) if len(r)>5 else np.nan),"xtr",np.round([np.interp(.03,r[:,1],r[:,i]) for i in (5,6)],2) if len(r)>5 else "")
    print("Schleife 11: gemeinsam, mit realem Antrieb")
    for b in (1500,1600,1700):
        for S in (.15,.16,.17,.185):
            p,V,r,VL=ev(b,S); print(b,S,"Wurzel %.0f V=%.0f km/h I=%.0f A VL=%.1f m/s Dicke@395: %.1f mm"%(p.secs[0][1],V*3.6,r["I"],VL,np.interp(395,[q[0] for q in p.secs],[q[1] for q in p.secs])*.08))
    for k,ro,t in ((1,.2,"glatt"),(1,.5,"mittel"),(1.25,.8,"vorsichtig"),(1.5,1,"schlecht")): 
        p,V,r,VL=ev(1600,.165,k,ro); print(t,round(V*3.6),"km/h",round(r["I"]),"A")
