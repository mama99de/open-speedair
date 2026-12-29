"""Nasenkontur v2.8 fuer beide Ruempfe: ein durchgehender, nach aussen gewoelbter Bogen vom Motor bis zur vollen Rumpfbreite.
Aufruf nach r21.py im Ordner mit geometrie.json und geometrie_21700.json. Wert(y) = voll-(voll-Stirn)*u^2, u=(y1-y)/(y1-y0), y0=-184.
Der Querschnitt geht im selben Gesetz vom Kreis (Exponent 2) zur Superellipse 2,5 ueber (siehe fn in formen/flaeche.py)."""
import json,numpy as np
from scipy.interpolate import PchipInterpolator as P
Y0=-184.; STIRN=(40.,40.,-3.)   # vorn rund, 40 mm Durchmesser
KANTE=((-188,36.),(-187.6,37.5),(-187,38.5),(-186,39.4))   # abgerundete Stirnkante
for datei,y1 in(("geometrie.json",-98.),("geometrie_21700.json",-94.)):
    G=json.load(open(datei)); r=G["rumpf"]; f=[P([q["y"] for q in r],[q[k] for q in r]) for k in("breite","hoehe","z")]
    voll=[float(g(y1)) for g in f]; u=lambda y:((y1-y)/(y1-Y0))**2
    bogen=[dict(y=float(y),**{k:round(e-(e-a)*u(y),3) for k,e,a in zip(("breite","hoehe","z"),voll,STIRN)}) for y in np.linspace(Y0,y1,13)]
    G["rumpf"]=[dict(y=y,breite=d,hoehe=d,z=-3.) for y,d in KANTE]+bogen+[q for q in r if q["y"]>y1+5]; json.dump(G,open(datei,"w"),indent=1,ensure_ascii=False); print(datei,len(G["rumpf"]))
