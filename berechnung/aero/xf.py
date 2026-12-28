import subprocess,os,tempfile,numpy as np
def polar(dat,Re,cls=None,alphas=None,M=0,ncrit=9,flap=None,npan=200,iters=100,to=25,cm=False):
    """XFOIL: cls=(a,b,step) oder alphas=(a,b,step); dat = Nx2 Array"""
    d=tempfile.mkdtemp(); np.savetxt(d+"/a.dat",dat,fmt="%.6f",header="a",comments="")
    s="PLOP\nG F\n\nLOAD a.dat\n"+f"PPAR\nN {npan}\n\n\n"
    if flap: s+=f"GDES\nFLAP\n{flap[0]}\n999\n0.5\n{flap[1]}\nEXEC\n\nPPAR\nN {npan}\n\n\n"
    s+=f"OPER\nITER {iters}\nVISC {Re}\nMACH {M}\nVPAR\nN {ncrit}\n\nPACC\np.txt\n\n"
    s+=("CSEQ %g %g %g\n"%cls if cls else "ASEQ %g %g %g\n"%alphas)+"PACC\n\nQUIT\n"
    try: subprocess.run(["/home/claude/aero-a68b/bin/xfoil"],input=s,text=True,cwd=d,capture_output=True,timeout=to,env={**os.environ,"DISPLAY":"","OSMAP":"/home/claude/aero-a68b/bin/osmap.dat"})
    except subprocess.TimeoutExpired: pass
    try:
        r=[list(map(float,l.split())) for l in open(d+"/p.txt").read().split("------\n")[-1].splitlines() if len(l.split())>=7]
    except Exception: r=[]
    r=np.array(r) if r else np.zeros((0,7)); return r[np.argsort(r[:,0])] if len(r) else r   # alpha CL CD CDp CM xtrT xtrB
