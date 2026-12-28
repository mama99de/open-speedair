import sys,numpy as np,matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
import json as _j; XT=(.77,.77); VL=lambda f:20*f
sys.path.insert(0,"/home/claude/formen-a68b"); sys.path.insert(0,"/home/claude/aero-a68b")
from flaeche import *; from shapely.geometry import Polygon,box,MultiPolygon; from shapely.ops import unary_union; from shapely import affinity
NO="#ff5a1f";NG="#e6ff1a";W="#f4f5f2";NR="#ff2d3f";CY="#19c8f0"
xs=np.linspace(0,800,240); RW=Polygon(np.r_[np.c_[xs,le(xs)],np.c_[xs,te(xs)][::-1]]).buffer(0); LW=affinity.scale(RW,-1,1,origin=(0,0)); FL=unary_union([RW,LW])
hs=G["scharnierlinie"]; hk=lambda v:np.interp(v,[32,337,340,735],[hs["klappe"][0][1],hs["klappe"][1][1],hs["quer"][0][1],hs["quer"][1][1]])
sp=TS[:,0]; TW=Polygon(np.r_[np.c_[sp,TS[:,2]],np.c_[sp,TS[:,2]+TS[:,1]][::-1]]).buffer(0)
PG=lambda *p:Polygon(p)
def beide(L): return [(affinity.scale(p,-1,1,origin=(0,0)),c) for p,c in L]+list(L)
def band(x0,x1,sch=0): return PG((x0+sch,-70),(x1+sch,-70),(x1-sch,100),(x0-sch,100))
D={}
# 1 Klinge: schraege Spitzen mit zwei Linien
D["1 Klinge"]=dict(o=beide([(band(600,900,26),NO),(band(565,580,26),W),(band(535,543,26),W)]),u=beide([(band(480,900,0),NO),(band(300,390,0),NO)]),l=[(PG((78,-60),(200,-60),(200,60),(62,60)),NO)],t="Neonorange, ruhig und schnell")
# 2 Blockstreifen: gerade Baender, um die Nase gezogen
D["2 Zebra"]=dict(o=beide([(box(640,-70,900,100),NG),(box(520,-70,580,100),NG),(box(400,-70,460,100),NG)]),u=beide([(box(560,-70,900,100),NR),(box(360,-70,460,100),NR),(box(160,-70,260,100),NR)]),l=[(box(0,-60,48,60),NG),(box(92,-60,200,60),NG)],s=NG,t="Oben Neongelb, unten Rot: gerade Schnitte, am einfachsten")
# 3 Pfeil: Winkel zeigen nach vorn
def winkel(x,b,h=60): return PG((x,-h+20),(x+b,-h+20),(x+b+55,100),(x+55,100))
D["3 Pfeil"]=dict(o=beide([(winkel(330,42),NG),(winkel(425,42),NG),(winkel(520,42),NG),(winkel(615,400),NG)]),u=beide([(winkel(250,80),NO),(winkel(420,500),NO)]),l=[(PG((30,-60),(58,-60),(80,60),(52,60)),NG),(PG((88,-60),(200,-60),(200,60),(110,60)),NG)],s=NG,t="Winkel zeigen die Flugrichtung")
# 4 Zweiseitig: links und rechts verschieden
D["4 Seitenwechsel"]=dict(o=[(box(430,-70,900,100),NO),(box(385,-70,412,100),NO),(box(-900,-70,-430,100),NG),(box(-412,-70,-385,100),NG)],u=[(box(300,-70,900,100),W),(box(-900,-70,-300,100),NR)],l=[(box(45,-60,200,60),"seite")],t="Rechts Orange, links Gelb: Lage sofort erkennbar")
# 5 Pixel: aufloesende Quadrate, Hinweis auf KI und 3D-Druck
g=36.; Q=[]; CYS={(1,0),(3,3),(4,1)}
MU=["0100","1010","0101","1101","0110","1011","1110","1101","1111"]
for i,z in enumerate(MU):
    x=372+i*g
    for j,q in enumerate(z):
        if q=="1": Q.append((box(x,-50+j*g,x+g-1.6,-50+(j+1)*g-1.6),CY if (i,j) in CYS else NO))
Q.append((box(372+9*g,-70,900,100),NO))
D["5 Pixel"]=dict(o=beide(Q),u=beide([(box(500,-70,900,100),NO),(box(442,-70,481,100),NO),(box(400,-70,426,100),NO),(box(372,-70,386,100),NO)]),l=[(PG((86,-60),(200,-60),(200,60),(86,60)),NO),(box(60,-60,74,60),NO)],t="Quadrate als Hinweis auf 3D-Druck und KI, viele Teile")
def teile(L,F):
    out=[]
    for p,c in L:
        q=p.intersection(F)
        for r in (q.geoms if hasattr(q,"geoms") else [q]):
            if r.geom_type=="Polygon" and r.area>30: out.append((r,c))
    return out
def ruderfugen(P): # an Ruderlinie und Klappenspalten trennen, 1 mm Luft
    v=np.linspace(32,728,80); L=unary_union([Polygon(np.r_[np.c_[s*v,hk(v)-.8],np.c_[s*v,hk(v)+.8][::-1]]).buffer(0) for s in (1,-1)]+[box(s*x-1,20,s*x+1,100) for s in (1,-1) for x in (31.8,338.5,728)]); return P.difference(L.intersection(box(-900,float(0),900,120)))
def maske(L,n=1601,m=260):
    from matplotlib.path import Path
    X,Y=np.meshgrid(np.linspace(-800,800,n),np.linspace(-46,86,m)); M=np.zeros(X.shape,bool); P=np.c_[X.ravel(),Y.ravel()]
    for r,_ in L: M|=Path(np.array(r.exterior.coords)).contains_points(P).reshape(X.shape)
    return X,Y,M
def turb(L,rt): # schlimmster Fall: jede Folienkante im laminaren Bereich loest Umschlag aus, Keil 7 Grad
    X,Y,M=maske(L); ch=chord(np.abs(X)); r=(Y-le(np.abs(X)))/ch; dy=Y[1,0]-Y[0,0];dx=X[0,1]-X[0,0]
    E=np.zeros(M.shape,bool); E[1:]|=M[1:]!=M[:-1]; E[:,1:]|=M[:,1:]!=M[:,:-1]; E&=(r>.015)&(r<rt)
    T_=np.zeros(M.shape); 
    for k in range(1,M.shape[0]):
        a=np.maximum(T_[k-1]-0,E[k]); 
        s=dy*np.tan(np.radians(7))/dx; acc=k
        T_[k]=a
        if k%max(1,int(round(1/s)))==0: T_[k]=np.maximum(a,np.maximum(np.r_[a[1:],0],np.r_[0,a[:-1]]))
    B=(T_>0)&(r>.015)&(r<rt); lam=(r>.0)&(r<rt); return B.sum()/lam.sum()
if __name__=="__main__":
    import xf,json
    A=np.array(G["foils"]["wurzel"]); 
    try: rt=XT
    except NameError: rt=(.60,.60)
    f=plt.figure(figsize=(16,20.5),facecolor="white"); f.text(.05,.975,"open speedAIr: fünf Designs mit Sichtkohle und Plotterfolie",fontsize=25,weight="bold",color="#1c1f24"); f.text(.05,.96,"Ohne Lack. Links von oben, rechts von unten gesehen, jeweils Nase oben. Maßstäblich aus den Konstruktionsdaten.",fontsize=13.5,color="#5b626c")
    info={}
    for i,(n,d) in enumerate(D.items()):
        y=.785-i*.187; O=[(ruderfugen(r),c) for r,c in teile(d["o"],FL)];U=[(ruderfugen(r),c) for r,c in teile(d["u"],FL)]
        fl=lambda L:[(q,c) for r,c in L for q in (r.geoms if hasattr(r,"geoms") else [r]) if q.area>25]; O,U=fl(O),fl(U)
        for k,L in enumerate((O,U)):
            a=f.add_axes([.04+k*.475,y-.015,.45,.155]); a.set_xlim(-815,815); a.set_ylim(-390,280); a.set_xlim(*((-815,815) if k==0 else (815,-815))); a.set_aspect("equal"); a.axis("off"); S=1 if k==0 else 1
            yy=np.linspace(-182,640,200); yc=lambda v:np.where(v<120,-v,-120-(v-120)*.42)   # Rumpfrohr verkuerzt gezeichnet
            q=yy<=-70; w=fw(yy)/2; a.fill(np.r_[w[q],-w[q][::-1]],np.r_[-yy[q],-yy[q][::-1]],fc="#e6e1d2",ec="#22252a",lw=.6,zorder=1); q=yy>=-72; a.fill(np.r_[w[q],-w[q][::-1]],np.r_[yc(yy[q]),yc(yy[q])[::-1]],fc="#2a2d33",ec="#22252a",lw=.6,zorder=1 if k==0 else 6)
            a.fill([-18.6,18.6,18.6,-18.6],[220,220,192,192],fc='#7d838c',ec='#22252a',lw=.6); a.fill([-14,14,14,-14],[192,192,182,182],fc='#22252a'); vv=np.linspace(-264,-221,30); rr_=19*np.sqrt(np.clip((vv+264)/43,0,1)); a.fill(np.r_[rr_,-rr_[::-1]],np.r_[-vv,-vv[::-1]],fc=d['s'] if 's' in d else NO,ec='#22252a',lw=.6); a.plot([-89,89],[229,229],color='#1c1f24',lw=2.2,solid_capstyle='round',zorder=0)
            for s in (1,-1):
                c=np.cos(np.radians(42)); 
                def tw(p): P=np.array(p.exterior.coords); return s*(8+P[:,0]*c),-120-(580-120)*.42-P[:,1]
                a.fill(*tw(TW),fc="#2a2d33",ec="#22252a",lw=.6,zorder=2)
                for p,cc in d["l"]:
                    r=p.intersection(TW); 
                    if r.is_empty: continue
                    col=(NO if s>0 else NG) if cc=="seite" else cc; a.fill(*tw(r),fc=col,zorder=3)
            v=np.array(FL.exterior.coords); a.fill(v[:,0],-v[:,1],fc="#2a2d33",ec="#22252a",lw=.8,zorder=4)
            for r,cc in L: P=np.array(r.exterior.coords); a.fill(P[:,0],-P[:,1],fc=cc,ec="none",zorder=5)
            for s in (1,-1): vv=np.linspace(32,728,50); a.plot(s*vv,-hk(vv),color="#000",lw=.6,zorder=6)
        area=sum(r.area for r,_ in O+U)/1e6; tl_=.5*(turb(O,rt[0])+turb(U,rt[1])); info[n]=(len(O)+len(U),area,tl_)
        f.text(.05,y+.150,n[2:],fontsize=19,weight="bold",color="#1c1f24"); f.text(.05,y+.137,d["t"],fontsize=12.5,color="#3d434b")
        f.text(.95,y+.150,f"{len(O)+len(U)} Folienteile am Flügel",ha="right",fontsize=12.5,color="#3d434b"); f.text(.95,y+.137,"Folie ca. %.0f g · Tempoverlust schlimmstenfalls ca. %.0f km/h"%(area*130,VL(tl_) if "VL" in globals() else -1),ha="right",fontsize=12.5,color="#3d434b")
        # Plotterdateien 1:1
        cols=sorted({c for _,c in O+U}); NM={NO:"neonorange",NG:"neongelb",W:"weiss",NR:"rot",CY:"cyan"}
        for c in cols:
            P=[r for r,cc in O if cc==c]; Pu=[affinity.scale(r,-1,1,origin=(0,0)) for r,cc in U if cc==c]
            H=0;s_="" 
            for tag,LL in (("oben",P),("unten",Pu)):
                if not LL: continue
                s_+=f'<g id="{tag}" fill="none" stroke="#000" stroke-width="0.1">'+"".join('<path d="M'+"L".join(f"{800+a:.2f} {H+50+b:.2f}" for a,b in r.exterior.coords[:-1])+'Z"/>' for r in LL)+"</g>"; H+=145
            open(f"/home/claude/open-speedair/dekor/{n[0]}_{n[2:].lower()}_{NM[c]}.svg","w").write(f'<svg xmlns="http://www.w3.org/2000/svg" width="1600mm" height="{H}mm" viewBox="0 0 1600 {H}">{s_}</svg>')
        TL=[(p.intersection(TW),cc) for p,cc in d["l"]]; open(f"/home/claude/open-speedair/dekor/{n[0]}_{n[2:].lower()}_leitwerk.svg","w").write('<svg xmlns="http://www.w3.org/2000/svg" width="340mm" height="75mm" viewBox="0 0 340 75"><g fill="none" stroke="#000" stroke-width="0.1">'+"".join('<path d="M'+"L".join(f"{(a if s>0 else 340-a):.2f} {b+19:.2f}" for a,b in r.exterior.coords[:-1])+'Z"/>' for r,_ in TL for s in (1,-1))+"</g></svg>")
    print(info); f.savefig("/home/claude/open-speedair/dekor/designs.png",dpi=100)
