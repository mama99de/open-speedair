# Fluegelwiderstand aus XFOIL-Streifen: voll turbulent (Umschlag bei 1 %) und mit natuerlichem Umschlag, 89 m/s
import sys; sys.path[:0]=["/home/claude/aero-a68b","/home/claude/formen-a68b"]; import os; os.chdir("/home/claude/aero-a68b")
import xf,numpy as np; import flaeche as f
src=open("xf.py").read().replace('N {ncrit}\\n\\nPACC','N {ncrit}\\nXTR {tr} {tr}\\n\\nPACC').replace("cm=False)","cm=False,tr=1.0)"); ns={}; exec(src,ns); pol=ns["polar"]
r=(1-np.cos(np.linspace(0,np.pi,81)))/2; xs=np.r_[30,150,300,450,600,700,760,790]
for cl in(.015,.105):
    for tr in(.01,1.):
        o=[]
        for x in xs:
            zu,zl=f.wing(x,r); c=f.chord(x); m=(zu[0]+zl[0])/2; D=np.r_[np.c_[r,(zu-m)/c][::-1],np.c_[r,(zl-m)/c][1:]]; p=pol(D,89*c/1.5e-5*1e-3,cls=(cl-.02,cl+.02,.01),tr=tr); o.append(np.interp(cl,p[:,1],p[:,2]) if len(p) else np.nan)
        o=np.array(o); k=~np.isnan(o); X=np.linspace(24,800,500); cd=np.interp(X,xs[k],o[k]); print("ca",cl,"turbulent" if tr<1 else "natuerlich",np.round(o,5),"Fluegel W %.2f N"%(2*.5*1.2*89**2*np.trapezoid(cd*f.chord(X),X)/1e6))
