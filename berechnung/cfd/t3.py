import aerosandbox as asb,time,sys
from foil2d import *
xy=asb.Airfoil("e387").coordinates
t=time.time(); n=mesh(xy,"e387_c.su2",n=130,h0=3e-5,ratio=1.18,thick=.03,R=30,wake=.02); print("Zellen",n)
r=run("v1","e387_c.su2",4,3e5,.15,trans=False,iters=1500,to=200); print("SST voll turbulent",r,time.time()-t,flush=True)
