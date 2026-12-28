from ganz import *
V_=[("mix(26000,3000):.0f","mix(26000,3000)*.6:.0f"),("105000)","85000)")]
C_=[("*SHELL SECTION,ELSET=H,MATERIAL=PM45,ORIENTATION=OX\\n0.25","*SHELL SECTION,ELSET=H,MATERIAL=PM45,ORIENTATION=OX\\n0.19")]
z=lambda v:"%.0f"%(v[0]*3.6) if v else ">576"
for lab,rp,E in (("vorsichtig",C_+V_,36e9),("Nennwerte",C_,45e9)):
    for K_ in ((1.5,3,2),(2.5,5,2),(3,6,2),(3,9,2),(4,6,2),(5,8,3),(6,12,4),(10,20,6),(20,40,10)):
        print(lab,K_,"symm",z(ganz(rp,*K_,E=E,Vmax=160,verbose=False)),"anti",z(ganz(rp,*K_,anti=True,E=E,Vmax=160,verbose=False)),flush=True)
