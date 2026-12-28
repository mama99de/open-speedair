# Schleife 56: Widerstand der offenen Nase, Tempo mit richtiger Strombegrenzung, Schwerpunkt
from stroeme import *
x,c,yl=shape("schwung"); F=[(a,b,k) for a,b,k,_ in Hh]; p=Plane([(a,b,foilof(a)) for a,b in zip(x,c)],FO,dict(b=165,ci=69,ca=45),F,1.16)
Vg=np.linspace(30,120,10)
# Zusatz (mm2 Widerstandsflaeche): rauhe drehende Glocke, Spalt/Kante hinter Motor, Durchstroemung mit Auslass 190 mm2, entfallende Schlitze -60..-110
for nm,A in (("v1 eng",0),("offen guenstig",60),("offen mittel",140),("offen unguenstig",260)):
    for ro,k,n2 in ((.2,1,"glatt"),(.5,1,"mittel"),(.8,1.25,"wellig")):
        if nm!="offen mittel" and n2!="mittel": continue
        D=[p.drag(v,rough=ro)*k+A*1e-6*.5*1.2*v*v for v in Vg]
        for lim in ((60,45) if n2=="mittel" else (60,)):
            lo,hi=40,115
            for _ in range(12):
                V=(lo+hi)/2; d,z=begrenzt(V,lim); lo,hi=(V,hi) if z["T"]>np.interp(V,Vg,D) else (lo,V)
            print(nm,n2,lim,"A: %.0f km/h, Akku %.0f A, Motor %.0f A, Tastgrad %.0f %%"%(V*3.6,z["Ib"],z["Im"],d*100),flush=True)
D=[p.drag(v,rough=.5)+140e-6*.6*v*v for v in Vg]
print("Waagerechtflug, noetiger Strom:")
for kmh in (60,80,100,150,200,250,290):
    V=kmh/3.6; f=lambda d:zustand(V,d)["T"]-(np.interp(V,Vg,D) if V>30 else p.drag(V)); d=brentq(f,.12,1.); z=zustand(V,d); print(kmh,"km/h Tastgrad %.0f %% Akku %.0f A Motor %.0f A %.0f W Drehzahl %.0f, Reichweite 2,4 Ah: %.0f min"%(d*100,z["Ib"],z["Im"],z["Pel"],z["n"],2.4/z["Ib"]*60),flush=True)
for kmh in (200,250,335): d,z=begrenzt(kmh/3.6,60,ocv=4.1); print("voll geladen",kmh,"Tastgrad %.2f Ib %.0f Im %.0f Pel %.0f"%(d,z["Ib"],z["Im"],z["Pel"]))
M=json.load(open("erg/massen_v1.json")); M=[[n,m+(-2 if n[:3]=="Spi" else 0),{"Mot":-204,"Spi":-241,"Reg":-141}.get(n[:3],y)] for n,m,y in M]+[["Motorträger",15,-178]]
for yb in (-20,-24,-28): N=[(m,yb if "Akku" in n else y) for n,m,y in M]; g=sum(a for a,_ in N); print("Akku",yb,g,"SP %.1f"%(sum(a*b for a,b in N)/g))
json.dump(M,open("erg/massen_v2.json","w"),ensure_ascii=False)
