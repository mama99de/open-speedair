"""Lippe: Schalen-FEM des Rumpfs um die Fluegelnase, Last 600 N nach oben unter der Lippe, Traegheit von Nase und Akku nach unten"""
import sys,subprocess,re,numpy as np; sys.path.insert(0,"/home/claude/formen-a68b"); from flaeche import *
def rechne(tl=2.0,El=50000.,vor=40.,nm="lip",Q=600.,kr=None,lagen=1.):
    ys=np.unique(np.r_[np.linspace(-150,-90,13),np.linspace(-90,-30,41),np.linspace(-30,70,34),np.linspace(70,130,16)]); nt=120; th=np.linspace(0,2*np.pi,nt,endpoint=False); kante=-38.
    N=[];nid={}
    for i,y in enumerate(ys):
        n=float(fn(y))
        for j,t in enumerate(th): c,s=np.cos(t),np.sin(t); N.append((float(fw(y))/2*np.sign(c)*abs(c)**(2/n),y,float(fz(y))+float(fh(y))/2*np.sign(s)*abs(s)**(2/n))); nid[i,j]=len(N)
    P=np.array(N); E={"G":[],"K":[],"L":[],"R":[]}; lipn={}
    for i in range(len(ys)-1):
        ym=(ys[i]+ys[i+1])/2
        for j in range(nt):
            q=[nid[i,j],nid[i,(j+1)%nt],nid[i+1,(j+1)%nt],nid[i+1,j]]; c=P[np.array(q)-1].mean(0)
            rand=np.interp(ym,[-46.01,-46,-36,0,30,60,72],[30,17.6,15.2,13.7,14.4,15.7,16.4])
            if kante<ym<70 and c[2]>rand: continue
            lip=kante-vor<ym<kante and c[2]>12 and abs(c[0])<21
            kra=kr and not lip and kante-vor<ym<kr[0] and min(rand,17.6)-kr[1]<c[2]
            E["L" if lip else "R" if kra else ("G" if ym<-70 else "K")].append(q)
            if lip and ym>-46 and c[2]>16:
                a=abs(np.cross(P[q[2]-1]-P[q[0]-1],P[q[3]-1]-P[q[1]-1])[2])/2
                for k in q: lipn[k]=lipn.get(k,0)+a/4
    s=sum(lipn.values()); F={k:Q*v/s for k,v in lipn.items()}
    us=set(k for v in E.values() for q in v for k in q)
    bod=[k for k in us if -112<P[k-1][1]<16 and P[k-1][2]<-18]; [F.__setitem__(k,F.get(k,0)-228./len(bod)) for k in bod]; na=[nid[0,j] for j in range(nt)]; [F.__setitem__(k,F.get(k,0)-160./len(na)) for k in na]
    f=open(nm+".inp","w"); w=f.write; w("*NODE,NSET=ALL\n"+"".join("%d,%.4f,%.4f,%.4f\n"%(k+1,*p) for k,p in enumerate(N) if k+1 in us)); e=0
    E={k:v for k,v in E.items() if v}
    for k,v in E.items():
        w(f"*ELEMENT,TYPE=S4,ELSET={k}\n"); 
        for q in v: e+=1; w("%d,%d,%d,%d,%d\n"%(e,*q))
    ec=lambda n,Ex,nu,G:f"*MATERIAL,NAME={n}\n*ELASTIC,TYPE=ENGINEERING CONSTANTS\n{Ex},{Ex},7000,{nu},0.3,0.3,{G},2700\n2700,20\n"
    w("*ORIENTATION,NAME=OY\n0,1,0,1,0,0\n"+ec("GL",18000,.15,3500)+ec("CF",14000,.75,26000)+ec("LI",El,.05,4000)+(ec("KR",26000,.3,15000)+f"*SHELL SECTION,ELSET=R,MATERIAL=KR,ORIENTATION=OY\n{kr[2]+.54}\n" if kr else "")+f"*SHELL SECTION,ELSET=G,MATERIAL=GL,ORIENTATION=OY\n0.4\n*SHELL SECTION,ELSET=K,MATERIAL=CF,ORIENTATION=OY\n0.54\n*SHELL SECTION,ELSET=L,MATERIAL=LI,ORIENTATION=OY\n{tl+.5}\n")
    # hinten gehalten; Spanten der Mutternplatte
    hal=[k for k in us if 51<P[k-1][1]<65 and 8<P[k-1][2]<15]; w("*BOUNDARY\n"+"".join(f"{k},1,3\n" for k in sorted(hal))); w("*STEP\n*STATIC\n*CLOAD\n"+"".join("%d,3,%.5g\n"%kv for kv in F.items())+"*NODE PRINT,NSET=ALL\nU\n"+"".join(f"*EL PRINT,ELSET={k}\nS\n" for k in E)+"*END STEP\n"); f.close()
    r=subprocess.run(["ccx","-i",nm],capture_output=True,text=True); d=open(nm+".dat").read(); assert "displacements" in d,r.stdout[-600:]
    b=re.split(r"\n\s*(?=displacements|stresses)",d); U={}; o={}; S_={}
    for q in b:
        if q.startswith("displ"): U={int(l.split()[0]):list(map(float,l.split()[1:])) for l in q.splitlines()[1:] if len(l.split())==4}
        if q.startswith("stress"):
            for l in q.splitlines()[1:]:
                t=l.split()
                if len(t)>=8: S_.setdefault(int(t[0]),[]).append(max(abs(float(z)) for z in t[2:8]))
        if q.startswith("stress"): k=re.search(r"set (\S+)",q.splitlines()[0]).group(1); v=np.array([[float(z) for z in l.split()[2:8]] for l in q.splitlines()[1:] if len(l.split())>=8]); o[k]=(np.percentile(abs(v[:,:3]),99.7),abs(v[:,:3]).max(),abs(v[:,3:]).max())
    ei=[q for k_ in ('G','K','L') for q in E[k_]]; k0=max(lipn,key=lambda k:P[k-1][1]*10-abs(P[k-1][0])); print(f"Lippe {tl} mm, {vor:.0f} mm weit:","Kante hebt sich %.2f mm"%U[k0][2],{k:[round(float(z)) for z in v] for k,v in o.items()},"(99,7 %, max, Schub; G Glas, K Kohle, L Lippe)",flush=True)
    if kr: print('     Kragen',kr)
    j0=len(E['G']); print('     Kragen max',max([max(S_[len(ei)+k+1]) for k in range(len(E['R']))]) if kr else '')
    for a_,b_ in (("Glas",(0,len(E["G"]))),("Kohle",(len(E["G"]),len(E["G"])+len(E["K"])))):
        t=sorted(((max(S_[k+1]),k) for k in range(*b_)),reverse=True)[:3]; print("    ",a_,[(round(v),P[np.array(ei[k])-1].mean(0).round().tolist()) for v,k in t])
rechne(2.)
for k in eval(sys.argv[1]): rechne(2.,kr=k)
