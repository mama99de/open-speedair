from n4 import *
x,c,yl=shape("schwung")
def norm(a): # gleiche Punktzahl, Mischung moeglich
    return a
A_,B_=np.array(foils["wurzel"]),np.array(foils["aussen"]); FF={"leitwerk":foils["leitwerk"]}; secs=[]
for i,(a,b,y) in enumerate(zip(x,c,yl)):
    w=float(np.clip((a-440)/(696-440),0,1)); n="wurzel" if w==0 else "aussen" if w==1 else f"misch{int(round(w*1000)):04d}"; FF[n]=np.round(A_*(1-w)+B_*w,6)
    secs.append(dict(x=round(float(a),2),chord=round(float(b),3),y_le=round(float(y),3),z=round(float(max(a-30,0)*np.tan(np.radians(2))),3),twist=0,foil=n))
J=json.load(open("geometrie.json")); J["sections"]=secs; J["foils"]={k:np.asarray(v).tolist() for k,v in FF.items()}; J["status"]="Schleife 25: geschwungener Randbogen"
f=lambda q:float(np.interp(q,x,yl)+.77*np.interp(q,x,c)); J["scharnierlinie"]=dict(klappe=[[32,f(32)],[337,f(337)]],quer=[[340,f(340)],[735,f(735)]]); J["ruder"]=dict(flap="x 32..400",quer="x 403..735")
# V-Leitwerk mit gerundeter Spitze: Stationen s, Tiefe, Nase relativ zur Viertellinie der Wurzel
TB,TI,TA=165.,69.,45.; J["leitwerk"]["halbspannweite"]=TB
ts=np.r_[0,18,36,54,72,90,105,117,128,138,146,152,156.5,160,162.4,164,165.]; cb=TI+(TA-TI)*ts/TB; u=np.clip((ts-90)/75,0,1); ct=cb*np.maximum((1-u**2.6)**.55,.08); lt_=-.25*cb+.68*(cb-ct)
J["leitwerk"]["sections"]=[[round(float(a),2),round(float(b),3),round(float(d),3)] for a,b,d in zip(ts,ct,lt_)]; print("Leitwerk je Haelfte cm2 %.1f (alt 88.4)"%(np.trapezoid(ct,ts)/100))
J["status"]="v1: Randbogen und Leitwerksspitzen gerundet"
json.dump(J,open("geometrie.json","w"),indent=1,ensure_ascii=False)
for k,v in FF.items():
    if k in("wurzel","aussen","leitwerk"): open(f"erg/SF-1600_{k}.dat","w").write(f"open speedAIr {k}\n"+"".join(f" {a:.6f} {b:.6f}\n" for a,b in np.asarray(v)))
print(len(secs),J["scharnierlinie"],"max y TE",float((yl+c).max()),"min LE",float(yl.min()))
s=.29; cx=275; L=lambda P:"L".join(f"{a:.1f} {b:.1f}" for a,b in P); y0=126
print(L([(cx+a*s,y0+b*s) for a,b in zip(x,yl)])); print(L([(cx+a*s,y0+b*s) for a,b in zip(x[::-1],(yl+c)[::-1])]))
