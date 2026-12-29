import sys,json,numpy as np,matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt; from PIL import Image
from matplotlib.patches import Polygon as MP,Circle; from scipy.interpolate import PchipInterpolator as P
sys.path.insert(0,"/home/claude/formen-a68b"); import flaeche as FL
plt.rcParams["font.family"]="Inter"; INK="#15181d";GR="#666";KO="#2c3037";OR="#ff5a1f";AK="#57b67c";AB="#9bd3b0";LI="#0f86d6"; O="/home/claude/open-speedair/bilder/"
def tafel(f): return lambda x,y,s,z=17,w="bold",c=INK: f.text(x,y,s,fontsize=z,weight=w,color=c)
def lab(a,t,p,q,fs=12): a.annotate(t,xy=p,xytext=q,ha="center",va="center",fontsize=fs,color=INK,zorder=20,arrowprops=dict(arrowstyle="-",color=INK,lw=.9)); a.plot(*p,"o",ms=4.5,color=INK,mec="white",zorder=20)
def bild(f,n,box,L,crop=(0,0,1,1)):
    im=Image.open(f"/home/claude/render/out/{n}.png").convert("RGB"); W,H=im.size; x0,y0,x1,y1=crop; im=im.crop((int(x0*W),int(y0*H),int(x1*W),int(y1*H))); a=f.add_axes(box); a.imshow(im); a.axis("off"); Q=json.load(open(f"/home/claude/render/out/{n}.json"))
    if n=="anlenkung": a.text(1000,60,"Ruder",ha="center",va="center",fontsize=13,color=INK,bbox=dict(boxstyle="round,pad=.35",fc="white",ec="none",alpha=.94))
    for k,(s,tx,ty) in L.items():
        p=(Q[k][0]*W-x0*W,(1-Q[k][1])*H-y0*H); a.annotate(s,xy=p,xytext=(tx,ty),ha="center",va="center",fontsize=13,color=INK,bbox=dict(boxstyle="round,pad=.35",fc="white",ec="none",alpha=.94),arrowprops=dict(arrowstyle="-",color="white",lw=1.6)); a.plot(*p,"o",ms=6,color="white",mec=INK)
def anlenkung():
    f=plt.figure(figsize=(15,15.6),facecolor="white"); T=tafel(f); T(.035,.965,"Ruderanlenkung am V-Leitwerk",25); T(.035,.945,"Von unten und hinten gesehen. Nur rund 24 mm Draht liegen frei im Luftstrom.",13,"normal",GR)
    h=.93*15/15.6*1050/1700; Qp="/home/claude/render/out/anlenkung.json"; q_=json.load(open(Qp)); q_["rohr"]=[1300/1700,1-850/1050]; json.dump(q_,open(Qp,"w")); bild(f,"anlenkung",[.035,.930-h,.93,h],dict(horn=("Ruderhorn, GFK 1,5 mm",470,760),kopf=("Gabelkopf M2",800,860),draht=("Stahldraht 1,2 mm",1010,960),flosse=("Flosse",1420,330),rohr=("Rumpfrohr",1440,560)))
    y0=.930-h; T(.035,y0-.045,"Seitenansicht quer zur Flosse"); T(.035,y0-.064,"Nase links, Maße in mm",12,"normal",GR); a=f.add_axes([.03,.03,.60,y0-.105]); a.set_aspect("equal"); a.axis("off"); a.set_xlim(-14,24); a.set_ylim(-12.5,6)
    y=np.linspace(596,633,200); hh=FL.lwh(y); ry=FL.RY; m=y<ry-.35; a.add_patch(MP(np.r_[np.c_[y[m]-ry,hh[m]],np.c_[y[m]-ry,-hh[m]][::-1]],fc=OR)); m=(y>ry+.1)&(hh>.02); h0=float(FL.lwh(ry)); yy=y[m]; un=np.minimum(hh[m],h0+0*yy); R=np.r_[[[0,h0]],np.c_[yy-ry,hh[m]],np.c_[yy-ry,-hh[m]][::-1],[[1.1,-float(FL.lwh(ry+1.1))]]]; a.add_patch(MP(R,fc="#e3c62a"))
    H=np.array(FL.horn2d())-[ry,0]; a.add_patch(MP(H,fc="#cdbb78",ec=INK,lw=1,zorder=5)); a.add_patch(Circle((0,-8),.65,fc="white",ec=INK,zorder=6)); a.plot([-14,-3],[-8-0.0,-8],color="#7d858e",lw=3,zorder=4); a.add_patch(MP([(-4,-9.2),(1.6,-9.2),(1.6,-6.8),(-4,-6.8)],fc="#aab2ba",ec=INK,lw=.8,zorder=4,alpha=.75)); a.plot([0],[h0],"o",ms=9,color=LI,zorder=9)
    a.annotate("",xy=(-7.5,h0),xytext=(-7.5,-8),arrowprops=dict(arrowstyle="<->",color=INK)); a.plot([-8,0],[h0]*2,color=GR,lw=.8,ls=(0,(3,2)),zorder=8); a.text(-8.1,-4.6,f"{h0+8:.1f}".replace(".",","),ha="right",fontsize=13)
    lab(a,"Scharnier auf der Oberseite",(0,h0),(5,4.7)); lab(a,"Horn im Ruder verklebt",(6,.2),(14,-4.5)); lab(a,"Loch Ø 1,3",(0,-8),(6,-11))
    for i,(k,v) in enumerate((("Weg","2 mm für 12° Ausschlag"),("Servohebel","4 bis 5 mm, innerstes Loch"),("Führungsrohr","außen 2,5, innen 1,3 bis 1,4 mm"),("Spiel","höchstens 0,2 mm im Rohr, sonst Flattergefahr"))): T(.66,y0-.075-i*.052,k,14); T(.66,y0-.093-i*.052,v,12.5,"normal",GR)
    T(.035,.012,"open speedAIr, Entwurf, gerechnet und noch nicht gebaut.",11,"normal",GR); f.savefig(O+"anlenkung.png",dpi=100)
def rumpf():
    f=plt.figure(figsize=(15,15.6),facecolor="white"); T=tafel(f); T(.035,.970,"Zweiter Rumpf für sechs 21700-Zellen",25); T(.035,.953,"Flügel, Leitwerk, Motor und Rumpfheck bleiben gleich. Neu sind nur vier Formteile vorn.",13,"normal",GR)
    cr=(0,.30,1,.86); h=.93*15/15.6*1050/1700*(cr[3]-cr[1]); y0=.932-h; cr=(0,.24,1,.80); bild(f,"nase_schnitt",[.035,y0,.93,h],dict(akku=("6 × 21700",820,520),regler=("Regler",1130,70),motor=("Motor",1500,90),platte=("Mutternplatte",300,60),hinten=("Akkuanschläge",330,510)),cr)
    G={n:[P([q["y"] for q in L],[q[k] for q in L]) for k in("breite","hoehe","z")] for n,L in ((n,json.load(open(f"/home/claude/aero-a68b/geometrie{s}.json"))["rumpf"]) for n,s in(("18650",""),("21700","_21700")))}
    def ring(n,y,t=0): w,hh,z=[float(q(y)) for q in G[n]]; e=2/float(FL.fn(y)); q=np.linspace(0,2*np.pi,400); return np.c_[(w/2-t)*np.sign(np.cos(q))*abs(np.cos(q))**e,z+(hh/2-t)*np.sign(np.sin(q))*abs(np.sin(q))**e]
    T(.035,y0-.040,"Querschnitt im Vergleich"); T(.035,y0-.056,"unter dem Flügel, gleicher Maßstab",12,"normal",GR)
    for i,(n,Z,d) in enumerate((("18650",[(9.5,-16.3),(-9.5,-16.3),(0,.2)],18.5),("21700",[(11,-18.65),(-11,-18.65),(0,.4)],21.4))):
        a=f.add_axes([.03+i*.225,y0-.300,.215,.235]); a.set_aspect("equal"); a.axis("off"); a.set_xlim(-31,31); a.set_ylim(-42,28); R=ring(n,0.); m=R[:,1]<14.; Q=R[m]; Q=Q[np.argsort(-np.arctan2(Q[:,0],-(Q[:,1]+3)))]; a.plot(Q[:,0],Q[:,1],color=KO,lw=3.2)
        r=np.linspace(-31,31,10); a.fill_between(r,14.3,24.6,color=OR,alpha=.18,lw=0); a.plot(r,0*r+14.3,color=OR,lw=1.6); a.plot(r,0*r+24.6,color=OR,lw=1.6)
        for c in Z: a.add_patch(Circle(c,d/2,fc=AK,ec="white",lw=1.2))
        w,hh=[float(q(0.)) for q in G[n][:2]]; a.text(0,-41,f"{n}: {w:.1f} × {hh:.1f} mm".replace(".",","),ha="center",fontsize=13,weight="bold",color=INK)
    T(.51,y0-.040,"Was es bringt"); X=(.51,.74,.865); yy=y0-.068
    rows=[("","18650","21700"),("Zelle","EVE 30PL","EVE 40PL"),("Fluggewicht","1,17 kg","1,32 kg"),("Höchsttempo, 55 A","ca. 321 km/h","ca. 322 km/h"),("Flugzeit bei 200 km/h","10 min","13,5 min"),("Flugzeit bei 250 km/h","5,5 min","7,4 min"),("Erwärmung, 30 s Vollgas","12 °C","7 °C"),("Landetempo","11,1 m/s","11,8 m/s"),("Blei in der Nase","keins","keins")]
    for i,r in enumerate(rows):
        for x,t,b in zip(X,r,(0,0,1)): f.text(x,yy-i*.0245,t,fontsize=12.5,color=INK if i else GR,weight="bold" if (i==0 or b) else "normal")
        f.add_artist(plt.Line2D([.51,.965],[yy-i*.0245-.008]*2,color="#e2e2e2",lw=.8))
    y1=y0-.335; T(.035,y1,"Seitenansicht"); T(.035,y1-.016,"schwarz: neuer Rumpf, blau: bisheriger, grün: Akku",12,"normal",GR); a=f.add_axes([.03,.03,.94,y1-.052]); a.set_aspect("equal"); a.axis("off"); a.set_xlim(-275,350); a.set_ylim(-40,36); ys=np.linspace(-182,345,300)
    for n,c,lw,z in(("21700",KO,3,4),("18650",LI,2,3)): w,hh,zc=G[n]; a.plot(ys,zc(ys)+hh(ys)/2,color=c,lw=lw,zorder=z); a.plot(ys,zc(ys)-hh(ys)/2,color=c,lw=lw,zorder=z)
    for yv in(-73.6,-1.4):
        for zv in(-18.65,.4): a.add_patch(MP([(yv-35.2,zv-10.7),(yv+35.2,zv-10.7),(yv+35.2,zv+10.7),(yv-35.2,zv+10.7)],fc=AK,ec="white",lw=1.2))
    r=np.linspace(0,1,80); zu,zl=FL.wing(0,r); yw=FL.le(0)+r*FL.chord(0); a.add_patch(MP(np.r_[np.c_[yw,zu+17.8],np.c_[yw,zl+17.8][::-1]],fc=OR,alpha=.35,ec=OR,lw=1.6,zorder=5)); a.axvline(229,color=GR,lw=1.2,ls=(0,(4,3)),ymin=.05,ymax=.9); a.text(233,-34,"ab hier gleiche\nForm wie bisher",fontsize=12,color=GR,va="center"); a.text(20,29,"Flügel",fontsize=12,color=INK,ha="center")
    T(.035,.012,"Gerechnet, noch nicht gebaut. Zelldaten 40PL nach Herstellerangabe und unabhängigem Test.",11,"normal",GR); f.savefig(O+"rumpf_21700.png",dpi=100)
anlenkung(); rumpf()
