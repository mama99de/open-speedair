import sys; from kraft import *; import pickle,matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from matplotlib.collections import PolyCollection; from matplotlib.colors import ListedColormap; from scipy.spatial import cKDTree
from matplotlib import font_manager; import glob as g_
plt.rcParams["font.family"]=["Inter","DejaVu Sans"]
INK="#14171c"; GR="#6b727c"
def lade2(fall,ordner):
    out=[]
    for P in sorted(g_.glob(fall+"/processor[0-9]")):
        m=netz(P)
        for n,w in(("p",1),("U",3),("nut",1)): m[n],m[n+"_b"]=feld(f"{ordner}/{os.path.basename(P)}/{n}",w,m["B"])
        out.append(m)
    return out
def polys(m,st,nf,ax): 
    fi,fl,X=m["fi"],m["fl"],m["X"]; return [X[fl[fi[i]:fi[i+1]]][:,ax]*1e3 for i in range(st,st+nf)]
def flaechen(o,ax,blick,V):
    Q=[];C=[];Z=[]; q=.5*V*V; b=np.array(blick,float)
    for m in o:
        for n,(nf,st) in m["B"].items():
            if nf and n.startswith(("wing","tail","hull","motor")):
                s=slice(st,st+nf); S=m["S"][s]; v=-(S@b)>0  # Normale zeigt aus dem Gebiet in den Koerper
                P=polys(m,st,nf,ax); cp=m["p"][m["own"][s]]/q; z=m["C"][s]@b
                for i in np.where(v)[0]: Q.append(P[i]); C.append(cp[i]); Z.append(z[i])
    k=np.argsort(Z); return [Q[i] for i in k],np.array(C)[k]
def symebene(o,V):
    Q=[];C=[]
    for m in o:
        nf,st=m["B"]["sym"]; c=m["C"][st:st+nf]*1e3; k=(c[:,1]>-420)&(c[:,1]<820)&(abs(c[:,2])<230); P=polys(m,st,nf,[1,2]); u=np.linalg.norm(m["U"][m["own"][st:st+nf]],axis=1)/V
        for i in np.where(k)[0]: Q.append(P[i]); C.append(u[i])
    return Q,np.array(C)
def ebene_y(o,y,V,x,z):
    CC=np.vstack([m["CC"] for m in o]); U=np.vstack([m["U"] for m in o]); p=np.concatenate([m["p"] for m in o]); k=abs(CC[:,1]-y)<.03; T=cKDTree(CC[k]); Xg,Zg=np.meshgrid(x,z); d,i=T.query(np.c_[Xg.ravel(),0*Xg.ravel()+y,Zg.ravel()]); pt=(p[k]+.5*(U[k]**2).sum(1))/(.5*V*V); return pt[i].reshape(Xg.shape)
