import sys; sys.path[:0]=["/home/claude/render","/home/claude/render/dekor"]; import os; os.chdir("/home/claude/render")
exec(open("b1.py").read().split("{\"flug\"")[0]); n=sys.argv[1]
s=reset(); g,p=flieger(.9); IM=f"/home/claude/render/dekor/{n}"
def folie(seite):
    m=carbon().copy(); m.name="K"+seite; N=m.node_tree.nodes;L=m.node_tree.links; b=N["Principled BSDF"]; im=N.new("ShaderNodeTexImage"); im.image=bpy.data.images.load(f"{IM}_{seite}.png"); im.extension="CLIP"
    tc=N.new("ShaderNodeTexCoord"); mp=N.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value=(1/16,1/1.32,1); mp.inputs["Location"].default_value=(.5,.86/1.32,0); L.new(tc.outputs["Object"],mp.inputs["Vector"]); L.new(mp.outputs[0],im.inputs[0])
    mx=N.new("ShaderNodeMixRGB"); old=b.inputs["Base Color"].links[0].from_socket; L.new(im.outputs["Alpha"],mx.inputs[0]); L.new(old,mx.inputs[1]); L.new(im.outputs["Color"],mx.inputs[2]); L.new(mx.outputs[0],b.inputs["Base Color"]); b.inputs["Metallic"].default_value=.12; L.new(im.outputs["Color"],b.inputs["Emission Color"]); mm=N.new("ShaderNodeMath"); mm.operation="MULTIPLY"; mm.inputs[1].default_value=.32; L.new(im.outputs["Alpha"],mm.inputs[0]); L.new(mm.outputs[0],b.inputs["Emission Strength"]); return m
for o in bpy.data.objects:
    if o.name.startswith("Fluegel"):
        m=folie("oben" if "oben" in o.name else "unten")
        for i in (0,1,3): o.data.materials[i]=m
    if o.name.startswith("Leitwerk"):
        import json; T_=json.load(open(f"{IM}_lw.json")); from matplotlib.path import Path as MP; sg=1 if sum(v.co.x for v in o.data.vertices)>0 else -1; o.data.materials.clear(); o.data.materials.append(carbon()); a0=np.radians(42)
        cs={c for q in T_ for c in [q["c"][0 if sg>0 else 1]]}; ix={}
        for c in cs: h=c.lstrip("#"); rgb=[((int(h[i:i+2],16)/255)**2.2) for i in (0,2,4)]; ix[c]=len(o.data.materials); o.data.materials.append(mat("F"+c,rgb,.35,0,.6))
        for f in o.data.polygons:
            x,y,z=f.center; S_=(sg*x*100-T["ansatz_x"]+2)*np.cos(a0)+(z*100-T["z"]+2)*np.sin(a0); Y_=-y*100-T["y_viertel"]
            for q in T_:
                if MP(np.array(q["p"])).contains_point((S_,Y_)): f.material_index=ix[q["c"][0 if sg>0 else 1]]
    if o.name.startswith("Spinner"):
        c=json.load(open(f"{IM}_sp.json")) if 0 else open(f"{IM}_sp.txt").read().strip("#\n"); o.data.materials[0]=mat("Sp",[((int(c[i:i+2],16)/255)**2.2) for i in (0,2,4)],.3,0,1.)
g.rotation_euler=(0,0,math.radians(-32)); g.location=(0,.6,.9); welt((.60,.62,.65),.55); V=[]
for i,(y,z) in enumerate([(60,0)]+[(-22-14*math.sin(t),14-14*math.cos(t)) for t in np.linspace(0,math.pi/2,24)]+[(-36,90)]): V+=[(-160,y,z),(160,y,z)]
mesh("Hohlkehle",V,[[2*i,2*i+1,2*i+3,2*i+2] for i in range(len(V)//2-1)],[mat("Grund",(.62,.63,.65),.75)])
licht((-9,4,17),(0,0,0),2600,10); licht((13,3,9),(0,0,0),900,6,(1,.95,.9)); licht((0,-14,12),(0,-2,1),1300,9,(.9,.95,1))
kamera((3.0,17.5,14.2),(-.05,-.8,.55),41); s.view_settings.look="None"; s.view_settings.view_transform="Standard"; s.view_settings.exposure=-.35; raus(f"dekor_{n}",1280,720,48)
