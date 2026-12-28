exec(open('flat6.py').read().split("for t,lab in")[0])
def mk(t,zr,zs=.01,d=0):
    mw=7850*np.pi/4*(d*1e-3)**2
    s=src_.replace("mr=1500*2*.32e-3*.23*ch*1.25; xr=.42*.23*ch; Sb=mr*xr;Ib=mr*(1.25*xr)**2",f"m0=1500*2*{t}e-3*.23*ch*1.25; x0_=.42*.23*ch; mr=m0+{mw}; Sb=m0*x0_+{mw}*.002; Ib=m0*(1.25*x0_)**2+{mw}*4e-6").replace("Dst=.02*np.diag(np.r_[np.sqrt(W2),0,0])",f"Dst=np.diag(np.r_[{2*zs}*np.sqrt(W2),{2*zr}*np.sqrt(Kq*Ms[n,n]),{2*zr}*np.sqrt(Kk*Ms[n+1,n+1])])").replace("def flutter","def fw"); assert "Kq*Ms" in s; exec(s,ns); return ns["fw"]
f=lambda fu,K,a=False:round((fu(H+V,*K,anti=a,verbose=False) or (260,0))[0]*3.6)
print("Karte v1, 0 Daempfung Ruder: Zeilen Querruder .75 1.5 3, Spalten Klappe 1.5 3 4 6")
fu=mk(.32,0)
for q_ in (.75,1.5,3): print(q_,[f(fu,(q_,k)) for k in (1.5,3,4,6)],flush=True)
fu=mk(.215,0); print("leicht")
for q_ in (.75,1.5,3): print(q_,[f(fu,(q_,k)) for k in (1.5,3,4,6)],flush=True)
for z in (.01,.02,.04):
    for t in (.32,.215):
        fu=mk(t,z); print("Ruderdaempfung",z,"Schale",t,"symm",[f(fu,K) for K in ((.5,1),(.75,1.5),(1,2),(1.5,3),(2,4),(3,6))],"anti",[f(fu,K,True) for K in ((.5,1),(1,2),(2,4))],flush=True)
