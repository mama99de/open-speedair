import aerosandbox as asb,numpy as np,time,sys
from foil2d import *
xy=asb.Airfoil("e387").coordinates
t=time.time(); print(mesh(xy,"e387_m.su2"),time.time()-t)
t=time.time(); print(run("v_e387_a2_300k","e387_m.su2",4,3e5,.1,iters=4000)); print(time.time()-t)
