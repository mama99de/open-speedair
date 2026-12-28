from flat import *
V=[("mix(26000,3000):.0f","mix(26000,3000)*.6:.0f"),("105000)","85000)")]
for K in ((.75,1.5),(1,2),(1.5,2),(1,3),(1.5,3),(2,4),(3,5)):
    flutter(V,*K,label=f"vorsichtig quer/klappe {K}"); 
for K in ((1.5,3),(2,4)): flutter(V,*K,anti=True,label=f"  antisymm. {K}")
