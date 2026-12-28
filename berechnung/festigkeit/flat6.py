import flat,inspect,sys; from flat import *
H=[("*SHELL SECTION,ELSET=H,MATERIAL=PM45,ORIENTATION=OX\\n0.25","*SHELL SECTION,ELSET=H,MATERIAL=ASA\\n1.2")]
V=[("mix(26000,3000):.0f","mix(26000,3000)*.6:.0f"),("105000)","85000)")]
src_=inspect.getsource(flat.flutter); ns=flat.__dict__
KK=((.5,1),(.75,1.5),(1,2),(1.5,3),(2,4),(2.5,5),(3,6),(4,8))
# modes() zwischenspeichern
cache={}; _m=flat.modes
def mm(r,nm="fr"):
    k=str(r)
    if k not in cache: cache[k]=_m(r,nm)
    return cache[k]
ns["modes"]=mm
for t,lab in ((.32,"volle Schale 0,32"),(.215,"Ruder 0,215 (Biax endet an der Ruderlinie)")):
  for d in (0,1.0,1.2,1.5,2.0):
    mw=7850*np.pi/4*(d*1e-3)**2
    s=src_.replace("mr=1500*2*.32e-3*.23*ch*1.25; xr=.42*.23*ch; Sb=mr*xr;Ib=mr*(1.25*xr)**2",f"m0=1500*2*{t}e-3*.23*ch*1.25; x0_=.42*.23*ch; mr=m0+{mw}; Sb=m0*x0_+{mw}*.002; Ib=m0*(1.25*x0_)**2+{mw}*4e-6").replace("def flutter","def fw"); assert "m0" in s; exec(s,ns)
    out=[]
    for anti in (False,True): out.append([(ns["fw"](H+V,*K,anti=anti,verbose=False) or (260,0))[0]*3.6 for K in KK])
    print(lab,"Draht",d,"mm (%.0f g fuer alle Ruder)"%(mw*1.4e3),"| symm",[round(v) for v in out[0]],"| anti",[round(v) for v in out[1]],flush=True)
