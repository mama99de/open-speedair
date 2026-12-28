"""Leitwerkssteckung: Form fuer den V-Verbinder, Kerne, Klebehilfe. Alle Masse aus flaeche.py"""
from formen import *
UN=m3.Manifold.batch_boolean; ADD=m3.OpType.Add
def ext(poly,y0,y1):
    p=np.array(poly,float); a=np.dot(p[:,0],np.roll(p[:,1],-1))-np.dot(p[:,1],np.roll(p[:,0],-1)); p=p if a>0 else p[::-1]
    # Extrusion laengs y: (x,z,h) -> (x,-h..): Rechtssystem x,z,-y
    M=m3.Manifold.extrude(m3.CrossSection([p.astype(np.float32)]),y1-y0); return M.transform(np.array([[1,0,0,0],[0,0,-1,y1],[0,1,0,0]],float))
def ueber(n,y0,y1,L=90.,top=120.): # alles oberhalb der um n versetzten Verbinderlinie
    l=vlinie(n,L); return ext(np.r_[l,[[l[-1][0],top],[l[0][0],top]]],y0,y1)
def rohr(off,y0,y1,N=16): # Rumpfrohr als Koerper, off nach aussen
    P=[]
    for y in np.linspace(y0,y1,N):
        t=np.cos(np.linspace(0,np.pi,61)); w,z=hull(float(min(y,640)),t); zc=fz(min(y,640)); hh=fh(min(y,640))/2
        for sg in(1,-1): P+=[[sg*max(ww+off,0),y,zc+(zz-zc)*(1+off/hh)] for ww,zz in zip(w,z)]
    return m3.Manifold.hull_points(np.array(P,np.float32))
def stiftk(d,sg,s0=PS[0],s1=PS[1]): a,b=vxz(s0,0,sg),vxz(s1,0,sg); return cyl((a[0],VY+PY,a[1]),(b[0],VY+PY,b[1]),d)
Yk=(VY+VW[0],VY+VW[1]); FERTIG={}
def raus(M,n,up=None):
    c=sorted(M.decompose(),key=lambda q:-q.volume()); 
    if len(c)>1: print("  Reste verworfen:",[round(q.volume(),2) for q in c[1:]])
    FERTIG[n]=c[0]; save(c[0],n,up); rep(n,None)
# 1 Verbinder selbst (Referenz) und Stifte
verb=ext(np.r_[vlinie(VD/2),vlinie(-VD/2)[::-1]],*Yk); FERTIG["verbinder"]=verb; print("Verbinder %.1f g"%(verb.volume()*1.55e-3))
# 2 Form fuer den Verbinder: Unterteil mit Rinne, Stempel presst auf genau 3 mm
LU=47.; zt=vxz(LU,VD/2)[1]+1.; zb=vlinie(-VD/2)[:,1].min()-9.; ym=sum(Yk)/2
U=box((0,ym,(zt+zb)/2),(100,44,zt-zb))-ueber(-VD/2,ym-5.05,ym+5.05); O=(ueber(VD/2,ym-4.9,ym+4.9)^box((0,ym,zt-40),(99.6,60,80.02)))+box((0,ym,zt+4),(100,44,8))
loch=UN([cyl((x,y,zb-1),(x,y,zt+9),5.4) for x in(-43.,43.) for y in(ym-14,ym+14)],ADD)
raus(U-loch,"verbinderform_unten"); raus(O-loch,"verbinderform_stempel",[[1,0,0],[0,-1,0],[0,0,-1]])
# 3 Stopfen: haelt die Mumpe vorn auf, fuehrt die zwei Gestaengerohre 3 mm
YS0,YS1=570.,575.
def rohrh(sg,y0,y1,d,n=24): # Gestaengerohr/Draht auf der gekruemmten Bahn
    Y=np.linspace(y0,y1,n); K_=[]
    for a_,b_ in zip(Y[:-1],Y[1:]):
        P_=[]
        for v_ in(a_,b_): x_,z_=gst(v_); P_+=[(sg*x_+d/2*np.cos(q)/np.cos(np.radians(12)),v_,z_+d/2*np.sin(q)) for q in np.linspace(0,2*np.pi,28,endpoint=False)]
        K_.append(m3.Manifold.hull_points(np.array(P_,np.float32)))
    return UN(K_,ADD)
GD=2.5   # Aussendurchmesser Fuehrungsrohr
stp=rohr(-.55-.15,YS0,YS1,4)-rohrh(1,YS0-1,YS1+1,GD+.15)-rohrh(-1,YS0-1,YS1+1,GD+.15); stp=stp-cyl((0,YS1-3.5,fz(573)+2.6),(0,YS1+1,fz(573)+2.6),3.1); raus(stp,"stopfen",[[1,0,0],[0,0,1],[0,-1,0]])
# 4 Kern in der Flosse (fuer beide Seiten gleich), Koordinaten (y,n,s)
def innen(s,o):
    r=np.linspace(0,1,80); y=tl(max(s,0))+r*tc(max(s,0)); h=np.maximum(F["leitwerk"](r)[0]*tc(max(s,0))-o,0); k=(y>=-5)&(y<=25.5); return [[a,g*b,s] for a,b in zip(y[k],h[k]) for g in(1,-1)]
P=np.array(innen(-1.,.42)+innen(44.,.42)); fk=m3.Manifold.hull_points(P.astype(np.float32)); pp=[]
for yv in(-7.,28.): pp+=[[yv,g*9,s] for g in(1,-1) for s in(-5.,float(sf(VY+yv))+.15)]
fk=fk-m3.Manifold.hull_points(np.array(pp,np.float32))
RA=[((-1.5,.8),(-3,42)),((11.2,13.),(-3,42)),((-1.5,13.),(39.2,42)),((11.2,23.),(13.2,15.2)),((17.,18.6),(-3,15.2)),((21.4,23.),(-3,15.2))]   # Rahmen: Rinne fuer Arm und Stift, nach oben und unten offen
fk=fk^UN([box(((a+b)/2,0,(c+d)/2),(b-a,20,d-c)) for (a,b),(c,d) in RA],ADD); raus(fk,"flossenkern",[[1,0,0],[0,-1,0],[0,0,-1]])
# 5 Klebehilfe: Wiege fuer das Rohr, zwei Rampen mit Fuehrungsrinne fuer die Arme, Rille fuer den Stift. Hinten offen fuer die Spritze
ZB=-34.; Y0,Y1=566.,634.; K=[box((0,(Y0+Y1)/2,ZB+2.5),(80,Y1-Y0,5)),box((0,(Y0+Y1)/2,(ZB+9)/2),(24,Y1-Y0,9-ZB))]
for g in(1,-1):
    a,b=vxz(9,.8,g),vxz(39,.8,g); K.append(ext([a,b,(b[0],ZB+1),(a[0],ZB+1)],576.,606.)); 
W=UN(K,ADD)-rohr(.2,Y0-3,Y1+3)
W=W-ueber(-VD/2-.05,Yk[0]-.12,Yk[1]+.12)
for g in(1,-1):
    a,b=vxz(3,0,g),vxz(14,0,g); r=cyl((a[0],VY+PY,a[1]),(b[0],VY+PY,b[1]),PD+.12); W=W-m3.Manifold.batch_hull([r,r.translate([-g*8*VS,0,8*VC])])
    # Durchbruch gegen Gewicht, Dach unter 45 Grad druckbar; Schlitz fuer Kabelbinder um Arm und Rampe
    q=[(15.5,ZB+9),(31,ZB+9),(31,-2.),(23.5,5.),(15.5,-3.)]; W=W-ext([(g*u,v) for u,v in q],570,612)
    q=[vxz(s,n,g) for s,n in((16,-9.),(22,-9.),(22,-5.5),(16,-5.5))]; W=W-ext(q,570,612)
for y in(571.,628.): W=W-box((0,y,-4),(60,8,4))   # Gummiband oder Kabelbinder ueber das Rohr
raus(W,"verbinder_klebehilfe")
# ---------- Pruefungen ----------
from shapely.ops import unary_union; from shapely.geometry import LineString
v=lambda a,b:(a^b).volume()
SW=unary_union(einschub()).buffer(.12,join_style=1).simplify(.01); schl=ext(np.array(SW.exterior.coords)[:-1],Yk[0]-.25,Yk[1]+.25)
tub=rohr(0,560,640)-rohr(-.55,559,641); ro=tub-schl; g3=(rohrh(1,500,600,GD)+rohrh(-1,500,600,GD))^rohr(0,500,640)
print("Loecher im Einschubbereich",len(SW.interiors)); mx=0
for P in einschub(n=60): K_=ext(np.array(P.exterior.coords)[:-1],*Yk); mx=max(mx,v(K_,ro),v(K_,g3))
print("Einschieben: groesste Ueberschneidung mit Rohr/Gestaenge %.4f mm3"%mx)
for g in(1,-1):
    for s_ in(float(sf(586))+.0,0.,-.6): q=SW.intersection(LineString([vxz(s_,n,g) for n in(-6,6)])); c_=[(z-VZ)*VC-(abs(x)-VX)*VS for x,z in q.coords]; print("Schlitz","links" if g<0 else "rechts","s=%.2f von n=%.2f bis %.2f, halbe Profildicke %.2f"%(s_,min(c_),max(c_),float(lwh(591))))
print("Ueberschneidungen mm3: Klebehilfe/Verbinder %.3f, /Stifte %.3f, /Rohr %.3f, Stopfen/Rohr %.3f, Verbinder/Gestaenge %.3f, Stifte/Gestaenge %.3f, Stifte/Verbinder %.3f"%(v(W,verb),v(W,stiftk(PD,1)+stiftk(PD,-1)),v(W,rohr(0,560,640)),v(stp,tub),v(verb,g3),v(stiftk(PD,1)+stiftk(PD,-1),g3),v(verb,stiftk(PD,1))))
for d in(2,6,12): print("Rumpf mit Verbinder %d mm angehoben: Beruehrung Klebehilfe %.3f"%(d,v((verb+rohr(0,566,640)+stiftk(PD,1)+stiftk(PD,-1)).translate([0,0,d]),W)))
mu=rohr(-.55,YS1,605)-verb-stiftk(PD,1)-stiftk(PD,-1)-g3; print("Mumpe %.2f cm3, %.1f g"%(mu.volume()/1e3,mu.volume()*1.0e-3)); print("Massen g: Stopfen %.2f Flossenkern je %.2f Klebehilfe %.0f"%tuple(FERTIG[k].volume()*1.07e-3 for k in("stopfen","flossenkern","verbinder_klebehilfe")))
g4=g3; aust=v(rohrh(1,500,600,GD),rohr(0,500,640)-rohr(-.55,499,641)); print("Gestaengerohr: Durchbruch Rumpfwand %.1f mm3, Verbinder %.4f, Stifte %.4f; Luft zum Verbinder %.2f mm"%(aust,v(g4,verb),v(g4,stiftk(PD,1)+stiftk(PD,-1)),verb.min_gap(g4,5.)))
dr=rohrh(1,500,RY,1.2); W3=rohr(0,500,640); 
hp=np.array(horn2d()); hk=m3.Manifold.batch_hull  # Horn als Koerper
def horn(sg):
    c=m3.CrossSection([ (hp if np.dot(hp[:,0],np.roll(hp[:,1],-1))>np.dot(hp[:,1],np.roll(hp[:,0],-1)) else hp[::-1]).astype(np.float32)]); E=m3.Manifold.extrude(c,HS_[1]-HS_[0])  # (y,n,s)
    k=float(hs(RY+1)); c0=HS_[0]-k*RY; return E.transform(np.array([[sg*k*VC,-sg*VS,sg*VC,sg*(VX+c0*VC)],[1,0,0,0],[k*VS,VC,VS,VZ+c0*VS]],float))
hh=horn(1); print("Horn/Rumpfrohr mit Ansatz: Abstand %.2f mm, Volumen %.0f mm3"%(hh.min_gap(W3,10.),abs(hh.volume())))
def dreh(M,gr): # Ruderausschlag um die Scharnierlinie auf der Oberseite
    n0=float(lwh(RY)); x0,z0=vxz(0,n0); ax_=np.array([VC,0,VS]); k=np.radians(gr); K=np.array([[0,-ax_[2],ax_[1]],[ax_[2],0,-ax_[0]],[-ax_[1],ax_[0],0]]); Rm=np.eye(3)+np.sin(k)*K+(1-np.cos(k))*K@K; o=np.array([x0,RY,z0]); return M.transform(np.c_[Rm,o-Rm@o])
r_=np.linspace(0,1,120); fest=[]
for s_ in np.linspace(.6,12,3): pass
FF=[]
for s_ in(.6,12.):
    yy=np.linspace(VY+tl(s_),RY-.6,60); FF+=[(vxz(s_,g*float(lwh(q,s_)))[0],q,vxz(s_,g*float(lwh(q,s_)))[1]) for q in yy for g in(1,-1)]
fest=m3.Manifold.hull_points(np.array(FF,np.float32)); 
for gr in(-14,-7,0,7,14): q=dreh(hh,gr); print("Ausschlag %+d Grad: Horn/feste Flosse %.4f, Horn/Rumpf %.4f mm3, Luft %.2f mm"%(gr,v(q,fest),v(q,W3),q.min_gap(W3,10.)))
n0=float(lwh(RY)); print("Hebel %.2f mm, Weg bei 12 Grad %.2f mm, freie Drahtlaenge %.0f mm"%(n0-HL[1],(n0-HL[1])*np.sin(np.radians(12)),RY-min(y for y in np.linspace(560,611,200) if gst(y)[0]>float(np.interp(gst(y)[1],[hull(float(y),t)[1] for t in np.linspace(-.9,.9,50)],[hull(float(y),t)[0] for t in np.linspace(-.9,.9,50)])))))
fz_=fz(586)-fh(586)/2+.55; print("frei zwischen Rohrboden und Verbinder %.1f mm"%(vlinie(-1.5)[:,1].min()-fz_))
if __name__=="__main__": json.dump(REP,open("pruefung_steckung.json","w"))
