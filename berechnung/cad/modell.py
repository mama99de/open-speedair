import geo,numpy as np; from lib import *; g=geo.load(); import json
W=Wing(g.wx,g.chord,g.yle,g.z,g.tw,g.foils,0,flat=0); ZW=17.8
W.zz=lambda q:np.maximum(abs(q)-30,0)*np.tan(np.radians(2))
CF='"CFK" (density: 1500 kg/m3)'; GF='"GFK" (density: 1850 kg/m3)'
from hull import Hull
H=Hull(g.hull); YN,YE=g.hull[0][0],g.hull[-1][0]
SL=g.d["scharnierlinie"]; hy=lambda x:np.interp(x,[32,337,340,735],[SL["klappe"][0][1],SL["klappe"][1][1],SL["quer"][0][1],SL["quer"][1][1]])
XA=[728,746,760,770,777.6,784.8,790.4,794.4,797.2,799,800];xs=[30,120,220,330,440,530,620,672,704,728]; full=[-v for v in xs[::-1]]+xs
def kn(L):
    r=[]
    for v in L:
        r.append(v)
        if abs(v)==30: r.append(v)
    return r
def poly(name,pts,c,side='xy(80 mm)',depth=160,mir=True):
    P='polygon(['+', '.join(f'[{f(a)} mm, {f(b)} mm]' for a,b in pts)+'])'
    s=f'  // {c}\n  sketch {name}_plan on {side} {{ feld = {P} }}\n  {name} = cut({name}_plan, depth: {depth} mm)\n'
    return s+(f'  {name}_l = mirror({name}, across: yz)\n' if mir else '')
SV=[(110,23.5,9.3,16.8,8.,'klappe'),(356,20.,7.1,16.6,7.,'querruder')]
for up,nm,ti in ((True,'fluegel_oben','Flügelschale oben'),(False,'fluegel_unten','Flügelschale unten')):
    b='  // Kohleschale, einteilig aus der gedruckten Form\n  schale = '+sew([W.shell(v,up,.32) for v in kn(full)])+'\n'
    b+=poly('ruderfeld',[(32,hy(32)-.4),(337,hy(337)-.4),(727.4,hy(727.4)-.4),(760,hy(727.4)-.4),(760,140),(32,140)],'Platz für Wölbklappe und Querruder')
    if not up:
        for x_,b_,y_,t_,h_,n_ in SV: b+=poly('fenster_'+n_,[(x_-b_/2-.3,y_-.1),(x_+b_/2+.3,y_-.1),(x_+b_/2+.3,y_+t_+.3),(x_-b_/2-.3,y_+t_+.3)],'Öffnung für das Servo, Deckel 0,3 mm')
    b+='  // zwei Schrauben M4 hinten\n  sketch schrauben_plan on xy(80 mm) { loecher = repeat(circle(d: '+('8.4' if up else '4.4')+' mm), at: [[11 mm, 58 mm], [-11 mm, 58 mm]]) }\n  schrauben = cut(schrauben_plan)\n'
    write(nm,ti,CF,'#33363b','made by layup then grind',b)
def ruder(nm,ti,x0,x1,col):
    X=[x0]+[v for v in xs if x0+4<v<x1-4]+[x1]; S=[W.wedge(v,hy(v)) for v in X]
    write(nm,ti,CF,col,'made by layup then grind','  // Ruder, angeschlagen mit elastischem Scharnier\n  ruder = '+sew(S)+'\n')
ruder('klappe','Wölbklappe',32.5,336.5,'#33363b'); ruder('querruder','Querruder',340.5,727.4,'#e8571c')
b='  // laufende Schale, hier voll gezeichnet\n  bogen = '+sew([W.wedge(v,W.le(v),n=13) for v in XA])+'\n'
write('randbogen','Randbogen',CF,'#e8571c','made by layup then grind',b)
A0=40
def cap(x): q=abs(x)/800; return np.interp(abs(x),[0,800],[20,6]),max(3.3,A0*(1-q)**1.35)
cq=[30,120,220,330,440,530,620,672,704,722]; cx=kn([-v for v in cq[::-1]]+cq)
for up,nm,ti in ((True,'gurt_oben','Holmgurt oben'),(False,'gurt_unten','Holmgurt unten')):
    S=[]
    for v in cx:
        w,A=cap(v); t=A/w; y=np.array([-w/2,0,w/2]); zu,zl=W.zs(v,y); a=zu-.36 if up else zl+.36; b=a-t if up else a+t
        L=[(y[0],a[0])]*2+[(y[1],a[1])]+[(y[2],a[2])]*2+[(y[2],b[2])]*2+[(y[1],b[1])]+[(y[0],b[0])]*2+[(y[0],a[0])]; S.append([[v,*q] for q in L])
    write(nm,ti,'"Kohle UD" (density: 1550 kg/m3)','#1f2023','made by layup','  // Kohlerovings, nach außen dünner\n  gurt = '+sew(S)+'\n')
def web(nm,ti,x0,x1,th):
    X=np.linspace(x0,x1,6); top=[];bot=[]
    for v in X:
        w,A=cap(v); zu,zl=W.zs(v,np.array([-th/2,0,th/2])); top.append((v,zu.min()-.36-A/w-.12)); bot.append((v,zl.max()+.36+A/w+.12))
    P='polygon(['+', '.join(f'[{f(a)} mm, {f(b)} mm]' for a,b in bot+top[::-1])+'])'
    write(nm,ti,'"ASA"','#e8e6df','made by print(walls: 4, infill: 100)',f'  // Umriss folgt dem Profil minus Schale, Gurt und Klebespalt\n  sketch umriss_plan on xz({f(-th/2)} mm) {{ umriss = {P} }}\n  steg = extrude(umriss_plan, {f(th)} mm)\n  frame print_bed = place(steg.back, at: [0, 0])\n')
WB=[('steg_1','Holmsteg innen',30.2,222,6),('steg_2','Holmsteg Mitte',222.4,414,5),('steg_3','Holmsteg außen',414.4,606,4),('steg_4','Holmsteg Spitze',606.4,720,3)]
web('steg_0','Holmsteg Zentrum',-29.8,29.8,8)
for a in WB: web(*a)
HS=[('hv1',30.4,222,0),('hv2',222.4,414,0),('hv3',414.4,618,0),('hh1',30.4,222,1),('hh2',222.4,414,1),('hh3',414.4,618,1),('rs1',32.6,184,2),('rs2',184.4,337,2),('rs3',340.4,533,2),('rs4',533.4,727,2)]
hsy=lambda x,k:float(np.interp(x,[30,232,385,620],[32.4,28.3,26.6,20.4] if k else [-25.5,-22.7,-20.5,-14.0]))
def hsteg(nm,x0,x1,k,th=1.2):
    # gerade Leiste je Abschnitt: ebene Platte, liegt flach auf dem Druckbett
    S=[]; ya,yb=(hsy(x0,k),hsy(x1,k)) if k<2 else (hy(x0)-2.,hy(x1)-2.)
    for v in np.linspace(x0,x1,7):
        y=ya+(yb-ya)*(v-x0)/(x1-x0); q=np.array([y-th/2,y+th/2]); zu,zl=W.zs(v,q); t=zu.min()-.36-.12; b=zl.max()+.36+.12
        L=[(q[0],b)]*2+[(q[1],b)]*2+[(q[1],t)]*2+[(q[0],t)]*2+[(q[0],b)]; S.append([[v,*p] for p in L])
    write(nm,('Hilfssteg vorn ','Hilfssteg hinten ','Ruderabschluss ')[k]+nm[-1],'"ASA"','#e8e6df','made by print(walls: 2, infill: 100)','  // stützt und schließt die Flügelschale\n  steg = '+sew(S)+'\n')
for a in HS: hsteg(*a)
# Rumpf
def ringe(y0,y1,t=0,over=0):
    ys=[v for v in (-188,-187.6,-187,-186,-184) if v>y0+.05]; ys=[y0]+ys+[v for v in np.arange(-176,y1-3,6)]+[y1]; r_=[H.ring(float(v),t) for v in ys]
    return r_+([H.ring(float(y1),t,y_at=y1+over)] if over else [])
def nase(y0,y1,t): return '  aussen = '+sew(ringe(y0,y1))+'\n  // Haut mit geschlossener Stirn: hier wird der Motor angeschraubt\n  innen = '+sewcut(ringe(y0+t,y1,t,3))+'\n'
def shellbody(y0,y1,t): st_=16 if y0<-70.5 else 45; return '  aussen = '+sew(H.solid(y0,y1,step=st_))+'\n  // Wandstärke des Laminats\n  innen = '+sewcut(H.solid(y0,y1,t,over=3,step=st_))+'\n'
LE=float(W.le(0)); TE=LE+float(W.c(0))
def pocket(off,lip):
    ys=LE-.35+(TE-LE+.7)*np.linspace(0,1,17)**1.5; zu,zl=W.zs(0,ys); zl=zl+ZW-off; zu=zu+ZW+off
    k=ys>LE+lip; P=[(ys[0],(zu[0]+zl[0])/2)]+list(zip(ys[1:],zl[1:]))+[(ys[-1],60)]+[(LE+lip,60)]+[(a,b) for a,b in list(zip(ys,zu))[::-1] if a<LE+lip and a>ys[0]]
    return P
YS=-70.
from shapely.geometry import Point as _P,LineString as _L
from shapely.ops import unary_union as _U
LK=[(9.5*np.cos(q),9.5*np.sin(q)) for q in np.radians([45,135,225,315])]
_f=_P(0,0).buffer(15.2,64).difference(_P(0,0).buffer(7,48)).difference(_U([_L([(0,0),(2.2*x_,2.2*z_)]).buffer(4.1,cap_style=2) for x_,z_ in LK]+[_P(q_).buffer(4.3) for q_ in LK])).buffer(-.8).buffer(.8,8)
FEN=sorted(_f.geoms,key=lambda q:-q.area)[:4]; print('Luftfenster Stirn: %d, zusammen %.0f mm2; alter Traeger %.0f mm2'%(len(FEN),sum(q.area for q in FEN),_P(0,0).buffer(17.4).difference(_U([_L([(-18,0),(18,0)]).buffer(4,cap_style=2),_L([(0,-18),(0,18)]).buffer(4,cap_style=2),_P(0,0).buffer(13.5)])).area))
def stirn(d):
    PZ_=lambda q:'polygon(['+', '.join(f'[{f(x_)} mm, {f(z_-3)} mm]' for x_,z_ in list(q.simplify(.03).exterior.coords)[:-1])+'])'
    lo='repeat(circle(d: %s mm), at: ['%f(d)+', '.join(f'[{f(x_)} mm, {f(z_-3)} mm]' for x_,z_ in LK)+'])'
    return lo,' + '.join(PZ_(q) for q in FEN)
lo_,fe_=stirn(3.3)
def durch(y): return f"""  // vier Löcher M3 auf 19 mm Lochkreis, Mitte frei für die Motorwelle, vier Fenster für Kühlluft und Kabel
  sketch stirn_plan on xz({f(-y)} mm) {{ feld = {lo_} + circle(d: 9 mm, center: [0, -3 mm]) + {fe_} }}
  stirn = cut(stirn_plan, both: true, depth: 9 mm)
"""
b='  // Glasfasernase lässt die Funkantennen frei\n'+nase(YN,YS,.5)+durch(-186)
write('rumpf_vorn','Rumpfnase Glas',GF,'#ece7d8','made by layup then grind',b)
b='  // Kohlerumpf mit Lippe für die Flügelnase\n'+shellbody(YS,YE,.55)+'  // Tasche genau in Flügelform: vorn bleibt die Lippe stehen\n  sketch tasche_plan on yz { feld = '+slab_yz(pocket(.2,8.))+' }\n  tasche = cut(tasche_plan, both: true, depth: 60 mm)\n'
b+='  // Luftauslass unten hinter dem Flügel\n  sketch aus_plan on xy(-60 mm) { schlitz = slot(from: [0, 99 mm], to: [0, 121 mm], width: 7 mm) }\n  auslass = cut(aus_plan, both: true, depth: 96 mm)\n'
write('rumpf_hinten','Rumpf Kohle',CF,'#33363b','made by layup then grind',b)
# V-Leitwerk mit Steckung
import sys; sys.path.insert(0,'/home/claude/formen-a68b'); import flaeche as FL
T=g.tail; t0=g.tf; bt=T["halbspannweite"]; 
def tail(sg):
    a=np.radians(T["winkel"]); S=[]; 
    for s,c,yl in [T['sections'][i] for i in (0,3,6,7,8,9,10,11,12,13,14,16)]:
        r=t0[0]; y=T['y_viertel']+yl+r*c; idx=np.unique(np.r_[0,2,5,np.linspace(8,80,11).astype(int)])
        up=[(y[i],t0[1][i]*c) for i in idx][::-1]; lo=[(y[i],t0[2][i]*c) for i in idx]
        L=[up[0],up[0],*up[1:],*lo[1:],lo[-1],up[0]]; so=(lambda yy:float(FL.sf(yy))+.08) if s==0 else (lambda yy:s); S.append([[sg*(T["ansatz_x"]+so(yy)*np.cos(a)-n*np.sin(a)),yy,T["z"]+so(yy)*np.sin(a)+n*np.cos(a)] for yy,n in L])
    return S
PZ=lambda P:'polygon(['+', '.join(f'[{f(x)} mm, {f(z)} mm]' for x,z in P)+'])'
def para(sg,s0,s1,h): return [FL.vxz(s_,n_,sg) for s_,n_ in((s0,-h),(s1,-h),(s1,h),(s0,h))]
Y1_,Y2_=FL.VY+FL.VW[0],FL.VY+FL.VW[1]; YP=FL.VY+FL.PY
def hornkoerper_(sg): return [[[*(lambda q:(q[0],y_,q[1]))(FL.vxz(s_+float(FL.hs(y_)),n_,sg))] for y_,n_ in (lambda H_:H_+H_[:1])(FL.horn2d())] for s_ in(FL.HS_[0]-.05,FL.HS_[1]+.05)]
def taschen(sg): return f"""  // Tasche für den durchgehenden Verbinder und Loch für den Passstift
  sketch arm_plan on xz({f(-Y1_+.2)} mm) {{ feld = {PZ(para(sg,-3,38.5,1.6))} }}
  arm = cut(arm_plan, depth: {f(Y2_-Y1_+.4)} mm)
  sketch stift_plan on xz({f(-YP+1.35)} mm) {{ feld = {PZ(para(sg,-3,12.3,1.35))} }}
  stift = cut(stift_plan, depth: 2.7 mm)
"""
for sg,n_,t_ in((-1,'r','rechts'),(1,'l','links')): write('leitwerk_'+n_,'V-Leitwerk '+t_,CF,'#e8571c','made by layup then grind','  // symmetrisches Profil, 7,4 % dick\n  flosse = '+sew(tail(sg))+'\n'+taschen(sg)+'  // Schlitz für das Ruderhorn\n  hornschlitz = '+sewcut(hornkoerper_(sg))+'\n')
# Profilansatz am Rumpf, hoechstens 1 mm; Ausschnitt fuer den Verbinder
def ansatz(sg):
    S=[]; idx=np.unique(np.r_[0,2,5,np.linspace(8,80,11).astype(int)]); y=FL.VY+FL.tl(0)+t0[0]*FL.tc(0); u=t0[1]*FL.tc(0); l=t0[2]*FL.tc(0)
    for k in(0,1):
        up=[(y[i],u[i]) for i in idx][::-1]; lo=[(y[i],l[i]) for i in idx]; L=[up[0],up[0],*up[1:],*lo[1:],lo[-1],up[0]]
        S.append([[*(lambda q:(q[0],yy,q[1]))(FL.vxz(float(FL.sf(yy))-(0 if k else 1.2),n,sg))] for yy,n in L])
    return S
def rohrweg(sg,y0,y1,d,step=9.,t0=None):
    # Führungsrohr und Draht: Kreise quer zur Flugrichtung entlang der Bahn
    S=[]; ys=np.unique(np.r_[np.arange(y0,y1,step),y1])
    for v in ys:
        x_,z_=FL.gst(v); q=np.linspace(0,2*np.pi,17); S.append([[sg*float(x_)+d/2*np.cos(w)/np.cos(np.radians(12)),float(v),float(z_)+d/2*np.sin(w)] for w in q[:-1]]); S[-1].append(S[-1][0])
    return S
def rohrcut(y0,y1,d): return ''.join(f'  gestaenge_{n_} = '+sewcut(rohrweg(sg,y0,y1,d))+'\n' for sg,n_ in((-1,'r'),(1,'l')))
vo,vu=FL.vlinie(1.5),FL.vlinie(-1.5)
from shapely.ops import unary_union as uu_
EIN=list(uu_(FL.einschub()).buffer(.12,join_style=1).simplify(.03).exterior.coords)[:-1]
b=open(OUT+'rumpf_hinten.part.txt').read(); m='  frame ursprung'; i=b.index(m)
b=b[:i]+'  // Leitwerksprofil, höchstens 1 mm hoch angeformt\n  ansatz_r = '+sew(ansatz(-1))+'\n  ansatz_l = '+sew(ansatz(1))+f"""
  // zwei Schlitze: der Verbinder wird seitlich auf einer Bogenbahn eingeschoben
  sketch einschub_plan on xz({f(-Y1_+.25)} mm) {{ feld = {PZ(EIN)} }}
  einschub = cut(einschub_plan, depth: {f(Y2_-Y1_+.5)} mm)
"""+''.join(f"""  sketch stift_{n_}_plan on xz({f(-YP+1.35)} mm) {{ feld = {PZ(para(sg,-6,6,1.35))} }}
  stift_{n_} = cut(stift_{n_}_plan, depth: 2.7 mm)
""" for sg,n_ in((-1,'r'),(1,'l')))+'  // Austritt der Gestänge\n'+rohrcut(576.,600.,2.65)+b[i:]
open(OUT+'rumpf_hinten.part.txt','w').write(b)
write('verbinder','Leitwerksverbinder',CF,'#1f6fb5','made by layup then grind',f"""  // Kohlerovings in der gedruckten Form gepresst, im Rumpf verklebt
  sketch v_plan on xz({f(-Y2_)} mm) {{ feld = {PZ(list(vo)+list(vu[::-1]))} }}
  verbinder = extrude(v_plan, {f(Y2_-Y1_)} mm)
""")
write('passstift','Passstift 2,5 mm','"CFK"'+CF[CF.index(' ('):],'#8b929a','bought\n  designation "CFK-Rundstab 2,5 mm"',f'  sketch rund_plan on xy({f(FL.PS[0])} mm) {{ rund = circle(d: 2.5 mm) }}\n  stift = extrude(rund_plan, {f(FL.PS[1]-FL.PS[0])} mm)\n')
def rk(y,t,m=40):
    r=np.array(H.ring(y,t,m))[:,[0,2]]; return r[:-1]
from shapely.geometry import Polygon as SP_,box as SB_
def teil(P,o=0): g=P; g=max(g.geoms,key=lambda q:q.area) if hasattr(g,'geoms') else g; return PZ(list(g.simplify(.01).exterior.coords)[:-1])
GX,GZ=2.3,9.4; ys0,ys1,ym1=570.,575.,605.
write('stopfen','Stopfen im Rumpfrohr','"ASA"','#e8e6df','made by print(walls: 4, infill: 100)',f"""  // hält die Mumpe vorn auf und führt die zwei Gestängerohre
  sketch stopfen_plan on xz({f(-ys1)} mm) {{ feld = {teil(SP_(rk(ys1,.55+.15)))} }}
  stopfen = extrude(stopfen_plan, 5 mm)
"""+rohrcut(569.,576.,2.65))
write('mumpe','Mumpe (Harz mit Baumwollflocken)','"Mumpe" (density: 1000 kg/m3)','#e3c35a','made by layup then grind',f"""  // wird von hinten mit der Spritze eingefüllt, umschließt Verbinder und Stifte
  sketch fuell_plan on xz({f(-ym1)} mm) {{ feld = {teil(SP_(rk(ym1,.56)))} }}
  fuellung = extrude(fuell_plan, {f(ym1-ys1)} mm)
  sketch aussparung_plan on xz({f(-Y1_+.02)} mm) {{ feld = {PZ(list(FL.vlinie(1.51,20))+list(FL.vlinie(-1.51,20)[::-1]))} }}
  aussparung = cut(aussparung_plan, depth: {f(Y2_-Y1_+.04)} mm)
"""+"".join(f"""  sketch stift_{n_}_plan on xz({f(-YP+1.27)} mm) {{ feld = {PZ(para(sg,-4.6,12.5,1.27))} }}
  stift_{n_} = cut(stift_{n_}_plan, depth: 2.54 mm)
""" for sg,n_ in((-1,'r'),(1,'l')))+rohrcut(574.,600.,2.52))
for sg,n_,t_ in((-1,'r','rechts'),(1,'l','links')):
    write('gestaenge_'+n_,'Gestängedraht '+t_,'"Stahl" (density: 7850 kg/m3)','#c9ced4','bought\n  designation "Federstahldraht 1,2 mm, gebogen"','  // läuft in einem Führungsrohr, tritt seitlich aus dem Rumpfrohr aus\n  draht = '+sew(rohrweg(sg,200.,540.,1.2,85.)[:-1]+rohrweg(sg,540.,598.,1.2,8.))+'\n')
HO=FL.horn2d()
def gk(sg,y0,y1,s0,s1,n0,n1,m=3):
    S=[]
    for v in np.linspace(y0,y1,m):
        x_,z_=(float(q) for q in FL.gst(v)); R=[(x_+a_*FL.VC-b_*FL.VS,z_+a_*FL.VS+b_*FL.VC) for a_,b_ in((s0,n0),(s1,n0),(s1,n1),(s0,n1))]; L=[[sg*u,float(v),w] for u,w in R]; S.append([L[0],L[0],L[1],L[1],L[2],L[2],L[3],L[3],L[0]])
    return S
for sg,n_,t_ in((-1,'r','rechts'),(1,'l','links')):
    write('gabelkopf_'+n_,'Gabelkopf M2 '+t_,'"Stahl" (density: 7850 kg/m3)','#aab2ba','bought\n  designation "Gabelkopf M2 Stahl mit Lötmuffe 1,2 mm und Sicherungsring"','  // greift in das Ruderhorn, zum Abziehen der Flosse aushängen\n  fuss = '+sew(gk(sg,598.1,603.,-1.6,1.6,-1.3,1.3))+'\n  zinke_a = '+sew(gk(sg,603.,613.2,-1.6,-.82,-1.3,1.3))+'\n  zinke_b = '+sew(gk(sg,603.,613.2,.82,1.6,-1.3,1.3))+'\n')
def hornkoerper(sg,o=0.): return [[[*(lambda q:(q[0],y_,q[1]))(FL.vxz(s_+float(FL.hs(y_)),n_,sg))] for y_,n_ in HO+HO[:1]] for s_ in(FL.HS_[0]-o,FL.HS_[1]+o)]
for sg,n_,t_ in((-1,'r','rechts'),(1,'l','links')):
    lo=[]
    for s_ in(FL.HS_[0]-.5,FL.HS_[1]+.5):
        q=[(FL.HL[0]+.65*np.cos(w),FL.HL[1]+.65*np.sin(w)) for w in np.linspace(0,2*np.pi,17)[:-1]]; lo.append([[*(lambda p_:(p_[0],y_,p_[1]))(FL.vxz(s_,m_,sg))] for y_,m_ in q+q[:1]])
    write('ruderhorn_'+n_,'Ruderhorn '+t_,'"GFK" (density: 1850 kg/m3)','#d8c98a','made by saw','  // 1,5 mm GFK, im Ruder eingeklebt, Loch für Gabelkopf M2\n  horn = '+sew(hornkoerper(sg))+'\n  loch = '+sewcut(lo)+'\n')

# Einbauten
P0=[]
def cyl(nm,ti,mat,col,shapes,y0,y1,made='bought',extra='',mass=None,des=None):
    b=f'  sketch rund_plan on xz({f(-y1)} mm) {{ rund = {shapes} }}\n  koerper = extrude(rund_plan, {f(y1-y0)} mm)\n'+extra
    write(nm,ti,mat,col,made+(f'\n  designation "{des}"' if des else ''),b,mass=mass)
def box(nm,ti,mat,col,w,l,h,made='bought',mass=None,des=None,extra=''):
    write(nm,ti,mat,col,made+(f'\n  designation "{des}"' if des else ''),f'  sketch plan on xy {{ kasten = rect({w} mm, {l} mm) }}\n  koerper = extrude(plan, {h} mm)\n'+extra,mass=mass)
C=lambda d,z=0,x=0:f'circle(d: {f(d)} mm, center: [{f(x)} mm, {f(z)} mm])'
cyl('motor','Motor 3115 1050KV','"Motor" (density: 3600 kg/m3)','#5a6068',C(37.2,-3),-220,-190.5,mass=126,des='Hobbywing XRotor 3115, 1050 KV',extra=f'  sketch welle_plan on xz(220 mm) {{ welle = {C(5,-3)} }}\n  welle = extrude(welle_plan, 16 mm)\n  // Motorboden, liegt an der Stirn des Rumpfs an\n  sketch boden_plan on xz(188 mm) {{ boden = circle(d: 27 mm, center: [0, -3 mm]) }}\n  boden = extrude(boden_plan, 2.6 mm)\n')
YSP=YN+.52
write('motorspant','Motorspant','"GFK" (density: 1900 kg/m3)','#c9d3b4','made by mill',f"""  // 3 mm GFK-Platte, wird beim Laminieren innen gegen die Stirn gelegt
  sketch platte_plan on xz({f(-YSP-3)} mm) {{ platte = circle(d: 35.6 mm, center: [0, -3 mm]) }}
  platte = extrude(platte_plan, 3 mm)
"""+durch(YSP+1.5))
write('spinner','Spinner 38 mm','"CFK"','#e8571c','bought\n  designation "Spinner 38 mm, Mittelstück 10 mm breit für Klappblätter, 5 mm Bohrung"','  sketch profil on xy(-3 mm) { halb = polygon([[0, -264 mm], [3.6 mm, -262.6 mm], [8.6 mm, -256 mm], [13.6 mm, -245.5 mm], [17.4 mm, -233.5 mm], [18.9 mm, -221.5 mm], [2.7 mm, -221.5 mm], [2.7 mm, -236.5 mm], [0, -236.5 mm]]) }\n  kappe = revolve(profil, axis: y)\n  // Schlitze für die Klappblätter\n  sketch schlitz_plan on yz { fenster = rect(w: 13 mm, h: 17 mm, center: [-229 mm, -3 mm]) }\n  schlitze = cut(schlitz_plan, both: true, depth: 60 mm)\n',mass=22)
S=[]
for r,c in ((15,9),(25,14),(40,19),(58,20),(74,16),(84,10),(89,5)):
    b=np.arctan(12.5*25.4/(2*np.pi*r)); q=[(-.5,0),(-.25,.06),(0,.085),(.25,.055),(.5,0),(.25,-.02),(0,-.03),(-.25,-.02)]; P=[]
    for u,v in q+[q[0]]: P.append([r,-229+u*c*np.sin(b)-v*c*np.cos(b),-3+u*c*np.cos(b)+v*c*np.sin(b)])
    S.append([P[0],*P])
write('blatt','Klappblatt 7x12,5','"CFK"','#1d1f22','bought\n  designation "Speed-Klappblatt LP2 7x12,5 Zoll"','  blatt = '+sew(S)+'\n',mass=5)
V21=bool(FL.VARIANTE); CD,CL_,CN,CM=(21.4,70.4,'EVE 40PL',70) if V21 else (18.5,65,'EVE 30PL',47)
box('regler','Regler Sequre 28120','"FR4" (density: 1900 kg/m3)','#2f62a0',20,50,17,mass=26,des='Sequre 28120, 120 A, 2-8S, ESCape32, BEC 10 A')
write('zelle','Zelle '+CN,'"Akku" (density: 2700 kg/m3)','#2f9e63','bought\n  designation "'+('EVE INR21700-40PL' if V21 else 'EVE INR18650-30PL')+'"',f'  sketch rund_plan on xz({f(-CL_/2)} mm) {{ rund = {C(CD)} }}\n  koerper = extrude(rund_plan, {f(CL_)} mm)\n',mass=CM)
box('servo8','Servo V-Leitwerk','"Aluminium" (density: 2700 kg/m3)','#9aa1aa',8,23.5,16.8,mass=9,des='KST X08 V6')
box('fservo8','Servo Wölbklappe','"Aluminium" (density: 2700 kg/m3)','#9aa1aa',23.5,16.8,8,mass=9,des='KST X08 Plus V6')
box('fservo7','Servo Querruder','"Aluminium" (density: 2700 kg/m3)','#9aa1aa',20,16.6,7,mass=6,des='KST X06 V6')
ANSCHLAG=1
box('empfaenger','Empfänger ExpressLRS','"FR4" (density: 1900 kg/m3)','#3f9a5b',14,18,3,mass=5,des='ExpressLRS-Empfänger mit 6 PWM-Ausgängen')
write('schraube','Senkschraube M4x12','"Stahl" (density: 7850 kg/m3)','#c9ced4','bought\n  designation "ISO 10642 M4x12"','  sketch halb_plan on xz { halb = polygon([[0, 0], [3.9 mm, 0], [2 mm, -2.1 mm], [2 mm, -12 mm], [0, -12 mm]]) }\n  schraube = revolve(halb_plan, axis: y)\n')
yb_=np.linspace(53.,63.,9); bu=float(W.zs(0,yb_)[1].max())+.36; bo=float(W.zs(0,yb_)[0].min())-.36; print('Buchse',bu,bo,W.zs(0,yb_))
write('buchse','Schraubbuchse','"ASA"','#e8e6df','made by print(walls: 6, infill: 100)',f'  // sitzt zwischen den Schalen, nimmt den Senkkopf auf\n  sketch ring_plan on xz {{ ring = polygon([[{f(max(2.2,4.25-(bo-bu-0)*0-1.9))} mm, 0], [5 mm, 0], [5 mm, {f(bo-bu)} mm], [4.2 mm, {f(bo-bu)} mm], [2.25 mm, {f(max(.3,bo-bu-1.9))} mm], [2.25 mm, 0]]) }}\n  buchse = revolve(ring_plan, axis: y)\n  frame print_bed = place(origin: [0, 0, 0], z: [0, 0, 1], x: [1, 0, 0])\n'.replace('[2.35 mm, 0], ',''))
write('servowange','Servowange','"ASA"','#e8e6df','made by print(walls: 3, infill: 100)','  // je zwei Stück links und rechts neben jedes Flügelservo kleben\n  sketch plan on xy { leiste = rect(2 mm, 13 mm) }\n  leiste = extrude(plan, 3.4 mm)\n  frame print_bed = place(leiste.start, at: [0, 0])\n')
write('servobrett','Servobrett Leitwerk','"ASA"','#e8e6df','made by print(walls: 4, infill: 100)','  // quer im Rumpfrohr eingeharzt, trägt beide Leitwerksservos\n  sketch plan on xy { brett = rect(21 mm, 34 mm) - repeat(circle(d: 3.2 mm), at: [[0, 14.5 mm], [0, -14.5 mm]]) }\n  brett = extrude(plan, 2 mm)\n  sketch wangen_plan on xy(2 mm) { wangen = repeat(rect(1.1 mm, 25 mm), at: [[9.95 mm, 0], [-9.95 mm, 0]]) }\n  wangen = extrude(wangen_plan, 5 mm)\n  frame print_bed = place(brett.start, at: [0, 0])\n')
# Zentrierkeile, Mutternplatte
zu,zl=W.zs(0,np.array([-30.,-14.])); zt=float(zl.max())+ZW
for sg,n in ((1,'l'),(-1,'r')):
    top=lambda y:float(W.zs(0,np.array([y]))[1][0])+ZW-.35
    S=[]
    for y in (-30.,-25,-20,-14.):
        a=[(sg*12.0,top(y)),(sg*(22.2 if V21 else 19.0),top(y)),(sg*(21.1 if V21 else 17.9),6.5),(sg*12.0,6.5)]; S.append([[p[0],y,p[1]] for p in [a[0],a[0],a[1],a[1],a[2],a[2],a[3],a[3],a[0]]])
    write('keil_'+n,'Zentrierkeil '+('links' if sg>0 else 'rechts'),'"ASA"','#e8571c','made by print(walls: 4, infill: 100)','  // klebt unter dem Flügel und liegt an der Rumpfwand an\n  keil = '+sew(S)+'\n')
box('mutternplatte','Mutternplatte','"ASA"','#e8e6df',42. if V21 else 36,13,6,made='made by print(walls: 5, infill: 100)',extra='  // Durchgang für die Schrauben\n  durchgang = hole(koerper.end, at: [[11 mm, 0], [-11 mm, 0]], d: 4.5 mm)\n  // Gewindeeinsätze M4 von unten, oben hält ein 1 mm dicker Bund\n  sketch einsatz_plan on xy { einsaetze = repeat(circle(d: 5.6 mm), at: [[11 mm, 0], [-11 mm, 0]]) }\n  einsatz = cut(einsatz_plan, both: true, depth: 10 mm)\n')
from shapely.geometry import Point as PT_
Z_AK=((11.,-18.65),(-11.,-18.65),(0,.4)) if V21 else ((9.5,-16.3),(-9.5,-16.3),(0,.2)); Y_AK=(-73.6,-1.4) if V21 else (-82.6,-15.8); AD=3.5
OHR=((20.,1.),(-20.,1.)) if V21 else ((16.3,1.),(-16.3,1.))
def loch_(y): return f"""  sketch loch_plan on xz({f(-y)} mm) {{ loecher = repeat(circle(d: 3.3 mm), at: [{', '.join(f'[{f(a)} mm, {f(b)} mm]' for a,b in OHR)}]) }}
  loecher = cut(loch_plan, both: true, depth: 12 mm)
"""
def anschlag(nm,ti,y0,oben,los=False):
    # voller Rand an der Rumpfwand, Zellen liegen ganz auf, in den Ecken bleibt Luft fuer Kuehlung und Kabel
    y1=y0+AD; t=(.5+.25 if y0<YS else .55+.15); k=SP_(rk(y0,t,120)).intersection(SP_(rk(y1,t,120))).buffer(0).intersection(SB_(-60,-60,60,oben))
    zel=uu_([PT_(c).buffer(CD/2+.9) for c in Z_AK]); fen=k.buffer(-4.).difference(zel).buffer(-.6).buffer(.6); mitte=PT_(0,sum(c[1] for c in Z_AK)/3).buffer(4.5)
    if los: k=k.buffer(-.3); fen=fen.difference(uu_([PT_(q).buffer(6) for q in OHR])).buffer(-.6).buffer(.6)
    F=[q for q in (fen.geoms if hasattr(fen,'geoms') else [fen]) if q.area>12]; F=[q for q in F if q.distance(mitte)>1.5]+[mitte]
    pf=k.difference(uu_(F)); print(nm,'Flaeche %.0f mm2, Rand %.0f mm, Fenster %d, ein Stueck %s, Luft an der Wand %.2f'%(pf.area,k.exterior.length,len(F),pf.geom_type=='Polygon',SP_(rk(y0,t-.15,120)).exterior.distance(PT_(k.bounds[2],k.centroid.y))))
    write(nm,ti,'"ASA"','#e8e6df','made by print(walls: 5, infill: 100)',f"""  // liegt ringsum an der Rumpfwand an und wird dort verklebt, Fenster für Kabel und Kühlluft
  sketch platte_plan on xz({f(-y1)} mm) {{ platte = {teil(k)} - {' - '.join(teil(q) for q in F)} }}
  platte = extrude(platte_plan, {f(AD)} mm)
{loch_(y1) if los else ''}  frame print_bed = place(platte.start, at: [0, 0])
""")
    if los:
        ya=y0-3.02; kr=SP_(rk(ya,t,120)).intersection(SP_(rk(y0-.02,t,120))).buffer(0).intersection(SB_(-60,-60,60,oben)); ri=kr.difference(kr.buffer(-3.5)).union(uu_([PT_(q).buffer(4.6) for q in OHR]).intersection(kr)).buffer(-.3).buffer(.3); ri=max(ri.geoms,key=lambda q:q.area) if hasattr(ri,'geoms') else ri
        in_=[SP_(q) for q in ri.interiors]; print('Haltering %.0f mm2'%ri.area,len(in_))
        write('haltering','Haltering Akkuanschlag','"ASA"','#e8e6df','made by print(walls: 5, infill: 100)',f"""  // ringsum im Rumpf verklebt, der vordere Akkuanschlag wird von hinten angeschraubt
  sketch ring_plan on xz({f(-y0+.02)} mm) {{ ring = {teil(SP_(ri.exterior))} - {' - '.join(teil(q) for q in in_)} - repeat(circle(d: 4 mm), at: [{', '.join(f'[{f(a)} mm, {f(b)} mm]' for a,b in OHR)}]) }}
  ring = extrude(ring_plan, 3 mm)
  frame print_bed = place(ring.start, at: [0, 0])
""")
yv_=min(Y_AK)-CL_/2; yh_=max(Y_AK)+CL_/2
anschlag('anschlag_vorn','Akkuanschlag vorn',yv_-.12-AD,13.,True); anschlag('anschlag_hinten','Akkuanschlag hinten',yh_+1.,13.)
parts=[('rumpf_vorn','o'),('rumpf_hinten','o'),('fluegel_oben','w'),('fluegel_unten','w'),('gurt_oben','w'),('gurt_unten','w'),('steg_0','w')]
mir=[]; 
zf=lambda x,y0,y1:float(W.zs(x,np.linspace(y0,y1,5))[1].max())+.34
pos=[('servobrett',(0,162,-9.1)),('regler',(0,-152,-10)),('mutternplatte',(0,58,float(W.zs(0,np.array([58.]))[1][0])+ZW-7.2)),('servo8',(5.2,162,-7)),('servo8',(-5.2,162,-7)),('empfaenger',(0,-111,13.6))]
for x in (11,-11): pos.append(('schraube',(x,58,bo+ZW+.15))); pos.append(('buchse',(x,58,bu+ZW)))
for sx in (1,-1):
    for x_,b_,y_,t_,h_,n_ in SV:
        for q in (1,-1):
            xw=x_+q*(b_/2+1.4); yy_=np.linspace(y_+2,y_+15,7); K2=np.tan(np.radians(2)); zt=min(float((W.zs(xw+d,yy_)[0]-d*K2).min()) for d in (-1,1))-.42
            pos.append(('servowange',(sx*xw,y_+8.5,zt-3.4+ZW),sx))
for y in Y_AK:
    for x,z in (((11.,-18.65),(-11.,-18.65),(0,.4)) if V21 else ((9.5,-16.3),(-9.5,-16.3),(0,.2))): pos.append(('zelle',(x,y,z)))
s='partdown 3\nassembly "open speedAIr" {\n'; k=0; fr='  frame o = place(origin: [0, 0, 0], z: [0, 0, 1], x: [1, 0, 0])\n  frame w = place(origin: [0, 0, %s mm], z: [0, 0, 1], x: [1, 0, 0])\n  frame wl = place(origin: [0, 0, %s mm], z: [0, 0, 1], x: [-1, 0, 0])\n'%(f(ZW),f(ZW)); jo=''
names=[]
def use(n,file,extra=''):
    global s; s+=f'  use {n} = part("{file}.part"{extra})\n'
for n,b in parts+[('verbinder','o'),('anschlag_vorn','o'),('anschlag_hinten','o'),('haltering','o'),('stopfen','o'),('mumpe','o'),('gestaenge_l','o'),('gestaenge_r','o'),('ruderhorn_l','o'),('ruderhorn_r','o'),('gabelkopf_l','o'),('gabelkopf_r','o'),('leitwerk_r','o'),('leitwerk_l','o'),('motor','o'),('motorspant','o'),('spinner','o'),('keil_l','o'),('keil_r','o')]:
    use(n,n); jo+=f'  joint j_{n} = fixed({b}, {n}.ursprung, same_way: true)\n'
for i,e_ in enumerate(pos):
    n,p=e_[:2]; k_=e_[2]*np.sin(np.radians(2)) if len(e_)>2 else 0.; c_=np.sqrt(1-k_*k_)
    use(f'{n}_{i}',n); fr+=f'  frame f{i} = place(origin: {pt(p)}, z: [{-k_:.6f}, 0, {c_:.6f}], x: [{c_:.6f}, 0, {k_:.6f}])\n'; jo+=f'  joint j{i} = fixed(f{i}, {n}_{i}.ursprung, same_way: true)\n'

for sg,n_ in((1,'l'),(-1,'r')):
    o_=FL.vxz(0,0,sg); fr+=f"  frame st_{n_} = place(origin: {pt((o_[0],YP,o_[1]))}, z: [{sg*FL.VC:.6f}, 0, {FL.VS:.6f}], x: [0, 1, 0])\n"; use('passstift_'+n_,'passstift'); jo+=f'  joint j_passstift_{n_} = fixed(st_{n_}, passstift_{n_}.ursprung, same_way: true)\n'
use('blatt_a','blatt'); use('blatt_b','blatt'); fr+='  frame bl = place(origin: [0, 0, -6 mm], z: [0, 0, -1], x: [-1, 0, 0])\n'
jo+='  joint jba = fixed(o, blatt_a.ursprung, same_way: true)\n  joint jbb = fixed(bl, blatt_b.ursprung, same_way: true)\n'
SP=[a[0] for a in HS]+['randbogen','klappe','querruder','steg_1','steg_2','steg_3','steg_4']
for n in SP: use(n,n); jo+=f'  joint j_{n} = fixed(w, {n}.ursprung, same_way: true)\n'
C2,S2=np.cos(np.radians(2)),np.sin(np.radians(2)); SZ={}
for (x,b_,y0,t_,h_,_),n in zip(SV,('fservo8','fservo7')):
    yy_=np.linspace(y0,y0+t_,15); K2=np.tan(np.radians(2)); zb=max(float((W.zs(x+d,yy_)[1]-d*K2).max()) for d in (-b_/2,0,b_/2))+.3; SZ[n]=(x,y0+t_/2,zb+ZW)
    print('Servo',n,'Luft oben %.2f'%(min(float((W.zs(x+d,yy_)[0]-d*K2).min()) for d in (-b_/2,0,b_/2))-.32-zb-h_))
    fr+=f'  frame s_{n} = place(origin: {pt(SZ[n])}, z: [{-S2:.6f}, 0, {C2:.6f}], x: [{C2:.6f}, 0, {S2:.6f}])\n'; use(n,n); jo+=f'  joint j_{n} = fixed(s_{n}, {n}.ursprung, same_way: true)\n'; SP.append(n)
for n in SP:
    use(n+'_l',n,', mirror: yz')
    if n.startswith('fservo'):
        q_=SZ[n]; fr+=f'  frame s_{n}_l = place(origin: {pt((-q_[0],q_[1],q_[2]))}, z: [{S2:.6f}, 0, {C2:.6f}], x: [{-C2:.6f}, 0, {S2:.6f}])\n'; jo+=f'  joint j_{n}_l = fixed(s_{n}_l, {n}_l.ursprung, same_way: true)\n'
    else: jo+=f'  joint j_{n}_l = fixed(wl, {n}_l.ursprung, same_way: true)\n'
s+=fr+jo+'}\n'
open(OUT+'main.asm.txt','w').write(s)
