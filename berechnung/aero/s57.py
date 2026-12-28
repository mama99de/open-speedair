from stroeme import *
x,c,yl=shape("schwung"); F=[(a,b,k) for a,b,k,_ in Hh]; p=Plane([(a,b,foilof(a)) for a,b in zip(x,c)],FO,dict(b=165,ci=69,ca=45),F,1.17)
Vg=np.linspace(30,120,10); dr={n:np.array([p.drag(v,rough=ro)*k+140e-6*.6*v*v for v in Vg]) for n,ro,k in (("glatt",.2,1),("mittel",.5,1),("wellig",.8,1.25))}
def vmax(n,lim,ocv=3.7):
    lo,hi=40,115
    for _ in range(12):
        V=(lo+hi)/2; d,z=begrenzt(V,lim,ocv=ocv); lo,hi=(V,hi) if z["T"]>np.interp(V,Vg,dr[n]) else (lo,V)
    return V*3.6,z
for n in dr:
    for lim in (55,45): v,z=vmax(n,lim); print(n,lim,"%.0f km/h Ib %.0f Im %.0f"%(v,z["Ib"],z["Im"]))
v,z=vmax("mittel",55,4.0); print("frisch geladen %.0f km/h Ib %.0f Im %.0f Pel %.0f"%(v,z["Ib"],z["Im"],z["Pel"]))
K=np.arange(0,341,20); R=dict(kmh=K.tolist(),frei=[],voll=[],ib=[],im=[],ibv=[],imv=[],level=[],levelm=[],T=[],D=[],Pm=[],Pe=[],Pz=[])
for k in K:
    V=max(k/3.6,.5); a=zustand(V,1.); av=zustand(V,1.,ocv=4.1); d,b=begrenzt(V,55); dv,bv=begrenzt(V,55,ocv=4.1)
    R["frei"].append(a["Ib"]);R["voll"].append(av["Ib"]);R["ib"].append(b["Ib"]);R["im"].append(b["Im"]);R["ibv"].append(bv["Ib"]);R["imv"].append(bv["Im"]);R["T"].append(b["T"]);R["Pm"].append(b["Pcu"]+b["Pfe"]);R["Pe"].append(b["Pesc"]);R["Pz"].append(b["Pz"])
    if 120<=k<=320:
        D=float(np.interp(V,Vg,dr["mittel"])) if V>30 else p.drag(V)
        try: dd=brentq(lambda d:zustand(V,d)["T"]-D,.15,1.); z=zustand(V,dd); R["level"].append(z["Ib"]);R["levelm"].append(z["Im"])
        except Exception: R["level"].append(None);R["levelm"].append(None)
    else: R["level"].append(None);R["levelm"].append(None)
json.dump({k:[None if v is None else float(v) for v in w] for k,w in R.items()},open("erg/stroeme.json","w"))
for i,k in enumerate(K): print(k,*["%s"%(None if R[q][i] is None else round(float(R[q][i]),1)) for q in ("frei","voll","ib","im","ibv","imv","level","levelm","T","Pm","Pe","Pz")])
