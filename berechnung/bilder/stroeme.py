import sys,json,numpy as np,matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
C1,C2,C3=sys.argv[1:4]; INK="#191919";G="#666666"
R=json.load(open("/home/claude/aero-a68b/erg/stroeme.json")); K=np.array(R["kmh"]); a=lambda k:np.array([np.nan if v is None else v for v in R[k]],float)
sys.path.insert(0,"/home/claude/aero-a68b"); import kuehlung
plt.rcParams["font.family"]="DejaVu Sans"
f=plt.figure(figsize=(14,12),facecolor="white"); f.text(.06,.962,"Antriebsströme und Kühlung",fontsize=24,weight="bold",color=INK); f.text(.06,.94,"open speedAIr · 6S1P EVE 30PL, Motor 3115 mit 1050 KV, Luftschraube 7×12,5 · gerechnet, nicht gemessen",fontsize=12,color=G)
def stil(x,t):
    x.set_title(t,loc="left",fontsize=14,weight="bold",color=INK,pad=12); [x.spines[s].set_visible(False) for s in ("top","right","left")]; x.spines["bottom"].set_color("#bbb"); x.grid(axis="y",color="#e6e6e6",lw=1); x.tick_params(colors=G,length=0,labelsize=11)
x=f.add_axes([.06,.535,.80,.35]); stil(x,"Akkustrom über dem Tempo (Ampere)")
x.plot(K,a("voll"),color=C2,lw=2); x.plot(K,a("ib"),color=C1,lw=2.6); x.plot(K,a("level"),color=C3,lw=2.6)
x.axhline(55,color="#999",lw=1,ls=(0,(4,3)),zorder=0); x.set_xlim(0,340); x.set_ylim(0,95)
def lab(x,y,t,c,ax): ax.annotate(t,(1,y),xycoords=("axes fraction","data"),xytext=(22,0),textcoords="offset points",va="center",fontsize=11,color=INK,annotation_clip=False); ax.plot([1.008,1.022],[y,y],transform=ax.get_yaxis_transform(),color=c,lw=3,clip_on=False)
lab(0,72,"Vollgas ohne Grenze,\nAkku voll",C2,x); lab(0,57,"Vollgas mit 55-A-\nGrenze",C1,x); lab(0,43,"waagerecht mit\ngleichem Tempo",C3,x)
i=int(np.nanargmax(a("voll"))); x.annotate("bis %.0f A"%a("voll")[i],(K[i],a("voll")[i]),xytext=(0,8),textcoords="offset points",ha="center",fontsize=11,color=INK)
for k in (200,): j=list(K).index(k); x.annotate("%.0f A"%a("level")[j],(k,a("level")[j]),xytext=(8,-14),textcoords="offset points",fontsize=11,color=INK); x.plot(k,a("level")[j],"o",ms=8,color=C3,mec="white",mew=2)
x.text(3,56.5,"Grenze im Regler: 55 A",fontsize=10.5,color=G); x.set_xlabel("Tempo in km/h",color=G,fontsize=11)
y=f.add_axes([.06,.09,.80,.35]); stil(y,"Temperatur der Motorwicklung bei Vollgas mit 325 km/h (°C, grob gerechnet)")
E={}
for fr,c in ((False,C2),(True,C1)):
    r=[kuehlung.temp(325,55,fr,90,kf=k) for k in (.6,1.,1.4)]; t=np.linspace(0,90,91); q=[np.interp(t,b[0],b[1][0]) for b in r]; y.fill_between(t,q[2],q[0],color=c,alpha=.15,lw=0); y.plot(t,q[1],color=c,lw=2.6); E[fr]=(q[1][-1],q[1][30]); y.plot(30,q[1][30],"o",ms=8,color=c,mec="white",mew=2,zorder=5); y.annotate("%.0f °C"%(round(q[1][30]/5)*5),(30,q[1][30]),xytext=(-10,10),textcoords="offset points",ha="right",fontsize=11,color=INK)
lab(0,E[False][0]-6,"eng im Rumpf\n(alter Entwurf)",C2,y); lab(0,E[True][0],"frei im Luftstrom\n(neu)",C1,y); y.set_xlim(0,90); y.set_ylim(0,260); y.axvline(30,color="#999",lw=1,ls=(0,(4,3)),zorder=0); y.text(31,8,"erlaubte Vollgaszeit: 30 s",fontsize=10.5,color=G); y.set_xlabel("Sekunden Vollgas",color=G,fontsize=11)
f.text(.06,.028,"Helle Bänder: Unsicherheit der äußeren Kühlung ±40 %. Grenze guter Wicklungen meist 150 °C oder mehr, Herstellerangabe beachten.",fontsize=10.5,color=G)
f.savefig("/home/claude/open-speedair/bilder/stroeme.png",dpi=115)
