from flatter import *
print("min aus symm/anti, vorsichtig; Zeilen Quer, Spalten Klappe 3 6 9 12 20")
def mi(p,**k): 
    r=[flatter(bau(p,anti=a,**k)) for a in(False,True)]; return min([x[0]*3.6 if x else 590 for x in r])
for q in(1.5,3,4,5,7,10,20): print(q,[round(mi(VOR,Kq=q,Kk=k,Kv=2)) for k in(3,6,9,12,20)],flush=True)
print("nominell 4/6",round(mi(NOM,Kq=4,Kk=6,Kv=2))); print("Lw-Ruder",[(v,round(mi(VOR,Kq=5,Kk=9,Kv=v))) for v in(.3,.5,.7,1,1.5,2)])
print("Flossendrehung",[(v,round(mi({**VOR,"kt":v},Kq=5,Kk=9,Kv=2))) for v in(1.5,3,5,8)])
print("Verbinder",[(v,round(mi({**VOR,"kc":v},Kq=5,Kk=9,Kv=2))) for v in(1,3,8)])
print("ohne Daempfung 4/6, 5/9",round(mi(VOR,Kq=4,Kk=6,Kv=2,zeta=0)),round(mi(VOR,Kq=5,Kk=9,Kv=2,zeta=0)), "0,5%",round(mi(VOR,Kq=5,Kk=9,Kv=2,zeta=.005)))
# Statik
def stat(p,V,anti,rohrf=1.,dw=1.,**k):
    D=bau(p,anti=anti,rohrf=rohrf,dw=dw,**k); I=D["I"]; Q=V*V*sum(q["Ka"]+np.outer(q["l"],q["q0"]) for q in D["ST"]); B=V*sum(q["Da"]+np.outer(q["l"],q["q1"]) for q in D["ST"]); return D,I,Q,B
print("\nRuderwirkung, V km/h: Stabilitaetsmass %, Hoehenruder %, Querruder-Rollrate %, Divergenz")
MAC=.108
for lab,p in(("Nennwerte",NOM),("vorsichtig",VOR)):
    for V in(20,50,70,89,100):
        D,I,Q,B=stat(p,V,False,dw=.77,Kq=4,Kk=6,Kv=2); e=[i for i in range(D["N"]) if i not in(I["hub"],I["nick"])]; r=[I["hub"],I["nick"]]
        # Kraft auf Freiheitsgrade = -Q q. Elastische Verformung bei Anstellwinkel 1
        A=D["K"][np.ix_(e,e)]+Q[np.ix_(e,e)]; qe=np.linalg.solve(A,-Q[np.ix_(e,r)]); Qf=Q[np.ix_(r,r)]+Q[np.ix_(r,e)]@qe; f_=lambda q:(-q[1,1]/q[0,1])   # Druckpunkt hinter y=0
        npr,npf=[-(f_(q))*-1 if 0 else q[1,1]/q[0,1]*1 for q in(Q[np.ix_(r,r)],Qf)]
        d=np.zeros(len(e)); d[e.index(I["lwr"])]=2.; qd=np.linalg.solve(A,d); mf=(Q[np.ix_(r,e)]@qd)[1]; mr=Q[I["nick"],I["lwr"]]
        # Lw-Ruder an Schwerpunkt y=-8.4
        w=np.linalg.eigvals(np.linalg.solve(D["K"][np.ix_(e,e)],Q[np.ix_(e,e)])); w=w[(abs(w.imag)<1e-6)&(w.real<0)].real; div=V/np.sqrt(-w.min())*3.6 if len(w) else np.inf
        lam=Qf[0,1]/Q[I["hub"],I["nick"]]
        D2,I2,Q2,B2=stat(p,V,True,Kq=4,Kk=6,Kv=2); e2=[i for i in range(D2["N"]) if i not in(I2["roll"],I2["gier"],I2["schieb"])]; ro=I2["roll"]; A2=D2["K"][np.ix_(e2,e2)]+Q2[np.ix_(e2,e2)]; d2=np.zeros(len(e2)); d2[e2.index(I2["quer"])]=4.
        G_=np.block([[A2,B2[np.ix_(e2,[ro])]],[Q2[np.ix_([ro],e2)],B2[np.ix_([ro],[ro])]]]); pf=np.linalg.solve(G_,np.r_[d2,0])[-1]; pr=-Q2[ro,I2["quer"]]/B2[ro,ro]
        print(lab,"%3.0f"%(V*3.6),"Neutralpunkt starr %.1f mm, elastisch %.1f mm; STM %.1f -> %.1f %%"%(npr*1e3,npf*1e3,(npr+.0084)/MAC*100,(npf+.0084)/MAC*100),"HR %.0f %%"%(100*mf/mr),"Auftrieb %.2f"%lam,"Rollrate %.0f %%"%(100*pf/pr),"Divergenz %.0f km/h"%div,flush=True)
