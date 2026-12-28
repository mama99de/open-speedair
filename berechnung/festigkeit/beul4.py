exec(open('beul.py').read().split('T="t=.095')[0])
N=("nx=48","nx=130"); T='t=.095+(.22 if inn=="B" else .12)+(.22 if mi else 0)'
W='for j,k in ((jc,"W"),(m-1,"H")): add('
def hs(js,xmax): return (W,'for j,k in ((jc,"W"),(m-1,"H"))+(tuple((q,"A") for q in %s) if xm<%g else ()): add('%(js,xmax))
SEC=("w(f\"*SHELL SECTION,ELSET=W,","w('*SHELL SECTION,ELSET=A,MATERIAL=ASA\\n1.6\\n'); w(f\"*SHELL SECTION,ELSET=W,")
var("Hilfssteg hinten bis 620",[N,hs("(jc+4,)",620),SEC])
var("Hilfssteg hinten (weiter hinten) bis 620",[N,hs("(jc+5,)",620),SEC])
var("Hilfssteg hinten + vorn bis 620",[N,hs("(jc+4,jc-4)",620),SEC])
var("Hilfssteg hinten + Biax 200 doppelt bis 350",[N,hs("(jc+4,)",620),SEC,(T,'t=.095+(.22 if inn=="B" else .12)+(.22 if xm<350 else 0)')])
var("doppelt Biax nur bis 420",[N,(T,'t=.095+(.22 if inn=="B" else .12)+(.22 if xm<420 else 0)')])
var("doppelt Biax bis 500",[N,(T,'t=.095+(.22 if inn=="B" else .12)+(.22 if xm<500 else 0)')])
