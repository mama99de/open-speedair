import json,numpy as np
from n4 import *
T8=asb.Airfoil("naca0008"); K8=T8.to_kulfan_airfoil().set_TE_thickness(.006)
def lw(bt,rl,m,k,v,sw=.68):
    ts=np.r_[np.linspace(0,bt-rl,6),bt-rl*(1-np.array([.2,.4,.55,.68,.78,.86,.92,.96,.985,1.]))]; cb=69-24*ts/bt; u=np.clip((ts-(bt-rl))/rl,0,1); c=cb*np.maximum((1-u**m)**k,.08) if rl else cb; le=-.25*cb+sw*(cb-c)
    A=2*np.trapezoid(c,ts)/1e6; g=np.radians(42)
    xs=[asb.WingXSec(xyz_le=[y/1e3,s*np.cos(g)/1e3+.008,s*np.sin(g)/1e3],chord=cc/1e3,airfoil=T8) for s,cc,y in zip(ts,c,le)]; W=asb.Airplane(wings=[asb.Wing(symmetric=True,xsecs=xs)],s_ref=A,c_ref=.057,b_ref=.3)
    d=asb.VortexLatticeMethod(W,asb.OperatingPoint(velocity=60,alpha=4),spanwise_resolution=2,chordwise_resolution=5).run(); L=float(d["CL"])*A*1e4
    cds=np.array([float(cdat(K8,0.0,95*q/1e3/nu,95/a0,hinge=.7)) for q in np.maximum(c,8)]); D=2*np.trapezoid(cds*c,ts)/1e6*.5*1.2*95**2
    # stumpfe Kante: Randwiderstand Hoerner ~ .1*t^2 (gerade) bzw ~0 gerundet
    D+=2*.5*1.2*95**2*(.12*(.08*c[-1]/1e3)**2*10 if rl==0 else 0); return L,D,A*1e4
r0=lw(155,0,2,1,0); print("gerade 155: Wirkung %.2f Widerstand %.3f N Flaeche %.0f"%r0)
for bt,rl,m,k,sw in ((162,50,2.6,.55,.68),(162,50,2.0,.5,.68),(160,30,2.2,.5,.68),(165,75,2.6,.55,.68),(170,100,2.6,.55,.68),(162,50,2.6,.55,.4),(162,50,2.6,.55,.95),(166,75,2.6,.55,.95)):
    L,D,A=lw(bt,rl,m,k,0,sw); print(bt,rl,m,k,sw,"Wirkung %.1f %%, Widerstand bei gleicher Wirkung %.3f N, Flaeche %.0f"%(100*L/r0[0],D*r0[0]/L,A),flush=True)
