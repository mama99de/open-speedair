import sys; exec(open('b1.py').read().split("{\"flug\"")[0])
import trimesh
def form(n,m,sg,lay):
    t=trimesh.load(f"/home/claude/formen-a68b/stl/{n}.stl"); t.merge_vertices(); v=lay(np.array(t.vertices)); F_=[list(f) for f in t.faces.tolist()]
    o=mesh(n,[T3(*p) for p in v],F_,[m],None,False); me=o.data; me.validate(); import bmesh; b=bmesh.new(); b.from_mesh(me); bmesh.ops.recalc_face_normals(b,faces=b.faces); b.to_mesh(me); b.free()
    for p in me.polygons: p.use_smooth=True
    me.set_sharp_from_angle(angle=math.radians(25)); return o
ED=[-825.,-589.3,-353.6,-117.9,117.9,353.6,589.3,825.]
def druck(name,col):
    m=mat(name,col,.42,0,.25); n=m.node_tree; w=n.nodes.new("ShaderNodeTexWave"); w.wave_type="BANDS"; w.bands_direction="X"; w.inputs["Scale"].default_value=62; w.inputs["Distortion"].default_value=.1; tc=n.nodes.new("ShaderNodeTexCoord"); bp=n.nodes.new("ShaderNodeBump"); bp.inputs["Strength"].default_value=.05; bp.inputs["Distance"].default_value=.01; n.links.new(tc.outputs["Object"],w.inputs["Vector"]); n.links.new(w.outputs[0],bp.inputs["Height"]); n.links.new(bp.outputs[0],n.nodes["Principled BSDF"].inputs["Normal"]); return m
def szene_formen():
    s=reset(); welt((.55,.58,.62),.5); A=druck("DruckA",(.045,.16,.27)); B=druck("DruckB",(.055,.19,.32))
    par=bpy.data.objects.new("unten",None); s.collection.objects.link(par)
    for k in range(7):
        dm=[float(dih(v)) for v in (abs(ED[k]),abs(ED[k+1]))]+([0.] if k==3 else []); z0=min(dm)-27.
        o=form(f"fluegel_unten_{k+1}",A if k%2 else B,1,lambda v,k=k,z0=z0:np.c_[v[:,2]+ED[k],v[:,0]-70.,v[:,1]+z0]); o.parent=par
    # Laminat in der linken Haelfte + Rovings
    cm=carbon(); xs=np.linspace(-800,60,120); r=np.linspace(0,1,40)**1.6; V=[]
    for x in xs:
        zu,zl=wing(float(x),r); V+=[T3(x,le(x)+q*chord(x),z+.35) for q,z in zip(r,zl)]
    n=40; o=mesh("Laminat",V,[[i*n+j,(i+1)*n+j,(i+1)*n+j+1,i*n+j+1] for i in range(119) for j in range(39)],[cm]); o.parent=par
    rm=mat("Roving",(.012,.012,.014),.5,.2,.3); V=[]; xs=np.linspace(-722,40,80)
    for x in xs:
        w=np.interp(abs(x),[0,800],[20,6])/2
        for y in np.linspace(-w,w,7): V.append(T3(x,y,float(wing(float(x),np.array([(y-le(x))/chord(x)]))[1][0])+1.4))
    o=mesh("Rovings",V,[[i*7+j,(i+1)*7+j,(i+1)*7+j+1,i*7+j+1] for i in range(79) for j in range(6)],[rm]); o.parent=par
    par.location=(0,0,.27); 
    # Rumpfform und Leitwerksform davor/dahinter: flach auf den Tisch
    G_=druck("DruckC",(.60,.17,.03)); YE=np.linspace(-200,658,5)
    for k in range(4):
        def lay(v,k=k):   # stl=(zv, ??, y)
            y=v[:,2]+YE[k]; zm=min(float(fz(min(max(q,-182),640))) for q in np.linspace(YE[k],YE[k+1],50)); return np.c_[y-215,v[:,0]-300.+zm,v[:,1]]
        form(f"rumpf_rechts_{k+1}",G_ if k%2 else druck("DruckD",(.68,.21,.045)),1,lay)
    form("leitwerk_A",A,1,lambda v:np.c_[v[:,2]+520,v[:,0]-300,v[:,1]])
    tb=mat("Tisch",(.34,.33,.31),.7); rausch(tb,6,(.30,.29,.27),(.37,.36,.34)); mesh("T",[(-80,-60,-.02),(80,-60,-.02),(80,60,-.02),(-80,60,-.02)],[[0,1,2,3]],[tb],None,False)
    licht((-10,10,15),(0,0,0),2300,14); licht((12,2,7),(0,0,0),700,4,(1,.94,.86)); licht((0,-12,8),(0,0,0),700,8,(.86,.93,1))
    kamera((-6.8,14.6,10.2),(-.35,.9,0),33); raus("formen",W,H,sm)
def szene_innen():
    s=reset(); welt((.05,.06,.08),.8); g=bpy.data.objects.new("g",None); s.collection.objects.link(g); ob=[]
    gl=mat("Klar",(.45,.62,.85),.12,0,0,.16); go=mat("KlarO",OR,.2,0,0,.45); kl=[gl,go,mat("FugeK",(.1,.1,.1),.5,0,0,.35),gl]; 
    ob+=fluegel(mats=kl)+[rumpf(mats=[gl,gl])]
    P_=dict(motortraeger=mat("PA",(.05,.05,.055),.6),regler=mat("Regler",(.03,.13,.38),.4),zelle=mat("Zelle",(.03,.33,.12),.35,0,.5),servo8=mat("Servo",(.20,.45,.75),.35,.2),fservo=mat("Servo",(.2,.45,.75),.35,.2),servobrett=mat("ASA",(.75,.73,.66),.55),servowange=mat("ASA",(.75,.73,.66),.55),steg=mat("ASA",(.75,.73,.66),.55),h=mat("Hilf",(.15,.55,.22),.5),rs=mat("ASA",(.75,.73,.66),.55),gurt=carbon(),keil=mat("Orange",OR,.3,0,1.),akku=mat("ASA",(.75,.73,.66),.55),scharf=mat("Gelb",(.85,.55,.02),.4),mutter=mat("ASA",(.75,.73,.66),.55),buchse=mat("ASA",(.75,.73,.66),.55),empf=mat("Empf",(.35,.05,.45),.4),schraube=mat("Stahl",(.55,.56,.58),.25,1))
    for f in sorted(glob.glob("/home/claude/render/mesh/*.stl")):
        b=os.path.basename(f)[:-4]; m=next((v for k,v in P_.items() if b.startswith(k)),None)
        if m: ob.append(stl(b,m,True))
    ob+=leitwerk()+[spinner()]+motor(); bm=mat("Blatt",(.012,.012,.014),.3,.2,.6); ob+=[stl("blatt_a",bm,True),stl("blatt_b",bm,True)]
    for o in ob: o.parent=g
    g.rotation_euler=(0,0,math.radians(-24)); g.location=(.3,.4,1.0)
    mesh("Grund",[(-90,-90,0),(90,-90,0),(90,90,0),(-90,90,0)],[[0,1,2,3]],[mat("Grund",(.035,.04,.05),.6)],None,False)
    licht((-8,6,15),(0,0,0),2300,10); licht((12,2,9),(0,0,0),800,6); s.cycles.transparent_max_bounces=40
    k=kamera((2.2,9.6,9.8),(.25,1.15,.9),46); raus("innen",W,H,sm)
{"formen":szene_formen,"innen":szene_innen}[sys.argv[1]]()
