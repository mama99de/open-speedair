"""Zweiter Rumpf (6 x 21700): nur die vorderen vier Formteile sind neu. Aufruf: RUMPF=21700 python3 rumpf21.py"""
from formen import *
import json
A=json.load(open("/home/claude/aero-a68b/geometrie.json"))["rumpf"]; o=[P([q["y"] for q in A],[q[k] for q in A]) for k in("breite","hoehe","z")]; y=np.linspace(YE[2],640,200)
print("Unterschied zu Rumpf 1 ab Segment 3 (y=%.1f): %.3f mm"%(YE[2],max(np.abs(a(y)-b(y)).max() for a,b in zip(o,(fw,fh,fz)))))
for side in("rechts","links"):
    for k in(0,1):
        M=fusseg(k,side); n=f"rumpf21_{side}_{k+1}"; save(M,n,np.array([[0,1,0],[0,0,1],[1,0,0]]) if side=="rechts" else np.array([[0,1,0],[0,0,-1],[1,0,0]])); rep(n,None)
