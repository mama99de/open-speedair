from flug import *; import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt; from matplotlib.collections import PolyCollection; from matplotlib.patches import Polygon as MP
plt.rcParams["font.family"]=["Inter","DejaVu Sans"]; INK="#14171c";GR="#5f6670";BL="#2a78d6";OR="#eb6834"; m0=1.172
D=pickle.load(open("erg.pkl","rb")); ko=lambda v,n=1:f"{v:.{n}f}".replace(".",",").replace("-","−")
f=plt.figure(figsize=(15,24),facecolor="white"); T=lambda x,y,s,z=16,w="bold",c=INK:f.text(x,y,s,fontsize=z,weight=w,color=c)
def ax(b,xl=None,yl=None):
    a=f.add_axes(b); [a.spines[s].set_visible(False) for s in("top","right","left")]; a.spines["bottom"].set_color("#c9ced4"); a.tick_params(length=0,labelsize=12,colors=GR); a.grid(axis="y",color="#e8eaed",lw=1); a.set_axisbelow(True)
    if xl: a.set_xlabel(xl,fontsize=12.5,color=GR)
    fm=lambda v,p:f"{v:g}".replace(".",",").replace("-","−"); a.xaxis.set_major_formatter(fm); a.yaxis.set_major_formatter(fm); return a
T(.04,.970,"Wirbelgitter-Analyse nach Art von FLZ_Vortex",25); T(.04,.956,"Eigenes Rechenprogramm, nicht FLZ_Vortex selbst. 18650-Rumpf, 1,17 kg, ohne Propeller, je Zustand ausgetrimmt.",13,"normal",GR)
# Panelbild
p0=punkt(m0,20); R=p0["R"]; U=R["F"]; T(.04,.930,"Druckverteilung auf dem Gitter bei 72 km/h"); T(.04,.919,"Je dunkler, desto mehr Auftrieb je Fläche",12.5,"normal",GR)
a=f.add_axes([.03,.70,.94,.215]); a.set_aspect("equal"); a.axis("off"); P=[];C=[]
for i,q in enumerate(N.A):
    A,B=q["q"]; ii=np.where((N.i==N.i[i]))[0]; 
Pn=[]
def ecken():
    out=[]
    for k in np.unique(N.i):
        ii=np.where(N.i==k)[0]; t=ST[k]; ya=N.a[ii,1]; yb=N.b[ii,1]
        for nn,j in enumerate(ii):
            if nn+1<len(ii): e1,e2=ya[nn+1],yb[nn+1]
            else: e1,e2=t["teq"][0][1],t["teq"][1][1]
            out.append((j,[(N.a[j,0],ya[nn]),(N.b[j,0],yb[nn]),(N.b[j,0],e2),(N.a[j,0],e1)]))
    return out
for j,q in ecken():
    q=np.array(q)*1e3; ar=.5*abs(np.dot(q[:,0],np.roll(q[:,1],1))-np.dot(q[:,1],np.roll(q[:,0],1)))*1e-6; d=np.linalg.norm(R["F"][j]@np.array([[0],[0],[1]]))/ar/(.5*rho)*np.sign(R["F"][j][2])
    for sg in(1,-1): P.append(q*[sg,1]); C.append(d)
yy=np.linspace(-188,640,300); w=F.fw(yy)/2; a.add_patch(MP(np.r_[np.c_[w,yy],np.c_[-w,yy][::-1]],fc="#dfe3e7",zorder=0))
from matplotlib.colors import LinearSegmentedColormap as LS
cm=LS.from_list("b",["#e2ecf8","#86b6ef","#2a78d6","#0d366b"]); pc=PolyCollection(P,array=np.clip(C,0,2),cmap=cm,edgecolors="white",linewidths=.25); pc.set_clim(0,1.2); a.add_collection(pc); a.set_xlim(-815,815); a.set_ylim(655,-200)
ypn=CG[1]*1e3; NP=ypn+D["smr"]*MAC*1e3
# ca-Verteilung
def vert(b,p,ti,su,kl):
    T(b[0]-.03,b[1]+b[3]+.026,ti); T(b[0]-.03,b[1]+b[3]+.014,su,12.5,"normal",GR); a=ax(b,"Abstand von der Rumpfmitte in mm"); k=iw&(xs<792); a.plot(xs[k],p["mx"][k],color=OR,lw=2.5); a.plot(xs[k],p["R"]["cl"][k],color=BL,lw=2.5); a.fill_between(xs[k],p["R"]["cl"][k],p["mx"][k],color="#eceef1",lw=0); a.set_ylim(0,1.6 if kl else 1.3); a.set_xlim(0,800)
    a.text(250,np.interp(250,xs[k],p["mx"][k])+.05,"ca, den das Profil höchstens schafft",fontsize=12.5,color=INK); a.text(250,np.interp(250,xs[k],p["R"]["cl"][k])-(.30 if kl else .17),"ca im Flug",fontsize=12.5,color=INK); return a
pA=punkt(m0,13.); pB=punkt(m0,13.,10,4)
vert([.07,.555,.40,.095],pA,"Abreißreserve bei 47 km/h, ohne Klappen",f"Die Reserve ist außen am Randbogen am kleinsten",0)
vert([.56,.555,.40,.095],pB,"Abreißreserve bei 47 km/h, mit Klappen","Wölbklappe 10°, Querruder 4°",1)
# Auftriebsverteilung
b=[.07,.385,.40,.105]; T(.04,b[1]+b[3]+.026,"Auftriebsverteilung"); T(.04,b[1]+b[3]+.014,"Auftrieb je Meter Spannweite in N, bei 72 km/h",12.5,"normal",GR); a=ax(b,"Abstand von der Rumpfmitte in mm"); G_=-R["G"][iw]*rho*400; L0=(G_*bs[iw]).sum()*4/np.pi/.8; x=np.linspace(0,800,300); a.plot(x,L0*np.sqrt(1-(x/800)**2),color="#8a929c",lw=2.5,ls=(0,(4,2))); a.plot(xs[iw],G_,color=BL,lw=2.5); a.set_xlim(0,800); a.set_ylim(0,L0*1.2); eo=R["CLw"]**2/np.pi/16; a.legend(["Ellipse (Ideal)","open speedAIr"],frameon=False,fontsize=12.5,loc="lower left",labelcolor=INK)
# Gesamtpolare
b=[.56,.385,.40,.105]; T(.53,b[1]+b[3]+.026,"Widerstand nach Herkunft"); T(.53,b[1]+b[3]+.014,"Beiwert cW mal 1000",12.5,"normal",GR); a=ax(b); W=[13,15,20,30,50,89]; Q=[punkt(m0,v) for v in W]; bo=np.zeros(6)
for k,c,l in(("CDf",BL,"Flügelprofil"),("CDi",OR,"induziert"),("CDr","#1baf7a","Rumpf"),("CDl","#eda100","Leitwerk")): h=np.array([q[k] for q in Q])*1e3; a.bar(range(6),h,.6,bottom=bo,color=c,label=l,edgecolor="white",linewidth=1.5); bo+=h
for i,v in enumerate(bo): a.text(i,v+.7,ko(v),ha="center",fontsize=12.5,color=INK)
a.xaxis.set_major_locator(matplotlib.ticker.FixedLocator(range(6))); a.set_xticklabels([f"{v*3.6:.0f}" for v in W]); a.set_xlabel("km/h",fontsize=12.5,color=GR); a.set_yticks([]); a.set_ylim(0,max(bo)*1.12); a.legend(frameon=False,fontsize=12.5,loc="upper right",labelcolor=INK)
# Gleitpolare
Vs=np.r_[np.arange(12.2,20,.4),np.arange(20,41,1.5)]
for (b,ti,su,key) in(([.07,.215,.40,.105],"Sinken im Gleitflug","m/s, Motor aus, Propeller angeklappt","sink"),([.56,.215,.40,.105],"Gleitzahl","Meter Strecke je Meter Höhe","E")):
    T(b[0]-.03,b[1]+b[3]+.026,ti); T(b[0]-.03,b[1]+b[3]+.014,su,12.5,"normal",GR); a=ax(b,"km/h")
    for m,c,l in((1.172,BL,"18650, 1,17 kg"),(1.316,OR,"21700, 1,32 kg")):
        vm=D["ab",m,0]["V"]; v=Vs[Vs>vm]; H=np.array([punkt(m,z)[key] for z in v]); a.plot(v*3.6,H,color=c,lw=2.5,label=l); i=H.argmin() if key=="sink" else H.argmax(); a.plot(v[i]*3.6,H[i],"o",ms=9,color=c,mec="white",mew=2); print(l,key,"%.1f km/h %.2f"%(v[i]*3.6,H[i]))
        if m==1.172: a.annotate(ko(H[i],2 if key=="sink" else 0),(v[i]*3.6,H[i]),(0,-19) if key=="sink" else (-20,4),textcoords="offset points",fontsize=12.5,ha="center",color=INK)
    a.set_xlim(40,148); a.legend(frameon=False,fontsize=12.5,loc="lower left" if key=="sink" else "upper right",labelcolor=INK)
    if key=="sink": a.set_ylim(6.5,0)
    else: a.set_ylim(0,29)
# Trimm
b=[.07,.055,.40,.10]; T(.04,b[1]+b[3]+.026,"Höhenruder zum Austrimmen"); T(.04,b[1]+b[3]+.014,"Grad, minus heißt gezogen",12.5,"normal",GR); a=ax(b,"km/h"); pp=D["pol",m0]; a.plot([q["V"]*3.6 for q in pp],[q["h"] for q in pp],color=BL,lw=2.5); a.axhline(0,color="#9aa4b2",lw=1); a.set_ylim(-7.5,1); a.set_xlim(40,325)
T(.53,.181,"Kennwerte"); K=[("Neutralpunkt",f"y = {ko(NP)} mm"),("Schwerpunkt",f"y = {ko(ypn)} mm"),("Stabilitätsmaß",f"{ko(D['smr']*100,0)} % (3D-Strömung: 17 %)"),("Einstellwinkeldifferenz","0°"),("Auftriebsanstieg",f"{ko(D['dc'],3)} je Grad"),("Abriss ohne Klappen",f"{ko(D['ab',m0,0]['V']*3.6,0)} km/h, CA {ko(D['ab',m0,0]['CL'],2)}"),("Abriss mit Klappen",f"{ko(D['ab',m0,10]['V']*3.6,0)} km/h, CA {ko(D['ab',m0,10]['CL'],2)}")]
for i,(k,v) in enumerate(K): T(.53,.160-i*.0168,k,13.5,"normal",GR); T(.72,.160-i*.0168,v,13.5)
T(.04,.012,"open speedAIr v2.8, Entwurf, noch nicht gebaut. Nur Rechenwerte.",11,"normal",GR); f.savefig("/home/claude/open-speedair/bilder/wirbelgitter.png",dpi=95)
pe=D["ab",m0,0]; k=iw&(xs<735); print("bei Abriss: Auslastung innen/200/400/600/730",[round(float(np.interp(x,xs[iw],(pe["R"]["cl"]/pe["mx"])[iw])),2) for x in(50,200,400,600,730,780)]); pe=D["ab",m0,10]; print([round(float(np.interp(x,xs[iw],(pe["R"]["cl"]/pe["mx"])[iw])),2) for x in(50,200,400,600,730,780)])
R=N.loese(3); Fl=N.str; RW=Netz(leitwerk=False).loese(3); print("Oswald Fluegel %.3f"%(RW["CL"]**2/np.pi/16/RW["CDi"]))
