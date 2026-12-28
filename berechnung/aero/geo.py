import json,numpy as np,aerosandbox as asb,warnings; warnings.filterwarnings("ignore")
def foilpts(a,te=.0,n=81):
    k=a.to_kulfan_airfoil() if not isinstance(a,asb.KulfanAirfoil) else a
    if te: k=k.set_TE_thickness(te)
    return k.to_airfoil(n_coordinates_per_side=n).coordinates
def write(P,foils,status,fn="geometrie.json"):
    b=P["b"]; secs=[]
    for x,c,tw,f in P["secs"]:
        x0=P["x_flat"]; z=0 if x<=x0 else (x-x0)*np.tan(np.radians(P["dih"]))
        secs.append(dict(x=round(x,1),chord=round(c,1),y_le=round(-P["spar"]*c,2),z=round(z,2),twist=tw,foil=f))
    G=dict(status=status,einheiten="mm, Grad; Nase -Y, Holmachse y=0, Z oben; Verwindung um Holmachse, + = Nase hoch",spannweite=b,sections=secs,scharnier=P["hinge"],
      foils={k:np.round(v,6).tolist() for k,v in foils.items()},rumpf=P["rumpf"],leitwerk=P["tail"],einstellwinkel=P["inc"],schwerpunkt_y=P["cg"],motor=P["motor"],prop=P["prop"],zellen=P["zellen"],massen=P["massen"],ruder=P["ruder"],laminat=P["laminat"])
    json.dump(G,open(fn,"w"),indent=1,ensure_ascii=False)
