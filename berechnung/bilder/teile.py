src=open("/home/claude/bilder/rumpf21.py").read(); exec(src[:src.index("def anlenkung")])
from matplotlib.patches import Rectangle as Re
f=plt.figure(figsize=(12,17.4),facecolor="white"); T=tafel(f)
T(.045,.962,"Teileübersicht",27); T(.045,.943,"Alle Kaufteile für Antrieb und Steuerung. Die Nummern zeigen den Einbauort, Rumpf für 18650.",13.5,"normal",GR)
a=f.add_axes([.02,.60,.96,.335]); a.set_aspect("equal"); a.axis("off"); a.set_xlim(-815,815); a.set_ylim(-655,305)
G=FL.G; hs=G["scharnierlinie"]; hk=lambda v:np.interp(v,[32,337,340,735],[hs["klappe"][0][1],hs["klappe"][1][1],hs["quer"][0][1],hs["quer"][1][1]])
yy=np.linspace(-188,640,400); w=FL.fw(yy)/2; add=lambda q,c,z,**k:a.add_patch(MP(q,fc=c,ec="none",zorder=z,**k))
add(np.r_[np.c_[w,-yy],np.c_[-w,-yy][::-1]],"#c4cad1",3); x=np.linspace(0,800,300)
for s in(1,-1):
    add(np.r_[np.c_[s*x,-FL.le(x)],np.c_[s*x,-FL.te(x)][::-1]],"#dfe3e7",2)
    for x0,x1 in((32,337),(340,728)): v=np.linspace(x0,x1,60); add(np.r_[np.c_[s*v,-hk(v)],np.c_[s*v,-FL.te(v)][::-1]],"#c4cad1",3)
    c=np.cos(np.radians(42)); TS=FL.TS; add(np.r_[np.c_[s*(8+TS[:,0]*c),-580-TS[:,2]],np.c_[s*(8+TS[:,0]*c),-580-TS[:,2]-TS[:,1]][::-1]],"#dfe3e7",2)
R=lambda x,y,b,l,c,z=6:a.add_patch(Re((x-b/2,-y-l),b,l,fc=c,ec="white",lw=.8,zorder=z))
v=np.linspace(-264,-221,40); r=19*np.sqrt(np.clip((v+264)/43,0,1))**1.15; add(np.r_[np.c_[r,-v],np.c_[-r,-v][::-1]],OR,6); a.plot([-89,89],[229]*2,color=INK,lw=4.5,zorder=5,solid_capstyle="round")
R(0,-220,37,32,"#5a6068"); R(0,-177,20,50,LI); R(0,-115,37,132,AK); R(0,-120,14,18,"#8b5fbf",7)
for s in(1,-1): R(s*110,8,23.5,16.8,LI); R(s*356,7,20,16.6,LI); R(s*5.2,150,8,23.5,LI)
def nr(n,p,q): a.plot([p[0],q[0]],[p[1],q[1]],color=INK,lw=1,zorder=9); a.plot(*p,"o",ms=4.5,color=INK,zorder=9); a.add_patch(Circle(q,25,fc=INK,ec="white",lw=1.5,zorder=10)); a.text(*q,str(n),color="white",fontsize=14,weight="bold",ha="center",va="center_baseline",zorder=11)
nr(1,(80,229),(150,270)); nr(2,(-10,248),(-100,275)); nr(3,(-14,206),(-150,215)); nr(4,(8,152),(120,190)); nr(5,(-14,70),(-150,130)); nr(6,(5,112),(170,120))
for s in(1,-1): nr(7,(s*110,-17),(s*190,-130)); nr(8,(s*356,-15),(s*430,-130)); 
nr(9,(8,-162),(110,-215)); nr(10,(12,40),(330,75))
rows=[("1","Luftschraube","Klappblätter 7 × 12,5 Zoll, z. B. LP2","1 Paar","43 €"),("2","Spinner","38 mm mit Mittelstück, 5-mm-Bohrung","1","ca. 25 €"),("3","Motor","Hobbywing XRotor 3115, 1050 KV","1","22 €"),("4","Regler","Sequre 28120 mit ESCape32 und 10-A-BEC","1","62 €"),("5","Akku","EVE INR18650-30PL, für Rumpf 2: EVE INR21700-40PL","6","je 4–6 €*"),("6","Empfänger","ExpressLRS mit 6 PWM-Ausgängen","1","ca. 20 €"),("7","Servo Wölbklappe","KST X08 Plus V6","2","je 43–52 €"),("8","Servo Querruder","KST X06 V6, 7 mm hoch","2","je 40–43 €"),("9","Servo V-Leitwerk","KST X08 V6","2","je 45–49 €"),("10","Temperaturfühler","am Akku, mit Telemetrie","1","ca. 10 €"),("–","Tempomesser","Staurohr oder GPS, Einbauort noch offen","1","ca. 15–30 €"),("–","Kabel und Stecker","mindestens 60 A, Balancerkabel 6S","1 Satz","ca. 20 €")]
X=(.045,.095,.295,.775,.955); y=.575
for x_,t in zip(X[1:],("Teil","Empfehlung","Menge","Preis")): f.text(x_,y,t,fontsize=12.5,color=GR,ha="right" if t=="Preis" else "left")
ln=lambda y,c="#e3e6ea":f.add_artist(plt.Line2D([.045,.955],[y,y],color=c,lw=1))
ln(y-.011,"#b9bfc7")
for i,q in enumerate(rows):
    yy_=y-.034-i*.0355
    for k,(x_,t) in enumerate(zip(X,q)): f.text(x_,yy_,t,fontsize=14,weight="bold" if k<2 else "normal",color=INK,ha="right" if k==4 else "left")
    ln(yy_-.0125)
y2=y-.034-12*.0355-.004; T(.045,y2,"Zusammen rund 530 €",17)
f.text(.045,y2-.016,"Stand Dezember 2026, ohne Versand. „ca.“ ist geschätzt. * 18650 geschätzt, Preis der 21700 noch prüfen.\nVor dem Kauf: Drehzahlfreigabe der Klappblätter (22.000 U/min) erfragen. Alle Servos müssen 8,4 V vertragen.\nDazu kommen Faser, Harz, Filament und Kleinteile, siehe Einkaufsliste.",fontsize=12,color=GR,va="top",linespacing=1.5)
f.savefig(O+"teile.png",dpi=110)
