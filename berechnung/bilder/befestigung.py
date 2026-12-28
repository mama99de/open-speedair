import sys,json,numpy as np,trimesh,matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from matplotlib.path import Path; from matplotlib.patches import PathPatch,Polygon as MP
sys.path.insert(0,"/home/claude/render"); import bef; from bef import *
plt.rcParams["font.family"]="Inter"; INK="#15181d";GR="#666";KO="#2c3037";FL_="#ff5a1f";LI="#0f86d6";HE="#d9d6cc";ST="#8d949c";AK="#57b67c"; O="/home/claude/open-speedair/bilder/"
def schnitt(t,ax_,wert,i,j):
    n=[0,0,0];n[ax_]=1; o=[0,0,0];o[ax_]=wert+1.3e-3; s=t.section(plane_origin=o,plane_normal=n)
    return [e.discrete(s.vertices)[:,[i,j]] for e in s.entities] if s is not None else []
def zeig(a,L,c,ec=None,lw=.6,z=3):
    if not L: return
    V=[];K=[]
    for p in L:
        V+=p.tolist(); K+=[Path.MOVETO]+[Path.LINETO]*(len(p)-2)+[Path.CLOSEPOLY]
    a.add_patch(PathPatch(Path(V,K),fc=c,ec=ec or c,lw=lw,zorder=z))
def lab(a,t,p,q,ha="center",va="center"): a.annotate(t,xy=p,xytext=q,ha=ha,va=va,fontsize=12.5,color=INK,zorder=9,arrowprops=dict(arrowstyle="-",color=INK,lw=.9,shrinkA=3,shrinkB=0)); a.plot(*p,"o",ms=4.5,color=INK,mec="white",mew=.8,zorder=9)
def skizze():
    f=plt.figure(figsize=(15,15.6),facecolor="white"); T=lambda x,y,s,z=17,c=INK,w="bold": f.text(x,y,s,fontsize=z,color=c,weight=w)
    T(.05,.963,"So sind Flügel und Leitwerk befestigt",25); T(.05,.942,"Schnitte aus den Konstruktionsdaten, maßstäblich. Haut dicker gezeichnet, damit man sie sieht.",13,GR,"normal")
    T(.05,.902,"1  Flügel von der Seite"); T(.05,.884,"Schnitt durch eine der beiden Schrauben, 11 mm neben der Mitte. Nase rechts.",12.5,GR,"normal")
    a=f.add_axes([.04,.555,.92,.32]); a.set_aspect("equal"); a.axis("off"); a.set_xlim(118,-112); a.set_ylim(-44,50); x=11.
    for n in("zelle_21","zelle_24"): zeig(a,schnitt(lade(n),0,x,1,2),AK,z=2)
    zeig(a,schnitt(lade("rumpf_vorn"),0,x,1,2),"#cbbf8e",lw=2.6); zeig(a,schnitt(lade("rumpf_hinten"),0,x,1,2),KO,lw=2.6); zeig(a,schnitt(lippe(),0,x,1,2),LI,z=4)
    for n in("fluegel_oben","fluegel_unten"): zeig(a,schnitt(lade(n),0,x,1,2),FL_,lw=2,z=5)
    for n in("gurt_oben","gurt_unten"): zeig(a,schnitt(lade(n),0,x,1,2),"#6b7078",z=4)
    zeig(a,schnitt(lade("steg_0"),0,x,1,2),HE,z=4); zeig(a,schnitt(lade("mutternplatte_5"),0,x,1,2),HE,ec="#8a877c",z=4); zeig(a,schnitt(lade("buchse_10"),0,x,1,2),HE,ec="#8a877c",z=5); zeig(a,schnitt(lade("schraube_9"),0,x,1,2),ST,ec=INK,z=6)
    lab(a,"Lippe aus Kohlelagen,\nmindestens 2 mm dick",(-49,19.3),(-66,42)); lab(a,"Flügelnase steckt\nunter der Lippe",(-41.5,17.6),(-24,42)); lab(a,"Holm",(0,23.),(9,42)); lab(a,"Schraube M4×12,\nKopf versenkt",(58,20.3),(58,42)); lab(a,"Mutternplatte mit\nM4-Einsatz, innen\nim Rumpf eingeklebt",(64,11),(96,-4)); lab(a,"Akku",(10,-16),(10,-39)); lab(a,"Rumpf",(-62,float(schnitt(lade("rumpf_hinten"),0,x,1,2) and min(p[(abs(p[:,0]+62)<6)][:,1].min() for p in schnitt(lade("rumpf_hinten"),0,x,1,2) if (abs(p[:,0]+62)<6).any()))+.3),(-76,-40))
    T(.05,.508,"2  Flügel von vorn"); T(.05,.490,"Schnitt 22 mm vor dem Holm",12.5,GR,"normal"); a=f.add_axes([.03,.10,.44,.375]); a.set_aspect("equal"); a.axis("off"); a.set_xlim(-50,50); a.set_ylim(-42,44); y=-22.
    for n in("zelle_24","zelle_25","zelle_26"): zeig(a,schnitt(lade(n),1,y,0,2),AK,ec="white",lw=1.5,z=2)
    zeig(a,schnitt(lade("rumpf_hinten"),1,y,0,2),KO,lw=2.6)
    for n in("fluegel_oben","fluegel_unten"): zeig(a,schnitt(lade(n),1,y,0,2),FL_,lw=2,z=5)
    for n in("keil_l","keil_r"): zeig(a,schnitt(lade(n),1,y,0,2),"#ffb08c",ec=FL_,z=5)
    lab(a,"Zentrierkeile unter dem Flügel\nliegen innen an der Rumpfwand an",(15.5,10.5),(12,38)); lab(a,"Flügel läuft durch",(-38,20),(-34,38)); lab(a,"Akku",(0,0),(38,-5)); a.annotate("",xy=(-31,10),xytext=(-24.5,10),arrowprops=dict(arrowstyle="<->",color=GR,lw=0))
    T(.53,.508,"3  V-Leitwerk von hinten"); T(.53,.490,"Schnitt durch den Verbinder, vergrößert",12.5,GR,"normal"); a=f.add_axes([.51,.10,.46,.375]); a.set_aspect("equal"); a.axis("off"); a.set_xlim(-24,24); a.set_ylim(-4,37.5)
    import flaeche as FL; from shapely.geometry import Polygon as SP; from shapely.ops import unary_union
    Y=586.; t=np.sin(np.linspace(-np.pi/2,np.pi/2,400)); w,z=hull(Y,t); zz=np.linspace(z[0],z[-1]+1,900); ww=np.maximum(np.interp(zz,z,w)*(zz<=z[-1]),FL.ansatz_x(Y,zz)); aus=SP(np.r_[np.c_[ww,zz],np.c_[-ww,zz][::-1]]).buffer(0); inn=aus.buffer(-.55); U=unary_union(FL.einschub()).buffer(.12)
    def z2(g,c,k=3):
        for p in(g.geoms if hasattr(g,"geoms") else [g]):
            if p.geom_type=="Polygon" and not p.is_empty: zeig(a,[np.array(r.coords) for r in[p.exterior,*p.interiors]],c,z=k,lw=.1)
    vb=SP(np.r_[FL.vlinie(1.5),FL.vlinie(-1.5)[::-1]]); st=lambda s1,g,h:SP([FL.vxz(s,n,g) for s,n in((.55,-h),(s1,-h),(s1,h),(.55,h))]); z2(inn,"#e8c14a",3); z2(U.intersection(aus),"#e8c14a",3); z2(aus.difference(inn).difference(U),KO,5)
    for g in(1,-1): z2(st(50,g,2.45),FL_,2); z2(st(50,g,2.0),"#e8c14a",3); zeig(a,[np.array([(g*float(FL.gst(578.)[0])+1.25*np.cos(q),float(FL.gst(578.)[1])+1.25*np.sin(q)) for q in np.linspace(0,2*np.pi,50)])],"#c3c8ce",z=6)
    z2(vb,LI,7)
    lab(a,"durchgehender\nVerbinder",(0,13.7),(0,32)); lab(a,"Mumpe",(-1.,7.),(-14,3)); lab(a,"Gestänge",(float(FL.gst(578.)[0]),float(FL.gst(578.)[1])),(14,3)); lab(a,"Profilansatz,\nmax. 1 mm",FL.vxz(-.1,-2.42,1),(17,12)); lab(a,"Flosse",FL.vxz(18,2.3,-1),(-10,34))
    T(.05,.062,"Der Flügel ist abnehmbar: zwei Schrauben lösen, hinten anheben, nach hinten aus der Lippe ziehen. Der Leitwerksverbinder ist im Rumpf verklebt.",13.5,INK,"normal"); T(.05,.038,"Entwurf, gerechnet, noch nicht gebaut. Die Lippe entsteht beim Laminieren am Flügel und ist hier vereinfacht dargestellt.",11,GR,"normal")
    f.savefig(O+"befestigung_skizze.png",dpi=100)
def bild3d():
    from PIL import Image
    f=plt.figure(figsize=(15,17.6),facecolor="white"); f.text(.035,.935,"Befestigung in 3D",fontsize=25,weight="bold",color=INK); W,H=.93,.93*15*10/16/17.6
    def eins(n,kasten,titel,unter,L):
        a=f.add_axes(kasten); a.imshow(Image.open(f"/home/claude/render/out/{n}.png").convert("RGB")); a.axis("off"); P=json.load(open(f"/home/claude/render/out/{n}.json")); x,y,w,h=kasten; f.text(x,y+h+.020,titel,fontsize=16,weight="bold",color=INK); f.text(x,y+h+.006,unter,fontsize=12,color=GR)
        w0,h0=Image.open(f"/home/claude/render/out/{n}.png").size
        for k,(t,tx,ty) in L.items():
            p=(P[k][0]*w0,(1-P[k][1])*h0); fs=13 if w>.6 else 11.5
            a.annotate(t,xy=p,xytext=(tx,ty),ha="center",va="center",fontsize=fs,color=INK,bbox=dict(boxstyle="round,pad=.35",fc="white",ec="none",alpha=.93),arrowprops=dict(arrowstyle="-",color="white",lw=1.6,shrinkB=0)); a.plot(*p,"o",ms=6,color="white",mec=INK,mew=1)
    eins("bef_flaeche",[.035,.385,.93,.93*15/16*10/17.6],"Flügel aufsetzen","Nase zuerst unter die Lippe schieben, hinten absenken, zwei Schrauben M4 anziehen (Flügel zur Ansicht gekürzt)",dict(schraube=("2 Schrauben M4×12",240,70),platte=("Mutternplatte",470,910),lippe=("Lippe",890,560),nase=("Flügelnase",1450,200),holm=("Holm",1130,150)))
    k=.93*15/16*10/17.6; b=.4575; h=b*15/16*10/17.6
    eins("bef_schnitt",[.035,.055,b,h],"Flügel montiert, aufgeschnitten","Vorn Formschluss, hinten verschraubt",dict(lippe=("Lippe",1330,330),buchse=("Schraube",300,220),akku=("Akku",1250,900),holm=("Holm",860,250)))
    eins("hilfe",[.035+b+.015,.055,b,h],"V-Leitwerk: Verbinder einkleben","Die gedruckte Klebehilfe hält den Verbinder, Mumpe kommt von hinten",dict(verbinder=("Verbinder",560,150),stift=("Passstift",1130,380),hilfe=("Klebehilfe",330,900)))
    f.text(.035,.025,"open speedAIr, Rendering aus dem 3D-Modell. Noch nicht gebaut.",fontsize=11,color=GR); f.savefig(O+"befestigung_3d.jpg",dpi=105,pil_kwargs=dict(quality=92)); i=Image.open(O+"befestigung_3d.jpg"); i.crop((0,70,i.width,i.height)).save(O+"befestigung_3d.jpg",quality=90)
skizze(); bild3d()
