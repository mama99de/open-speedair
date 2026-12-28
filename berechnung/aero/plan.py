import json,numpy as np,matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages; from matplotlib.patches import Polygon,Rectangle
plt.rcParams.update({"font.family":"DejaVu Sans","font.size":9})
G=json.load(open("geometrie.json")); S=G["sections"]; X=np.array([s["x"] for s in S]);C=np.array([s["chord"] for s in S])
c=lambda x:np.interp(x,X,C); SY=np.array([q['y_le'] for q in S]); le=lambda x:np.interp(x,X,SY); te=lambda x:le(x)+c(x); _s=G['scharnierlinie']; hy=lambda x:np.interp(x,[32,735],[_s['klappe'][0][1],_s['quer'][1][1]])
A=lambda x:np.maximum(3.3,40*(1-np.asarray(x,float)/800)**1.35); gw=lambda x:np.interp(x,[0,800],[20,6]); nr=lambda x:np.ceil(A(x)/1.1).astype(int)
INK="#22252a";COL=dict(st80="#3d4249",biax="#2f7f9e",st100="#7a5ea8",glas="#d9b84a",ud="#e0621b",rov="#c0301c",mitte="#3f9a5b")
NAME=dict(st80="Spread Tow 80 g/m², 45°",biax="Biaxgelege 200 g/m² (±45°)",st100="Spread Tow 100 g/m², 45°",glas="Glasgewebe",ud="UD-Kohle 150 g/m²",rov="Roving 16k",mitte="Mittelverstärkung Biax 200 g/m²")
def page(pdf,t,sub):
    f=plt.figure(figsize=(16.54,11.69)); f.text(.04,.95,t,fontsize=20,weight="bold",color=INK); f.text(.04,.922,sub,fontsize=11,color="#555"); f.text(.04,.022,"open speedAIr · Belegungsplan v2.7 · gerechnet, noch nicht gebaut oder belastet",fontsize=8.5,color="#777"); return f
def ax(f,r): a=f.add_axes(r); a.set_aspect("equal"); a.axis("off"); return a
def strip(a,x0,x1,f0,f1,col,al=1,z=2,hatch=None,mir=False,n=40,ec=None):
    x=np.linspace(x0,x1,n); P=np.r_[np.c_[x,-f0(x)],np.c_[x,-f1(x)][::-1]]
    if mir: P[:,0]*=-1
    a.add_patch(Polygon(P,fc=col,ec=ec or INK,lw=.8,alpha=al,zorder=z,hatch=hatch))
def table(f,r,rows,w,head=True,fs=9.5):
    a=f.add_axes(r); a.axis("off"); t=a.table(cellText=rows,colWidths=w,cellLoc="left",loc="upper left"); t.auto_set_font_size(False); t.set_fontsize(fs)
    for (i,j),q in t.get_celld().items(): q.set_edgecolor("#c8ccd2"); q.set_linewidth(.6); q.PAD=.03; q.set_height(1/max(len(rows),1)); q.set_text_props(color=INK,weight="bold" if head and i==0 else "normal"); q.set_facecolor("#eceef1" if head and i==0 else "white")
    return a
def dim(a,x0,x1,y,t,fs=9): a.annotate("",(x0,y),(x1,y),arrowprops=dict(arrowstyle="<->",lw=.8,color=INK)); a.text((x0+x1)/2,y+6,t,ha="center",fontsize=fs,color=INK)
pdf=PdfPages("/home/claude/Belegungsplan.pdf")
# Seite 1 Fluegel
f=page(pdf,"1  Flügelschalen oben und unten","Beide Formen gleich belegen, spiegelbildlich. Gezeichnet ist die rechte Hälfte, Nase oben. Reihenfolge von der Form nach innen.")
lagen=[("st80",0,800,"Lage 1: Spread Tow 80 g/m² unter 45°, ganze Fläche, 20 mm über die Mitte"),("biax",0,600,"Lage 2 innen: Biaxgelege 200 g/m² von der Mitte bis 600 mm"),("st100",590,800,"Lage 2 außen: Spread Tow 100 g/m² unter 45°, 10 mm Überlappung"),("mitte",0,120,"Lage 3: Mittelverstärkung Biax 200 g/m², durchgehend 240 mm breit")]
y=.755
for k,(cn,x0,x1,t) in enumerate(lagen):
    a=ax(f,[.04,y-k*.155,.62,.13]); strip(a,0,800,le,te,"white",z=1); strip(a,x0,x1,le,te,COL[cn],.9,hatch="//" if cn in("st80","st100") else ("xx" if cn in("biax","mitte") else None)); a.plot([32,735],[-hy(32),-hy(735)],"--",color="white" if cn=="st80" else INK,lw=1,zorder=5)
    if k==0: strip(a,-20,0,lambda x:le(0)+0*x,lambda x:te(0)+0*x,COL[cn],.45)
    a.plot([0,0],[60,-105],"-.",color="#999",lw=.8); a.set_xlim(-30,810); a.set_ylim(-100,75); a.text(0,66,t,fontsize=11,color=INK,weight="bold")
a=ax(f,[.04,.105,.62,.17]); strip(a,0,800,le,te,"white",z=1); strip(a,0,722,lambda x:-gw(x)/2,lambda x:gw(x)/2,COL["rov"],1,3); a.plot([32,735],[-hy(32),-hy(735)],"--",color=INK,lw=1); a.set_xlim(-30,810); a.set_ylim(-145,75); a.text(0,66,"Lage 4: Holmgurt aus 16k-Rovings, dazu gedruckte Hilfsstege (grün)",fontsize=11,weight="bold",color=INK)
hx=np.linspace(30,618,30)
for v in ([32.4,28.3,26.6,20.4],[-25.5,-22.7,-20.5,-14.]): a.plot(hx,-np.interp(hx,[30,232,385,620],v),color='#3f9a5b',lw=2.5,zorder=4)
for x in (0,200,400,600,800): a.plot([x,x],[-92,-98],color=INK,lw=.8); a.text(x,-115,f"{x}",ha="center",fontsize=9)
a.text(400,-140,"Abstand von der Flügelmitte in mm",ha="center",fontsize=9)
rows=[["Abstand\nmm","Tiefe\nmm","Gurt-\nbreite mm","Rovings\nje Gurt"]]+[[f"{x}",f"{c(x):.0f}",f"{gw(x):.0f}",f"{nr(x)}"] for x in (0,100,200,300,400,500,600,700)]
table(f,[.70,.47,.26,.40],rows,[.25]*4)
f.text(.70,.885,"Holmgurt: Rovings nach außen auslaufen lassen",fontsize=11,weight="bold",color=INK)
f.text(.70,.42,"So liest du den Plan",fontsize=11,weight="bold",color=INK)
f.text(.70,.405,"• Gestrichelt: Ruderlinie\n• Grün: gedruckte Hilfsstege 1,2 mm gegen Beulen,\n  auf ganzer Länge mit beiden Schalen verkleben\n• Schraffur //: Faserrichtung 45° zur Flugrichtung\n• Schraffur xx: ±45°, das Gelege gerade auflegen\n• Rovings: 1,1 mm² Laminat je 16k-Strang angenommen.\n  Mit deinem Strang nachmessen und Zahl anpassen.\n• Die Rovings enden gestaffelt, nie mehrere\n  an derselben Stelle.\n• Nasenkante und Endleiste: 3 mm Klebefläche frei\n  halten, Gewebe erst nach dem Angelieren besäumen.\n• Servoöffnungen erst nach dem Entformen schneiden.\n• Ruderabschlüsse (gedruckt): mit einer Lage Spread\n  Tow 80 g/m² unter 45° ummanteln und einkleben.",fontsize=10.5,color=INK,linespacing=1.55,va="top")
pdf.savefig(f); f.savefig("/home/claude/bp1.png",dpi=70); plt.close(f)
# Seite 2 Rumpf + Leitwerk
R=G["rumpf"]; ry=np.array([r["y"] for r in R],float); rh=np.array([r["hoehe"] for r in R],float); rw=np.array([r["breite"] for r in R],float); rz=np.array([r["z"] for r in R],float)
U=np.pi/4*(rw+rh)  # halber Umfang
f=page(pdf,"2  Rumpf und V-Leitwerk","Zwei Rumpfhälften links und rechts. Die Nase ist aus Glas, damit der Empfänger Funkkontakt behält.")
def rs(a,x0,x1,col,hatch=None,al=.9):
    q=np.linspace(x0,x1,60); t=np.interp(q,ry,rz+rh/2); b=np.interp(q,ry,rz-rh/2); a.add_patch(Polygon(np.r_[np.c_[q,t],np.c_[q,b][::-1]],fc=col,ec=INK,lw=.8,alpha=al,hatch=hatch))
L=[([("glas",-188,-55,None),("st80",-70,640,"//")],"Lage 1: vorn Glas 100 g/m², ab hier Spread Tow 80 g/m² unter 45°, 15 mm Überlappung"),([("glas",-188,-55,None),("biax",-70,640,"xx")],"Lage 2: vorn Glas 160 g/m², hinten Biaxgelege 200 g/m²"),([("glas",-188,-70,None),("mitte",-85,140,"xx")],"Lage 3: vorn Glas 160 g/m², Flügelbereich zusätzlich Biaxgelege")]
for k,(ps,t) in enumerate(L):
    a=ax(f,[.04,.76-k*.125,.62,.10]); rs(a,-188,640,"white")
    for cn,x0,x1,h in ps: rs(a,x0,x1,COL[cn],h)
    a.set_xlim(-250,675); a.set_ylim(-35,60); a.text(-188,42,t,fontsize=11,weight="bold",color=INK)
a=ax(f,[.04,.375,.62,.115]); rs(a,-188,640,"white")
for s in (1,-1):
    q=np.linspace(-70,650,50); m=np.interp(q,ry,rz)+s*np.interp(q,ry,rh)*.40; a.plot(q,m,color=COL["ud"],lw=5,solid_capstyle="butt")
a.text(-188,42,"Lage 4: je zwei UD-Streifen 150 g/m² übereinander, 12 mm breit, oben und unten neben der Naht",fontsize=11,weight="bold",color=INK); a.set_xlim(-250,675); a.set_ylim(-60,60)
for x in (-200,0,200,400,600): a.text(x,-42,f"{x}",ha="center",fontsize=9)
a.text(200,-58,"y in mm, 0 = Holmachse",ha="center",fontsize=9)
T=G["leitwerk"]; b,ci,ca=T["halbspannweite"],T["tiefe_innen"],T["tiefe_aussen"]
for k,(cn,t,h) in enumerate([("st80","Leitwerk, Lage 1 und 2: Spread Tow 80 g/m²,\n+45° und −45°, ganze Fläche","//"),("ud","Leitwerk, Lage 3: Holmgurt UD 150 g/m²,\n10 mm breit bei 30 % der Tiefe",None)]):
    a=ax(f,[.04+k*.31,.07,.28,.25]); ts=np.array(T['sections']); P=np.r_[np.c_[ts[:,0],-ts[:,2]],np.c_[ts[:,0],-ts[:,2]-ts[:,1]][::-1]]; a.add_patch(Polygon(P,fc=COL[cn] if k==0 else "white",ec=INK,lw=.9,hatch=h,alpha=.9))
    if k==1: a.add_patch(Polygon([[0,-.05*ci+5],[b-22,-.05*ca+4],[b-22,-.05*ca-4],[0,-.05*ci-5]],fc=COL["ud"],ec=INK,lw=.8))
    a.plot([4,b-16],[-.45*ci,-.45*ca],"--",color="white" if k==0 else INK); a.set_xlim(-5,b+8); a.set_ylim(-75,62); a.text(0,28,t,fontsize=11,weight="bold",color=INK); a.text(b/2,-70,f"{b:.0f} mm lang, Tiefe {ci:.0f} auf {ca:.0f} mm, Spitze gerundet",ha="center",fontsize=9)
rows=[["Bauteil","Lagen von außen nach innen","Dicke ca."],["Flügel, 0 bis 600 mm","80 ST + 200 Biax","0,32 mm"],["Flügel, 600 bis 800 mm","80 ST + 100 ST","0,22 mm"],["Flügelmitte, ± 120 mm","80 ST + 2 × 200 Biax","0,54 mm"],["Rumpfnase","Glas 100 + 160 + 160","0,40 mm"],["Rumpf hinten","80 ST + 200 Biax + 2 × UD","0,32 mm"],["Rumpf am Flügel","80 ST + 2 × 200 Biax","0,54 mm"],["V-Leitwerk","2 × 80 ST + UD-Gurt","0,19 mm"],["Lippe vorn","ca. 10 × Gewebe 200, 0/90°","min. 2 mm"]]
f.text(.69,.885,"Lagenaufbau auf einen Blick",fontsize=11,weight="bold",color=INK); table(f,[.69,.53,.28,.34],rows,[.33,.48,.19],fs=8.6)
f.text(.69,.49,"Hinweise",fontsize=11,weight="bold",color=INK)
f.text(.69,.475,"• ST = Spread Tow\n• Empfänger und Antennen in die Glasnase.\n• Lippe: ca. 10 Lagen Gewebe innen unter die Haut,\n  15 bis 40 mm nach vorn gestaffelt, Flügel in\n  Trennfolie einsetzen und so abformen.\n• Motorspant 3 mm GFK innen auf die nasse Stirn\n  der Nase legen, bevor die Form zugeht.\n• Kohle leitet Strom. Akkuschacht und Kabelwege\n  innen mit einer Lage Glas auslegen.\n• Rumpfnaht: innen mit Nahtband 25 mm\n  oder mit Schlauch andrücken. Gedruckte Form nur\n  mit wenig Druck und erst nach einem Probelauf.\n• Rahmen um die Flügelöffnung: 3 Lagen Gewebe\n  200 g, 14 mm breit, von der Lippe bis y = 69.\n• Mutternplatte und Akkuanschläge einharzen,\n  nicht nur kleben.",fontsize=10.5,color=INK,linespacing=1.55,va="top")
pdf.savefig(f); f.savefig("/home/claude/bp2.png",dpi=70); plt.close(f)
# Seite 3 Zuschnitt und Mengen
S_half=np.trapezoid(C,X)/1e6; pieces=[]
def pc(n,m,l,w,an,col,fr=None): pieces.append((n,m,l,w,an,col,fr or l*w/1e6))
cm=c(0)*1.03+20
pc("F1 Flügel Außenlage","Spread Tow 80 g",830,cm,4,"st80"); pc("F2 Flügel innen","Biax 200 g",630,cm,4,"biax"); pc("F3 Flügel außen","Spread Tow 100 g",225,c(590)*1.03+20,4,"st100"); pc("F4 Flügelmitte","Biax 200 g",240,cm,2,"mitte")
um=lambda a,b_:np.interp(np.linspace(a,b_,30),ry,U).max()+20
pc("R1 Rumpf hinten außen","Spread Tow 80 g",730,um(-70,640),2,"st80"); pc("R2 Rumpf hinten innen","Biax 200 g",730,um(-70,640),2,"biax"); pc("R3 Rumpf am Flügel","Biax 200 g",225,um(-85,140),2,"mitte")
pc("N1 Nase außen","Glas 100 g",150,um(-188,-55),2,"glas"); pc("N2 Nase innen","Glas 160 g",150,um(-188,-55),4,"glas"); pc("L1 Leitwerk","Spread Tow 80 g",190,ci*1.03+20,8,"st80")
f=page(pdf,"3  Zuschnitt und Materialbedarf","Maße mit 10 mm Zugabe je Rand. Spread Tow so ausschneiden, dass die Bänder 45° zur langen Kante laufen.")
a=ax(f,[.04,.09,.44,.80]); y=0
for n,m,l,w,an,col,_ in pieces:
    a.add_patch(Rectangle((0,y-w),l,w,fc=COL[col],ec=INK,lw=.8,alpha=.85,hatch="//" if "Tow" in m else ("xx" if "Biax" in m else None))); a.text(l+12,y-w/2,f"{n}\n{l:.0f} × {w:.0f} mm, {an} Stück",va="center",fontsize=9.5,color=INK); y-=w+16
a.set_xlim(-5,1120); a.set_ylim(y,10)
gsm={"Spread Tow 80 g":80,"Spread Tow 100 g":100,"Biax 200 g":200,"Glas 100 g":100,"Glas 160 g":160}; tot={}
for n,m,l,w,an,col,fl in pieces: tot[m]=tot.get(m,0)+fl*an
rows=[["Material","Zuschnitt\nm²","kaufen mit\n25 % Reserve","Fasergewicht\ng"]]; fas=0
for m,v in tot.items(): rows.append([m,f"{v:.2f}".replace(".",","),f"{v*1.25:.2f} m²".replace(".",","),f"{v*gsm[m]:.0f}"]); fas+=v*gsm[m]
xs=np.linspace(0,785,300); rl=2*2*np.trapezoid(nr(xs),xs)/1e3; rows.append(["Roving 16k",f"{rl:.0f} m",f"{rl*1.15:.0f} m",f"{rl*1.0:.0f}"]); ud=(8*.72*.012+4*.17*.010); rows.append(["UD-Kohle 150 g",f"{ud:.2f}".replace(".",","),f"{ud*1.25:.2f} m²".replace(".",","),f"{ud*150:.0f}"]); fas+=rl+ud*150
f.text(.55,.885,"Materialbedarf für ein Modell",fontsize=11,weight="bold",color=INK); table(f,[.55,.57,.42,.30],rows,[.31,.2,.25,.24],fs=9.5)
harz=fas*.95
f.text(.55,.52,"Harz",fontsize=11,weight="bold",color=INK); f.text(.55,.46,f"Fasern im Zuschnitt zusammen rund {fas:.0f} g. Dazu etwa {harz:.0f} g Harz mit Härter,\nmit Verschnitt im Becher rund {harz*1.4/50:.0f}".replace(".",",")+"0 g. In Portionen anrühren: Dein Harz hat 55 min Topfzeit." if False else f"Fasern im Zuschnitt zusammen rund {fas:.0f} g, dazu etwa {harz:.0f} g Harz mit Härter.\nMit Rest im Becher rund {round(harz*1.4,-1):.0f} g einplanen. In kleinen Portionen anrühren, Topfzeit beachten.",fontsize=10.5,color=INK,linespacing=1.6)
f.text(.55,.40,"Reihenfolge beim Laminieren",fontsize=11,weight="bold",color=INK)
f.text(.55,.385,"1.  Form trennen, dünn mit Harz einstreichen und leicht angelieren lassen\n2.  Außenlage auflegen, von der Mitte nach außen andrücken, keine Blasen\n3.  Innenlagen auflegen, Übergänge gestaffelt\n4.  Rovings tränken, abstreifen und auf der Holmachse ablegen\n5.  Abreißgewebe dort, wo später geklebt wird, dann Vlies und Vakuum\n6.  Vor dem Verkleben: Stege, Hilfsstege und Schraubbuchsen trocken einpassen\n7.  Mit eingedicktem Harz verkleben, Formen verschrauben, über Nacht aushärten\n8.  Erst nach vollem Aushärten entformen. Tempern nur außerhalb der gedruckten Form\n9.  Flügel mit Gewichten belasten, bevor er fliegt",fontsize=10.5,color=INK,linespacing=1.6,va="top")
pdf.savefig(f); f.savefig("/home/claude/bp3.png",dpi=70); plt.close(f); pdf.close(); print(tot,rl,fas,harz)
