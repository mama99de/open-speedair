import numpy as np, subprocess, os, sys, csv, re
import gmsh
SU2=os.path.abspath(os.path.dirname(__file__))+"/su2/bin/SU2_CFD"
def cosdist(n,s0,s1):
    # geometric clustering at both ends (tanh)
    t=np.linspace(-1,1,n); 
    lo,hi=0.5,8.0
    for _ in range(60):
        d=(lo+hi)/2; x=(1+np.tanh(d*t)/np.tanh(d))/2
        if x[1]-x[0]>s0: lo=d
        else: hi=d
    return x
def surface(xy,n,le=6e-4,te=1.5e-3):
    """resample on arclength w/ splines; xy TE upper->LE->TE lower, blunt te kept"""
    from scipy.interpolate import CubicSpline
    s=np.r_[0,np.cumsum(np.hypot(*np.diff(xy,axis=0).T))]
    k=np.r_[True,np.diff(s)>1e-9]; xy=xy[k]; s=s[k]
    cs=CubicSpline(s,xy); u=np.linspace(0,s[-1],4000); P=cs(u); il=np.argmin(P[:,0]); sl=u[il]
    def leg(a,b,nn,da,db):
        # tanh blend with different ends
        t=np.linspace(0,1,nn); L=b-a
        A=np.sqrt(da/db); B=1/(nn*np.sqrt(da*db)/L)
        lo,hi=1e-3,30
        for _ in range(80):
            d=(lo+hi)/2
            if np.sinh(d)/d<B: lo=d
            else: hi=d
        uu=.5*(1+np.tanh(d*(t-.5))/np.tanh(d/2)); return a+L*uu/(A+(1-A)*uu)
    up=leg(0,sl,n,te,le); lo=leg(sl,s[-1],n,le,te)
    return cs(np.r_[up,lo[1:]])
def mesh(xy,out,n=180,h0=1e-5,ratio=1.13,nte=8,R=50,wake=0.012,thick=None):
    gmsh.initialize(); gmsh.option.setNumber("General.Terminal",0); g=gmsh.model.geo
    S=surface(xy,n)
    blunt=np.hypot(*(S[0]-S[-1]))>2e-4
    if not blunt: S[-1]=S[0]; S=S[:-1]
    pts=[g.addPoint(x,y,0,.01) for x,y in S]
    m=len(pts)
    lines=[g.addLine(pts[i],pts[(i+1)%m]) for i in range(m-1)]
    if blunt:
        lt=g.addLine(pts[-1],pts[0])
    else: lt=g.addLine(pts[-1],pts[0])
    for l in lines: g.mesh.setTransfiniteCurve(l,2)
    g.mesh.setTransfiniteCurve(lt,nte if blunt else 2)
    c=g.addPoint(.5,0,0); f=[g.addPoint(.5+R*np.cos(a),R*np.sin(a),0,5) for a in np.arange(4)*np.pi/2]
    arcs=[g.addCircleArc(f[i],c,f[(i+1)%4]) for i in range(4)]
    s=g.addPlaneSurface([g.addCurveLoop(arcs),g.addCurveLoop(lines+[lt])])
    g.synchronize()
    fld=gmsh.model.mesh.field
    b=fld.add("BoundaryLayer"); fld.setNumbers(b,"CurvesList",lines+[lt]); fld.setNumber(b,"Size",h0); fld.setNumber(b,"Ratio",ratio)
    fld.setNumber(b,"Thickness",thick or .035); fld.setNumber(b,"Quads",1); 
    te=[pts[0],pts[-1]] if blunt else [pts[0]]
    fld.setNumbers(b,"FanPointsList",te); fld.setNumbers(b,"FanPointsSizesList",[12]*len(te) if blunt else [25])
    fld.setAsBoundaryLayer(b)
    # sizes: distance + wake box
    d=fld.add("Distance"); fld.setNumbers(d,"CurvesList",lines[::4]); fld.setNumber(d,"Sampling",2)
    e=fld.add("MathEval"); fld.setString(e,"F",f"{wake}+0.10*F{d}")
    w=fld.add("Box"); 
    for k,v in dict(VIn=wake*1.5,VOut=5,XMin=.9,XMax=2.5,YMin=-.08,YMax=.12,Thickness=8).items(): fld.setNumber(w,k,v)
    mn=fld.add("Min"); fld.setNumbers(mn,"FieldsList",[e,w]); fld.setAsBackgroundMesh(mn)
    for o in ("MeshSizeExtendFromBoundary","MeshSizeFromPoints","MeshSizeFromCurvature"): gmsh.option.setNumber("Mesh."+o,0)
    gmsh.option.setNumber("Mesh.Algorithm",6)
    gmsh.model.addPhysicalGroup(1,arcs,name="farfield"); gmsh.model.addPhysicalGroup(1,lines+[lt],name="airfoil"); gmsh.model.addPhysicalGroup(2,[s],name="fluid")
    gmsh.model.mesh.generate(2); gmsh.write(out); ne=sum(len(x) for x in gmsh.model.mesh.getElements(2)[1]); gmsh.finalize(); return ne
BASE="""SOLVER= {solver}
KIND_TURB_MODEL= {turb}
{turbopt}
MATH_PROBLEM= DIRECT
RESTART_SOL= {restart}
AOA= {aoa}
{flow}
REF_ORIGIN_MOMENT_X= 0.25
REF_ORIGIN_MOMENT_Y= 0.0
REF_ORIGIN_MOMENT_Z= 0.0
REF_LENGTH= 1.0
REF_AREA= 1.0
MARKER_FAR= ( farfield )
MARKER_PLOTTING= ( airfoil )
MARKER_MONITORING= ( airfoil )
NUM_METHOD_GRAD= WEIGHTED_LEAST_SQUARES
CFL_NUMBER= {cfl}
CFL_ADAPT= YES
CFL_ADAPT_PARAM= ( 0.3, 1.03, 0.5, {cflmax}, 1e-2 )
LINEAR_SOLVER= FGMRES
LINEAR_SOLVER_PREC= ILU
LINEAR_SOLVER_ERROR= 1E-2
LINEAR_SOLVER_ITER= 8
MUSCL_FLOW= YES
SLOPE_LIMITER_FLOW= VENKATAKRISHNAN
VENKAT_LIMITER_COEFF= 0.05
TIME_DISCRE_FLOW= EULER_IMPLICIT
CONV_NUM_METHOD_TURB= SCALAR_UPWIND
MUSCL_TURB= NO
TIME_DISCRE_TURB= EULER_IMPLICIT
CFL_REDUCTION_TURB= 0.7
ITER= {iters}
CONV_FIELD= LIFT, DRAG
CONV_STARTITER= 1500
CONV_CAUCHY_ELEMS= 300
CONV_CAUCHY_EPS= 2E-6
MESH_FILENAME= {mesh}
MESH_FORMAT= SU2
TABULAR_FORMAT= CSV
OUTPUT_FILES= (RESTART, SURFACE_CSV, PARAVIEW)
OUTPUT_WRT_FREQ= 100000
VOLUME_OUTPUT= (COORDINATES, SOLUTION, PRIMITIVE)
SCREEN_WRT_FREQ_INNER= 200
SCREEN_OUTPUT= (INNER_ITER, RMS_RES, LIFT, DRAG)
HISTORY_OUTPUT= (ITER, RMS_RES, AERO_COEFF)
"""
def run(d,meshf,aoa,Re,M,trans=True,iters=6000,Tu=None,rat=10,restart=None,cfl=1,cflmax=40,to=3000):
    os.makedirs(d,exist_ok=True)
    Tu=Tu or 0.001
    if M>=.1:
        solver="RANS"; flow=f"""MACH_NUMBER= {M}
FREESTREAM_TEMPERATURE= 288.15
REYNOLDS_NUMBER= {Re}
REYNOLDS_LENGTH= 1.0
MARKER_HEATFLUX= ( airfoil, 0.0 )
CONV_NUM_METHOD_FLOW= ROE
USE_VECTORIZATION= NO
ENTROPY_FIX_COEFF= 0.05
"""
    else:
        a=np.deg2rad(aoa); solver="INC_RANS"; flow=f"""INC_DENSITY_INIT= 1.0
INC_VELOCITY_INIT= ({np.cos(a)},{np.sin(a)},0)
INC_NONDIM= INITIAL_VALUES
VISCOSITY_MODEL= CONSTANT_VISCOSITY
MU_CONSTANT= {1/Re}
MARKER_HEATFLUX= ( airfoil, 0.0 )
CONV_NUM_METHOD_FLOW= FDS
"""
    turb="SST" ; opt=f"SST_OPTIONS= V2003m\nFREESTREAM_TURBULENCEINTENSITY= {Tu}\nFREESTREAM_TURB2LAMVISCRATIO= {rat}\n"
    if trans: opt+="KIND_TRANS_MODEL= LM\nFREESTREAM_INTERMITTENCY= 1.0\n"
    if restart: subprocess.run(["cp",restart,d+"/solution_flow.dat"]); opt+="SOLUTION_FILENAME= solution_flow.dat\n"
    open(d+"/c.cfg","w").write(BASE.format(solver=solver,turb=turb,turbopt=opt,restart="YES" if restart else "NO",aoa=aoa if M>=.1 else 0,flow=flow,cfl=cfl,cflmax=cflmax,iters=iters,mesh=os.path.abspath(meshf)))
    with open(d+"/log","w") as f: 
        try: subprocess.run(["nice","-n","5",SU2,"c.cfg"],cwd=d,stdout=f,stderr=f,timeout=to,env={**os.environ,"OMP_NUM_THREADS":"1"})
        except subprocess.TimeoutExpired: pass
    return hist(d,aoa,M)
def hist(d,aoa,M):
    try: r=list(csv.reader(open(d+"/history.csv")))
    except Exception: return None
    h=[x.strip().strip('"').strip() for x in r[0]]; A=np.array([[float(z) for z in x] for x in r[1:] if len(x)==len(h)])
    cd=A[-200:,h.index("CD")].mean(); cl=A[-200:,h.index("CL")].mean(); cm=A[-1,h.index("CMz")]
    pass
    return dict(cl=cl,cd=cd,cm=cm,it=len(A),std_cd=A[-200:,h.index("CD")].std(),res=A[-1,3])
