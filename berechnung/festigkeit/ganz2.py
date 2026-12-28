import ganz as G_; from ganz import *; import sys
V_=[("mix(26000,3000):.0f","mix(26000,3000)*.6:.0f"),("105000)","85000)")]
C_=[("*SHELL SECTION,ELSET=H,MATERIAL=PM45,ORIENTATION=OX\\n0.25","*SHELL SECTION,ELSET=H,MATERIAL=PM45,ORIENTATION=OX\\n0.19")]
T='t=.095+(.22 if inn=="B" else .12)+(.22 if mi else 0)'
import inspect
s=inspect.getsource(G_.ganz); ns=G_.__dict__
def ruder(t): # Ruderschale t mm
    q=s.replace("1500*2*.32e-3*.23*ch*1.25",f"1500*2*{t}e-3*.23*ch*1.25"); d=dict(ns); exec(q,d); return d["ganz"]
O={"A Abschluss CFK 0,19":(C_+V_,.32),
"B A + Biax bis Spitze":(C_+V_+[('"B" if x<600 else "T"','"B"')],.32),
"C A + 2. Biax auf ganzer Laenge":(C_+V_+[(T,"t=.095+.44"+"+(.22 if mi else 0)")],.32),
"D C, aber Ruder nur 0,32":(C_+V_+[('"B" if x<600 else "T"','"B"'),(T,"t=.095+(.44 if xm<500 else .22)+(.22 if mi else 0)")],.32),
"E B mit Rudern 0,215":(C_+V_+[('"B" if x<600 else "T"','"B"')],.215)}
for n,(rp,tr) in O.items():
    g=ruder(tr); out=[]
    for K_ in ((1,2,1),(1.5,3,2),(2,4,2),(3,6,2)): v=g(rp,*K_,anti=True,E=36e9,Vmax=170,verbose=False); out.append("%.0f"%(v[0]*3.6) if v else ">612")
    print(n,"anti",out,flush=True)
