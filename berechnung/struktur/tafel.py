from flatter import *; import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
plt.rcParams["font.family"]=["Inter","DejaVu Sans"]; INK="#14171c";GR="#5f6670";BL="#2a78d6";OR="#eb6834"
def mi(p,**k): r=[flatter(bau(p,anti=a,**k)) for a in(False,True)]; return min([x[0]*3.6 if x else 590 for x in r])
F_=[("Anlenkung nach neuem Test (5 / 9 Nm je rad)",mi(VOR,Kq=5,Kk=9)),("Anlenkung nach altem Test (4 / 7)",mi(VOR,Kq=4,Kk=7)),("Test alt, wenig Dämpfung (0,5 %)",mi(VOR,Kq=4,Kk=7,zeta=.005)),("Anlenkung doppelt so weich (2 / 3,5)",mi(VOR,Kq=2,Kk=3.5)),("Flosse sitzt locker",mi({**VOR,"kt":1.5},Kq=5,Kk=9))]; print(F_,mi(NOM,Kq=5,Kk=9), "2,5/4,5",mi(VOR,Kq=2.5,Kk=4.5),"kt10",mi({**VOR,"kt":10.},Kq=5,Kk=9))
import contextlib,io
with contextlib.redirect_stdout(io.StringIO()): exec(open("t5.py").read().split("# Statik")[1].split('print("\\nRuder')[0])
Vs=np.array([15,30,45,60,70,80,90,100]); HR=[];RR=[];SM=[]
for V in Vs:
    D,I,Q,B=stat(VOR,V,False,dw=.77,Kq=5,Kk=9,Kv=2); r=[I["hub"],I["nick"]]; e=[i for i in range(D["N"]) if i not in r]; A=D["K"][np.ix_(e,e)]+Q[np.ix_(e,e)]; qe=np.linalg.solve(A,-Q[np.ix_(e,r)]); q=Q[np.ix_(r,r)]+Q[np.ix_(r,e)]@qe; SM.append((q[1,1]/q[0,1]+.0084)/.108*100); d=np.zeros(len(e)); d[e.index(I["lwr"])]=2; HR.append(100*(Q[np.ix_(r,e)]@np.linalg.solve(A,d))[1]/Q[I["nick"],I["lwr"]])
    D,I,Q,B=stat(VOR,V,True,Kq=5,Kk=9,Kv=2); ro=I["roll"]; e=[i for i in range(D["N"]) if i not in(ro,I["gier"],I["schieb"])]; d=np.zeros(len(e)); d[e.index(I["quer"])]=5; G_=np.block([[D["K"][np.ix_(e,e)]+Q[np.ix_(e,e)],B[np.ix_(e,[ro])]],[Q[np.ix_([ro],e)],B[np.ix_([ro],[ro])]]]); RR.append(100*np.linalg.solve(G_,np.r_[d,0])[-1]/(-Q[ro,I["quer"]]/B[ro,ro]))
print(HR,RR,SM)
f=plt.figure(figsize=(15,15.6),facecolor="white"); T=lambda x,y,s,z=16,w="bold",c=INK:f.text(x,y,s,fontsize=z,weight=w,color=c)
T(.04,.958,"Flattern, Ruderwirkung und Festigkeit",25); T(.04,.938,"Vorsichtige Materialwerte: 60 % Schub- und 81 % Holmsteifigkeit",13,"normal",GR)
T(.04,.895,"Ab wann Flattern droht"); T(.04,.876,"km/h, schlechtester Fall. Gestrichelt: zulässige 360 km/h",12.5,"normal",GR); a=f.add_axes([.35,.625,.58,.235])
for i,(l,v) in enumerate(F_): a.barh(-i,v,.58,color=BL if v>=432 else OR); a.text(v-6,-i,f"{v:.0f}",va="center",ha="right",fontsize=14,weight="bold",color="white"); a.text(-8,-i,l,va="center",ha="right",fontsize=13,color=INK)
a.axvline(360,color=INK,lw=1.5,ls=(0,(4,3))); a.set_xlim(0,540); a.axis("off")
def ax(b,x): a=f.add_axes(b); [a.spines[s].set_visible(False) for s in("top","right","left")]; a.spines["bottom"].set_color("#c9ced4"); a.tick_params(length=0,labelsize=12,colors=GR); a.grid(axis="y",color="#e8eaed",lw=1); a.set_axisbelow(True); a.set_xlabel(x,fontsize=12.5,color=GR); a.yaxis.set_major_locator(matplotlib.ticker.MaxNLocator(5,integer=True)); return a
T(.04,.575,"Ruderwirkung"); T(.04,.556,"Prozent gegenüber einem starren Flieger",12.5,"normal",GR); a=ax([.075,.355,.38,.185],"km/h"); a.plot(Vs*3.6,RR,color=BL,lw=2.5); a.plot(Vs*3.6,HR,color=OR,lw=2.5); a.set_ylim(0,105); a.set_xlim(50,362); a.text(200,97,"Querruder",fontsize=13,color=INK); a.text(150,72,"Höhenruder",fontsize=13,color=INK)
T(.53,.575,"Stabilitätsmaß"); T(.53,.556,"Prozent der mittleren Flügeltiefe",12.5,"normal",GR); a=ax([.565,.355,.38,.185],"km/h"); a.plot(Vs*3.6,SM,color=BL,lw=2.5); a.set_ylim(0,20); a.set_xlim(50,362)
T(.04,.300,"Festigkeit im Grenzfall"); T(.04,.281,"Flügel und Rumpf bei 80 g, Verbinder bei größtem Leitwerksauftrieb und 360 km/h. Prozent der angesetzten Festigkeit",12.5,"normal",GR); a=f.add_axes([.35,.05,.58,.215])
L_=[("Rumpfhaut an der Lippe, bisher",306/120*100),("dieselbe Stelle mit Rahmen, 3 Lagen",126/350*100),("Lippe 2 mm",136/350*100),("Knick im Leitwerksverbinder, ohne Mumpe",21.7/25*100),("derselbe Knick, mit guter Mumpe",10.2/25*100),("Holmgurt, mit Servoöffnungen",346/700*100),("Klebung Holm und Steg",6.8/12*100)]
for i,(l,v) in enumerate(L_): a.barh(-i,min(v,130),.58,color=OR if v>80 else BL); a.text(min(v,130)+2,-i,f"{v:.0f} %",va="center",fontsize=13.5,weight="bold",color=INK); a.text(-2,-i,l,va="center",ha="right",fontsize=13,color=INK)
a.axvline(100,color=INK,lw=1.5,ls=(0,(4,3))); a.set_xlim(0,146); a.axis("off"); T(.04,.018,"Balken ab 130 % abgeschnitten. open speedAIr, Entwurf, noch nicht gebaut. Nur Rechenwerte.",11,"normal",GR); f.savefig("/home/claude/open-speedair/bilder/struktur.png",dpi=95)
