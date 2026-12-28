import bpy,sys,math,glob,os,numpy as np
from mathutils import Vector,Matrix,Euler
sys.path.insert(0,"/home/claude/formen-a68b")
from flaeche import *
SC=.001*10   # 1 BE = 100 mm
C_=bpy.context
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True); s=bpy.context.scene; s.render.engine="CYCLES"; s.cycles.device="CPU"; s.cycles.use_denoising=True; s.cycles.denoiser="OPENIMAGEDENOISE"; s.view_settings.view_transform="AgX"; s.view_settings.look="AgX - Medium High Contrast"; s.world=bpy.data.worlds.new("w"); s.render.threads_mode="AUTO"; return s
def mat(name,col,rough=.35,metal=0,coat=0,alpha=1,trans=0):
    if name in bpy.data.materials: return bpy.data.materials[name]
    m=bpy.data.materials.new(name); m.use_nodes=True; b=m.node_tree.nodes["Principled BSDF"]; b.inputs["Base Color"].default_value=(*col,1); b.inputs["Roughness"].default_value=rough; b.inputs["Metallic"].default_value=metal; b.inputs["Coat Weight"].default_value=coat; b.inputs["Coat Roughness"].default_value=.04; b.inputs["Alpha"].default_value=alpha; b.inputs["Transmission Weight"].default_value=trans; return m
def carbon(name="Kohle"):
    if name in bpy.data.materials: return bpy.data.materials[name]
    m=mat(name,(.02,.022,.026),.32,.35,1.); n=m.node_tree; N=n.nodes; L=n.links; b=N["Principled BSDF"]
    tc=N.new("ShaderNodeTexCoord"); mp=N.new("ShaderNodeMapping"); mp.inputs["Rotation"].default_value=(0,0,math.radians(45)); ch=N.new("ShaderNodeTexChecker"); ch.inputs["Scale"].default_value=1/.2*1.0; ch.inputs["Color1"].default_value=(.016,.017,.02,1); ch.inputs["Color2"].default_value=(.05,.053,.06,1)
    L.new(tc.outputs["Object"],mp.inputs["Vector"]); L.new(mp.outputs["Vector"],ch.inputs["Vector"]); L.new(ch.outputs["Color"],b.inputs["Base Color"]); return m
OR=(.80,.115,.018)
def mesh(name,V,F,mats,mi=None,smooth=True,col=None):
    me=bpy.data.meshes.new(name); me.from_pydata([tuple(v) for v in V],[],F); 
    for m in mats: me.materials.append(m)
    if mi is not None: me.polygons.foreach_set("material_index",mi)
    me.polygons.foreach_set("use_smooth",[smooth]*len(me.polygons)); me.update(); o=bpy.data.objects.new(name,me); (col or bpy.context.scene.collection).objects.link(o); return o
def T3(x,y,z): return (x*SC,-y*SC,z*SC)   # Nase nach +Y
hs=G["scharnierlinie"]; HK=lambda x:float(np.interp(x,[32,337,340,735],[hs["klappe"][0][1],hs["klappe"][1][1],hs["quer"][0][1],hs["quer"][1][1]]))
def fluegel(schnitt=None,nurunten=False,mats=None):
    M=mats or [carbon(),mat("Orange",OR,.3,0,1.),mat("Fuge",(.004,.004,.005),.8),mat("KohleKlappe",(.055,.058,.065),.4,.3,.8)]
    xs=np.unique(np.r_[np.linspace(0,700,71),np.linspace(700,790,31),np.linspace(790,800,15),[31.4,32.4,336.6,340.2,727.4,728.4]]); xs=np.r_[-xs[::-1][:-1],xs]
    k1=np.linspace(0,1,34)**1.9; k2=np.linspace(0,1,9); obs=[]
    for up in (True,False):
        if nurunten and up: continue
        V=[];n=0
        for x in xs:
            a=abs(x); rh=(HK(max(a,32))-le(a))/chord(a); rh=min(rh,.90); r=np.r_[k1*(rh-.35/chord(a) if a<728 else rh*.996),rh+.35/chord(a)*(a<728)+(rh*.001 if a>=728 else 0)+k2*0+(1-rh)*k2*.999]; r=np.clip(r,0,1); zu,zl=wing(a,r); z=zu if up else zl
            V+=[T3(x,le(a)+q*chord(a),zz+17.8) for q,zz in zip(r,z)]; n=len(r)
        F=[];mi=[]
        for i in range(len(xs)-1):
            xm=abs(xs[i]+xs[i+1])/2
            for j in range(n-1):
                q=[i*n+j,(i+1)*n+j,(i+1)*n+j+1,i*n+j+1]; F.append(q if not up else q[::-1])
                hinten=j>=len(k1); fuge=j==len(k1)-1
                if xm>727.9: m=1
                elif (31.4<xm<32.4) or (336.6<xm<340.2): m=2 if hinten or fuge else 0
                elif xm<31.4: m=0
                elif fuge: m=2
                elif hinten: m=3 if xm<338 else 1
                else: m=0
                mi.append(m)
        obs.append(mesh("Fluegel_"+("oben" if up else "unten"),V,F,M,mi))
    return obs
def rumpf(y0=-188,y1=640,mats=None,m=72):
    ys=np.unique(np.r_[-188,-187.6,-187,-186.5,-186,-185,-184,np.linspace(-182,y1,150),[-70]]); th=np.linspace(-np.pi/2,np.pi/2,m//2+1); V=[]
    for y in ys:
        w,z=hull(float(y),np.sin(th)); P=[(a,b) for a,b in zip(w,z)]+[(-a,b) for a,b in zip(w[1:-1][::-1],z[1:-1][::-1])]; V+=[T3(a,y,b) for a,b in P]
    n=len(P); F=[];mi=[]
    for i in range(len(ys)-1):
        for j in range(n): F.append([i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j]); mi.append(0 if ys[i]<-70.01 else 1)
    F.append(list(range(n))[::-1] if False else [(len(ys)-1)*n+j for j in range(n)]); mi.append(1)
    return mesh("Rumpf",V,F,mats or [mat("Glas",(.80,.76,.64),.35,0,.7),carbon()],mi)
def leitwerk():
    r=(1-np.cos(np.linspace(0,np.pi,41)))/2; a0=np.radians(T["winkel"]); O=mat("Orange",OR,.3,0,1.); FU=mat("Fuge",(.004,.004,.005),.8); ob=[]
    ss=np.unique(np.r_[np.linspace(0,90,20),TS[:,0]]); 
    for sg in (1,-1):
        V=[];F=[];mi=[]
        for s in ss:
            y,z=tail(s,r); rh=(.70*np.interp(s,[0,165],[69,45])-.25*np.interp(s,[0,165],[69,45])-tl(s))/tc(s)
            j=np.argmin(abs(r-rh)) if s<140 else None
            P=[(yy,zz) for yy,zz in zip(y,z)]+[(yy,-zz) for yy,zz in zip(y[1:][::-1],z[1:][::-1])]; V+=[T3(sg*(T["ansatz_x"]-2+s*np.cos(a0)-zz*np.sin(a0)),T["y_viertel"]+yy,T["z"]-2+s*np.sin(a0)+zz*np.cos(a0)) for yy,zz in P]
        n=len(P)
        for i in range(len(ss)-1):
            for j in range(n):
                q=[i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j]; F.append(q if sg>0 else q[::-1]); mi.append(0)
        o=mesh("Leitwerk",V,F,[O,FU],mi); ob.append(o)
        # Ruderfuge als duennes Band
        for sd in (1,-1):
            L=[]
            for s in np.linspace(3,140,30):
                cb=np.interp(s,[0,165],[69,45]); yv=.45*cb; rr=(yv-tl(s))/tc(s); zz=float(F_lw(rr))*tc(s)*sd
                for dy in (-.35,.35): L.append(T3(sg*(T["ansatz_x"]-2+s*np.cos(a0)-(zz+sd*.06)*np.sin(a0)),T["y_viertel"]+yv+dy,T["z"]-2+s*np.sin(a0)+(zz+sd*.06)*np.cos(a0)))
            ob.append(mesh("Fuge",L,[[2*i,2*i+1,2*i+3,2*i+2] for i in range(29)],[FU]))
    return ob
def F_lw(r): return globals()["F"]["leitwerk"](r)[0]
def spinner():
    n=64;v=np.r_[-264,-264+42.5*np.linspace(0,1,40)[1:]**1.6]; V=[];F=[]
    for q in v:
        rr=18.9*np.sin(np.pi/2*min(1,(q+264)/42.5))**.78 if q>-264 else .01
        V+=[T3(rr*np.cos(t),q,-3+rr*np.sin(t)) for t in np.linspace(0,2*np.pi,n,endpoint=False)]
    for i in range(len(v)-1):
        for j in range(n): F.append([i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j])
    return mesh("Spinner",V,F,[mat("Orange",OR,.3,0,1.)])
import re
BOX={}
for l in open("/home/claude/render/bodies_ok.txt"):
    q=re.match(r'\d*:?\s*"([^"]+)": about x ([-\d.]+)\.\.([-\d.]+), y ([-\d.]+)\.\.([-\d.]+), z ([-\d.]+)\.\.([-\d.]+)',l)
    if q: BOX[q[1]]=[float(v) for v in q.groups()[1:]]
def stl(n,m,smooth=False,pre="/home/claude/render/mesh/"):
    import trimesh; t=trimesh.load(pre+n+".stl"); t.merge_vertices(); b=BOX.get(n)
    if b is None: b=next((v for k,v in BOX.items() if re.sub(r"_\d+$","",k)==re.sub(r"_\d+$","",n)),None)
    t.apply_translation(np.array([b[0],b[2],b[4]])-t.bounds[0]); V=[T3(*v) for v in t.vertices]; o=mesh(n,V,[f[::-1] if False else list(f)[::-1] for f in t.faces.tolist()],[m],None,smooth)
    if smooth: 
        for p in o.data.polygons: p.use_smooth=True
        o.data.set_sharp_from_angle(angle=math.radians(35))
    return o
def dreh_teil(n,prof,m,sm=False):
    k=72;V=[];F=[]
    for r,q in prof: V+=[T3(r*np.cos(t),q,-3+r*np.sin(t)) for t in np.linspace(0,2*np.pi,k,endpoint=False)]
    for i in range(len(prof)-1):
        for j in range(k): F.append([i*k+j,i*k+(j+1)%k,(i+1)*k+(j+1)%k,(i+1)*k+j])
    o=mesh(n,V,F,[m],None,True); o.data.set_sharp_from_angle(angle=math.radians(30)); return o
def motor():
    al=mat("MotorGlocke",(.035,.037,.042),.28,.9); si=mat("MotorSilber",(.55,.56,.58),.3,1); cu=mat("Kupfer",(.75,.30,.12),.35,.9); ob=[]
    ob.append(dreh_teil("Glocke",[(2.6,-219.5),(8,-219.8),(16.8,-219.3),(18.3,-218),(18.6,-216.5),(18.6,-197.5),(17.4,-197.2),(17.2,-200)],al)); ob.append(dreh_teil("Ring",[(18.62,-207.4),(18.75,-207.2),(18.75,-205.8),(18.62,-205.6)],mat("Orange",OR,.3,0,1.)))
    ob.append(dreh_teil("Staender",[(16.6,-201),(16.6,-194.6),(12,-193.8)],cu)); ob.append(dreh_teil("Boden",[(12.5,-194),(14.6,-191.5),(14.6,-188.2),(4,-188.1)],si)); ob.append(dreh_teil("Welle",[(2.5,-236),(2.5,-219)],si)); return ob
def flieger(dreh=0):
    grp=bpy.data.objects.new("Flieger",None); bpy.context.scene.collection.objects.link(grp); ob=fluegel()+[rumpf()]+leitwerk()+[spinner()]+motor()+[stl('motorspant',mat('Spant',(.62,.66,.50),.5),True)]
    bm=mat("Blatt",(.012,.012,.014),.3,.2,.6); bl=[stl("blatt_a",bm,True),stl("blatt_b",bm,True)]; piv=bpy.data.objects.new("Prop",None); piv.location=T3(0,-229,-3); bpy.context.scene.collection.objects.link(piv)
    bpy.context.view_layer.update()
    for b in bl: b.parent=piv; b.matrix_parent_inverse=piv.matrix_world.inverted()
    piv.rotation_euler=(0,dreh,0); sr=mat("Stahl",(.55,.56,.58),.25,1)
    for f in glob.glob("/home/claude/render/mesh/schraube_*.stl"): ob.append(stl(os.path.basename(f)[:-4],sr,True))
    for o in ob+[piv]: o.parent=grp
    return grp,piv
def kamera(loc,ziel,mm=50,f=None):
    s=bpy.context.scene; c=bpy.data.cameras.new("k"); c.lens=mm; o=bpy.data.objects.new("k",c); s.collection.objects.link(o); o.location=loc; o.rotation_euler=(Vector(ziel)-Vector(loc)).to_track_quat("-Z","Y").to_euler(); s.camera=o; c.clip_end=1e5
    if f: c.dof.use_dof=True; c.dof.aperture_fstop=f; c.dof.focus_distance=(Vector(ziel)-Vector(loc)).length
    return o
def licht(loc,ziel,e,gr,col=(1,1,1)):
    l=bpy.data.lights.new("l","AREA"); l.energy=e; l.size=gr; l.color=col; o=bpy.data.objects.new("l",l); bpy.context.scene.collection.objects.link(o); o.location=loc; o.rotation_euler=(Vector(ziel)-Vector(loc)).to_track_quat("-Z","Y").to_euler(); return o
def himmel(elev=18,rot=130,st=.22):
    w=bpy.context.scene.world; w.use_nodes=True; n=w.node_tree; sk=n.nodes.new("ShaderNodeTexSky")
    try: sk.sky_type="MULTIPLE_SCATTERING"
    except Exception: pass
    sk.sun_elevation=math.radians(elev); sk.sun_rotation=math.radians(rot); sk.sun_disc=True; n.links.new(sk.outputs[0],n.nodes["Background"].inputs[0]); n.nodes["Background"].inputs[1].default_value=st
def welt(c,s=1):
    w=bpy.context.scene.world; w.use_nodes=True; w.node_tree.nodes["Background"].inputs[0].default_value=(*c,1); w.node_tree.nodes["Background"].inputs[1].default_value=s
def raus(n,w=1920,h=1080,sm=96):
    s=bpy.context.scene; s.render.resolution_x=w; s.render.resolution_y=h; s.cycles.samples=sm; s.render.filepath=f"/home/claude/render/out/{n}.png"; bpy.ops.render.render(write_still=True)
