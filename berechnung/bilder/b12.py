# Hinteres Rumpf-Formteil mit 10-mm-Kanal fuer den Schlauch, beide Haelften aufgeklappt
import sys; A=list(sys.argv); sys.argv=["x",""]+A[1:]; exec(open("b5.py").read().split("for n in q[1].split")[0]); W,H,sm=(1600,900,56) if len(A)<2 else (800,450,16)
import os; os.chdir("/home/claude/formen-a68b"); from formen import fusseg; os.chdir("/home/claude/render")
s=reset(); dx=58.
for side,sg,c in(("rechts",1,(.86,.25,.05)),("links",-1,(.10,.33,.62))):
    g=fusseg(3,side).to_mesh(); v=np.array(g.vert_properties)[:,:3]; t=trimesh.Trimesh(np.c_[sg*(v[:,1]-12.3)+sg*dx,v[:,0]-580,v[:,2]],np.array(g.tri_verts),process=False)
    if sg<0: t.invert()
    if t.volume<0: t.invert()
    ob(t,mat("F"+side,c,.5),25)
t=trimesh.creation.cylinder(radius=4.7,height=300,sections=48); t.apply_transform(trimesh.transformations.rotation_matrix(math.pi/2,[1,0,0])); t.apply_translation([dx,60,0]); ob(t,mat("Schlauch",(.75,.80,.85),.15,0,.5),40)
grund(-.39); z=(0,-.55,0); stil(z); kamera((2.6,-5.2,4.3),z,40); raus("schlauch",W,H,sm)
punkte("schlauch",dict(kanal=T3(-dx,95,0),ende=T3(-dx,60,0),schlauch=T3(dx,150,4)))
