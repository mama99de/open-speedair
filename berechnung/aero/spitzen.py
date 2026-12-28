# Schleife 48: Randbogen Fluegel und Leitwerk. Bewertung: Vollgas geradeaus, 40-g-Wende bei 80 m/s, Abrissreserve
from n4 import *
F=[(a,b,c) for a,b,c,_ in Hh]; T0=dict(b=162,ci=69,ca=45)
E_=np.r_[0,.0375,np.linspace(.12,.80,9),.84,.88,.91,.94,.96,.972,.981,.988,.993,.9965,.9988,1.0]
def form(p,qq,taper,off,oe,S=.16,h=800.):
    e=E_; r=np.interp(e,[0,.035,1],[1,1,taper])*np.clip(1-np.clip((e-.035)/.965,0,1)**p,0,1)**qq; r=np.maximum(r,.045); c=S*1e6/(2*np.trapezoid(r,e*h))*r
    return e*h,c,-.35*c+off*np.clip((e-.62)/.38,0,1)**oe
def wert(x,c,yl):
    p=Plane([(a,b,foilof(a)) for a,b in zip(x,c)],FO,T0,F,1.14); D0=p.drag(93.)
    xs=[asb.WingXSec(xyz_le=[y/1e3,a/1e3,max(a-30,0)*np.tan(np.radians(2))/1e3],chord=b/1e3,airfoil=FO[foilof(a)].to_airfoil()) for a,b,y in zip(x,c,yl)]
    A=asb.Airplane(wings=[asb.Wing(symmetric=True,xsecs=xs)],s_ref=p.S,c_ref=p.mac,b_ref=1.6); o=[]
    for a in (3.,7.): d=asb.VortexLatticeMethod(A,asb.OperatingPoint(velocity=40,alpha=a),spanwise_resolution=1,chordwise_resolution=5).run(); o.append((float(d["CL"]),float(d["CD"])))
    K=(o[1][1]-o[0][1])/(o[1][0]**2-o[0][0]**2); ee=1/(np.pi*p.AR*K)
    q=.5*1.2*80**2; CL=1.14*9.81*40/(q*p.S); Di=q*p.S*CL**2/(np.pi*p.AR*min(ee,1.0)); D40=p.drag(80.,n=40,detail=True); Dw=D40[0]-D40[1]["induziert"]+Di
    n=60; th=np.arange(1,n+1)*np.pi/(2*n+1); y=np.cos(th)*.8; C=np.interp(y,x/1e3,c/1e3); N=2*np.arange(n)+1; mu=C*2*np.pi/(4*1.6); M=np.sin(np.outer(th,N))*(N*mu[:,None]+np.sin(th)[:,None]); An=np.linalg.solve(M,mu*.12*np.sin(th)); cl=4*1.6*(np.sin(np.outer(th,N))@An)/C
    lim=np.array([nf(FO[foilof(v*1e3)],12*cc/nu,.04)[0].max() for v,cc in zip(y,C)]); rel=cl/lim; k=y<.77; i=rel[k].argmax(); res=1-np.interp(.7,y[::-1],rel[::-1])/rel[k].max()
    return D0,Dw,ee,y[k][i]*1e3,100*res,c[0],np.interp(696,x,c)
if __name__=="__main__":
    print("p  q  Zuspitzung Pfeilung | D 335 km/h | D Wende 40 g | e | Abriss bei | Reserve 700 mm | Tiefe 696")
    for v in ((5.5,.6,.66,20,2.4),(4,.6,.66,20,2.4),(4,.5,.66,20,2.4),(7,.6,.6,20,2.4),(3,.5,.72,20,2.4),(5.5,.6,.6,20,2.4),(5.5,.6,.72,20,2.4),(5.5,.5,.6,20,2.4),(5.5,.6,.66,0,2.4),(5.5,.6,.66,35,2.4),(5.5,.6,.66,50,2.4),(5.5,.6,.66,35,3.5),(4,.5,.62,30,2.4)):
        r=wert(*form(*v)); print(v,"| %.3f | %.2f | %.3f | %.0f | %.0f %% | %.0f"%(r[0],r[1],r[2],r[3],r[4],r[6]),flush=True)
