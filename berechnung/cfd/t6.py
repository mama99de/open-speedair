import json,time,sys,numpy as np
import foil2d; from foil2d import *; from ogrid import omesh
sys.path.insert(0,"/home/claude/aero-a68b"); import aerosandbox as asb, xf
foil2d.BASE=foil2d.BASE.replace("SLOPE_LIMITER_FLOW= VENKATAKRISHNAN\nVENKAT_LIMITER_COEFF= 0.05","SLOPE_LIMITER_FLOW= NONE").replace("CFL_ADAPT_PARAM= ( 0.3, 1.03, 0.5,","CFL_ADAPT_PARAM= ( 0.5, 1.02, 2.0,")
G=json.load(open("/home/claude/aero-a68b/geometrie.json")); A=np.array(G["foils"]["wurzel"])
k=asb.Airfoil("mh54").to_kulfan_airfoil().set_TE_thickness(.0035); t=float(asb.Airfoil(coordinates=A).max_thickness()); m=(k.upper_weights+k.lower_weights)/2;h=(k.upper_weights-k.lower_weights)/2*t/float(k.max_thickness())
B=asb.KulfanAirfoil(name="b",upper_weights=m+h,lower_weights=m-h,leading_edge_weight=k.leading_edge_weight,TE_thickness=.0035).to_airfoil(n_coordinates_per_side=81).coordinates
N,C=(sys.argv[1],A if sys.argv[1]=="eigen" else B)
r=xf.polar(C,8e5,alphas=(-3,3,.25)); al=float(np.interp(.03,r[:,1],r[:,0])); print(N,"alpha",al,"XFOIL cd %.5f"%np.interp(.03,r[:,1],r[:,2]),flush=True)
print(omesh(C,f"{N}.su2",n=120,h0=4e-6)[:2]); t0=time.time()
for tr in (False,True):
    r=run(f"{N}_{int(tr)}",f"{N}.su2",al,8e5,0,trans=tr,iters=5000,cfl=5,cflmax=60,to=700); print(N,"Umschlag" if tr else "turbulent",{k:round(float(v),5) for k,v in r.items()},"%.0f s"%(time.time()-t0),flush=True)
