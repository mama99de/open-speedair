# Schleife 25: Randbogen
import freeze2; from freeze2 import *
from scipy.interpolate import PchipInterpolator as PI
def shape(kind,S=.16,h=800.):
    e=np.r_[0,.0375,np.linspace(.12,.80,9),.84,.88,.91,.94,.96,.972,.981,.988,.993,.9965,.9988,1.0]
    if kind=="gerade": r=np.interp(e,[0,.035,.55,.87,.97,1],[1,1,.84,.58,.476,.36]); off=0*e
    else:
        base=np.interp(e,[0,.035,1],[1,1,.66]) if kind!="ellipse" else np.interp(e,[0,.035,1],[1,1,.80])
        p,q={"bogen":(7,.60),"schwung":(5.5,.60),"ellipse":(2.6,.52)}[kind]; r=base*np.clip(1-np.clip((e-.035)/.965,0,1)**p,0,1)**q
        r=np.maximum(r,.045); off={"bogen":10,"schwung":20,"ellipse":8}[kind]*np.clip((e-.62)/.38,0,1)**2.4
    c=S*1e6/(2*np.trapezoid(r,e*h))*r; return e*h,c,-.35*c+off
def foilof(x): return "w" if x<=440 else "a"
if __name__=="__main__":
    F=[(a,b,c) for a,b,c,_ in Hh]; T0=dict(b=155,ci=69,ca=45)
    for k in ("gerade","bogen","schwung","ellipse"):
        x,c,yl=shape(k); p=Plane([(a,b,foilof(a)) for a,b in zip(x,c)],FO,T0,F,1.087)
        xs=[asb.WingXSec(xyz_le=[y/1e3,a/1e3,max(a-30,0)*np.tan(np.radians(2))/1e3],chord=b/1e3,airfoil=FO[foilof(a)].to_airfoil()) for a,b,y in zip(x,c,yl)]
        W=asb.Wing(symmetric=True,xsecs=xs); A=asb.Airplane(wings=[W],s_ref=p.S,c_ref=p.mac,b_ref=1.6); o=[]
        for a in (3.,7.): d=asb.VortexLatticeMethod(A,asb.OperatingPoint(velocity=40,alpha=a),spanwise_resolution=1,chordwise_resolution=5).run(); o.append((float(d["CL"]),float(d["CD"])))
        K=(o[1][1]-o[0][1])/(o[1][0]**2-o[0][0]**2); ee=1/(np.pi*p.AR*K)
        # ueberziehen: Prandtl
        n=60; th=np.arange(1,n+1)*np.pi/(2*n+1); y=np.cos(th)*.8; C=np.interp(y,x/1e3,c/1e3); N=2*np.arange(n)+1; mu=C*2*np.pi/(4*1.6); M=np.sin(np.outer(th,N))*(N*mu[:,None]+np.sin(th)[:,None]); An=np.linalg.solve(M,mu*.12*np.sin(th)); cl=4*1.6*(np.sin(np.outer(th,N))@An)/C
        lim=np.array([nf(FO[foilof(q*1e3)],12*cc/nu,.04)[0].max() for q,cc in zip(y,C)]); rel=cl/lim; j=rel.argmax(); eP=An[0]**2/np.sum(N*An**2)
        print(k,"Wurzel %.0f, bei 696: %.0f, bei 776: %.0f, Spitze %.0f"%(c[0],np.interp(696,x,c),np.interp(776,x,c),c[-1]),"e VLM %.3f Prandtl %.3f"%(ee,eP),"D90 %.3f N"%p.drag(90),"Abriss beginnt bei %.0f mm, Reserve bei 700 mm %.0f %%"%(y[j]*1e3,100*(1-np.interp(.7,y[::-1],rel[::-1])/rel[j])))
