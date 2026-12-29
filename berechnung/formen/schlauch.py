"""Nur das hintere Rumpf-Formteil mit dem Schlauchkanal neu erzeugen (gilt fuer beide Ruempfe)"""
from formen import *
for side in("rechts","links"):
    n=f"rumpf_{side}_4"; save(fusseg(3,side),n,np.array([[0,1,0],[0,0,1 if side=="rechts" else -1],[1,0,0]])); rep(n,None)
