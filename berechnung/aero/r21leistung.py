# Vergleich der zwei Ruempfe: Tempo, Flugzeit, Landung, Schwerpunkt, Last
from stroeme import *
x,c,yl=shape("schwung"); T_=dict(b=165,ci=69,ca=45); FR={}
for n,fn_ in(("18650","geometrie.json"),("21700","geometrie_21700.json")): FR[n]=[(q["y"],q["breite"],q["hoehe"]) for q in json.load(open(fn_))["rumpf"]]
M=json.load(open("erg/massen_v2.json")); M=[[n,m,{"Kon":-74}.get(n[:3],y)] for n,m,y in M if not n.startswith("Akku")]+[["Verbinder, Mumpe, Kerne, Horn, Gabelkopf",12,592]]
cg=lambda L:(sum(m for _,m,_ in L),sum(m*y for _,m,y in L)/sum(m for _,m,_ in L))
FA={"18650":dict(m=305,y=-36.2,Rc=.0065,Ah=3.0,extra=0),"21700":dict(m=443,y=-32.,Rc=.0051,Ah=4.0,extra=4)}
for n,q in FA.items():
    L=M+[["Akku",q["m"],q["y"]],["Rumpf mehr",q["extra"],-20]]; mt,yc=cg(L); need=(-8.4*mt-sum(m*y for a,m,y in L if a!="Akku"))/q["m"]; print(n,"Masse %.0f g, Schwerpunkt y=%.1f, noetige Akkumitte %.1f"%(mt,yc,need))
    p=Plane([(a,b,foilof(a)) for a,b in zip(x,c)],FO,T_,FR[n],mt/1e3); Vg=np.linspace(28,120,10)
    for nm,ro,k in(("glatt",.2,1),("mittel",.5,1),("wellig",.8,1.25)):
        dr=np.array([p.drag(v,rough=ro)*k+140e-6*.6*v*v for v in Vg]); r=[]
        for lim in(55,45):
            lo,hi=40,115
            for _ in range(13): V=(lo+hi)/2; d,z=begrenzt(V,lim,Rc=q["Rc"]); lo,hi=(V,hi) if z["T"]>np.interp(V,Vg,dr) else (lo,V)
            r.append("%d A: %.0f km/h, Motor %.0f A"%(lim,V*3.6,z["Im"]))
        print("  ",nm,"; ".join(r))
        if nm=="mittel":
            for k_ in(150,200,250):
                D=np.interp(k_/3.6,Vg,dr); dd=brentq(lambda d:zustand(k_/3.6,d,Rc=q["Rc"])["T"]-D,.15,1.); z=zustand(k_/3.6,dd,Rc=q["Rc"]); print("   %d km/h: %.1f A, Flugzeit %.1f min (80 %%)"%(k_,z["Ib"],q["Ah"]*.8/z["Ib"]*60))
            z=begrenzt(55.6,55,ocv=4.1,Rc=q["Rc"])[1]; print("   200 km/h voll, Grenze 55: Motor %.0f A; Zellverlust bei 55 A %.0f W je Zelle, Erwaermung 30 s %.0f K"%(z["Im"],55**2*q["Rc"],55**2*q["Rc"]*30/((47 if n=="18650" else 70)*1.0)))
    print("   Rumpfwiderstand 320 km/h %.2f N, Landung %.1f m/s (Verhaeltnis), Flaechenbelastung %.0f g/dm2"%(p.drag(88.9,detail=True)[1]["Rumpf"],11.1*np.sqrt(mt/1178),mt/16))
