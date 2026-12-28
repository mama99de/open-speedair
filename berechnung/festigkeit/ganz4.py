from ganz import *
V_=[("mix(26000,3000):.0f","mix(26000,3000)*.6:.0f"),("105000)","85000)")]
C_=[("*SHELL SECTION,ELSET=H,MATERIAL=PM45,ORIENTATION=OX\\n0.25","*SHELL SECTION,ELSET=H,MATERIAL=PM45,ORIENTATION=OX\\n0.19")]
for lab,rp,E in (("vorsichtig",C_+V_,36e9),("Nennwerte",C_,45e9)):
    for K_ in ((.5,1,1),(1.5,3,1),(1.5,3,2),(2,4,1.5)):
        o=[ganz(rp,*K_,anti=a,E=E,Vmax=160,verbose=False) for a in (False,True)]; print(lab,K_,["%.0f"%(v[0]*3.6) if v else ">576" for v in o],flush=True)
