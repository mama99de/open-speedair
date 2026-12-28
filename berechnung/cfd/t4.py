import aerosandbox as asb,time,sys
from foil2d import *
import foil2d
foil2d.BASE=foil2d.BASE.replace("SLOPE_LIMITER_FLOW= VENKATAKRISHNAN\nVENKAT_LIMITER_COEFF= 0.05","SLOPE_LIMITER_FLOW= NONE")
xy=asb.Airfoil("e387").coordinates; print(len(xy),xy[0],xy[-1])
t=time.time(); n=mesh(xy,"e387_i.su2",n=200,h0=1e-5,ratio=1.15,thick=.03,R=40,wake=.012); print("Zellen",n)
for tr in (False,True):
    r=run("i_%d"%tr,"e387_i.su2",4,3e5,0,trans=tr,iters=5000,cfl=10,cflmax=100,to=230,restart=None); print("Transition" if tr else "turbulent",r,time.time()-t,flush=True)
