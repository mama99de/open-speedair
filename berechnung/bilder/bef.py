# gemeinsame Geometrie fuer Befestigungsbilder: CAD-Netze in Einbaulage, Lippe als Verstaerkung
import sys,re,numpy as np,trimesh,manifold3d as m3
sys.path.insert(0,"/home/claude/formen-a68b"); from flaeche import *
C="/tmp/cadm/";R_="/home/claude/render/mesh/"
BOX={}
for l in open("/home/claude/render/bodies_ok.txt"):
    q=re.match(r'\d*:?\s*"([^"]+)": about x ([-\d.]+)\.\.([-\d.]+), y ([-\d.]+)\.\.([-\d.]+), z ([-\d.]+)\.\.([-\d.]+)',l)
    if q: BOX[q[1]]=[float(v) for v in q.groups()[1:]]
def lade(n):
    import os
    neu=os.path.exists(C+n+".stl"); t=trimesh.load((C if neu else R_)+n+".stl"); t.merge_vertices()
    if neu:
        if n.startswith(("fluegel","klappe")): t.apply_translation([0,0,17.8])
    else: b=BOX[n]; t.apply_translation(np.array([b[0],b[2],b[4]])-t.bounds[0])
    return t
def M(t): return m3.Manifold(m3.Mesh(np.asarray(t.vertices,np.float32),np.asarray(t.faces,np.uint32)))
def Tm(m): q=m.to_mesh(); return trimesh.Trimesh(q.vert_properties[:,:3],q.tri_verts,process=False)
def lippe():
    # Verstaerkung unter der Rumpfhaut, 40 mm breit, laeuft nach vorn aus, formt die Fluegelnase ab
    ys=np.linspace(-80,-38.3,60); xs=np.linspace(-20,20,41); O=[];U=[]
    for y in ys:
        n=float(fn(y)); w=fw(y)/2-.55; h=fh(y)/2-.55; zt=fz(y)+h*(1-np.minimum(abs(xs)/w,1)**n)**(1/n); t=np.interp(y,[-80,-58,-46,-38],[.15,2.,4.6,4.6])
        O.append(zt-.02); U.append(zt-t)
    O=np.array(O);U=np.array(U); ny,nx=O.shape; X,Y=np.meshgrid(xs,ys); V=np.r_[np.c_[X.ravel(),Y.ravel(),O.ravel()],np.c_[X.ravel(),Y.ravel(),U.ravel()]]; k=ny*nx; F=[]
    i=lambda a,b:a*nx+b
    for a in range(ny-1):
        for b in range(nx-1): F+=[[i(a,b),i(a,b+1),i(a+1,b+1)],[i(a,b),i(a+1,b+1),i(a+1,b)],[k+i(a,b),k+i(a+1,b+1),k+i(a,b+1)],[k+i(a,b),k+i(a+1,b),k+i(a+1,b+1)]]
    R=[i(0,b) for b in range(nx)]+[i(a,nx-1) for a in range(1,ny)]+[i(ny-1,b) for b in range(nx-2,-1,-1)]+[i(a,0) for a in range(ny-2,0,-1)]
    for p,q in zip(R,R[1:]+R[:1]): F+=[[p,k+p,q],[q,k+p,k+q]]
    t=trimesh.Trimesh(V,F); t.fix_normals(); t.merge_vertices(); m=M(t)
    # Fluegel abziehen (voller Koerper)
    r=(1-np.cos(np.linspace(0,np.pi,81)))/2; P=[]
    zu,zl=wing(0,r); pol=np.r_[np.c_[le(0)+r*chord(0),zu+17.8+.05],np.c_[le(0)+r*chord(0),zl+17.8-.05][::-1][1:]]
    cs=m3.CrossSection([(pol if np.dot(pol[:,0],np.roll(pol[:,1],-1))>np.dot(pol[:,1],np.roll(pol[:,0],-1)) else pol[::-1]).astype(np.float32)]); w=m3.Manifold.extrude(cs,60).transform(np.array([[0,0,1,-30],[1,0,0,0],[0,1,0,0]],float))
    # unterhalb der Profilsehne weg
    m=m-w-m3.Manifold.cube([60,30,40]).translate([-30,-46.0,17.8-40]); c=sorted(m.decompose(),key=lambda q:-q.volume()); return Tm(c[0])
if __name__=="__main__":
    t=lippe(); print("Lippe",t.bounds.round(1).tolist(),t.is_watertight,round(t.volume))
    h=lade("rumpf_hinten")
    for x in(0.01,11.):
        s=h.section(plane_origin=[x,0,0],plane_normal=[1,0,0]); v=s.vertices; q=v[(v[:,1]>-70)&(v[:,1]<120)]; print(x,"Ausschnittkanten:",[ (round(a,1),round(b,1)) for _,a,b in q if b>5][:0], q[(q[:,2]>0)][:,1].min(), sorted({round(float(a)) for a in q[q[:,2]>5][:,1]})[:20],sorted({round(float(a)) for a in q[q[:,2]>5][:,1]})[-12:])
    for y in(-42,-22,10,58,80): 
        s=h.section(plane_origin=[0,y,0],plane_normal=[0,1,0]); print(y,"oberste z",s.vertices[:,2].max().round(2),"x dort",abs(s.vertices[s.vertices[:,2]>s.vertices[:,2].max()-.3][:,0]).round(1).tolist()[:4], "Fluegel unten",float(wing(0,np.array([(y-le(0))/chord(0)]))[1][0]+17.8), "oben",float(wing(0,np.array([(y-le(0))/chord(0)]))[0][0]+17.8),"Rumpf oben",float(fz(y)+fh(y)/2))
