# Schnitt durch den Rumpf 21700 mit direkt angeschraubtem Motor
src=open("b9.py").read(); import sys; A=list(sys.argv); sys.argv=["x","","0"]+A[1:]; exec(src.split("for n in q[2].split")[0])
import re as _r
def L6(n): t=trimesh.load(f"/tmp/c6/{n}.stl"); t.merge_vertices(); return t
B=bb("c6"); s=reset(); W,H,sm=(1700,1050,64) if len(A)<2 else (850,525,14)
def schnitt(n,mm,cap):
    t=bef.Tm(bef.M(L6(n)).trim_by_plane([-1,0,0],0.).trim_by_plane([0,-1,0],-215)); o=ob(t,mm); o.data.materials.append(cap); c=t.triangles_center[:,0]>-1e-3
    for p,k in zip(o.data.polygons,c): p.material_index=int(k)
schnitt("rumpf_hinten",ko(),mat("Kohleschnitt",(.13,.14,.16),.9)); schnitt("rumpf_vorn",glas(),mat("GlasS",(.9,.85,.6),.9)); schnitt("motorspant",mat("Spant",(.45,.62,.30),.5),mat("SpantS",(.55,.72,.38),.7))
for k,b in B.items():
    n=_r.sub(r"_\d+$","",k)
    m={"zelle":mat("Zelle",(.10,.42,.20),.35,0,.4),"anschlag_vorn":neon(),"anschlag_hinten":neon(),"haltering":mat("Ring",(.92,.72,.06),.5),"schraube":st(),"mutternplatte":hell(),"regler":mat("Regler",(.06,.20,.50),.4)}.get(n)
    if m is None: continue
    t=L6({"regler":"regler_1","mutternplatte":"mutternplatte_2"}.get(n,n)); t.apply_translation(np.array([b[0],b[2],b[4]])-t.bounds[0]); ob(t,m,30)
for z in(-3+9.5*2**-.5,-3-9.5*2**-.5): 
    for x in(9.5*2**-.5,-9.5*2**-.5): t=trimesh.creation.cylinder(radius=2.7,height=3.,sections=40); t.apply_transform(trimesh.transformations.rotation_matrix(math.pi/2,[1,0,0])); t.apply_translation([x,-182.6,z]); ob(t,st(),30)
spinner(); motor(); grund(-1.2); z=(-.02,.80,-.02); stil(z); kamera((5.0,2.6,1.35),z,56); raus("nase_schnitt",W,H,sm)
punkte("nase_schnitt",dict(motor=T3(18,-207,0),spant=T3(0,-186,-19),schraube=T3(6.7,-181.5,3.7),regler=T3(10,-150,0),ring=T3(0,-114,-31.5),vorn=T3(20,-109,-6),akku=T3(20,-60,-15),hinten=T3(20,36.5,-4),platte=T3(18,58,12)))
