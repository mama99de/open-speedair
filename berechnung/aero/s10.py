import s9; from s9 import *
def hull2(L1=-242,Lt=665,w=47,h=54):
    return [(L1,42,42,-3),(L1+35,45,45,-3),(-140,w,50,-1),(-60,w,h,0),(60,w,h,0),(125,46.5,47,2),(200,36,37,6),(310,24.5,25.5,10.5),(430,18.5,19.5,13),(560,15,16,15),(Lt,11,12,16)]
s9.hull=hull2
M2=[("Motor HK-3226-900",.239,-192),("Spinner, Prop",.040,-250),("Akku 8S1P 30PL",.405,-43),("Regler FSESC 6.8",.095,98),("Flügel mit Servos",.36,22),("Rumpf+Deckel",.165,95),("V-Leitwerk",.036,612),("Leitwerksservos",.024,215),("Empfänger+Antenne",.012,160),("Kabel, Stecker",.07,30),("Schrauben, Stege, Halter",.03,0)]
if __name__=="__main__":
    m,x=cg(M2); print("m %.3f SP %.1f"%(m,x)); F=[(a,b,c) for a,b,c,_ in hull2()]
    for ci,ca,bt,G,yq in ((80,50,190,42,605),(76,48,170,40,605),(72,46,160,40,605),(72,46,160,45,605),(66,42,150,42,605)):
        A,sc=ap(.17,1.6,.84,.58,ci,ca,bt,G,yq); s=stab(A,x); sv=vlm_sm(A,x); p=Plane(sc,FO,dict(b=bt,ci=ci,ca=ca),F,m); D,d=p.drag(95,detail=True); St=bt*(ci+ca)/1e6
        g=np.radians(G); lt=(yq-x)/1e3
        # Handrechnung: a_w, a_t, Abwind, Rumpfmoment nach Multhopp (vereinfacht)
        aw=2*np.pi*p.AR/(2+np.sqrt(4+p.AR**2)); ARt=(2*bt*np.cos(g))**2/1e6/(St*np.cos(g)); at=2*np.pi*ARt/(2+np.sqrt(4+ARt**2)); eps=2*aw/(np.pi*p.AR)
        Vh=St*np.cos(g)**2*lt/(p.S*p.mac); a=np.array(F)/1e3; Kf=np.pi/2*np.trapezoid(a[:,1]**2*np.where(a[:,0]<0,1.15,.15),a[:,0])/(p.S*p.mac)
        c4=(-.10*p.mac*1e3) # Neutralpunkt Fluegel relativ Holm 35 %
        SM=(x*-1+c4)/(p.mac*1e3)+0+Vh*at/aw*(1-eps)-Kf/aw
        print(ci,ca,bt,G,"SM: VLM %.1f, Buildup %.1f, Hand mit Rumpf %.1f %% | Vh %.2f Cnb %.4f D95 %.2f"%(sv*100,s[0]*100,SM*100,Vh,s[1],D))
    # Randbogen/Verwindung: oertlicher Auftriebsbeiwert
    print("Schleife 9 Zuspitzung/Verwindung: CLmax-Reserve")
    for k1,k2,tw in ((.84,.58,0),(.86,.62,0),(.86,.62,-1.0),(.88,.66,-.8),(.80,.50,0)):
        t=(0,0,0,tw*.6,tw*.9,tw); A,sc=ap(.17,1.6,k1,k2,72,46,160,42,605,twist=t); W=asb.Airplane(wings=[A.wings[0]],s_ref=A.s_ref,c_ref=A.c_ref,b_ref=A.b_ref)
        r=asb.LiftingLine(W,asb.OperatingPoint(velocity=13,alpha=6),spanwise_resolution=8); 
        try: o=r.run(); 
        except Exception as e: print("LL",e); break
        # einfacher Prandtl als Kontrolle
        n=40; th=np.arange(1,2*n,2)[:n]*np.pi/(4*n); th=(np.arange(1,n+1))*np.pi/(2*n+1); y=np.cos(th)*.8; X=[q[0]/1e3 for q in sc]; C=np.interp(y,X,[q[1]/1e3 for q in sc]); T=np.interp(y,X,t)
        N=2*np.arange(n)+1; mu=C*2*np.pi/(4*1.6); M=np.sin(np.outer(th,N))*(N*mu[:,None]+np.sin(th)[:,None]); An=np.linalg.solve(M,mu*np.radians(8.5+T)*np.sin(th)); cl=4*1.6*(np.sin(np.outer(th,N))@An)/C
        lim=np.array([nf(FO["w"] if yy<.25 else FO["a"],13*c/nu,.04)[0].max() for yy,c in zip(y[::5],C[::5])]); print(k1,k2,tw,"CL ges",round(float(o["CL"]),3),"cl/clmax innen->aussen",np.round((cl[::5]/lim)[::-1],2))
