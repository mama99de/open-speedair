from system import *
G=json.load(open("geometrie.json")); s=.29; cx=275; y0=62+330*s
X=[q["x"] for q in G["sections"]];C=[q["chord"] for q in G["sections"]]
R=[(cx+x*s,y0-.35*c*s) for x,c in zip(X,C)];T=[(cx+x*s,y0+.65*c*s) for x,c in zip(X,C)]
L=lambda P:"M"+"L".join(f"{a:.0f} {b:.0f}" for a,b in P)+"Z"
P=R+T[::-1]+[(2*cx-a,b) for a,b in T]+[(2*cx-a,b) for a,b in R[::-1]]
print("FL",L(P)); f=G["rumpf"]; print("RU",L([(cx+r["breite"]/2*s,y0+r["y"]*s) for r in f]+[(cx-r["breite"]/2*s,y0+r["y"]*s) for r in f[::-1]]),"y0",y0)
import math; b=205*math.cos(math.radians(37))
for sg in(1,-1): print("LW",L([(cx+sg*8*s,y0+(600-24)*s),(cx+sg*(8+b)*s,y0+(600-15)*s),(cx+sg*(8+b)*s,y0+(600+46)*s),(cx+sg*8*s,y0+(600+71)*s)]))
d=json.load(open("erg/profil_wurzel.json"));v=np.array(d["v"]);k=asb.KulfanAirfoil(name="w",upper_weights=v[:8],lower_weights=v[8:16],leading_edge_weight=v[16],TE_thickness=d["TE"])
for n,q in(("NEU",k),("MH54",kul("mh54",.0035,float(k.max_thickness())))):
    c=q.to_airfoil(n_coordinates_per_side=16).coordinates; print(n,L([(45+460*a,480-460*b) for a,b in c]))
print(k.max_thickness(),k.max_camber(),k.local_thickness(np.array([.25,.35,.45])))
