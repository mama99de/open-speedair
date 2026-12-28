exec(open('beul.py').read().split('T="t=.095')[0])
import numpy as np
N=("nx=48","nx=130"); T='t=.095+(.22 if inn=="B" else .12)+(.22 if mi else 0)'
var("Ist, richtige Dicke",[N])
var("Ist, feiner",[("nx=48","nx=170")])
var("2 Lagen Biax 200 bis 600",[N,(T,'t=.095+(.44 if inn=="B" else .12)+(.22 if mi else 0)')])
# Sandwich: aussen .095+.11, Kern h, innen .11 (gleiche Fasermenge auf beide Seiten verteilt). Membran E*t erhalten, Biegung ueber t_eq
for h in (.5,.8,1.,1.5):
  var(f"Schaumkern {h} mm, Fasermenge gleich",[N,("T=t+(tc if cap else 0)",f"T=(t+tc if cap else 1.732*({h}+t/2)); kk=1 if cap else t/T"),
   ("{EX[k]:.0f},{mix(14000,6500):.0f}","{EX[k]*kk:.0f},{mix(14000,6500)*kk:.0f}"),("{mix(26000,3000):.0f}","{mix(26000,3000)*kk:.0f}")])
