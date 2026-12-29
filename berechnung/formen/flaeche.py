"""Aussenflaechen aus geometrie.json (mm). Fluegel: zu,zl(x,y); Rumpf: halbe Breite x(y,z); Leitwerk"""
import json,numpy as np
from scipy.interpolate import PchipInterpolator as P
import os
VARIANTE=os.environ.get("RUMPF","")          # leer = 18650, "21700" = zweiter Rumpf
G=json.load(open("/home/claude/aero-a68b/geometrie%s.json"%("_"+VARIANTE if VARIANTE else "")))
class Foil:
    def __init__(s,xy):
        a=np.array(xy,float); i=a[:,0].argmin(); x0=a[i,0]; c=a[:,0].max()-x0; y0=a[i,1]
        f=lambda q:(np.sqrt(np.clip((q[:,0]-x0)/c,0,1)),q[:,1]/c)
        su,yu=f(a[:i+1][::-1]); sl,yl=f(a[i:]); k=np.r_[True,np.diff(su)>1e-9]; m=np.r_[True,np.diff(sl)>1e-9]
        s.u=P(su[k],yu[k]); s.l=P(sl[m],yl[m])
    def __call__(s,r): q=np.sqrt(np.clip(r,0,1)); return s.u(q),s.l(q)
F={k:Foil(v) for k,v in G["foils"].items()}
SX=np.array([s["x"] for s in G["sections"]]);SC=np.array([s["chord"] for s in G["sections"]]);SF=[s["foil"] for s in G["sections"]]
TIP=800.
def chord(x): return np.interp(np.abs(x),SX,SC)
def dih(x): return np.maximum(np.abs(x)-30,0)*np.tan(np.radians(2.0))
SL=np.array([s["y_le"] for s in G["sections"]])
def le(x): return np.interp(np.abs(x),SX,SL)
def te(x): return le(x)+chord(x)
def wing(x,r):
    """x Skalar, r Tiefenanteile -> zu,zl"""
    x=abs(x); i=min(max(np.searchsorted(SX,x,side="right")-1,0),len(SX)-2); t=min(max((x-SX[i])/(SX[i+1]-SX[i]),0),1); a=F[SF[i]](r); b=F[SF[i+1]](r); c=chord(x)
    return (a[0]*(1-t)+b[0]*t)*c+dih(x),(a[1]*(1-t)+b[1]*t)*c+dih(x)
R=np.array([[q["y"],q["breite"],q["hoehe"],q["z"]] for q in G["rumpf"]],float)
fw,fh,fz=[P(R[:,0],R[:,i]) for i in (1,2,3)]
Y1_=-94. if VARIANTE else -98.   # bis hierhin laeuft der Bogen der Nase
fn=lambda y:np.where(np.asarray(y)<Y1_,2.5-.5*np.clip((Y1_-np.asarray(y,float))/(Y1_+184),0,1)**2,np.interp(y,[-120,100,190,640],[2.5,2.5,2.1,2.0]))
def hull(y,t):
    """t in [-1,1] Hoehe relativ; -> halbe Breite, z"""
    n=fn(y); return fw(y)/2*(1-np.abs(t)**n)**(1/n),fz(y)+t*fh(y)/2
T=G["leitwerk"]
TS=np.array(T["sections"],float)
def tc(s): return np.interp(s,TS[:,0],TS[:,1])
def tl(s): return np.interp(s,TS[:,0],TS[:,2])
def tail(s,r): # s ab Wurzel; Profil symmetrisch; y relativ zur Viertellinie
    c=tc(s); return tl(s)+r*c,F["leitwerk"](r)[0]*c

# ---------- Leitwerkssteckung: Profilansatz (hoechstens 1 mm), V-Verbinder, Passstifte ----------
VA=np.radians(T["winkel"]); VC,VS=np.cos(VA),np.sin(VA); VX,VZ,VY=T["ansatz_x"],T["z"],T["y_viertel"]; VM=VZ-VX*VS/VC   # Hoehe, in der sich die Flossenmitten treffen = Rohrmitte
VB=6.; VL=38.; VD=3.; VW=(1.,11.); PY,PD,PS=20.,2.5,(-4.5,12.)    # Biegeradius Mitte, Armlaenge s, Dicke, Lage laengs; Stift: Lage, Durchmesser, von/bis s
def vxz(s,n,sg=1): return sg*(VX+s*VC-n*VS),VZ+s*VS+n*VC
def lwh(y,s=0.): # halbe Profildicke bei y (global)
    r=(np.asarray(y,float)-VY-tl(s))/tc(s); return np.where((r>=0)&(r<=1),F["leitwerk"](np.clip(np.atleast_1d(r),0,1))[0].reshape(np.shape(r))*tc(s),0.)
def _rs(y,n):
    s=np.linspace(-6,6,2401); x,z=vxz(s,n); p=float(fn(y)); q=(abs(x)/(fw(y)/2))**p+(abs(z-fz(y))/(fh(y)/2))**p; k=np.where(q<=1)[0]; return s[k[-1]]
_y=np.linspace(VY+tl(0)+3,VY+tl(0)+tc(0)-2,30); _h=np.array([min(_rs(v,n) for n in np.linspace(-float(lwh(v)),float(lwh(v)),9)) for v in _y]); _p=np.polyfit(_y,_h,1); _p[1]+=(_h-np.polyval(_p,_y)).min()+1.
def sf(y): return np.polyval(_p,y)      # Trennflaeche Ansatz/Flosse
def ansatz_x(y,z):
    """groesste Breite x des Ansatzes bei y,z (0 = kein Ansatz dort); zusammen mit dem Rohr ohne Hinterschnitt in x"""
    h=float(lwh(y)); z=np.asarray(z,float)
    if h<=.02: return 0*z
    e=float(sf(y)); n=np.maximum(-h,(z-VZ-e*VS)/VC); s=(z-VZ-n*VC)/VS; ok=(n<=h)&(s>=-4); return np.where(ok,VX+s*VC-n*VS,0.)
def vlinie(n=0.,L=VL,t=48): # Mittellinie des Verbinders, um n nach oben/innen versetzt
    w=np.linspace(-VA,VA,t); zc=VM+VB/VC; return np.array([vxz(L,n,-1)]+[((VB-n)*np.sin(q),zc-(VB-n)*np.cos(q)) for q in w]+[vxz(L,n,1)])
def einschub(L=VL,d=VD,sp=.1,n=110):
    """Vom V-Verbinder ueberstrichene Flaeche (x,z) beim seitlichen Einschieben von rechts nach links durch zwei Schlitze (Drehpunkte bei s=sp)"""
    from shapely.geometry import Polygon as SP,LineString,Point; from shapely.ops import unary_union; from shapely import affinity as af; from scipy.optimize import brentq
    C=LineString(vlinie(0,L,121)); G_=C.length; A,B=np.array(vxz(sp,0,-1)),np.array(vxz(sp,0,1)); c=np.hypot(*(B-A)); V=np.array(C.buffer(d/2,cap_style=2,join_style=1).exterior.coords); e=lambda u:np.array(C.interpolate(u).coords[0]); out=[]
    for u in np.linspace(0,C.project(Point(*A)),n):
        v=brentq(lambda v:np.hypot(*(e(v)-e(u)))-c,u+.5,min(u+2.2*c,G_)); p,q=e(u),e(v); th=-np.arctan2(*(q-p)[::-1]); R_=np.array([[np.cos(th),-np.sin(th)],[np.sin(th),np.cos(th)]]); out.append(SP((V-p)@R_.T+A))
    vor=[af.translate(out[0],k,0) for k in np.linspace(c+L,0,50)]; return vor+out
# ---------- Anlenkung der Leitwerksruder: Scharnier auf der Oberseite, Horn unten, Gestaenge tritt seitlich aus dem Rohr ----------
RY=611.05; HS_=(1.,2.5); HL=(RY,-8.); _hx,_hz=vxz(sum(HS_)/2,HL[1])     # Scharnierlinie y, Hornplatte s von/bis, Loch (y,n)
def gst(y): # Mitte des Gestaenges (x,z) rechts der Mitte
    y=np.asarray(y,float); g=np.tan(np.radians(12.)); yk=RY-(_hx-2.3)/g; d=9.  # weicher Uebergang um den Knick yk
    t=y-yk; x=2.3+g*np.where(t<-d,0,np.where(t>d,t,(t+d)**2/(4*d))); z=np.interp(y,[540,RY],[9.4,_hz]); return x,z
def horn2d():
    h=lambda y:float(lwh(y)); P=[(612.4,h(612.4)-.6),(622.,h(622.)-.6),(622.,-h(622.)),(619.5,-h(619.5)-.4),(613.3,-7.6)]
    P+=[(HL[0]+2.2*np.cos(q),HL[1]+2.2*np.sin(q)) for q in np.radians(np.linspace(-10,-200,16))]; return P+[(612.4,-h(612.4)-1.2)]
hs=lambda y:(np.asarray(y,float)-RY)*np.tan(np.radians(12.))*VC      # Hornplatte steht in Richtung des Gestaenges (rund 9 Grad)
