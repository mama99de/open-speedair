import re,numpy as np
exec(open('beul.py').read().split('T="t=.095')[0])
fak=lambda d:[float(l.split()[1]) for l in d.splitlines() if re.match(r"\s+\d+\s+[-\d.E+]+\s*$",l)][:12]
B='"*STEP\\n*BUCKLE\\n4\\n"+loads()'
for nx in (48,72,96,130,170):
  for sc in (1.,.2):
    try: var(f"Netz {nx} Lastanteil {sc} (Faktor mal Anteil = auf volle Last)",[("nx=48",f"nx={nx}"),(B,f'"*STEP\\n*BUCKLE\\n10\\n"+loads({sc})')])
    except Exception as e: print(nx,sc,"Fehler",repr(e)[:120],flush=True)
