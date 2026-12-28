import n3; from n3 import *; import geo as G
def load(f):
    d=json.load(open(f"erg/{f}.json")); v=np.array(d["v"]); return asb.KulfanAirfoil(name="w",upper_weights=v[:8],lower_weights=v[8:16],leading_edge_weight=v[16],TE_thickness=d["TE"])
FO["w"]=load("profil_w_.084")
X=[0,28,440,696,776,800]; fn=["wurzel"]*3+["aussen"]*3; SEC=secs2(1600,.16e6)
foils={"wurzel":FO["w"].to_airfoil(n_coordinates_per_side=81).coordinates,"aussen":FO["a"].to_airfoil(n_coordinates_per_side=81).coordinates,"leitwerk":np.array(json.load(open("erg/profil_leitwerk.json")))}
Hh=hull3(L1=-182)
P=dict(b=1600,x_flat=30,dih=2.0,spar=.35,hinge=.77,inc=0,cg=-8,secs=[(x,c,0,f) for (x,c,_),f in zip(SEC,fn)],rumpf=[dict(y=y,breite=w,hoehe=h,z=z) for y,w,h,z in Hh],
 tail=dict(typ="V",halbspannweite=155,winkel=42,tiefe_innen=69,tiefe_aussen=45,y_viertel=580,scharnier=.70,foil="leitwerk",ansatz_x=4.905,z=16.053,einstellwinkel=0),
 motor=dict(typ="Hobbywing XRotor 3115 1050KV",d=37.2,l=32,welle="5 mm / M5",m=126,y=-204),prop="LP2 7x12,5 Klapp, 38-mm-Spinner",zellen="6S1P EVE INR18650-30PL, Dreierbuendel 2 lang, Mitte y=-31",massen=1090,ruder=dict(flap="x 32..337",quer="x 340..728"),laminat="siehe Belegungsplan")
import os
if __name__=="__main__":
    G.write(P,foils,"Stand Schleife 24","geometrie.json")
    p=Plane(SEC,FO,dict(b=155,ci=69,ca=45),[(a,b,c) for a,b,c,_ in Hh],1.09)
    for nm,k,ro in (("glatt",1,.2),("mittel",1,.5),("vorsichtig",1.25,.8)):
        Vg=np.linspace(60,120,7);D=[p.drag(v,rough=ro)*k for v in Vg]; d=dict(DRB,Dp=7,Pp=12.5,cmax=.021); lo,hi=40,120
        for _ in range(12):
            V=(lo+hi)/2;r=drive(V,**d); lo,hi=(V,hi) if r["T"]>np.interp(V,Vg,D) else (lo,V)
        print(nm,"%.0f km/h %.0f A"%(V*3.6,r["I"]))
    print("VL",p.vlande(),"S",p.S,"AR",p.AR); s=.29; cx=275; y0=50+297*s
    L=lambda P:"M"+"L".join(f"{a:.0f} {b:.0f}" for a,b in P)+"Z"
    XX=[q[0] for q in SEC];C=[q[1] for q in SEC]; R=[(cx+x*s,y0-.35*c*s) for x,c in zip(XX,C)];T=[(cx+x*s,y0+.65*c*s) for x,c in zip(XX,C)]
    print("FL",L(R+T[::-1]+[(2*cx-a,b) for a,b in T]+[(2*cx-a,b) for a,b in R[::-1]])); print("RU",L([(cx+w/2*s,y0+y*s) for y,w,h,z in Hh]+[(cx-w/2*s,y0+y*s) for y,w,h,z in Hh[::-1]]),"y0",y0)
    b=155*np.cos(np.radians(42))
    for g in(1,-1): print("LW",L([(cx+g*6*s,y0+(580-17)*s),(cx+g*(6+b)*s,y0+(580-11)*s),(cx+g*(6+b)*s,y0+(580+34)*s),(cx+g*6*s,y0+(580+52)*s)]))
    k=.47; x0=40+295*k; yc=440; print("SEITE",L([(x0+y*k,yc-(z+h/2)*k) for y,w,h,z in Hh]+[(x0+y*k,yc-(z-h/2)*k) for y,w,h,z in Hh[::-1]]),"x0",x0); print([ (n,round(x0+v*k)) for n,v in (("spinner",-295),("nase",-250),("motor",-238),("motorend",-206),("akku0",-117),("akku1",17),("LE",-44),("TE",81),("esc0",95),("esc1",145),("lw0",563),("lw1",632))])
