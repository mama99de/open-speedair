src=open("b9.py").read(); import sys; A=list(sys.argv); sys.argv=["x","","0"]+A[1:]; exec(src.split("for n in q[2].split")[0])
import re as _r
def L5(n): t=trimesh.load(f"/tmp/c5/{n}.stl"); t.merge_vertices(); return t
B=bb("c4"); s=reset(); W,H,sm=(1700,1050,70) if len(A)<2 else (850,525,16)
for n,mm,cap in(("rumpf_hinten",ko(),mat("Kohleschnitt",(.13,.14,.16),.9)),("rumpf_vorn",glas(),mat("GlasS",(.9,.85,.6),.9))):
    t=bef.Tm(bef.M(L5(n)).trim_by_plane([-1,0,0],0.).trim_by_plane([0,-1,0],-150).trim_by_plane([0,1,0],-150)); o=ob(t,mm); o.data.materials.append(cap); c=t.triangles_center[:,0]>-1e-3
    for p,k in zip(o.data.polygons,c): p.material_index=int(k)
for k in B:
    n=_r.sub(r"_\d+$","",k)
    if n=="zelle": t=L5("zelle_19"); m=mat("Zelle",(.10,.42,.20),.35,0,.4)
    elif n in("anschlag_vorn","anschlag_hinten"): t=L5(n); m=neon()
    elif n=="zugschlaufe": t=L5(n); m=neon()
    elif n=="schraube": t=L5("schraube_7"); m=st()
    elif n=="mutternplatte": t=L5("mutternplatte_3"); m=hell()
    elif n=="scharfstecker": t=L5("scharfstecker_2"); m=mat("Gelb",(.85,.62,.05),.5)
    else: continue
    b=B[k]; t.apply_translation(np.array([b[0],b[2],b[4]])-t.bounds[0]); ob(t,m,30)
grund(-1.2); z=(-.02,.25,-.06); stil(z); kamera((4.3,2.6,-.35),z,62); licht((3,2,-1.5),z,120,3); raus("anschlag",W,H,sm)
punkte("anschlag",dict(vorn=T3(8,-105,8),hinten=T3(20,42,-2),schraube=T3(11,54,16),schlaufe=T3(5,-84,-34),stecker=T3(8,-111,-18),akku=T3(20,-60,-15)))
