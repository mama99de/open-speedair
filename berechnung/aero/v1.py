from geo import *
m=asb.Airfoil("mh54"); 
F={"wurzel":foilpts(m,.0035),"knick":foilpts(m,.004),"rand":foilpts(m,.006),"leitwerk":foilpts(asb.Airfoil("naca0008"),.005)}
P=dict(b=1600,x_flat=30,dih=2.0,spar=.35,hinge=.77,inc=0,cg=-3,
 secs=[(0,162,0,"wurzel"),(28,162,0,"wurzel"),(450,136,0,"knick"),(700,98,-.3,"rand"),(785,72,-.5,"rand"),(800,50,-.5,"rand")],
 rumpf=[dict(y=y,breite=w,hoehe=h,z=z) for y,w,h,z in [(-330,42,42,-22),(-290,46,47,-22),(-230,47,51,-22),(-120,47,52,-22),(0,47,52,-22),(80,46,50,-21),(160,40,43,-18),(300,28,30,-12),(450,21,22,-8),(560,18,19,-6),(690,12,14,-4)]],
 tail=dict(typ="V",halbspannweite=205,winkel=37,tiefe_innen=95,tiefe_aussen=62,y_viertel=600,scharnier=.70,foil="leitwerk",ansatz_x=8,z=-4,einstellwinkel=0),
 motor=dict(typ="vorlaeufig: Aussenlaeufer d42 l45 ca. 200 g",y=-300),prop="RFM 10x16 Klapp (vorlaeufig), Spinner 42 mm",zellen="9S1P EVE INR18650-30PL (vorlaeufig), Dreierbuendel 3 lang, 420 g",
 massen="siehe v2",ruder=dict(flap="x 30..400",quer="x 405..760"),laminat="Aussen 80 g Spread Tow, Holmgurte Roving, vorlaeufig 0,35 mm Schale")
if __name__=="__main__":
    write(P,F,"v1"); s=P["secs"]; print("S",sum((b[0]-a[0])*(a[1]+b[1]) for a,b in zip(s,s[1:]))/1e4)
