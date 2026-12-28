import sys
from szene import *; import bef,trimesh,manifold3d as m3
q=sys.argv; W,H,sm=(1600,1000,56) if len(q)<3 else (800,500,16)
def ob(t,m,sm_=30):
    o=mesh("t",[T3(*v) for v in t.vertices],[list(f)[::-1] for f in t.faces.tolist()],[m],None,True); o.data.set_sharp_from_angle(angle=math.radians(sm_)); return o
def grund(z=-1.0):
    V=[]
    for (y,zz) in [(60,z)]+[(-22-14*math.sin(t),z+14-14*math.cos(t)) for t in np.linspace(0,math.pi/2,24)]+[(-36,90)]: V+=[(-160,y,zz),(160,y,zz)]
    mesh("Hohlkehle",V,[[2*i,2*i+1,2*i+3,2*i+2] for i in range(len(V)//2-1)],[mat("Grund",(.52,.54,.57),.8)])
def stil(ziel): 
    s=bpy.context.scene; s.view_settings.look="None"; s.view_settings.view_transform="Standard"; s.view_settings.exposure=-.35; welt((.70,.72,.75),.62)
    z=Vector(ziel); licht(z+Vector((-4,3,6)),z,520,9); licht(z+Vector((5,-3,5)),z,380,8,(1,.95,.9))
def stift(p,q_,r=.35,c="Orange"):
    a,b=Vector(T3(*p)),Vector(T3(*q_)); n=max(1,int((b-a).length/.06)); m=mat("Linie",(.95,.18,.02),.6)
    for i in range(n):
        u,v=a.lerp(b,i/n),a.lerp(b,(i+.55)/n); bpy.ops.mesh.primitive_cylinder_add(radius=r*SC,depth=(v-u).length,location=(u+v)/2); o=bpy.context.object; o.rotation_euler=(b-a).to_track_quat("Z","Y").to_euler(); o.data.materials.append(m)
ko=lambda:mat("KohleGlatt",(.045,.049,.058),.62,.1,.12); glas=lambda:mat("Glas",(.80,.76,.64),.35,0,.7); st=lambda:mat("Stahl",(.62,.63,.66),.25,1); neon=lambda:mat("Teil",(.88,.16,.02),.45); hell=lambda:mat("Hell",(.78,.77,.72),.5); lip=lambda:mat("Lippe",(.02,.42,.75),.5)
def rumpfteile(): return [ob(bef.lade("rumpf_vorn"),glas()),ob(bef.lade("rumpf_hinten"),ko()),ob(bef.lippe(),lip()),ob(bef.lade("mutternplatte_5"),hell()),stl('motortraeger',mat('Traeger',(.03,.032,.036),.6),True)]
def kurz(n,m,b=150):
    k=bef.M(bef.lade(n)).trim_by_plane([-1,0,0],-b).trim_by_plane([1,0,0],-b); h=bef.Tm(k); o=ob(h,m); o.data.materials.append(mat("FlS",(.95,.30,.04),.8))
    for p,c in zip(o.data.polygons,np.abs(h.triangles_center[:,0])>b-1e-3): p.material_index=int(c)
    return o
def fluegelteile(): return [kurz(n,ko()) for n in("fluegel_oben","fluegel_unten")]+[kurz(n,mat("KohleKlappe",(.085,.092,.105),.62,.1,.12)) for n in("klappe","klappe_l")]+[kurz(n,mat("Gurt",(.18,.19,.21),.7)) for n in("gurt_oben","gurt_unten")]+[ob(bef.lade("steg_0"),hell())]+[ob(bef.lade(n),neon()) for n in("keil_l","keil_r")]+[ob(bef.lade(n),hell()) for n in("buchse_10","buchse_12")]
A={}
def bild_flaeche():
    s=reset(); rumpfteile(); g=bpy.data.objects.new("F",None); s.collection.objects.link(g); 
    
    for o in fluegelteile(): o.parent=g
    # Nase zuerst: Drehpunkt an der Fluegelnase
    piv=Vector(T3(0,-44,18.5)); d=math.radians(-10); g.matrix_world=Matrix.Translation(piv+Vector((0,-.30,1.0)))@Matrix.Rotation(-d if False else d*-1,4,"X")@Matrix.Translation(-piv)
    R=g.matrix_world.copy()
    for sg in (1,-1):
        c=R@Vector(T3(sg*11,58,21)); n=(R.to_3x3()@Vector((0,0,1))).normalized(); o=ob(bef.lade("schraube_9" if sg>0 else "schraube_11"),st()); o.matrix_world=Matrix.Translation(n*.34)@R; 
        top=c+n*.14; u=lambda v:(v.x/SC,-v.y/SC,v.z/SC); stift(u(top),u(c+n*.0)); stift(u(c-n*.07),(sg*11,58,15.2))
    a=R@Vector(T3(0,-46,18)); stift((a.x/SC,-a.y/SC,a.z/SC),(0,-41,18.5))
    grund(-1.4); z=(0,-.12,.62); stil(z); kamera((4.6,-3.3,2.0),z,62); raus("bef_flaeche",W,H,sm); g_=lambda *p:R@Vector(T3(*p)); punkte("bef_flaeche",dict(nase=g_(140,-40,20.5),holm=g_(150,0,24),keil=g_(15,-22,8),buchse=g_(-11,58,20.4),schraube=o.matrix_world@Vector(T3(-11,58,14)),platte=T3(16,60,14.6),lippe=T3(12,-40,20),glas=T3(18,-130,14),rohr=T3(6,190,8)))
def halb(t,x): return bef.Tm(bef.M(t).trim_by_plane([-1,0,0],-x))
def bild_schnitt():
    s=reset(); rot=mat("Schnitt",(.85,.10,.02),.8); x=11.
    def sch(n,m,cap):
        t=n if not isinstance(n,str) else bef.lade(n); 
        if t.bounds[1][0]<=x-.01: ob(t,m); return
        if t.bounds[0][0]>=x: return
        h=halb(t,x); o=ob(h,m); o.data.materials.append(cap); c=h.triangles_center[:,0]>x-1e-3
        for p,k in zip(o.data.polygons,c): p.material_index=1 if k else 0
    hc=mat("Kohleschnitt",(.13,.14,.16),.9)
    sch("rumpf_vorn",glas(),mat("GlasS",(.9,.85,.6),.9)); sch("rumpf_hinten",ko(),hc); sch(bef.lippe(),lip(),mat("LippeS",(.03,.50,.88),.8)); sch("mutternplatte_5",hell(),mat("HellS",(.80,.79,.74),.9))
    fc=mat("FlS",(.95,.30,.04),.8)
    for n in("fluegel_oben","fluegel_unten"): sch(n,ko(),fc)
    for n in("gurt_oben","gurt_unten"): sch(n,mat("Gurt",(.18,.19,.21),.7),mat("GurtS",(.40,.42,.46),.9))
    sch("steg_0",hell(),mat("HellS",(.80,.79,.74),.9)); sch("buchse_10",hell(),mat("HellS",(.80,.79,.74),.9)); sch("buchse_12",hell(),hell()); ob(bef.lade("schraube_9"),st()); ob(bef.lade("schraube_11"),st()); ob(bef.lade("keil_r"),neon()); sch("keil_l",neon(),neon())
    for i in range(21,27): sch(f"zelle_{i}",mat("Zelle",(.10,.42,.20),.4),mat("ZelleS",(.16,.52,.28),.9))
    grund(-1.4); z=(.11,-.10,.10); stil(z); licht((5,1,1.5),z,160,3); kamera((3.9,1.15,1.35),z,72); raus("bef_schnitt",W,H,sm); punkte("bef_schnitt",dict(lippe=T3(11,-52,18.5),nase=T3(11,-42,18),holm=T3(11,3,22),schraube=T3(11,58,9),buchse=T3(11,54,18.5),platte=T3(11,53,11),akku=T3(11,-30,-16),haut=T3(11,30,24.5),keil=T3(-15,-22,9)))
def bild_leitwerk():
    s=reset(); ob(bef.lade("rumpf_hinten"),ko()); a=math.radians(42); le_=trimesh.load("/home/claude/formen-a68b/stl/leitwerk_klebelehre.stl"); le_.apply_translation([-90,572,-20]); 
    for n,sg in(("leitwerk_l",1),("leitwerk_r",-1)):
        o=ob(bef.lade(n),neon()); d=Vector((sg*math.cos(a),0,math.sin(a)))*.34; o.location=d
        for y in(574,606): p=np.array([sg*(8),y,12.6]); u=np.array([sg*math.cos(a),0,math.sin(a)]); stift(p+u*32,p-u*1)
    o=ob(le_,hell()); o.location=(0,0,-.42)
    grund(-1.05); z=(0,-5.85,.5); stil(z); kamera((1.35,-10.2,2.5),z,44); raus("bef_leitwerk",W,H,sm); punkte("bef_leitwerk",dict(rohr=T3(2,560,18),fuge=T3(6,606,14),flosse=Vector(T3(-75,600,75))+Vector((-math.cos(a)*.34,0,math.sin(a)*.34)),wurzel=Vector(T3(8,585,14))+Vector((math.cos(a)*.34,0,math.sin(a)*.34)),lehre=T3(70,612,10-42),wiege=T3(0,612,-35)))
    print("Lehre",le_.bounds)
def punkte(n,P):
    import json; from bpy_extras.object_utils import world_to_camera_view as w
    bpy.context.view_layer.update(); json.dump({k:[w(bpy.context.scene,bpy.context.scene.camera,Vector(v))[i] for i in(0,1)] for k,v in P.items()},open(f"out/{n}.json","w"))
for n in q[1].split(","): {"f":bild_flaeche,"s":bild_schnitt,"l":bild_leitwerk}[n]()
