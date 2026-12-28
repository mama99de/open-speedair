from spitzen import *
def vert(x,c,flapin=0,flapout=0):
    n=80; th=np.arange(1,n+1)*np.pi/(2*n+1); y=np.cos(th)*.8; C=np.interp(y,x/1e3,c/1e3); N=2*np.arange(n)+1; mu=C*2*np.pi/(4*1.6)
    tau=.52; da=np.where((y>.032)&(y<.337),flapin,0)+np.where((y>=.340)&(y<.728),flapout,0); a=lambda al:np.radians(al+tau*da)
    M=np.sin(np.outer(th,N))*(N*mu[:,None]+np.sin(th)[:,None]); out=[]
    lim=np.array([nf(FO[foilof(v*1e3)],11*cc/nu,.03,float(f))[0].max() for v,cc,f in zip(y,C,da)]) 
    lo,hi=0,20
    for _ in range(30):
        al=(lo+hi)/2; An=np.linalg.solve(M,mu*(a(al)+np.radians(1.0))*np.sin(th)); cl=4*1.6*(np.sin(np.outer(th,N))@An)/C; k=y<.77; m=(cl/lim)[k].max(); lo,hi=(al,hi) if m<1 else (lo,al)
    CL=np.pi*(1.6**2/.16)*An[0]; return y,cl/lim,CL
x,c,yl=form(5.5,.6,.66,20,2.4)
for n,fi,fo in (("ohne Klappen",0,0),("Klappe innen 10, Querruder 0",10,0),("Klappe 10, Querruder 4",10,4),("Klappe 6, Querruder 6",6,6),("Butterfly 40/-8",25,-8)):
    y,r,CL=vert(x,c,fi,fo); print(n,"CLmax %.2f -> %.1f m/s | Auslastung bei"%(CL,np.sqrt(2*1.14*9.81/(1.2*.16*CL))),{v:round(float(np.interp(v/1e3,y[::-1],r[::-1])),2) for v in (20,200,380,450,550,650,700,750)})
