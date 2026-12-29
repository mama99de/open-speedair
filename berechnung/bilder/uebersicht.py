import sys,numpy as np,matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from matplotlib.patches import Polygon,Rectangle,FancyBboxPatch
sys.path.insert(0,"/home/claude/formen-a68b"); from flaeche import *
plt.rcParams["font.family"]="DejaVu Sans"
K="#2b2f35";O="#e8571c";GL="#e9e3d2";INK="#1c1f24";GR="#6b727c"
f=plt.figure(figsize=(16,10.6),facecolor="white"); a=f.add_axes([0,0,1,1]); a.set_xlim(-980,980); a.set_ylim(-700,598); a.axis("off"); a.set_aspect("equal")
P=lambda q,c,z=2,al=1,ec=INK,lw=.8:a.add_patch(Polygon(q,fc=c,ec=ec,lw=lw,zorder=z,alpha=al))
# Draufsicht: Nase nach oben; Y -> -y
OY=215; x=np.linspace(0,800,200); hs=G["scharnierlinie"]; hk=lambda v:np.interp(v,[32,337,340,735],[hs["klappe"][0][1],hs["klappe"][1][1],hs["quer"][0][1],hs["quer"][1][1]])
yy=np.linspace(-188,640,400); w=fw(yy)/2
q=yy<=-65; P(np.r_[np.c_[w[q],OY-yy[q]],np.c_[-w[q],OY-yy[q]][::-1]],GL,3); q=yy>=-68; P(np.r_[np.c_[w[q],OY-yy[q]],np.c_[-w[q],OY-yy[q]][::-1]],K,3)
for s in (1,-1):
    P(np.r_[np.c_[s*x,OY-le(x)],np.c_[s*x,OY-te(x)][::-1]],K,4,.96)
    for x0,x1,c in ((32,337,"#454b54"),(340,728,O)):
        v=np.linspace(x0,x1,60); P(np.r_[np.c_[s*v,OY-hk(v)],np.c_[s*v,OY-te(v)][::-1]],c,5)
    v=np.linspace(728,800,30); P(np.r_[np.c_[s*v,OY-le(v)],np.c_[s*v,OY-te(v)][::-1]],O,5)
    v=np.linspace(0,722,50); g=np.interp(v,[0,800],[20,6])/2; P(np.r_[np.c_[s*v,OY-g],np.c_[s*v,OY+g][::-1]],"#8a919b",6,.9,lw=.4)
    for k in ([32.4,28.3,26.6,20.4],[-25.5,-22.7,-20.5,-14.]): a.plot(s*np.linspace(30,618,40),OY-np.interp(np.linspace(30,618,40),[30,232,385,620],k),color="#7fd18b",lw=1.4,zorder=6)
    for xs,d in ((110,23.5),(356,20)): a.add_patch(Rectangle((s*xs-d/2,OY-25.4),d,16.6,fc="#7db4e6",ec="white",lw=.6,zorder=7))
    T_=G["leitwerk"]; c=np.cos(np.radians(42)); P(np.r_[np.c_[s*(8+TS[:,0]*c),OY-580-TS[:,2]],np.c_[s*(8+TS[:,0]*c),OY-580-TS[:,2]-TS[:,1]][::-1]],O,5)
a.add_patch(Rectangle((-17.8,OY+184.5),35.6,3,fc="#c9d3b4",ec=INK,lw=.5,zorder=8))
B=[(-220,-188,37,"#9aa1aa"),(-177,-127,20,"#3f78bd"),(-115,17,37,"#44b06c")]
for y0,y1,b,c in B: a.add_patch(Rectangle((-b/2,OY-y1),b,y1-y0,fc=c,ec=INK,lw=.7,zorder=8 if y1<-46 else 8,alpha=.95 if y1<0 else .55))
for s in (1,-1): a.add_patch(Rectangle((s*5.2-4,OY-174),8,23.5,fc="#7db4e6",ec="white",lw=.5,zorder=8)); a.plot(s*11,OY-58,"o",ms=4,color="white",zorder=9)
v=np.linspace(-264,-221,30); r=19*np.sqrt(np.clip((v+264)/43,0,1))**1.15; P(np.r_[np.c_[r,OY-v],np.c_[-r,OY-v][::-1]],O,4); a.plot([-89,89],[OY+229]*2,color=INK,lw=4,zorder=3,solid_capstyle="round")
L=lambda t,xy,xt,ha="left":a.annotate(t,xy,xt,fontsize=11.5,color=INK,ha=ha,va="center",arrowprops=dict(arrowstyle="-",color=GR,lw=.9,shrinkB=0),zorder=12)
L("Klappluftschraube 7×12,5",(60,OY+229),(150,OY+300)); L("Motor 3115, direkt am Rumpf",(18,OY+188),(150,OY+252)); L("Regler mit ESCape32,\ndirekt hinter dem Motor",(10,OY+155),(150,OY+200))
L("Akku 6S1P 18650 Tabless",(-18,OY+75),(-150,OY+215),"right"); L("Rumpfnase aus Glas (Funk)",(-20,OY+150),(-150,OY+262),"right")
L("Flügelnase steckt unter der Rumpflippe",(-8,OY+44),(-150,OY+168),"right"); L("zwei versenkte Schrauben M4",(11,OY-58),(150,OY-132)); L("zwei Leitwerksservos",(8,OY-162),(150,OY-185))
L("Holm aus Kohlerovings",(-560,OY),(-640,OY+95),"right"); L("gedruckte Hilfsstege gegen Beulen",(-470,OY+18),(-430,OY+118),"center"); L("Servo Wölbklappe",(110,OY-17),(240,OY+112),"center"); L("Servo Querruder",(356,OY-16),(470,OY+85),"center")
L("Querruder",(-600,OY-45),(-640,OY-120),"center"); L("Wölbklappe",(-230,OY-68),(-250,OY-130),"center"); L("geschwungener Randbogen",(780,OY-10),(770,OY+75),"center"); L("V-Leitwerk 42°",(-90,OY-585),(-190,OY-545),"right")
a.annotate("",(-800,OY-225),(800,OY-225),arrowprops=dict(arrowstyle="<->",color=GR,lw=1),zorder=1); a.text(-560,OY-219,"Spannweite 1600 mm",fontsize=11.5,color=GR,ha="center")
# Seitenansicht
SX_=-640;SYY=-510; X=lambda y:SX_+(y+215)*.78; Z=lambda z:SYY+z*.78
a.text(-900,-330,"Seite",fontsize=12,color=GR,weight="bold")
for q,c in ((yy<=-65,GL),(yy>=-68,K)): P(np.r_[np.c_[X(yy[q]),Z(fz(yy[q])+fh(yy[q])/2)],np.c_[X(yy[q]),Z(fz(yy[q])-fh(yy[q])/2)][::-1]],c,3)
P(np.r_[np.c_[X(v),Z(-3+r)],np.c_[X(v),Z(-3-r)][::-1]],O,4)
rr=np.linspace(0,1,80)**1.5; zu,zl=wing(0,rr); yw=le(0)+rr*chord(0); P(np.r_[np.c_[X(yw),Z(zu+17.8)],np.c_[X(yw),Z(zl+17.8)][::-1]],"#59606a",5,lw=.8,ec="white")
for y0,y1,z0,z1,c in ((-220,-188,-21.6,15.6,"#9aa1aa"),(-177,-127,-10,7,"#3f78bd"),(-115,17,-25.5,9.4,"#44b06c"),(150,174,-7,9.8,"#7db4e6")): a.add_patch(Rectangle((X(y0),Z(z0)),(y1-y0)*.78,(z1-z0)*.78,fc=c,ec=INK,lw=.6,zorder=4,alpha=.95))
hh_=155*np.sin(np.radians(42)); sn=np.sin(np.radians(42)); P(np.r_[np.c_[X(580+TS[:,2]),Z(13+TS[:,0]*sn)],np.c_[X(580+TS[:,2]+TS[:,1]),Z(13+TS[:,0]*sn)][::-1]],O,5)
# Vorderansicht
FX,FY=490,-500
for s in (1,-1):
    vx=np.linspace(0,800,60); zz=np.array([wing(float(t),np.array([.3])) for t in vx])[:,:,0]; P(np.r_[np.c_[FX+s*vx*.45,FY+(zz[:,0]+17.8)*.45],np.c_[FX+s*vx*.45,FY+(zz[:,1]+17.8)*.45][::-1]],K,4)
    P([[FX+s*8*.45*1,FY+11*.45],[FX+s*(8+155*c)*.45 if False else FX+s*(8+155*np.cos(np.radians(42)))*.45,FY+(12.6+hh_)*.45],[FX+s*(8+153*np.cos(np.radians(42)))*.45,FY+(16.6+hh_)*.45],[FX+s*5*.45,FY+15*.45]],O,3)
t=np.linspace(0,2*np.pi,60); P(np.c_[FX+22.2*.45*np.cos(t),FY-1*.45+24.3*.45*np.sin(t)],GL,5); a.text(210,-330,"Vorn",fontsize=12,color=GR,weight="bold")
a.text(-900,535,"open speedAIr",fontsize=30,weight="bold",color=INK); a.text(-900,497,"Version 2.8 · maßstäblich aus den Konstruktionsdaten",fontsize=12.5,color=GR)
D=[("321 km/h","Höchsttempo waagerecht\n(281 bis 339 je nach Oberfläche)"),("1,17 kg","Fluggewicht"),("16 dm²","Flügelfläche"),("11,1 m/s","Landetempo mit Klappen"),("3,6-fach","Beulsicherheit bei\n80-facher Erdbeschleunigung")]
for i,(b,t_) in enumerate(D): a.text(-880+i*370,-610,b,fontsize=19,weight="bold",color=O,va="center"); a.text(-880+i*370,-632,t_,fontsize=10.5,color=INK,va="top")
a.text(970,-692,"Alle Werte gerechnet. Noch nicht gebaut, belastet oder geflogen.",fontsize=9.5,color=GR,ha="right")
f.savefig("/home/claude/open-speedair/bilder/uebersicht.png",dpi=130)
