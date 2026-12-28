import sys,json,numpy as np,matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
sys.path.insert(0,"/home/claude/formen-a68b"); from flaeche import *; import aerosandbox as asb
plt.rcParams["font.family"]="DejaVu Sans"; INK="#191919";GR="#666666";C="#257de0";R_="#f47230"
print([(s["x"],round(s["chord"],1),s["foil"]) for s in G["sections"]])
r=(1-np.cos(np.linspace(0,np.pi,241)))/2
def kontur(q):
    A=np.array(G["foils"][q]) if q in G["foils"] else None; return A
def oz(A):
    i=np.argmin(A[:,0]); a,b=A[:i+1][::-1],A[i:]; x=np.linspace(0,1,1001); u=np.interp(x,a[:,0],a[:,1]);l=np.interp(x,b[:,0],b[:,1]); return x,np.maximum(u,l),np.minimum(u,l)
mh=np.array(asb.Airfoil("mh54").coordinates); N=[("wurzel","Wurzelprofil","vom Rumpf bis 436 mm",chord(0)),("aussen","Außenprofil","ab 704 mm bis zur Spitze, dazwischen fließender Übergang",None),("leitwerk","Leitwerksprofil","symmetrisch, eigene Optimierung",69.)]
f=plt.figure(figsize=(13,13.4),facecolor="white"); f.text(.06,.963,"Die Profile von open speedAIr",fontsize=24,weight="bold",color=INK); f.text(.06,.942,"Maßstäblich, nicht überhöht. Eigene Optimierung, ausgehend von MH 54, MH 30, RG 14 (Flügel), NACA 0008, HT13 (Leitwerk).",fontsize=12.5,color=GR)
W={}
for i,(k,t,s,_) in enumerate(N):
    x,u,l=oz(np.array(G["foils"][k])); d=u-l;m=(u+l)/2; W[k]=(100*d.max(),100*x[d.argmax()],100*m.max(),100*x[m.argmax()])
    a=f.add_axes([.05,.735-i*.165,.9,.13]); a.fill(np.r_[x,x[::-1]],np.r_[u,l[::-1]],fc=C,alpha=.16); a.plot(np.r_[x,x[::-1]],np.r_[u,l[::-1]],color=C,lw=2); a.set_aspect("equal"); a.set_xlim(-.01,1.01); a.axis("off")
    if k!="leitwerk": a.plot(x,m,color=GR,lw=1,ls=(0,(5,3)))
    hx=.70 if k=="leitwerk" else .77; a.plot([hx]*2,[np.interp(hx,x,l),np.interp(hx,x,u)],color=INK,lw=1.2); a.annotate("Ruder",((1+hx)/2,-.03),ha="center",fontsize=10.5,color=GR)
    f.text(.06,.735-i*.165+.128,t,fontsize=16,weight="bold",color=INK); w=W[k]; z=f"{s} · Dicke {w[0]:.1f} % bei {w[1]:.0f} % der Tiefe"+(f" · Wölbung {w[2]:.1f} % bei {w[3]:.0f} %" if k!="leitwerk" else "")
    f.text(.06,.735-i*.165+.110,z.replace(".",","),fontsize=12,color=GR)
a=f.add_axes([.07,.075,.88,.245]); x,u,l=oz(np.array(G["foils"]["wurzel"])); xm,um,lm=oz(mh); dm=(um-lm).max(); k_=W["wurzel"][0]/100/dm; mm=(um+lm)/2; tt=(um-lm)*k_/2
a.plot(np.r_[xm,xm[::-1]],100*np.r_[mm+tt,(mm-tt)[::-1]],color=R_,lw=2); a.plot(np.r_[x,x[::-1]],100*np.r_[u,l[::-1]],color=C,lw=2.4)
[a.spines[q].set_visible(False) for q in("top","right","left","bottom")]; a.grid(color="#e8e8e8"); a.tick_params(length=0,colors=GR,labelsize=11); a.set_xticks(np.linspace(0,1,6),[f"{int(q*100)}" for q in np.linspace(0,1,6)]); a.set_xlabel("Profiltiefe in %",color=GR,fontsize=11); a.set_ylabel("Höhe in %",color=GR,fontsize=11)
a.legend(handles=[plt.Line2D([],[],color=C,lw=2.6,label="unser Wurzelprofil"),plt.Line2D([],[],color=R_,lw=2.6,label="MH 54, auf gleiche Dicke gebracht")],frameon=False,fontsize=12,loc="upper right",labelcolor=INK)
f.text(.06,.352,"Vergleich mit dem bekannten MH 54",fontsize=16,weight="bold",color=INK); f.text(.06,.334,"Höhe hier rund 3-fach überhöht, damit man den Unterschied sieht",fontsize=12,color=GR); f.text(.06,.02,"Gerechnet, nicht im Windkanal gemessen.",fontsize=10.5,color=GR)
f.savefig("/home/claude/open-speedair/bilder/profile.png",dpi=110); print(W,"MH54 Dicke %.1f Woelbung %.1f"%(100*dm,100*mm.max()))
b=a.get_position(); ar=(np.ptp(a.get_ylim())/100)/np.ptp(a.get_xlim()); print("Ueberhoehung %.1f"%((b.height*13.4/ar)/(b.width*13)))
