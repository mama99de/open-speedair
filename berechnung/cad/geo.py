"""Geometrie aus geometrie.json (oder Vorlaeufig). mm, Nase -Y, x Spannweite, z hoch."""
import json,os,numpy as np
from scipy.interpolate import PchipInterpolator as P
import os
J='/home/claude/aero-a68b/geometrie%s.json'%('_'+os.environ['RUMPF'] if os.environ.get('RUMPF') else '')
def naca(t,m,p=.4,te=.004,n=81):
    s=(1-np.cos(np.linspace(0,np.pi,n)))/2
    yt=5*t*(.2969*np.sqrt(s)-.126*s-.3516*s**2+.2843*s**3-.1036*s**4)+te/2*s
    c=np.where(s<p,m/p**2*(2*p*s-s*s),m/(1-p)**2*(1-2*p+2*p*s-s*s))
    return s,c+yt,c-yt
def split(xy):
    xy=np.array(xy,float);i=xy[:,0].argmin()
    u=xy[:i+1][::-1];l=xy[i:]
    x0=xy[i,0];c=max(u[-1,0],l[-1,0])-x0
    def f(a):
        s=(a[:,0]-x0)/c;_,k=np.unique(np.round(s,7),return_index=True);return P(np.sqrt(s[k].clip(0,1)),a[k,1]/c)
    fu,fl=f(u),f(l);s=(1-np.cos(np.linspace(0,np.pi,81)))/2
    return s,fu(np.sqrt(s)),fl(np.sqrt(s))
class Geo:
    pass
def load():
    g=Geo()
    d=json.load(open(J)) if os.path.exists(J) else None
    if d is None or os.environ.get('V0'):
        g.src='v0';X=[0,300,600,780,830,850]
        g.wx=X;g.chord=[180,172,148,118,92,60];
        g.xh=0.75
        hy=0.45*180
        g.yle=[0.75*0+(-.3*180)+0 for _ in X]
        # gerade Scharnierlinie bei y=+80
        g.yle=[80-.75*c for c in g.chord]
        g.z=[0,300*.026,600*.026,780*.026,830*.026,850*.026];g.tw=[0,0,-.4,-.8,-1,-1]
        a=naca(.088,.016);b=naca(.08,.014);g.foils=[a,a,b,b,b,b]
    else:
        g.d=d
        from adapter import adapt
        adapt(g,d)
    return g
