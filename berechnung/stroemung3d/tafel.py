import sys; from bild import *
FALL,ORD=sys.argv[1],sys.argv[2]; V=89.; o=lade2(FALL,ORD)
import os
E_={k:pickle.load(open(f"erg_{k}.pkl","rb"))[0] for k in[os.path.basename(p)[4:-4] for p in glob.glob("erg_*.pkl")]}; q=.5*1.2*V*V*.16
def su(k): R=sum(E_[k].values()); return R[0].sum(),R[1].sum()/q,R[2].sum()/q/.108
al=[-1,0,2,5]; P=[su(f"mittel_a{a}") for a in al]; print(P)
f=plt.figure(figsize=(15,19.2),facecolor="white"); T=lambda x,y,s,fs=15,w="bold",c=INK,**k:f.text(x,y,s,fontsize=fs,weight=w,color=c,**k)
T(.035,.965,"3D-Strömungsrechnung bei 320 km/h",25); T(.035,.949,"Geradeausflug, Strömung überall turbulent angenommen, ohne Propeller. Rot: Überdruck, blau: Unterdruck.",13,"normal",GR)
a=f.add_axes([.01,.60,.98,.345]); a.set_aspect("equal"); a.axis("off")
for bl,s in(((0,0,1),1),((0,0,-1),-1)):
    Q,C=flaechen(o,[0,1],bl,V); pc=PolyCollection([p*[s,1] for p in Q],array=C,cmap="RdBu_r",edgecolors="face",linewidths=.25,rasterized=True); pc.set_clim(-.45,.45); a.add_collection(pc)
a.set_xlim(-830,830); a.set_ylim(665,-290); a.text(430,170,"Oberseite",ha="center",fontsize=14,weight="bold",color=INK); a.text(-430,170,"Unterseite",ha="center",fontsize=14,weight="bold",color=INK)
ca=f.add_axes([.70,.655,.22,.011]); cb=f.colorbar(pc,cax=ca,orientation="horizontal"); cb.set_ticks([-.45,0,.45]); cb.set_ticklabels(["Unterdruck","0","Überdruck"]); cb.outline.set_visible(False); ca.tick_params(length=0,labelsize=12,colors=GR)
T(.035,.575,"Schnitt durch die Rumpfmitte"); T(.035,.561,"Luftgeschwindigkeit in km/h, dunkel ist abgebremste Luft",12.5,"normal",GR)
a=f.add_axes([.035,.375,.93,.18]); Q,C=symebene(o,V); pc=PolyCollection(Q,array=C*V*3.6,cmap="viridis",edgecolors="face",linewidths=.3,rasterized=True); pc.set_clim(180,380); a.add_collection(pc); a.set_xlim(-320,730); a.set_ylim(-110,140); a.set_aspect("equal"); a.axis("off"); a.set_facecolor("white")
ca=f.add_axes([.70,.572,.22,.009]); cb=f.colorbar(pc,cax=ca,orientation="horizontal"); cb.set_ticks([180,280,380]); cb.outline.set_visible(False); ca.tick_params(length=0,labelsize=12,colors=GR)
def achse(a):
    for s in("top","right","left"): a.spines[s].set_visible(False)
    a.spines["bottom"].set_color("#c9ced4"); a.tick_params(length=0,labelsize=12,colors=GR); a.grid(axis="y",color="#e8eaed",lw=1); a.set_axisbelow(True)
# Widerstand
T(.035,.335,"Widerstand in Newton"); T(.035,.321,"alles turbulent, 3D-Werte vom feinsten Netz",12.5,"normal",GR)
a=f.add_axes([.035,.075,.42,.215]); K=["Flügel","Rumpf und Motor","Leitwerk"]; R=E_[FALL+"_a-1"]; cf=[R["Flügel"][0].sum(),R["Rumpf"][0].sum()+R["Motor, Spinner"][0].sum(),R["Leitwerk"][0].sum()]; ef=[8.26,1.37,.99]
x=np.arange(3); b1=a.bar(x-.2,ef,.37,color="#9aa4b2",label="bisherige Formeln und XFOIL"); b2=a.bar(x+.2,cf,.37,color="#2a78d6",label="3D-Strömungsrechnung"); a.set_xticks(x,K); achse(a); a.set_ylim(0,max(cf+ef)*1.22); a.set_yticks([])
for b in(b1,b2): 
    for r_ in b: a.text(r_.get_x()+r_.get_width()/2,r_.get_height()+.12,f"{r_.get_height():.1f}".replace(".",","),ha="center",fontsize=13,color=INK)
a.legend(frameon=False,fontsize=12.5,loc="upper right",labelcolor=INK)
# Moment
T(.54,.335,"Längsstabilität"); T(.54,.321,"Nickmoment um den Schwerpunkt, fallend heißt stabil",12.5,"normal",GR)
a=f.add_axes([.575,.09,.39,.205]); CA=[p[1] for p in P]; CM=[p[2] for p in P]; a.plot(CA,CM,color="#2a78d6",lw=2.5); a.plot(CA,CM,"o",ms=9,color="#2a78d6",mec="white",mew=2); achse(a); a.axhline(0,color="#9aa4b2",lw=1); a.set_xlabel("Auftriebsbeiwert",fontsize=12.5,color=GR); a.xaxis.set_major_formatter(lambda v,p:f"{v:.1f}".replace(".",",")); a.yaxis.set_major_formatter(lambda v,p:f"{v:.2f}".replace(".",",")); a.set_ylim(-.115,.02); a.set_yticks([-.1,-.05,0])
for a_,x_,y_ in zip(al,CA,CM): a.annotate(f"{a_}°".replace("-","−"),(x_,y_),(-2,-24) if a_==-1 else ((-14,12) if a_==5 else (10,8)),textcoords="offset points",fontsize=12.5,color=INK)
T(.035,.018,sys.argv[3]+" Entwurf, noch nicht gebaut, keine Messwerte.",11,"normal",GR)
f.savefig("/home/claude/open-speedair/bilder/stroemung.png",dpi=100)
