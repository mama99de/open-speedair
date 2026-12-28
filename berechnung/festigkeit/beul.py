import re,numpy as np,fl
def modes(name,N,k=3):
    out=[];cur=None
    for l in open(name+".frd"):
        if l.startswith(" -4"): cur={} if "DISP" in l else None
        elif l.startswith(" -3") and cur: out.append(cur);cur=None
        elif l.startswith(" -1") and cur is not None: cur[int(l[3:13])]=[float(l[13+12*i:25+12*i]) for i in range(3)]
    return out
def fak(d): return [float(l.split()[1]) for l in d.splitlines() if re.match(r"\s+\d+\s+[-\d.E+]+\s*$",l)][:4]
src=open('fl.py').read()
def var(nm,repl):
    s=src
    for a,b in repl: assert a in s,a; s=s.replace(a,b)
    g={"__name__":"v"}; exec(compile(s,"v","exec"),g)
    d,xs,nid,m,jc,lay,N,sets=g["run"]("v",step="buck"); f=fak(d)
    # expandierte Knoten: Koordinaten aus frd lesen
    X={};on=False
    for l in open("v.frd"):
        if l.startswith("    2C"): on=True
        elif on and l.startswith(" -3"): break
        elif on and l.startswith(" -1"): X[int(l[3:13])]=[float(l[13+12*i:25+12*i]) for i in range(3)]
    pos=[]
    for M in modes("v",N)[-4:]:
        k=max(M,key=lambda n:sum(v*v for v in M[n])); pos.append(tuple(round(v) for v in X[k]))
    print(nm,"Faktoren",[round(v,2) for v in f],"Ort",pos,flush=True)
T="t=.095+(.22 if inn==\"B\" else .12)+(.22 if mi else 0)"
var("Ist",[])
for nx in (96,): var("Ist, feineres Netz",[("nx=48","nx=%d"%nx)])
var("eine Biaxlage 200 g mehr bis 600",[(T,"t=.095+(.44 if inn==\"B\" else .12)+(.22 if mi else 0)")])
var("Biax bis zur Spitze",[('"B" if x<600 else "T"','"B"')])
# Sandwich 1 mm: Biegesteifigkeit ueber gleichwertige Dicke/Modul: t_eq=sqrt(3)*(h+tf) , E_eq so, dass E*t gleich bleibt
for h in (.6,1.,1.5):
  var("Sandwich Schaumkern %.1f mm in den Schalenfeldern"%h,[("T=2*t+(tc if cap else 0)","T=(2*t+tc if cap else 1.732*(%g+t/2)); kk=1 if cap else 2*t/2/T"%h),
   ("mix=lambda p,q:p*(1-u)+q*u","mix=lambda p,q:(p*(1-u)+q*u)")
   ,("{EX[k]:.0f},{mix(14000,6500):.0f}","{EX[k]*kk:.0f},{mix(14000,6500)*kk:.0f}"),("{mix(26000,3000):.0f}","{mix(26000,3000)*kk:.0f}")])
