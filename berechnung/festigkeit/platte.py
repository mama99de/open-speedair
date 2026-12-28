import subprocess,re,numpy as np
E1,G,nu,t,b,L=14000.,26000.,.75,.32,34.,170.
ny,nx=12,60; n=lambda i,j:i*(ny+1)+j+1
w=["*NODE,NSET=ALL"]+[f"{n(i,j)},{L*i/nx},{b*j/ny},0" for i in range(nx+1) for j in range(ny+1)]
w+=["*ELEMENT,TYPE=S4,ELSET=P"]+[f"{i*ny+j+1},{n(i,j)},{n(i+1,j)},{n(i+1,j+1)},{n(i,j+1)}" for i in range(nx) for j in range(ny)]
w+=["*MATERIAL,NAME=M","*ELASTIC,TYPE=ENGINEERING CONSTANTS",f"{E1},{E1},7000,{nu},.3,.3,{G},2700","2700,20","*ORIENTATION,NAME=O","1,0,0,0,1,0",f"*SHELL SECTION,ELSET=P,MATERIAL=M,ORIENTATION=O",f"{t}","*BOUNDARY"]
ed=[n(i,j) for i in range(nx+1) for j in range(ny+1) if i in(0,nx) or j in(0,ny)]; w+=[f"{k},3,3" for k in ed]+[f"{n(0,j)},1,1" for j in range(ny+1)]+["1,2,2"]
w+=["*STEP","*BUCKLE","3","*CLOAD"]+[f"{n(nx,j)},1,{-.01*b/ny*(.5 if j in(0,ny) else 1)}" for j in range(ny+1)]+["*END STEP"]
open("pl.inp","w").write("\n".join(w)+"\n"); subprocess.run(["ccx","-i","pl"],capture_output=True)
f=[float(l.split()[1]) for l in open("pl.dat") if re.match(r"\s+\d+\s+[-\d.E+]+\s*$",l)]
Q=E1/(1-nu**2);D=Q*t**3/12;print("Platte ccx %.2f N/mm, Formel %.2f N/mm"%(f[0]*.01,2*np.pi**2/b**2*(D+nu*D+2*G*t**3/12)))
