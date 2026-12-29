import json,numpy as np
from scipy.interpolate import PchipInterpolator as P
nf=lambda y,Y1=-98.:2.5-.5*min((Y1-y)/(Y1+184),1)**2 if y<Y1 else np.interp(y,[-120,100,190,640],[2.5,2.5,2.1,2])
for v,Z,d,front in(("",[(9.5,-16.3),(-9.5,-16.3),(0,.2)],18.5,-102.1),("_21700",[(11,-18.65),(-11,-18.65),(0,.4)],21.4,-103.3)):
    R=json.load(open("/home/claude/aero-a68b/geometrie%s.json"%v))["rumpf"]; o=[P([r["y"] for r in R],[r[k] for r in R]) for k in("breite","hoehe","z")]
    for D in range(0,17,2):
        y=front-D; w,h,z=[float(a(y)) for a in o]; n=float(nf(y,-94. if v else -98.)); q=np.linspace(0,2*np.pi,1441); t=.5
        K=np.c_[(w/2-t)*np.sign(np.cos(q))*abs(np.cos(q))**(2/n),z+(h/2-t)*np.sign(np.sin(q))*abs(np.sin(q))**(2/n)]
        print(v or "18650",D,"y=%.1f Luft %.2f"%(y,min(np.hypot(*(K-np.array(c)).T).min()-d/2 for c in Z)))
