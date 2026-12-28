import sys; q=sys.argv; src=open("b5.py").read(); sys.argv=["x","",*q[1:]]; exec(src.split("for n in q[1].split")[0])
sys.path.insert(0,"/home/claude/formen-a68b"); import flaeche as FL
klein=len(q)>3; W,H,sm=(1700,1050,70) if not klein else (850,525,16); a=math.radians(42)
def L(d,n): t=trimesh.load(f"/tmp/{d}/{n}.stl"); t.merge_vertices(); return t
def bb(d): 
    B={}
    for l in open(f"/tmp/{d}/b.txt"):
        m=re.match(r'\d*:?\s*"([^"]+)": about x ([-\d.]+)\.\.([-\d.]+), y ([-\d.]+)\.\.([-\d.]+), z ([-\d.]+)\.\.([-\d.]+)',l)
        if m: B[m[1]]=[float(v) for v in m.groups()[1:]]
    return B
def anl():
    s=reset(); ob(bef.Tm(bef.M(L("c3","rumpf_hinten")).trim_by_plane([0,1,0],440)),ko(),24)
    for n in "lr":
        # Flosse entlang der Ruderlinie teilen: festes Teil und Ruder
        F_=bef.M(L("c3","leitwerk_"+n)); sg=1 if n=="l" else -1; 
        hy=lambda s_:FL.VY+.45*np.interp(s_,[0,165],[69,45]); P0=np.array([*(lambda v:(v[0],hy(0),v[1]))(FL.vxz(0,0,sg))]); P1=np.array([*(lambda v:(v[0],hy(140),v[1]))(FL.vxz(140,0,sg))]); d=P1-P0; nn=np.array([-sg*math.sin(a),0,math.cos(a)]); m_=np.cross(d,nn); m_/=np.linalg.norm(m_); m_=m_ if m_[1]>0 else -m_
        o=float(m_@P0); ob(bef.Tm(F_.trim_by_plane(list(-m_),-o+.15)),neon()); ob(bef.Tm(F_.trim_by_plane(list(m_),o+.15)),mat("Ruder",(.93,.78,.10),.45))
        ob(L("c3","ruderhorn_"+n),mat("Horn",(.80,.72,.42),.5)); ob(L("c3","gabelkopf_"+n),st(),30); ob(L("c3","gestaenge_"+n),st())
    s.view_layers[0].cycles.use_denoising=True; z=(.10,-6.05,.13); stil(z); licht((2,-9,-3),z,150,4); welt((.70,.72,.75),.62)
    kamera((2.15,-8.1,-.85),z,85); raus("anlenkung",W,H,sm)
    f=lambda p:T3(*p); q1=FL.vxz(1.75,-8,1); punkte("anlenkung",dict(horn=f((*(lambda v:(v[0],614.5,v[1]))(FL.vxz(2.6,-5,1)),)) if 0 else T3(FL.vxz(3.,-5,1)[0],615.5,FL.vxz(3.,-5,1)[1]),kopf=T3(FL.gst(600.)[0]+.5,600.,FL.gst(600.)[1]-1.3),draht=T3(FL.gst(594.)[0],594.,FL.gst(594.)[1]),ruder=T3(FL.vxz(45,-1,1)[0],612,FL.vxz(45,-1,1)[1]),flosse=T3(FL.vxz(45,-2,1)[0],588,FL.vxz(45,-2,1)[1]),rohr=T3(0,560,FL.fz(560)-FL.fh(560)/2),aus=T3(FL.gst(584.)[0]+.3,584.,FL.gst(584.)[1])))
def rumpf21():
    s=reset(); x=0.; dx=[0,1.0]; 
    for i,(d,alt) in enumerate((("c4",False),)):
        B=bb(d); h=[bef.M(L(d,n)) for n in("rumpf_hinten","rumpf_vorn")]
        for m_,mm,cap in zip(h,(ko(),glas()),(mat("Kohleschnitt",(.13,.14,.16),.9),mat("GlasS",(.9,.85,.6),.9))):
            t=bef.Tm(m_.trim_by_plane([-1,0,0],0.).trim_by_plane([0,-1,0],-215)); o=ob(t,mm); o.data.materials.append(cap); c=t.triangles_center[:,0]>-1e-3
            for p,k in zip(o.data.polygons,c): p.material_index=int(k)
        for j in range(21,27):
            t=L(d,"zelle_21"); b=B[f"zelle_{j}"]; t.apply_translation(np.array([b[0],b[2],b[4]])-t.bounds[0]); ob(t,mat("Zelle",(.10,.42,.20),.35,0,.4),30)
        for n,mm in(("regler_1",mat("Regler",(.06,.20,.50),.4)),("scharfstecker_2",mat("Gelb",(.85,.62,.05),.5)),("motortraeger",mat('Traeger',(.03,.032,.036),.6)),("mutternplatte_5",hell()),("servobrett_0",hell()),("servo8_6",mat("Servo",(.25,.45,.75),.4))): 
            t=bef.lade(n); b=B[n]; t.apply_translation(np.array([b[0],b[2],b[4]])-t.bounds[0]); ob(t,mm)
    spinner(); motor(); grund(-1.2); z=(-.05,.62,-.05); stil(z); kamera((5.6,2.3,1.9),z,52); raus("rumpf21",W,H,sm)
    punkte("rumpf21",dict(akku=T3(11,-55,-15),regler=T3(10,-150,0),stecker=T3(8,-111,-20),motor=T3(18,-205,0),platte=T3(18,58,12),servo=T3(9,162,3),lippe=T3(0,-55,22)))
for n in q[2].split(","): {"a":anl,"r":rumpf21}[n]()
