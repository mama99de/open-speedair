import flat; from flat import *
H=[("*SHELL SECTION,ELSET=H,MATERIAL=PM45,ORIENTATION=OX\\n0.25","*SHELL SECTION,ELSET=H,MATERIAL=ASA\\n1.2")]
V=[("mix(26000,3000):.0f","mix(26000,3000)*.6:.0f"),("105000)","85000)")]
T='t=.095+(.22 if inn=="B" else .12)+(.22 if mi else 0)'
cases={"v1":H+V,"Biax bis zur Spitze":H+V+[('"B" if x<600 else "T"','"B"')],"Abschluss aus CFK":V,"Holm 20 % mehr":H+V+[("max(3.3,A0*(1-x/800)**1.35)","max(5.,1.2*A0*(1-x/800)**1.35)")]}
import inspect
srcf=inspect.getsource(flat.flutter)
light=srcf.replace("mr=1500*2*.32e-3*.23*ch*1.25","mr=1500*2*.18e-3*.23*ch*1.3").replace("def flutter","def fl_light")
ns=flat.__dict__; exec(light,ns)
bal=srcf.replace("mr=1500*2*.32e-3*.23*ch*1.25; xr=.42*.23*ch","mr=1500*2*.18e-3*.23*ch*1.3; xr=.30*.23*ch").replace("def flutter","def fl_vorn"); exec(bal,ns)
for n,c in cases.items():
    r=[(flutter(c,*K,verbose=False) or (260,0))[0] for K in ((1,2),(1.5,3),(2,3.5),(2,4),(2.5,5))]; print(n,[f"{v*3.6:.0f}" for v in r],flush=True)
for nm,fu in (("leichte Ruder (Schale 0,18 mm)",ns["fl_light"]),("leichte Ruder, Schwerpunkt 30 % der Rudertiefe",ns["fl_vorn"])):
    for lab,c in (("",H+V),):
        r=[(fu(c,*K,verbose=False) or (260,0))[0] for K in ((.75,1.5),(1,2),(1.5,3),(2,3.5),(2,4),(2.5,5),(3,6))]; print(nm,[f"{v*3.6:.0f}" for v in r],flush=True)
