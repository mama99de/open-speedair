import sys; from szene import *
q=float(sys.argv[2]) if len(sys.argv)>2 else .5; W,H=int(1920*q),int(1080*q); sm=int(24 if q<.9 else 110)
def rausch(m,skala,c1,c2,detail=8):
    n=m.node_tree; N=n.nodes; L=n.links; t=N.new("ShaderNodeTexNoise"); t.inputs["Scale"].default_value=skala; t.inputs["Detail"].default_value=detail; r=N.new("ShaderNodeValToRGB"); r.color_ramp.elements[0].position=.35; r.color_ramp.elements[1].position=.65; r.color_ramp.elements[0].color=(*c1,1); r.color_ramp.elements[1].color=(*c2,1); tc=N.new("ShaderNodeTexCoord"); L.new(tc.outputs["Object"],t.inputs["Vector"]); L.new(t.outputs["Fac"],r.inputs["Fac"]); L.new(r.outputs["Color"],N["Principled BSDF"].inputs["Base Color"])
def szene_flug():
    s=reset(); g,p=flieger(.6); s.view_settings.look="None"; s.view_settings.view_transform="Standard"; s.view_settings.exposure=-1.0
    g.rotation_euler=Euler((math.radians(9),math.radians(36),math.radians(22))); himmel(32,75,.085)
    # Boden: grosse gewellte Wiese mit Feldern
    n=160; ext=5200; X=np.linspace(-ext,ext,n); rng=np.random.default_rng(4); V=[]
    for y in X:
        for x in X: V.append((x,y,-150+14*math.sin(x/310+1)*math.cos(y/420)+9*math.sin(y/160+x/500)-(90*np.exp(-((y+900)/600)**2))*0+max(0,(math.hypot(x,y)-1300))*.16*(1+.5*math.sin(x/260)*math.cos(y/330+2))))
    F=[[i*n+j,i*n+j+1,(i+1)*n+j+1,(i+1)*n+j] for i in range(n-1) for j in range(n-1)]; gm=mat("Wiese",(.07,.12,.03),.95); rausch(gm,.012,(.018,.05,.010),(.075,.095,.026),12); mesh("Land",V,F,[gm])
    # Baeume als Kugeln in Gruppen
    import bmesh; bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=4,radius=1); me=bpy.data.meshes.new("b"); bm.to_mesh(me); bm.free(); tm=mat("Baum",(.02,.045,.012),.95); me.materials.append(tm); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); d=mat('Baum',(0,0,0)).node_tree; t_=d.nodes.new('ShaderNodeTexNoise'); t_.inputs['Scale'].default_value=5; t_.inputs['Detail'].default_value=6; dp=d.nodes.new('ShaderNodeBump'); dp.inputs['Strength'].default_value=1; dp.inputs['Distance'].default_value=.5; d.links.new(t_.outputs[0],dp.inputs['Height']); d.links.new(dp.outputs[0],d.nodes['Principled BSDF'].inputs['Normal'])
    for k in range(70):
        cx,cy=rng.uniform(-1500,1500),rng.uniform(-2600,200)
        for _ in range(26):
            x,y=cx+rng.normal(0,50),cy+rng.normal(0,18); z=-150+14*math.sin(x/310+1)*math.cos(y/420)+9*math.sin(y/160+x/500)+max(0,(math.hypot(x,y)-1300))*.16*(1+.5*math.sin(x/260)*math.cos(y/330+2)); r=rng.uniform(5,10); o=bpy.data.objects.new("b",me); o.location=(x,y,z+r*.5); o.scale=(r,r,r*rng.uniform(.9,1.4)); s.collection.objects.link(o)
    # Propellerunschaerfe
    s.frame_set(1); p.rotation_euler=(0,0,0); p.keyframe_insert("rotation_euler",frame=0); p.rotation_euler=(0,.9,0); p.keyframe_insert("rotation_euler",frame=2)
    s.render.use_motion_blur=True; s.render.motion_blur_shutter=.8; s.frame_set(1); s.cycles.volume_bounces=0
    kamera((7.5,20.5,5.2),(.0,-1.15,-.35),37); raus("flug",W,H,sm)
def szene_studio():
    s=reset(); g,p=flieger(.9); g.rotation_euler=(math.radians(0),math.radians(0),math.radians(-32)); g.location=(0,.6,.9); welt((.60,.62,.65),.55)
    n=40; V=[];
    for i,(y,z) in enumerate([(60,0)]+[(-22-14*math.sin(t),14-14*math.cos(t)) for t in np.linspace(0,math.pi/2,24)]+[(-36,90)]): V+=[(-160,y,z),(160,y,z)]
    mesh("Hohlkehle",V,[[2*i,2*i+1,2*i+3,2*i+2] for i in range(len(V)//2-1)],[mat("Grund",(.50,.51,.53),.75)])
    licht((-9,4,17),(0,0,0),2600,10); licht((13,3,9),(0,0,0),900,6,(1,.95,.9)); licht((0,-14,12),(0,-2,1),1300,9,(.9,.95,1))
    kamera((3.0,17.5,14.2),(-.05,-.85,.55),41); raus("studio",W,H,sm)
{"flug":szene_flug,"studio":szene_studio}[sys.argv[1]]()
