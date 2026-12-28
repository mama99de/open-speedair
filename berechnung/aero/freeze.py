from final import *; import geo as G
X=[0,28,440,696,776,800]; fn=["wurzel","wurzel","wurzel","aussen","aussen","aussen"]
SEC=secs2(1600,.175e6)
foils={"wurzel":FO["w"].to_airfoil(n_coordinates_per_side=81).coordinates,"aussen":FO["a"].to_airfoil(n_coordinates_per_side=81).coordinates,"leitwerk":G.foilpts(asb.Airfoil("naca0008"),.006)}
P=dict(b=1600,x_flat=30,dih=2.0,spar=.35,hinge=.77,inc=0,cg=-5,secs=[(x,c,0,f) for (x,c,_),f in zip(SEC,fn)],
 rumpf=[dict(y=y,breite=w,hoehe=h,z=z) for y,w,h,z in hull2()],
 tail=dict(typ="V",halbspannweite=170,winkel=42,tiefe_innen=74,tiefe_aussen=48,y_viertel=605,scharnier=.70,foil="leitwerk",ansatz_x=6,z=15,einstellwinkel=0),
 motor=dict(typ="Scorpion HK-3226-900KV",d=40.9,l=50.5,welle=4.98,m=239,y=-192),prop="8x10 Klapp, 42-mm-Spinner",zellen="8S1P EVE INR18650-30PL, Dreierbuendel, Mitte y=-30",massen=1449,ruder=dict(flap="x 32..400",quer="x 403..760"),laminat="siehe Belegungsplan")
G.write(P,foils,"eingefroren Schleife 14","geometrie.json")
for k,v in foils.items():
    if k!="leitwerk": open(f"erg/OV-1600_{k}.dat","w").write(f"OV-1600 {k}\n"+"".join(f" {a:.6f} {b:.6f}\n" for a,b in v))
print([(x,round(c,1)) for x,c,_ in SEC])
