from system import *; import time
J=json.load(open("geometrie.json"))
fus=[(r["y"],r["breite"],r["hoehe"]) for r in J["rumpf"]]
tail=dict(b=205,ci=95,ca=62)
secs=[(0,162),(28,162),(450,136),(700,98),(785,72),(800,50)]
t=time.time()
for n in ("mh54","mh30","mh32","rg15","hq1580","s3021","hs522","hd800","naca1408","mh43","rg14","e220","ag24","ag40","hq17","mh42"):
    try: k=kul(n,t=None)
    except Exception as e: print(n,"fehlt"); continue
    p=Plane([(x,c,"a") for x,c in secs],{"a":k},tail,fus,1.8)
    D,d=p.drag(90,detail=True); v,cl=p.vlande()
    print(n,"t=%.3f"%k.max_thickness(),"D90=%.2f N"%D,{a:round(float(b),2) for a,b in d.items()},"cd1000Re %.5f %.5f"%(cdat(k,.03,8e5,.26,rough=0),cdat(k,.03,8e5,.26,rough=1)),"VL=%.1f m/s clmax %.2f"%(v,cl))
print(p.S,p.AR,time.time()-t)
