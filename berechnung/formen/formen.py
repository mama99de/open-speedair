from flaeche import *; import trimesh,manifold3d as m3,sys,os,json
def solid(xs,rows,back):
    """xs: Schichtkoordinate; rows[i]=(N,2) Kontur (a,b) der Formoberflaeche; back[i]: b der Rueckseite. Koerper a/b/x, Material bei b<Kontur"""
    n=len(rows[0]); V=[];Fa=[]
    for x,q,bk in zip(xs,rows,back):
        V+= [(x,a,b) for a,b in q]+[(x,a,bk+0*a) for a,_ in q]
    N=2*n; idx=lambda i,j,k:i*N+j+k*n
    for i in range(len(xs)-1):
        for j in range(n-1):
            a,b,c,d=idx(i,j,0),idx(i,j+1,0),idx(i+1,j+1,0),idx(i+1,j,0); Fa+=[(a,c,b),(a,d,c)]
            a,b,c,d=idx(i,j,1),idx(i,j+1,1),idx(i+1,j+1,1),idx(i+1,j,1); Fa+=[(a,b,c),(a,c,d)]
        for j,s in ((0,1),(n-1,-1)):
            a,b,c,d=idx(i,j,0),idx(i+1,j,0),idx(i+1,j,1),idx(i,j,1); Fa+=[(a,b,c),(a,c,d)][::1] if s<0 else [(a,c,b),(a,d,c)]
    for i,s in ((0,1),(len(xs)-1,-1)):
        for j in range(n-1):
            a,b,c,d=idx(i,j,0),idx(i,j+1,0),idx(i,j+1,1),idx(i,j,1); Fa+=[(a,b,c),(a,c,d)] if s>0 else [(a,c,b),(a,d,c)]
    t=trimesh.Trimesh(np.array(V),np.array(Fa),process=False)
    if t.volume<0: t.invert()
    M=m3.Manifold(m3.Mesh(np.asarray(t.vertices,np.float32),np.asarray(t.faces,np.uint32)))
    if M.status()!=m3.Error.NoError: raise RuntimeError(str(M.status()))
    return M
def cyl(p0,p1,d,seg=40):
    p0,p1=np.array(p0,float),np.array(p1,float); v=p1-p0; L=np.linalg.norm(v); T=trimesh.geometry.align_vectors([0,0,1],v/L); T[:3,3]=p0
    return m3.Manifold.cylinder(L,d/2,d/2,seg).transform(T[:3])
def box(c,s): return m3.Manifold.cube(s,True).translate(list(map(float,c)))
def save(M,name,up=None):
    """up: 3x3-Matrix fuer Drucklage"""
    g=M.to_mesh(); t=trimesh.Trimesh(np.array(g.vert_properties)[:,:3],np.array(g.tri_verts),process=False)
    if up is not None: t.vertices=t.vertices@np.array(up,float).T
    if np.linalg.det(np.array(up if up is not None else np.eye(3)))<0: t.invert()
    t.vertices-=t.bounds[0]; t.export(f"stl/{name}.stl"); return t
REP=[]
def rep(name,t):
    q=trimesh.load(f"stl/{name}.stl"); e=q.extents; ok=q.is_watertight and max(e)<=245.01; REP.append(dict(name=name,mm=[round(float(v),1) for v in e],dicht=bool(q.is_watertight),passt=bool(max(e)<=245.01),koerper=int(q.body_count),volumen_cm3=round(float(q.volume)/1e3,1))); print(REP[-1],flush=True)
UPX=[[0,1,0],[0,0,1],[1,0,0]]  # x -> Druckhoehe
# ---------- Fluegel ----------
YV,YHI=-70.,109.; EDGE=[-825.,-589.3,-353.6,-117.9,117.9,353.6,589.3,825.]; H=27.
def wrow(x,up):
    ax=min(abs(x),TIP); r=(1-np.cos(np.linspace(0,np.pi,81)))/2; r[0],r[-1]=0,1
    zu,zl=wing(ax,r); L,Te=le(ax),te(ax); d=dih(ax) if abs(x)<=TIP else dih(x); 
    if abs(x)>TIP: zu=zl=np.full(81,d)
    zmL=d+0*zu[0]; mid=(zu[-1]+zl[-1])/2; nose=(zu[0]+zl[0])/2
    z=zu if up else zl; y=L+r*(Te-L); 
    f=np.linspace(YV,L,6)[:-1]; b=np.linspace(Te,YHI,6)
    zf=np.interp(f,[YV,L],[nose,nose]); zb=np.full(6,mid)
    y=np.r_[f,y,b[0]+1e-3,b[1:]]; z=np.r_[zf,z,mid,zb[1:]]; z[5]=nose
    return y,z,d
def wingseg(k,up):
    a,b=EDGE[k],EDGE[k+1]; xs=set(np.linspace(a,b,31))|{v*s for v in SX for s in (1,-1) if a<v*s<b}|{v for v in (-30,30) if a<v<b}
    if b>TIP: xs|={TIP,TIP+.02}
    if a<-TIP: xs|={-TIP,-TIP-.02}
    xs=sorted(xs); s=1 if up else -1; rows=[];bk=[]
    for x in xs:
        y,z,d=wrow(x,up); rows.append(np.c_[y,-s*z]); bk.append(-s*d-H)   # Form oben: Material oberhalb -> gespiegelt in b
    M=solid(xs,rows,bk); zc=lambda x:-s*dih(x)
    tool=[]
    # Schrauben M5 und Passstifte 6 mm durch beide Haelften
    for x in np.linspace(a+22,b-22,4):
        for y in (YV+10,YHI-10): tool.append(cyl((x,y,zc(x)-H-1),(x,y,zc(x)+5),5.4))
    xm=(a+b)/2
    for y in (YV+10,YHI-10): tool.append(cyl((xm,y,zc(xm)-12),(xm,y,zc(xm)+5),6.1))
    # Segmentstoss: 2 Stifte 8 mm, 2 Schrauben M5 mit Taschen von der Rueckseite
    for e,dr in ((a,1),(b,-1)):
        if abs(e)>820: continue
        for y in (-42,64): tool.append(cyl((e-dr,y,zc(e)-17),(e+dr*21,y,zc(e)-17),8.15))
        for y in (-8,32): 
            tool.append(cyl((e-dr,y,zc(e)-19),(e+dr*30,y,zc(e)-19),5.4)); tool.append(box((e+dr*19,y,zc(e)-H+3.5),(16,14,2*10.0)))
    M=M-m3.Manifold.batch_boolean(tool,m3.OpType.Add); return M,s
def allwing():
    for up in (True,False):
        for k in range(7):
            M,s=wingseg(k,up); n=f"fluegel_{'oben' if up else 'unten'}_{k+1}"; 
            U=[[0,1,0],[0,0,1],[1,0,0]]; 
            if up: U=[[0,1,0],[0,0,1],[1,0,0]]
            # Rueckspiegelung: b=-s*z ; Aufbau links/rechts bleibt richtig, wenn fuer oben z=-b gesetzt wird
            if up: U=np.array([[0,1,0],[0,0,-1],[1,0,0]]); 
            save(M,n,U); rep(n,None); np.save(f"stl/.{n}.npy",0) if False else None
# ---------- Rumpf ----------
Y0R=float(R[0,0]); YE=list(np.linspace(-200,658,5)); YE[4]=685.; YR=640.; DS=10.; ZF=52.   # Segmentstoesse fest, Stirnwand der Form 12 mm dick
def frow(y,side,fein=False):
    q=min(max(y,Y0R),640); th=np.linspace(-np.pi/2,np.pi/2,241 if fein else 73); t=np.sin(th); w,z=hull(q,t); 
    if fein: w=np.maximum(w,ansatz_x(q,z)); w[0]=w[-1]=0
    if y<Y0R: w=0*w
    if y>YR:              # hinter dem Rumpfende: runder Kanal 10 mm fuer den Schlauch zum Aufblasen, 8 mm weicher Uebergang
        k=min((y-YR)/8,1); k=k*k*(3-2*k); zm=float(fz(YR)); w=w+(DS/2*np.cos(th)-w)*k; z=z+(zm+DS/2*t-z)*k; w[0]=w[-1]=0
    zc=float(fz(q)); lo=np.linspace(zc-ZF,z[0],6)[:-1]; hi=np.linspace(z[-1],zc+ZF,6)[1:]
    return np.r_[lo,z,hi],np.r_[0*lo,w,0*hi]
def fusseg(k,side):
    a,b=YE[k],YE[k+1]; ys=set(np.linspace(a,b,35))|{v for v in R[:,0] if a<v<b}; fein=k==3
    if fein: v0,v1=VY+tl(0),VY+tl(0)+tc(0); ys=[v for v in ys if not v0-.6<v<v1+.6]+list(np.linspace(v0,v0+8,33))+list(np.linspace(v0+8,v1,80))[1:]+[v0-.02,v1+.02]
    ys=set(ys)
    if a<Y0R: ys|={Y0R-.02,Y0R}
    if b>YR: ys|=set(YR+np.linspace(0,8,17))
    ys=sorted(ys); rows=[];HF=38.; 
    for y in ys: z,w=frow(y,side,fein); rows.append(np.c_[z,-w])
    M=solid(ys,rows,[-HF]*len(ys)); zc=lambda y:float(fz(min(max(y,Y0R),640))); tool=[]
    for y in np.linspace(a+28,b-28,4):
        for s in (1,-1): tool.append(cyl((y,zc(y)+s*42,-HF-1),(y,zc(y)+s*42,5),5.4))
    ym=(a+b)/2
    for s in (1,-1): tool.append(cyl((ym,zc(ym)+s*42,-12),(ym,zc(ym)+s*42,5),6.1))
    for e,dr in ((a,1),(b,-1)):
        if e<Y0R-10 or e>650: continue
        vs=24 if VARIANTE and abs(e-YE[1])<1 else 12   # breiter Rumpf: Schrauben weiter aussen, sonst zu wenig Wand
        for s in (1,-1):
            tool.append(cyl((e-dr,zc(e)+s*34,-20),(e+dr*21,zc(e)+s*34,-20),8.15)); tool.append(cyl((e-dr,zc(e)+s*vs,-32),(e+dr*30,zc(e)+s*vs,-32),5.4)); tool.append(box((e+dr*19,zc(e)+s*vs,-HF+2),(16,13,18)))
    if k==0:   # Stirnwand: vier Loecher M3, gewachste Schrauben halten dort beim Laminieren den Motorspant
        for s in (1,-1): tool.append(cyl((-201,-3+s*9.5*2**-.5,-9.5*2**-.5),(Y0R+1,-3+s*9.5*2**-.5,-9.5*2**-.5),3.1))
    return M-m3.Manifold.batch_boolean(tool,m3.OpType.Add)
def allfus():
    for side in ("rechts","links"):
        for k in range(4):
            M=fusseg(k,side); n=f"rumpf_{side}_{k+1}"; U=np.array([[0,1,0],[0,0,1],[1,0,0]]) if side=="rechts" else np.array([[0,1,0],[0,0,-1],[1,0,0]])
            save(M,n,U); rep(n,None)
# ---------- Leitwerk (symmetrisches Profil: ein Formpaar fuer links und rechts) ----------
def tailmold():
    bt=T["halbspannweite"]; a,b=-20.,bt+20; xs=sorted(set(np.linspace(a,b,41))|{0.,-.02,float(bt),bt+.02}|set(map(float,TS[:,0]))); rows=[]
    for x in xs:
        s=min(max(x,0),bt); r=(1-np.cos(np.linspace(0,np.pi,61)))/2; y,z=tail(s,r); z=z.copy()
        if x<0 or x>bt: z*=0
        z[0]=0
        f=np.linspace(-46,y[0],5)[:-1]; h=np.linspace(y[-1]+1e-3,82,5); rows.append(np.c_[np.r_[f,y,h],-np.r_[0*f,z,0*h]])
    HT=18.; M=solid(xs,rows,[-HT]*len(xs)); tool=[]
    for x in np.linspace(a+10,b-10,4):
        for y in (-37,73): tool.append(cyl((x,y,-HT-1),(x,y,5),5.4))
    for y in (-37,73): tool.append(cyl(((a+b)/2,y,-11),((a+b)/2,y,5),6.1))
    M=M-m3.Manifold.batch_boolean(tool,m3.OpType.Add)
    save(M,"leitwerk_A",np.array([[0,1,0],[0,0,1],[1,0,0]])); rep("leitwerk_A",None); save(M,"leitwerk_B",np.array([[0,1,0],[0,0,-1],[1,0,0]])); rep("leitwerk_B",None)
# ---------- Rueckendeckel: Kappe ueber Akku und Fluegel ----------
YD=(-150.,110.); 
def deckel():
    segs=[(-172.,-20.),(-20.,132.)]; WX=20.
    for k,(a,b) in enumerate(segs):
        ys=sorted(set(np.linspace(a,b,31))|{v for v in R[:,0] if a<v<b}); rows=[]; x=np.linspace(-WX-24,WX+24,97)
        for y in ys:
            n=fn(y); w=fw(y)/2; t=(1-np.minimum(np.abs(x)/w,1)**n)**(1/n); z=fz(y)+t*fh(y)/2; 
            zk=fz(y)+(1-(min(WX/w,1))**n)**(1/n)*fh(y)/2; sl=np.where(np.abs(x)>WX,zk-(np.abs(x)-WX)*.35,z); rows.append(np.c_[x,-sl])
        M=solid(ys,rows,[-42.]*len(ys)); tool=[]
        e,dr=(b,-1) if k==0 else (a,1)
        for s in (1,-1): tool+= [cyl((e-dr,s*33,-33),(e+dr*21,s*33,-33),8.15),cyl((e-dr,s*14,-36),(e+dr*30,s*14,-36),5.4),box((e+dr*19,s*14,-42),(16,13,14))]
        M=M-m3.Manifold.batch_boolean(tool,m3.OpType.Add); n=f"deckel_{k+1}"; save(M,n,np.array([[0,1,0],[0,0,-1],[1,0,0]])); rep(n,None)
if __name__=="__main__":
    allwing(); allfus(); tailmold(); json.dump(REP,open("pruefung.json","w"),indent=1)
    print("alle dicht:",all(r["dicht"] for r in REP),"alle passen:",all(r["passt"] for r in REP),"ein Koerper:",all(r["koerper"]==1 for r in REP),"Volumen L",sum(r["volumen_cm3"] for r in REP)/1e3)
