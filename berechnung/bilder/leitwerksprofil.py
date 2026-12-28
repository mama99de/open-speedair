import sys,json,numpy as np,matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
sys.path.insert(0,"/home/claude/aero-a68b"); from lwprofil import *
INK="#191919";GR="#666666"; K=[("NACA 0008","NACA 0008","#f47230"),("JX-Fe-250","JX-Fe-250 (J. Günzel)","#00b894"),("eigen naca0008","open speedAIr","#257de0")]
D=json.load(open("/home/claude/aero-a68b/erg/lwcheck.json")); S={"NACA 0008":voll(halb(lade("naca0008"))[0]),"JX-Fe-250":voll(halb(lade("JX-Fe-250"))[0]),"eigen naca0008":np.array(json.load(open("/home/claude/aero-a68b/erg/profil_leitwerk.json")))}
f=plt.figure(figsize=(13,12.2),facecolor="white"); T=lambda x,y,s,z=16,c=INK,w="bold": f.text(x,y,s,fontsize=z,color=c,weight=w)
T(.06,.957,"Das neue Leitwerksprofil",24); T(.06,.932,"Drei symmetrische Profile, alle mit gleich dicker Hinterkante (0,6 %), gerechnet mit XFOIL",12.5,GR,"normal")
def ax(b,x,y): a=f.add_axes(b); [s.set_visible(False) for s in a.spines.values()]; a.grid(color="#e8e8e8"); a.set_axisbelow(True); a.tick_params(length=0,colors=GR,labelsize=11); a.set_xlabel(x,color=GR,fontsize=11); a.set_ylabel(y,color=GR,fontsize=11); return a
T(.06,.885,"Form"); T(.06,.866,"Höhe rund 3-fach überhöht",12,GR,"normal"); a=ax([.07,.635,.88,.215],"Profiltiefe in %","Höhe in %")
for k,n,c in K: v=S[k]*100; a.plot(v[:,0],v[:,1],color=c,lw=2.4,label=n+f", {D[k]['dick']:.1f} % dick".replace(".",","))
a.set_ylim(-4.6,4.6); f.legend(*a.get_legend_handles_labels(),frameon=False,fontsize=12,ncol=3,loc="upper right",bbox_to_anchor=(.955,.905),labelcolor=INK)
T(.06,.557,"Ruderwirkung um die Mitte beim Landen"); T(.06,.538,"40 km/h, Anstellwinkel 0",12,GR,"normal"); a=ax([.07,.09,.38,.425],"Ruderausschlag in Grad","Auftriebsbeiwert")
for k,n,c in K: y=[0]+D[k]["ruder"]["45000.0"][:4]; a.plot(range(5),y,color=c,lw=2.4,marker="o",ms=8,mec="white",mew=1.5)
a.set_xlim(-.1,4.2); a.set_xticks(range(5)); a.set_ylim(0,.21); a.set_yticks([0,.05,.1,.15,.2]); a.yaxis.set_major_formatter(lambda v,p:f"{v:.2f}".replace(".",","))
T(.53,.557,"Widerstand bei etwa 320 km/h"); T(.53,.538,"cd × 10.000, weniger ist besser",12,GR,"normal"); a=ax([.55,.09,.4,.425],"",""); a.grid(axis="x",visible=False); a.set_yticks([])
for i,(k,n,c) in enumerate(K):
    for j in range(3): v=D[k]["cd"][0][j]; a.bar(j+(i-1)*.27,v,.25,color=c); a.text(j+(i-1)*.27,v+1.2,f"{v:.0f}",ha="center",fontsize=11.5,color=INK)
a.set_xticks(range(3),["ruhige Luft","etwas Turbulenz","stark turbulent\n(Propellerstrahl)"]); a.tick_params(axis="x",labelsize=11.5)
T(.06,.022,"Gerechnet, nicht im Windkanal gemessen. JX-Fe-250: Jochen Günzel, github.com/jxjo/Airfoils, CC BY-SA 4.0.",10.5,GR,"normal")
f.savefig("/home/claude/open-speedair/bilder/leitwerksprofil.png",dpi=110)
