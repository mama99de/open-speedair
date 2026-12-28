"""Geschlossene Aussenhaut (halbes Modell) fuer die 3D-Stroemung. Aufruf: [RUMPF=21700] python3 geo3d.py ziel.  Meter; Anstroemung +y, z oben, x Spannweite."""
import sys,os,numpy as np; sys.path.insert(0,"/home/claude/formen-a68b")
import flaeche as f, manifold3d as m3
ziel=sys.argv[1]; os.makedirs(ziel,exist_ok=True); ZW=17.8
def loft(R):  # R: (n Ringe, m Punkte, 3), geschlossene Ringe, Deckel als Faecher
    n,m,_=R.shape; V=np.vstack([R.reshape(-1,3),R[0].mean(0),R[-1].mean(0)]); T=[]
    for i in range(n-1):
        a=i*m+np.arange(m); b=i*m+(np.arange(m)+1)%m; T+=[np.c_[a,b,b+m],np.c_[a,b+m,a+m]]
    a=np.arange(m); b=(a+1)%m; T+=[np.c_[b,a,0*a+n*m],np.c_[a+(n-1)*m,b+(n-1)*m,0*a+n*m+1]]
    T=np.vstack(T).astype(np.uint32); M=m3.Manifold(m3.Mesh(V.astype(np.float32),T))
    if M.volume()<0: M=m3.Manifold(m3.Mesh(V.astype(np.float32),T[:,::-1].copy()))
    assert M.status()==m3.Error.NoError and M.volume()>0,(M.status(),M.volume()); return M
q=np.linspace(0,np.pi,111); r=(1-np.cos(q))/2; r=r**1.0
def fring(zu,zl,ys): return np.r_[ys[::-1],ys[1:]],np.r_[zu[::-1],zl[1:]]
xs=np.unique(np.r_[np.linspace(-20,680,141),np.linspace(680,799.9,121)]); W=[]
for x in xs:
    zu,zl=f.wing(x,r); y=f.le(x)+r*f.chord(x); yy,zz=fring(zu,zl,y); W.append(np.c_[0*yy+x,yy,zz+ZW])
wing=loft(np.array(W))
ss=np.unique(np.r_[-2.5,np.linspace(-2,140,72),np.linspace(140,164.9,60)]); Q=[]
for s in ss:
    y,h=f.tail(max(s,0),r); yy=np.r_[y[::-1],y[1:]]+f.VY; n=np.r_[h[::-1],-h[1:]]; x,z=f.vxz(s,n); Q.append(np.c_[x,yy,z])
tail=loft(np.array(Q))
t=np.linspace(0,2*np.pi,121)[:-1]; H=[]
for y in np.unique(np.r_[np.r_[-188,-187.8,-187.6,-187.3,-187,-186.5,-186,-185,-184],np.linspace(-182,240,170),np.linspace(240,640,90)]):
    n=float(f.fn(y)); c,s=np.cos(t),np.sin(t); H.append(np.c_[f.fw(y)/2*np.sign(c)*abs(c)**(2/n),0*c+y,f.fz(y)+f.fh(y)/2*np.sign(s)*abs(s)**(2/n)])
hull=loft(np.array(H))
def rot(P):
    P=np.array(P,float); return loft(np.array([np.c_[max(a,.05)*np.cos(t),0*t+y,max(a,.05)*np.sin(t)-3] for y,a in P]))
sp=[[-264,.05],[-263.6,1.7],[-262.6,3.6],[-256,8.6],[-245.5,13.6],[-233.5,17.4],[-221.5,18.9],[-220,18.9]]
from scipy.interpolate import PchipInterpolator as Pc
a=np.array(sp); yy=np.linspace(0,1,40)**2*43.9-264; sp=[[y,float(np.sqrt(max(Pc(a[:,0],a[:,1]**2)(y),0)))] for y in yy]
motor=rot(sp+[[-219.9,18.9],[-219.8,18.6],[-187.5,18.6]])   # Motor direkt am Rumpf, der 2,5 mm schmale Drehspalt ist geschlossen
keep=m3.Manifold.cube([2000,3000,2000]).translate([-10,-1500,-1000])
parts=[("wing",wing),("tail",tail),("hull",hull),("motor",motor)]; ids={}
U=None
for n,p in parts: p=p.as_original(); ids[p.original_id()]=n; U=p if U is None else U+p
cut=keep.as_original(); ids[cut.original_id()]="sym"; U=U^cut
G=U.to_mesh(); V=np.array(G.vert_properties)[:,:3]; T=np.array(G.tri_verts); reg=np.empty(len(T),object); ri=list(G.run_index)
for k,o in enumerate(G.run_original_id): reg[ri[k]//3:ri[k+1]//3]=ids[o]
C=V[T].mean(1)
def frac(n): 
    if n=="wing": x=C[:,0]; return (C[:,1]-f.le(x))/f.chord(x)
    s=(C[:,0]-f.VX)*f.VC+(C[:,2]-f.VZ)*f.VS; s=np.clip(s,0,165); return (C[:,1]-f.VY-f.tl(s))/f.tc(s)
for n in ("wing","tail"):
    k=reg==n; q=frac(n); reg[k&(q<.03)]=n+"_le"; reg[k&(q>.985)]=n+"_te"
print("Volumen cm3",U.volume()/1e3,"Dreiecke",len(T),{n:int((reg==n).sum()) for n in set(reg)})
A=np.cross(V[T[:,1]]-V[T[:,0]],V[T[:,2]]-V[T[:,0]])/2
print("benetzt cm2 (halb)",{n:round(np.linalg.norm(A[reg==n],axis=1).sum()/100,1) for n in set(reg)})
with open(ziel+"/flieger.stl","w") as o:
    for n in sorted(set(reg)-{"sym"}):
        o.write("solid %s\n"%n)
        for t_,a_ in zip(T[reg==n],A[reg==n]):
            o.write("facet normal %g %g %g\nouter loop\n"%tuple(a_/max(np.linalg.norm(a_),1e-12))+"".join("vertex %.7g %.7g %.7g\n"%tuple(p/1000) for p in V[t_])+"endloop\nendfacet\n")
        o.write("endsolid %s\n"%n)
X=np.linspace(0,800,4001); c=f.chord(X); print("S m2",2*np.trapezoid(c,X)/1e6,"MAC mm",np.trapezoid(c*c,X)/np.trapezoid(c,X),"y_ac",np.trapezoid(c*(f.le(X)+c/4),X)/np.trapezoid(c,X))
