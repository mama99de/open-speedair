import sys,subprocess,numpy as np,re; sys.path.insert(0,"/home/claude/formen-a68b")
from flaeche import *
SLN=G["scharnierlinie"]; hinge=lambda x:np.interp(x,[32,735],[SLN["klappe"][0][1],SLN["quer"][1][1]])
def run(name,A0=40.,inner=lambda x:"B" if x<600 else "T",Ltot=876.,step="stat",webt=6.,tors=0.,nx=130,mid=True):
    xs=np.unique(np.r_[0,np.linspace(6,30,3),np.linspace(45,740,nx)]); N=[];nid={};E={"o":[],"u":[],"s":[],"h":[]}
    capw=lambda x:np.interp(x,[0,800],[20,6])/2; capA=lambda x:max(3.3,A0*(1-x/800)**1.35)
    def ys(x): 
        L=le(x);w=capw(x);H=hinge(max(x,32)); return np.r_[L+(-w-L)*np.linspace(0,1,8)**1.7,0,w,w+(H-w)*np.linspace(0,1,7)[1:]]
    m=len(ys(0.)); 
    for i,x in enumerate(xs):
        y=ys(x); r=(y-le(x))/chord(x); zu,zl=wing(x,r); t=.16
        for j in range(m):
            for s,z,d in (("o",zu,-t),("u",zl,t)):
                if j==0: nid[(i,j,s)]=nid.get((i,0,"o")) or len(N)+1
                if j>0 or s=="o":
                    zz=(zu[0]+zl[0])/2 if j==0 else z[j]+d*(1 if abs(zu[j]-zl[j])>.7 else 0); N.append((x,y[j],zz)); nid[(i,j,s)]=len(N)
    jc=8; el=[];sets={}
    def add(set_,q): el.append(q); sets.setdefault(set_,[]).append(len(el))
    lay={}
    for i in range(len(xs)-1):
        xm=(xs[i]+xs[i+1])/2
        for s in "ou":
            for j in range(m-1):
                q=[nid[(i,j,s)],nid[(i+1,j,s)],nid[(i+1,j+1,s)],nid[(i,j+1,s)]]; 
                cap=j in (jc-1,jc); k=f"{'C' if cap else 'S'}{inner(xm)}{'M' if xm<120 and mid else ''}{i if cap else ''}"; add(k+("O" if s=="o" else "U"),q); lay[k+("O" if s=="o" else "U")]=(cap,inner(xm),xm<120 and mid,capA(xm)/(2*capw(xm)))
        for j,k in ((jc,"W"),(m-1,"H"))+(tuple((q,"A") for q in (jc+4,jc-3)) if xm<620 else ()): add(k,[nid[(i,j,"u")],nid[(i+1,j,"u")],nid[(i+1,j,"o")],nid[(i,j,"o")]])
    f=open(name+".inp","w"); w=f.write
    w("*NODE,NSET=ALL\n"+"".join("%d,%.5f,%.5f,%.5f\n"%(k+1,*p) for k,p in enumerate(N)))
    for k,v in sets.items(): w(f"*ELEMENT,TYPE=S4,ELSET={k}\n"+"".join("%d,%d,%d,%d,%d\n"%(e,*el[e-1]) for e in v))
    # nasses Handlaminat, vorsichtig: ±45-Lage als homogenes Laminat (Ex 14, G 26 GPa), Rovings 105 GPa
    w("*MATERIAL,NAME=PM45\n*ELASTIC,TYPE=ENGINEERING CONSTANTS\n14000,14000,7000,0.75,0.3,0.3,26000,2500\n2500,20\n*DENSITY\n1.5E-9\n*MATERIAL,NAME=UD\n*ELASTIC,TYPE=ENGINEERING CONSTANTS\n105000,6500,6500,0.3,0.3,0.4,3000,3000\n2300,20\n*DENSITY\n1.55E-9\n*MATERIAL,NAME=ASA\n*ELASTIC\n1800,0.38\n*DENSITY\n1.07E-9\n*ORIENTATION,NAME=OX\n1,0,0,0,1,0\n")
    global EX; EX={}
    mats="";secs=""
    for k,(cap,inn,mi,tc) in lay.items():
        t=.095+(.22 if inn=="B" else .12)+(.22 if mi else 0); T=t+(tc if cap else 0); u=(tc/T if cap else 0); mix=lambda p,q:p*(1-u)+q*u
        EX[k]=mix(14000,105000); mats+=f"*MATERIAL,NAME=M{k}\n*ELASTIC,TYPE=ENGINEERING CONSTANTS\n{EX[k]:.0f},{mix(14000,6500):.0f},7000,{mix(.75,.3):.3f},0.3,0.3,{mix(26000,3000):.0f},2700\n2700,20\n*DENSITY\n1.52E-9\n"
        secs+=f"*SHELL SECTION,ELSET={k},MATERIAL=M{k},ORIENTATION=OX\n{T:.4f}\n"
    w(mats+secs)
    w('*SHELL SECTION,ELSET=A,MATERIAL=ASA\n1.2\n'); w(f"*SHELL SECTION,ELSET=W,MATERIAL=ASA\n{webt}\n*SHELL SECTION,ELSET=H,MATERIAL=ASA\n1.2\n")
    # Symmetrie bei x=0; gehalten an Lippe (vorn) und Schrauben
    root=[nid[(0,j,s)] for j in range(m) for s in "ou"]; root=sorted(set(root)); w("*BOUNDARY\n"+"".join(f"{n},1,1\n{n},5,6\n" for n in root))
    sup=[nid[(i,1,s)] for i in range(4) for s in "ou"]+[nid[(i,m-1,s)] for i in range(3) for s in "ou"]; w("".join(f"{n},3,3\n" for n in sorted(set(sup)))+f"{nid[(0,jc,'u')]},2,2\n")
    c=chord(xs); el_=np.sqrt(np.clip(1-(xs/800)**2,0,1)); q=(c/np.trapezoid(c,xs)+el_/np.trapezoid(el_,xs))/2*Ltot/2; dx=np.gradient(xs)
    def loads(sc=1.):
        F={}
        for i in range(len(xs)):
            y=ys(xs[i]); Fz=q[i]*dx[i]*sc; r=(y-le(xs[i]))/c[i]; p=np.sqrt(np.clip((1-r)/(r+.03),0,None)); p*=np.gradient(y); p/=p.sum(); 
            for j in range(m): 
                for s,a in (("o",.65),("u",.35)): F[nid[(i,j,s)]]=F.get(nid[(i,j,s)],0)+Fz*p[j]*a
        return "*CLOAD\n"+"".join("%d,3,%.6g\n"%kv for kv in F.items())
    if step=="stat": w("*STEP\n*STATIC\n"+loads()+"*NODE PRINT,NSET=ALL\nU\n*EL PRINT,ELSET=W\nS\n"+"".join(f"*EL PRINT,ELSET={k}\nS\n" for k in lay)+"*END STEP\n")
    elif step=="buck": w("*STEP\n*BUCKLE\n4\n"+loads()+"*NODE FILE\nU\n*END STEP\n")
    else: w("*STEP\n*FREQUENCY\n6\n*NODE FILE\nU\n*END STEP\n")
    f.close(); r=subprocess.run(["nice","ccx","-i",name],capture_output=True,text=True,timeout=500); d=open(name+".dat").read() if r.returncode==0 else r.stdout[-800:]
    return d,xs,nid,m,jc,lay,N,sets
if __name__=="__main__":
    d,xs,nid,m,jc,lay,N,sets=run("stat"); 
    if "displacements" not in d: print(d); sys.exit()
    blk=re.split(r"\n\s*(?=displacements|stresses)",d); U={int(l.split()[0]):list(map(float,l.split()[1:])) for l in blk[1].splitlines()[1:] if len(l.split())==4} if "displacements" in blk[1] else {}
    if not U: 
        for b in blk:
            if b.startswith("displacements"): U={int(l.split()[0]):list(map(float,l.split()[1:])) for l in b.splitlines()[1:] if len(l.split())==4}
    tip=len(xs)-1; a=U[nid[(tip,1,"o")]][2];b=U[nid[(tip,m-1,"o")]][2]; print("Durchbiegung bei 740 mm: %.0f mm, Verdrehung %.2f Grad"%(U[nid[(tip,jc,'o')]][2],np.degrees((a-b)/(N[nid[(tip,m-1,'o')]-1][1]-N[nid[(tip,1,'o')]-1][1]))))
    mx={}
    for bl in blk:
        if bl.startswith("stresses"):
            g=re.search(r"set (\S+)",bl.splitlines()[0]); k=g.group(1) if g else "?"; v=np.array([[float(q) for q in l.split()[2:8]] for l in bl.splitlines()[1:] if len(l.split())>=8])
            if len(v): 
                c="Gurt" if k[0]=="C" else "Schale" if k[0]=="S" else "Steg"; o=mx.setdefault(c,[0,0]); 
                if c=="Steg": o[0]=max(o[0],abs(v[:,3:6]).max())
                elif c=="Gurt": f_=105000/EX[k]; o[0]=max(o[0],v[:,0].max()*f_);o[1]=min(o[1],v[:,0].min()*f_)
                else: o[0]=max(o[0],abs(v[:,3]).max());o[1]=max(o[1],abs(v[:,:2]).max())
    print({k:[round(q) for q in v] for k,v in mx.items()},"MPa (Gurt: Zug/Druck laengs; Schale: Schub/Normal; Steg: Schub)")
    d=run("beul",step="buck")[0]; print("Beulfaktoren",[float(l.split()[1]) for l in d.splitlines() if re.match(r"\s+\d+\s+[-\d.E+]+\s*$",l)][:4])
    d=run("freq",step="f")[0]; print("Eigenfrequenzen Hz (Halbfluegel, symmetrisch gehalten)",[round(float(l.split()[3]),0) for l in d.splitlines() if re.match(r"\s+\d+\s+[\d.E+-]+\s+[\d.E+-]+\s+[\d.E+-]+",l)][:6])
