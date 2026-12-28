from system import *; import xf
for K,Re in (("wurzel",9e5),("aussen",5e5)):
    d=json.load(open(f"erg/profil_{K}.json")); v=np.array(d["v"]); k=asb.KulfanAirfoil(name=K,upper_weights=v[:8],lower_weights=v[8:16],leading_edge_weight=v[16],TE_thickness=d["TE"])
    for nm,q in ((K,k),("mh54",kul("mh54",d["TE"],float(k.max_thickness())))):
        P=q.to_airfoil(n_coordinates_per_side=100).coordinates
        for cl in (.02,.35):
            r=xf.polar(P,Re if cl<.1 else Re*.66,alphas=(-2,5,.25),M=.26 if cl<.1 else .18)
            m=len(r)>4; x=np.interp(cl,r[:,1],r[:,2]) if m else np.nan
            print(K,nm,"cl",cl,"XFOIL cd %.5f"%x,"NeuralFoil %.5f"%cdat(q,cl,Re if cl<.1 else Re*.66,.26 if cl<.1 else .18,rough=0),"Dicke %.4f Woelbung %.4f"%(q.max_thickness(),q.max_camber()))
