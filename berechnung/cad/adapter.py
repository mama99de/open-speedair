import geo,os,numpy as np
Y1_=-94. if os.environ.get("RUMPF") else -98.
nf=lambda y:2.5-.5*min((Y1_-y)/(Y1_+184),1)**2 if y<Y1_ else np.interp(y,[-120,100,190,640],[2.5,2.5,2.1,2.0])
def adapt(g,d):
    s=d["sections"]; g.src=d["status"]; F={k:geo.split(v) for k,v in d["foils"].items()}
    g.wx=[q["x"] for q in s if q["x"]!=28]; q=[q for q in s if q["x"]!=28]; g.chord=[a["chord"] for a in q]; g.yle=[a["y_le"] for a in q]; g.z=[a["z"] for a in q]; g.tw=[0]*len(q); g.foils=[F[a["foil"]] for a in q]
    g.hull=[(r["y"],r["breite"],r["hoehe"],r["z"],float(nf(r["y"]))) for r in d["rumpf"]]; g.tail=d["leitwerk"]; g.tf=F["leitwerk"]
