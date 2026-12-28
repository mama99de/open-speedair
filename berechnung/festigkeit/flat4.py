from flat import *
H=[("*SHELL SECTION,ELSET=H,MATERIAL=PM45,ORIENTATION=OX\\n0.25","*SHELL SECTION,ELSET=H,MATERIAL=ASA\\n1.2")]
V=[("mix(26000,3000):.0f","mix(26000,3000)*.6:.0f"),("105000)","85000)")]
F=[("nx=48","nx=96")]
for K in ((.75,1.5),(1,2),(1.5,3),(2,4),(3,6)):
    flutter(H,*K,label=f"v1 Nennwerte {K}"); flutter(H+V,*K,label=f"v1 vorsichtig {K}"); flutter(H+V,*K,anti=True,label=f"v1 vorsichtig antisymm. {K}")
