import json
M=[r for r in json.load(open("erg/massen_v2.json")) if not r[0].startswith(("Akku","Scharf","Motortr","Regler"))]
M+=[["Regler",26,-152],["Motorspant 3 mm, Scheiben",5,-183],["Nase 6 mm länger",2,-184],["Akkuanschlag vorn und Haltering",8,-117],["Akkuanschlag hinten",5,20],["Verbinder, Mumpe, Kerne, Horn, Gabelkopf",12,592]]
for n,m,y,ex in(("18650",305,-49.2,0),("21700",443,-37.5,6)):
    for b in(0,5,10):
        L=M+[["Akku",m,y],["Rumpf mehr",ex,-20],["Blei",b,-176]]; s=sum(r[1] for r in L); print(n,"Blei",b,"Masse",s,"SP %.2f"%(sum(r[1]*r[2] for r in L)/s))
    L=M+[["Rumpf mehr",ex,-20]]; s=sum(r[1] for r in L)+m; print("  Akkumitte fuer -8.4: %.1f"%((-8.4*s-sum(r[1]*r[2] for r in L))/m))
