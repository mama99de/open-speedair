import numpy as np, geo
from scipy.interpolate import PchipInterpolator as P
import os
OUT='/home/claude/cad-a68b/project%s/'%('_'+os.environ['RUMPF'] if os.environ.get('RUMPF') else '')
def f(v): 
    s=f"{v:.3f}".rstrip('0').rstrip('.'); return '0' if s in('-0','') else s
def pt(p): return '['+', '.join(f(c)+' mm' if f(c)!='0' else '0' for c in p)+']'
def lst(ps): return '['+', '.join(pt(p) for p in ps)+']'
def sew(secs): return 'sew(['+'['+',\n    '.join(lst(s) for s in secs)+']])'
def sewcut(secs,o=''): return 'cut(sew: ['+'['+',\n    '.join(lst(s) for s in secs)+']]'+o+')'
def write(name,title,mat,color,made,body,extra='',mass=None):
    fr='  frame ursprung = place(origin: [0, 0, 0], z: [0, 0, 1], x: [1, 0, 0])\n'
    s=f'partdown 3\npart "{title}" {{\n  material {mat}\n  color "{color}"\n  {made}\n'
    if mass: s+=f'  mass {mass} g\n'
    s+=extra+body.rstrip()+'\n'+fr+'}\n'
    open(OUT+name+'.part.txt','w').write(s)
class Wing:
    """Tragflaeche: Oberflaeche als Funktion"""
    def __init__(s,x,chord,yle,z,tw,foils,yref=0,flat=0):
        s.x=np.array(x,float);k='linear'
        mk=lambda v:P(s.x,v)
        s.c=lambda q:np.interp(q,s.x,chord);s.le=lambda q:np.interp(q,s.x,yle)
        s.zz=lambda q:np.interp(max(q-flat,0),s.x-0,z) if flat else np.interp(q,s.x,z)
        s.tw=lambda q:np.interp(q,s.x,tw);s.foils=foils;s.yref=yref
    def foil(s,q):
        i=np.clip(np.searchsorted(s.x,q,side='right')-1,0,len(s.x)-2);t=(q-s.x[i])/(s.x[i+1]-s.x[i]);t=np.clip(t,0,1)
        a,b=s.foils[i],s.foils[i+1]
        return a[0],a[1]*(1-t)+b[1]*t,a[2]*(1-t)+b[2]*t
    def zs(s,q,y):
        """Ober-/Unterseite bei x=q, y"""
        S,u,l=s.foil(abs(q));c=s.c(abs(q));le=s.le(abs(q));r=np.clip((np.asarray(y,float)-le)/c,0,1)
        g=np.sqrt(S);zu=np.interp(np.sqrt(r),g,u)*c;zl=np.interp(np.sqrt(r),g,l)*c
        dz=s.zz(abs(q))-(np.asarray(y,float)-s.yref)*np.tan(np.radians(s.tw(abs(q))))
        return zu+dz,zl+dz
    def shell(s,q,up,t,n=22,y1=None):
        """geschlossene Schleife einer Schale"""
        c=s.c(abs(q));le=s.le(abs(q));sf=1 if up else -1
        te=le+c if y1 is None else y1
        y=le+(te-le)*(1-np.cos(np.linspace(0,np.pi/2*1,n)))**1
        y=le+(te-le)*np.linspace(0,1,n)**1.8
        zu,zl=s.zs(q,y);zo=zu if up else zl;zm=(zu+zl)/2
        outer=np.c_[y,zo]
        d=np.gradient(outer,axis=0);nrm=np.c_[d[:,1],-d[:,0]]*sf;nrm/=np.linalg.norm(nrm,axis=1)[:,None]
        nrm[0]=[1,0]
        inn=outer+nrm*t; inn[0]=[le+t,np.interp(le+t,y,zm)]
        inn[-1,0]=te
        zu2,zl2=s.zs(q,inn[:,0]);m=(zu2+zl2)/2
        inn[:,1]=np.maximum(inn[:,1],m+.01) if up else np.minimum(inn[:,1],m-.01)
        inn[:,0]=np.maximum.accumulate(inn[:,0])
        o=outer[::-1]                         # TE->LE aussen
        L=[o[0],*o,o[-1],inn[0],*inn,inn[-1],o[0]]
        L=[o[0],o[0],*o[1:],o[-1],inn[0],*inn,inn[-1],o[0]]
        if not up: L=[L[0]]+L[::-1][:-1]
        return [[q,a,b] for a,b in L]
    def wedge(s,q,y0,n=9,t=0,back=None):
        """Ruderquerschnitt ab y0 bis Hinterkante; t: Innenversatz"""
        te=s.le(abs(q))+s.c(abs(q)) if back is None else back
        y=np.linspace(y0,te,n);zu,zl=s.zs(q,y)
        if t: zu,zl=zu-t,zl+t
        if t: 
            m=(zu+zl)/2;zu=np.maximum(zu,m+.15);zl=np.minimum(zl,m-.15)
        u=np.c_[y,zu];l=np.c_[y,zl]
        L=[u[-1],u[-1],*u[::-1][1:],u[0],l[0],*l,l[-1],u[-1]]
        return [[q,a,b] for a,b in L]
def slab_yz(pts): # Polygon auf yz
    return 'polygon(['+', '.join(f'[{f(a)} mm, {f(b)} mm]' for a,b in pts)+'])'
