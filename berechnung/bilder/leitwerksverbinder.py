import sys,json,numpy as np,matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt; from PIL import Image
sys.path.insert(0,"/home/claude/formen-a68b"); from flaeche import *; import flaeche as FL
from shapely.geometry import Polygon as SP,box as SB,Point; from shapely.ops import unary_union; from matplotlib.path import Path; from matplotlib.patches import PathPatch
plt.rcParams["font.family"]="Inter"; INK="#15181d";GR="#666";KO="#2c3037";OR="#ff5a1f";LI="#0f86d6";HE="#d9d6cc";MU="#e8c14a";ST="#7d858e"; O="/home/claude/open-speedair/bilder/"
f=plt.figure(figsize=(15,22.4),facecolor="white"); T=lambda x,y,s,z=17,w="bold",c=INK: f.text(x,y,s,fontsize=z,weight=w,color=c)
T(.035,.975,"Leitwerksverbinder einbauen",25); T(.035,.960,"Der Rumpf ist fertig. Der Verbinder wird seitlich eingeschoben und von hinten mit Mumpe verklebt.",13,"normal",GR)
def zeig(a,g,c,z=3,ec=None,lw=.8):
    for p in(g.geoms if hasattr(g,"geoms") else [g]):
        if p.is_empty or p.geom_type!="Polygon": continue
        V=[];K=[]
        for r in[p.exterior,*p.interiors]: q=list(r.coords); V+=q; K+=[Path.MOVETO]+[Path.LINETO]*(len(q)-2)+[Path.CLOSEPOLY]
        a.add_patch(PathPatch(Path(V,K),fc=c,ec=ec or "none",lw=lw,zorder=z))
def lab(a,t,p,q): a.annotate(t,xy=p,xytext=q,ha="center",va="center",fontsize=12,color=INK,zorder=20,arrowprops=dict(arrowstyle="-",color=INK,lw=.9)); a.plot(*p,"o",ms=4.5,color=INK,mec="white",zorder=20)
# 1 Einschieben
T(.035,.927,"1  Seitlich einschieben"); T(.035,.914,"von hinten gesehen, Verbinder folgt einem Bogen durch beide Schlitze",12,"normal",GR)
Y=586.; t=np.sin(np.linspace(-np.pi/2,np.pi/2,400)); w,z=hull(Y,t); zz=np.linspace(z[0],z[-1]+1,900); ww=np.interp(zz,z,w); ax_=ansatz_x(Y,zz); ww=np.maximum(ww*(zz<=z[-1]),ax_); aus=SP(np.r_[np.c_[ww,zz],np.c_[-ww,zz][::-1]]).buffer(0); U=unary_union(einschub()).buffer(.12); haut=aus.difference(aus.buffer(-.6)).difference(U)
P=einschub(n=110); N=len(P)
for k,(i,tt) in enumerate(((37,"Spitze ansetzen"),(78,"gerade durchschieben"),(140,"am Knick mitdrehen"),(N-1,"mittig: fertig"))):
    a=f.add_axes([.02+k*.243,.757,.235,.148]); a.set_aspect("equal"); a.axis("off"); a.set_xlim(-47,60) if k<2 else a.set_xlim(-47,47); a.set_ylim(2,62); zeig(a,P[i],LI,5); zeig(a,haut,KO,4)
    for g in(1,-1): zeig(a,Point(g*float(FL.gst(578.)[0]),float(FL.gst(578.)[1])).buffer(1.25),"#b9bec5",3)
    a.text(0,-1.5,f"{'abcd'[k]}  {tt}",ha="center",fontsize=12.5,color=INK)
# 2 Klebehilfe
T(.035,.722,"2  In die Klebehilfe legen und von hinten füllen"); T(.035,.709,"Die Rampen halten beide Arme im richtigen Winkel. Farben nur zur Ansicht.",12,"normal",GR)
h=.93*15/22.4*860/1700; a=f.add_axes([.035,.698-h,.93,h]); a.imshow(Image.open("/home/claude/render/out/hilfe.png").convert("RGB").crop((0,90,1700,950))); a.axis("off"); Q=json.load(open("/home/claude/render/out/hilfe.json"))
for k,(s,tx,ty) in dict(verbinder=("Verbinder",560,70),stift=("Passstift",1130,300),hilfe=("Klebehilfe, gedruckt",330,790),spritze=("Spritze mit Mumpe",1420,330),rohr=("fertiger Rumpf",330,70)).items():
    p=(Q[k][0]*1700,(1-Q[k][1])*1050-90); a.annotate(s,xy=p,xytext=(tx,ty),ha="center",va="center",fontsize=13,color=INK,bbox=dict(boxstyle="round,pad=.35",fc="white",ec="none",alpha=.94),arrowprops=dict(arrowstyle="-",color="white",lw=1.6)); a.plot(*p,"o",ms=6,color="white",mec=INK)
# 3 Laengsschnitt
y0=.698-h; T(.035,y0-.032,"3  Schnitt längs durch das Rumpfende"); T(.035,y0-.045,"Nase links, zum Füllen das Heck nach oben halten",12,"normal",GR)
a=f.add_axes([.03,y0-.235,.94,.178]); a.set_aspect("equal"); a.axis("off"); a.set_xlim(553,694); a.set_ylim(-9,34); ys=np.linspace(553,640,80); o=[float(fz(v)+fh(v)/2) for v in ys]; u=[float(fz(v)-fh(v)/2) for v in ys]
zeig(a,SP(np.r_[np.c_[ys,o],np.c_[ys,np.array(o)-.9][::-1]]),KO,6); zeig(a,SP(np.r_[np.c_[ys,u],np.c_[ys,np.array(u)+.9][::-1]]),KO,6)
ii=lambda a_,b_:SP([(a_,float(fz(a_)-fh(a_)/2)+.5),(b_,float(fz(b_)-fh(b_)/2)+.5),(b_,float(fz(b_)+fh(b_)/2)-.5),(a_,float(fz(a_)+fh(a_)/2)-.5)])
zeig(a,ii(570,575),HE,4,ec="#8a877c"); zeig(a,ii(575,605),MU,3); zeig(a,SB(581,float(vlinie(-1.5)[:,1].min()),591,float(vlinie(-1.5)[:,1].min())+3),LI,7); zeig(a,Point(600,13.4).buffer(1.25),ST,7,ec=INK); zeig(a,SB(553,8.6,586,11.1),"#c3c8ce",5,ec="#8d949c")
zeig(a,SB(614,10.6,668,14.6),"#dfe6ec",7,ec="#7f8a94"); zeig(a,SB(668,3.,700,22.),"#dfe6ec",7,ec="#7f8a94"); zeig(a,SB(676,3.6,700,21.4),MU,8)
lab(a,"Stopfen hält die\nMumpe vorn auf",(572.5,15),(566,29.5)); lab(a,"Verbinder",(586,13.7),(588,29)); lab(a,"Passstift",(600,13.4),(606,29)); lab(a,"Mumpe",(596,6.9),(607,-5)); lab(a,"Gestängerohr, tritt seitlich aus",(562,9.4),(571,-5)); lab(a,"Spritze durch das\noffene Rumpfende",(645,12.6),(640,29.5))
T(.035,y0-.250,"Reihenfolge",15)
for i,l in enumerate(("Stopfen mit zwei Gestängerohren bis kurz vor die Schlitze schieben, Rohre seitlich herausführen, Verbinder und Stifte einsetzen.","Rumpf in die Klebehilfe legen, mit Gummi sichern, Heck hoch, rund 3 ml Mumpe einspritzen.","Klebehilfe flach auf den Tisch, beide Flügelspitzen auf gleiche Höhe bringen, 24 Stunden aushärten lassen.","Flossen spielfrei anpassen: Arme mit Trennfolie umwickeln, Flossen mit Mumpe füllen, aufschieben, aushärten, abziehen.","Flossen aufstecken und mit wenig Klebstoff sichern.")): T(.035,y0-.268-i*.0155,f"{i+1}.  {l}",12.5,"normal",INK)
T(.035,.008,"open speedAIr, Entwurf, gerechnet und noch nicht gebaut.",11,"normal",GR); f.savefig(O+"leitwerksverbinder.png",dpi=100)
