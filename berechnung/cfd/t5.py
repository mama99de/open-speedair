import aerosandbox as asb,time,sys
import foil2d; from foil2d import *; from ogrid import omesh
foil2d.BASE=foil2d.BASE.replace("SLOPE_LIMITER_FLOW= VENKATAKRISHNAN\nVENKAT_LIMITER_COEFF= 0.05","SLOPE_LIMITER_FLOW= NONE").replace("CFL_ADAPT_PARAM= ( 0.3, 1.03, 0.5,","CFL_ADAPT_PARAM= ( 0.5, 1.02, 2.0,")
xy=asb.Airfoil("e387").coordinates
n,b,L=omesh(xy,"e387_o.su2",n=110); print("Zellen",n,"schlecht",b); t=time.time()
for tr in (False,True):
    r=run("o_%d"%tr,"e387_o.su2",4,3e5,0,trans=tr,iters=6000 if tr else 3000,cfl=5,cflmax=60,to=250); print("Transition" if tr else "turbulent",r,"%.0f s"%(time.time()-t),flush=True)
