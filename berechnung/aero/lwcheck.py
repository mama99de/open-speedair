from lwopt import *; import os
import aerosandbox as asb
H={"NACA 0008":voll(halb(lade("naca0008"))[0]),"JX-Fe-250":voll(halb(lade("JX-Fe-250"))[0]),"JX-Fe-150":voll(halb(lade("JX-Fe-150"))[0]),"HT14":voll(halb(lade("ht14"))[0]),"HT12":voll(halb(lade("ht12"))[0])}
for n,s in(("naca0008",1),("ht13",2)): H["eigen "+n]=np.array(json.load(open(f"erg/lw_{n}_0.072_{s}.json")))
def pf(v,Re,M,nc,np_):
    p=polar(v,Re,alphas=(0,2,.1),M=M,ncrit=nc,to=40,npan=np_); return float(WA@np.interp(AL,p[:,0],p[:,2]))*1e4 if len(p)>10 else np.nan
out={}
for n,v in H.items():
    t=v[:81][::-1,1]; x=np.linspace(0,1,1001);d=2*np.interp(x,r,t)
    o=dict(dick=d.max()*100,bei=d.argmax()/10,d70=d[700]*100,flaeche=float(np.trapezoid(d,x)),cd=[[np.nanmean([pf(v,Re,M,nc,k) for k in(160,200,240)]) for nc in(9,5,2.5)] for Re,M in((410e3,.26),(270e3,.26))])
    o["rauh"]=None
    o["ruder"]={Re:[float((lambda p:p[0,1] if len(p) else np.nan)(polar(v,Re,alphas=(0,.2,.2),flap=(.7,f),ncrit=nc))) for f in(1,2,3,4,6,8)] for Re,nc in((45e3,9),(80e3,9))}
    p=polar(v,45e3,alphas=(0,10,.25),ncrit=9,to=60); o["clmax45"]=float(p[:,1].max()) if len(p) else None
    nf=asb.Airfoil(coordinates=v).get_aero_from_neuralfoil(alpha=np.array([0,1.]),Re=350e3,mach=.26,n_crit=5,model_size="xxxlarge"); o["nf"]=(nf["CD"]*1e4).round(1).tolist()
    out[n]=o; print(n,"d %.2f @%.0f d70 %.2f"%(o["dick"],o["bei"],o["d70"]),"cd410",np.round(o["cd"][0],1),"cd270",np.round(o["cd"][1],1),"Ruder45",np.round(o["ruder"][45e3],3),"R80",np.round(o["ruder"][80e3],3),"clmax",o["clmax45"],"NF",o["nf"],"A %.4f"%o["flaeche"],flush=True)
json.dump(out,open("erg/lwcheck.json","w"))
a,b=H["eigen naca0008"],H["eigen ht13"]; print("Unterschied der zwei Laeufe max % Tiefe",np.abs(a-b)[:,1].max()*100)
