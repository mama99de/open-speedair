import sys; q=sys.argv; src=open("b5.py").read(); sys.argv=["x","",*q[1:]]; exec(src.split("for n in q[1].split")[0])
sys.path.insert(0,"/home/claude/formen-a68b"); import flaeche as FL
W,H,sm=(1700,1050,70) if len(q)<3 else (850,525,16); a=math.radians(42)
def L(n,b=None):
    t=trimesh.load("/tmp/c2/"+n+".stl"); t.merge_vertices()
    if b is not None: t.apply_translation(np.array(b)-t.bounds[0])
    return t
blau=lambda:mat("StabK",(.05,.42,.70),.35,.1,.6); ge=lambda:mat("Mumpe",(.85,.62,.12),.7)
s=reset(); h=bef.M(L("rumpf_hinten")).trim_by_plane([0,1,0],400); ob(bef.Tm(h),ko(),24); ob(L("verbinder",(-34.15,581,12.21)),blau()); [ob(trimesh.load("/home/claude/steckung/stift_%s.stl"%n),st()) for n in "lr"]
hl=trimesh.load("/tmp/c2/hilfe.stl"); hl.apply_translation([-40,566,-34-hl.bounds[0][2]]); ob(hl,neon(),30)
# Spritze
def zyl(p,q_,r,m):
    A_,B_=Vector(T3(*p)),Vector(T3(*q_)); bpy.ops.mesh.primitive_cylinder_add(radius=r*SC,depth=(B_-A_).length,location=(A_+B_)/2,vertices=64); o=bpy.context.object; o.rotation_euler=(B_-A_).to_track_quat("Z","Y").to_euler(); o.data.materials.append(m); bpy.ops.object.shade_smooth_by_angle(angle=.6); return o
kl=mat("Spritze",(.82,.86,.90),.25,0,.5); z0=12.5
zyl((0,612,z0),(0,668,z0),2.3,kl); zyl((0,668,z0),(0,676,z0),5,kl); zyl((0,676,z0),(0,738,z0),9.5,kl); zyl((0,738,z0),(0,741,z0),13,kl); zyl((0,741,z0),(0,766,z0),4,kl); zyl((0,766,z0),(0,769,z0),10,kl); zyl((0,722,z0),(0,722.6,z0),9.56,ge())
grund(-.345); z=(.03,-6.22,.05); stil(z); kamera((-2.6,-8.7,2.25),z,60); raus("hilfe",W,H,sm)
punkte("hilfe",dict(verbinder=T3(*(lambda v:(v[0],584,v[1]))(FL.vxz(30,1.5,1))),stift=T3(*(lambda v:(v[0],600,v[1]))(FL.vxz(10,1.2,1))),hilfe=T3(-34,630,-31),spritze=T3(-4,705,z0+8.5),rohr=T3(-3,545,17),oeffnung=T3(-3,640,15),rampe=T3(*(lambda v:(v[0],596,v[1]))(FL.vxz(30,.8,-1)))))
