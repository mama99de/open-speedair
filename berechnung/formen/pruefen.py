import trimesh,numpy as np,json,glob
from flaeche import G,SX,SC,SF,R,dih,SL
from scipy.spatial import cKDTree
out={}
raw={k:np.array(v,float) for k,v in G["foils"].items()}
def sec(x): # unabhaengig: Rohkoordinaten, linear, ohne Spline
    ax=abs(x); i=min(np.searchsorted(SX,ax,side="right")-1,len(SX)-2); t=(ax-SX[i])/(SX[i+1]-SX[i]); c=np.interp(ax,SX,SC)
    P=raw[SF[i]]*(1-t)+raw[SF[i+1]]*t; return np.c_[P[:,0]*c+np.interp(ax,SX,SL),P[:,1]*c+dih(ax)],P[:,0].argmin()
def dense(P,n=4000): s=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]; u=np.linspace(0,s[-1],n); return np.c_[np.interp(u,s,P[:,0]),np.interp(u,s,P[:,1])]
E=[-825.,-589.3,-353.6,-117.9,117.9,353.6,589.3,825.]; mx=0; al=[]
rng=np.random.default_rng(1)
for up in ("oben","unten"):
    for k in range(7):
        t=trimesh.load(f"stl/fluegel_{up}_{k+1}.stl"); a=max(E[k],-799);b=min(E[k+1],799)
        n=t.face_normals; # Entformen: Hoehlung muss von der Trennebene aus sichtbar sein
        for x in rng.uniform(a,b,6):
            s=t.section(plane_origin=[0,0,x-E[k]+1e-4],plane_normal=[0,0,1]); 
            P,i=sec(x); P=P[:i+1] if up=="oben" else P[i:]; D=dense(P[(P[:,0]>P[:,0].min()+.0)])
            # Lage im STL: y verschoben um YV=-70, z um Rueckseite -> per Trennebene ausrichten
            pts=np.vstack([dense(e.discrete(s.vertices)[:,:2]) if hasattr(e,"discrete") else 0 for e in s.entities]); 
            y=pts[:,0]-70.; z=pts[:,1]; z0=dz[(up,k)] if 'dz' in globals() and (up,k) in dz else None
            if z0 is None:
                # Versatz aus Geometrie: Rueckseite oben = max z = H+dih_max ; unten = min z
                H=27.; e=[abs(E[k]),abs(E[k+1])]; dm=[float(dih(v)) for v in e]+([0.] if k==3 else [])
                z0=(min(dm)-H) if up=="unten" else None
                if up=="oben": z0=(max(dm)+H)-t.extents[1]
            Q=np.c_[y,z+z0]; tr=cKDTree(Q); d,_=tr.query(D); al+=list(d[20:-20]); mx=max(mx,d[20:-20].max())
al=np.array(al); print("Fluegelform gegen Rohprofil: Mittel %.4f mm, 99 %% %.4f, max %.4f mm (%d Punkte)"%(al.mean(),np.percentile(al,99),al.max(),len(al)))
# Entformbarkeit: Strahlen von der Trennseite, erste getroffene Flaeche muss alle Oberflaechenpunkte der Hoehlung sein
bad=0;tot=0
for f in sorted(glob.glob("stl/*.stl")):
    t=trimesh.load(f); nm=f[4:-4]; d=np.array([0,1.,0]) if ("unten" in nm or "rechts" in nm or nm=="leitwerk_A") else np.array([0,-1.,0])
    c=t.triangles_center; ang=t.face_normals@d; 
    # Flaechen der Formseite: nach aussen Richtung d, nicht Bohrungen
    m=(ang>1e-3)&(t.area_faces>.02); p=c[m]+d*1e-3; hit=t.ray.intersects_any(p,np.tile(d,(len(p),1))); ar=t.area_faces[m]; tot+=ar.sum(); bad+=ar[hit].sum()
print("Flaeche mit Hinterschnitt (inkl. Bohrungen/Taschen, die nichts mit dem Laminat zu tun haben): %.2f %%"%(100*bad/tot))
