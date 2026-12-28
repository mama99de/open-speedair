from s4 import *
import aerosandbox.numpy as anp
def hull(L1=-255,Lt=640,w=46,h=54,k=1.0):
    return [(L1,41,41,-2),(L1+40,w-1,w-1,-2),(-150,w,50,-1),(-60,w,h,0),(40,w,h,0),(100,w-3,h-6,2),(180,35,37,6),(300,24,25,11),(420,19,20,13),(560,15,16,15),(Lt,11,12,16)]
MASS=[("Motor+Spinner",.279,-200),("Akku 8S1P",.405,-57),("Regler",.095,150),("Flügel mit Servos",.36,22),("Rumpf+Deckel",.16,90),("V-Leitwerk",.042,600),("Leitwerksservos",.024,205),("Empfänger+Antenne",.012,-150),("Kabel, Kleinteile",.06,-20)]
def cg(M=MASS): m=sum(a[1] for a in M); return m,sum(a[1]*a[2] for a in M)/m
def ap(S,b,k1,k2,ci,ca,bt,G,yq,twist=(0,0,0,0,0,0),spar=.35,dih=2.,z=.02):
    sc=secs(b*1e3,S*1e6,k1,k2); xs=[]
    for (x,c,f),tw in zip(sc,twist):
        x/=1e3;c/=1e3; xs.append(asb.WingXSec(xyz_le=[-spar*c,x,z+x*np.tan(np.radians(dih))],chord=c,twist=tw,airfoil=FO[f].to_airfoil()))
    W=asb.Wing(name="W",symmetric=True,xsecs=xs); T=asb.Airfoil("naca0008"); g=np.radians(G)
    tl=asb.Wing(name="V",symmetric=True,xsecs=[asb.WingXSec(xyz_le=[(yq-.25*ci)/1e3,.008,0],chord=ci/1e3,airfoil=T),asb.WingXSec(xyz_le=[(yq-.25*ca)/1e3+0.0,.008+bt/1e3*np.cos(g),bt/1e3*np.sin(g)],chord=ca/1e3,airfoil=T)])
    H=hull(); F=asb.Fuselage(xsecs=[asb.FuselageXSec(xyz_c=[y/1e3,0,zz/1e3],width=w/1e3,height=h/1e3) for y,w,h,zz in H])
    return asb.Airplane(wings=[W,tl],fuselages=[F],s_ref=W.area(),c_ref=W.mean_aerodynamic_chord(),b_ref=b),sc
def stab(A,xcg,V=60,m=1.44):
    A.xyz_ref=[xcg/1e3,0,0]
    def r(a,b=0): return asb.AeroBuildup(A,asb.OperatingPoint(velocity=V,alpha=a,beta=b),xyz_ref=A.xyz_ref).run()
    q=[r(0),r(1.)]; dCL=float(np.ravel(q[1]["CL"]-q[0]["CL"])[0]); dCm=float(np.ravel(q[1]["Cm"]-q[0]["Cm"])[0]); s=r(0,2.); 
    return -dCm/dCL, float(np.ravel(s["Cn"])[0])/np.radians(2),float(np.ravel(s["Cl"])[0])/np.radians(2),dCL
def vlm_sm(A,xcg):
    A2=asb.Airplane(wings=A.wings,s_ref=A.s_ref,c_ref=A.c_ref,b_ref=A.b_ref,xyz_ref=[xcg/1e3,0,0]); o=[]
    for a in (0,2.): 
        v=asb.VortexLatticeMethod(A2,asb.OperatingPoint(velocity=60,alpha=a),spanwise_resolution=6,chordwise_resolution=5,xyz_ref=[xcg/1e3,0,0]); d=v.run(); o.append((float(d["CL"]),float(d["Cm"])))
    return -(o[1][1]-o[0][1])/(o[1][0]-o[0][0])
if __name__=="__main__":
    m,x=cg(); print("Masse %.3f kg, SP y=%.1f mm"%(m,x))
    print("Schleife 7 Rumpf: Widerstand 95 m/s")
    b0=dict(b=205,ci=95,ca=62)
    for nm,F in (("v1 47x52",FUS),("46x54, kurze Nase",[(a,b,c) for a,b,c,_ in hull()]),("44x52",[(a,b,c) for a,b,c,_ in hull(w=44,h=52)]),("46x54, Heck +60",[(a,b,c) for a,b,c,_ in hull(Lt=700)])):
        p=Plane(secs(1600,.17e6,.84,.58),FO,b0,F,m); D,d=p.drag(95,detail=True); print(nm,"D=%.2f"%D,"Rumpf %.2f"%d["Rumpf"],"benetzt %.4f"%p.Swf)
    print("Schleife 8 Leitwerk")
    for ci,ca,bt,G,yq in ((95,62,205,37,585),(85,55,205,37,585),(85,55,185,37,585),(78,50,205,37,585),(85,50,190,42,585),(80,50,190,42,585)):
        A,sc=ap(.17,1.6,.84,.58,ci,ca,bt,G,yq); s=stab(A,x); sv=vlm_sm(A,x); p=Plane(sc,FO,dict(b=bt,ci=ci,ca=ca),[(a,b,c) for a,b,c,_ in hull()],m); D,d=p.drag(95,detail=True)
        print(ci,ca,bt,G,"SM AeroBuildup %.1f %% VLM(ohne Rumpf) %.1f %% Cnb %.4f Clb %.4f D=%.2f LW %.2f"%(s[0]*100,sv*100,s[1],s[2],D,d["Leitwerk"]))
