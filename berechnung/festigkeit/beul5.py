exec(open('beul.py').read().split('T="t=.095')[0])
import sys; sys.path.insert(0,"/home/claude/formen-a68b"); import numpy as np
from flaeche import *
SLN=G["scharnierlinie"]; hinge=lambda x:np.interp(x,[32,735],[SLN["klappe"][0][1],SLN["quer"][1][1]])
def ys(x):
    w=np.interp(x,[0,800],[20,6])/2;L=le(x);H=hinge(max(x,32)); return np.r_[L+(-w-L)*np.linspace(0,1,8)**1.7,0,w,w+(H-w)*np.linspace(0,1,7)[1:]]
W='for j,k in ((jc,"W"),(m-1,"H")): add('
B='"*STEP\\n*BUCKLE\\n4\\n"+loads()'
for js in ("(jc+4,jc-4)","(jc+4,jc-3)","(jc+3,jc-3)"):
  jj=[int(v[2:]) for v in js[1:-1].split(",")]; m=0
  for x in (30,232,385,620):
    y=ys(x); print(js,"x",x,"y",[round(float(y[8+j]),1) for j in jj],"Hoehe",[round(float(np.subtract(*wing(x,np.array([(y[8+j]-le(x))/chord(x)])))[0]-.7),1) for j in jj],end="; ")
  print()
  for th in (1.2,):
   for sc in (1.,.25):
    var(f"{js} {th} mm Lastanteil {sc}",[("nx=48","nx=130"),(W,'for j,k in ((jc,"W"),(m-1,"H"))+(tuple((q,"A") for q in %s) if xm<620 else ()): add('%js),("w(f\"*SHELL SECTION,ELSET=W,",f"w('*SHELL SECTION,ELSET=A,MATERIAL=ASA\\n{th}\\n'); w(f\"*SHELL SECTION,ELSET=W,"),(B,f'"*STEP\\n*BUCKLE\\n4\\n"+loads({sc})')])
