import geo,numpy as np
from lib import *
g=geo.load()
T=.6            # Fluegelschale
YH=80.          # Scharnierlinie
GAP=.6
W=Wing(g.wx,g.chord,g.yle,g.z,g.tw,g.foils,0,flat=30)
B=g.wx[-1]
KL=(34,430);QR=(433,B-32)
def stations(lo,hi,step=70):
    s=set([lo,hi]+[v for v in g.wx if lo<v<hi]);k=int((hi-lo)//step)+1
    r=sorted(s|set(np.linspace(lo,hi,k+1)));o=[r[0]]
    for v in r[1:]:
        if v-o[-1]>4 or v in s: 
            if v not in s or v-o[-1]>4 or True:o.append(v)
    return o
