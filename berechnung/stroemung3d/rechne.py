"""python3 rechne.py fall geometrieart V alpha(Grad) iterationen [start]  -> RANS k-omega-SST, voll turbulent, halbes Modell"""
import sys,os,glob,subprocess as sp,numpy as np,shutil
fall,V,al,N=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]),int(sys.argv[4]); neu="start" in sys.argv; stufe1="stufe1" in sys.argv or neu; nu=1.5e-5; rho=1.2
from netz_h import w
a=np.radians(al); D=(0,np.cos(a),np.sin(a)); L=(0,-np.sin(a),np.cos(a)); v=lambda q:"(%.8g %.8g %.8g)"%tuple(q)
k=1.5*(.002*V)**2; om=k/(10*nu)
O=f"{fall}/0.orig"; W='"(wing|tail|hull|motor).*"'; F="#includeEtc \"caseDicts/setConstraintTypes\"\n"
def feld(n,typ,dim,i,fern,wand): w(fall,"0.orig/"+n,f"dimensions {dim};internalField uniform {i};boundaryField{{\n{F} fern{{{fern}}} {W}{{{wand}}}}}",typ,n)
U=v(V*np.array(D))
feld("U","volVectorField","[0 1 -1 0 0 0 0]",U,f"type freestreamVelocity;freestreamValue uniform {U};value uniform {U};","type noSlip;")
feld("p","volScalarField","[0 2 -2 0 0 0 0]","0","type freestreamPressure;freestreamValue uniform 0;value uniform 0;","type zeroGradient;")
feld("k","volScalarField","[0 2 -2 0 0 0 0]","%g"%k,f"type inletOutlet;inletValue uniform {k:g};value uniform {k:g};",f"type kqRWallFunction;value uniform {k:g};")
feld("omega","volScalarField","[0 0 -1 0 0 0 0]","%g"%om,f"type inletOutlet;inletValue uniform {om:g};value uniform {om:g};",f"type omegaWallFunction;blended true;value uniform {om:g};")
feld("nut","volScalarField","[0 2 -1 0 0 0 0]","%g"%(k/om),"type calculated;value uniform 0;","type nutUSpaldingWallFunction;value uniform 0;")
w(fall,"constant/transportProperties",f"transportModel Newtonian;nu {nu};"); w(fall,"constant/turbulenceProperties","simulationType RAS;RAS{RASModel kOmegaSST;turbulence on;printCoeffs off;}")
fc=lambda n,p:f"{n}{{type forceCoeffs;libs(\"libforces.so\");writeControl timeStep;writeInterval 1;log false;patches({p});rho rhoInf;rhoInf {rho};liftDir {v(L)};dragDir {v(D)};pitchAxis(-1 0 0);CofR(0 -0.0084 0.005);magUInf {V};lRef 0.108;Aref 0.08;}}"
ff=lambda n,p:f"f_{n}{{type forces;libs(\"libforces.so\");writeControl timeStep;writeInterval 1;log false;patches({p});rho rhoInf;rhoInf {rho};CofR(0 -0.0084 0.005);}}"
G=dict(fluegel='"wing.*"',leitwerk='"tail.*"',rumpf="hull motor"); G2=dict(alles='"(wing|tail|hull|motor).*"',**G)
t0=max([int(float(os.path.basename(q))) for q in glob.glob(fall+"/processor0/[0-9]*")]+[0]) if not neu else 0
w(fall,"system/controlDict",f"application simpleFoam;startFrom latestTime;startTime 0;stopAt endTime;endTime {t0+N};deltaT 1;writeControl timeStep;writeInterval {min(N,100)};purgeWrite 1;writeFormat binary;writePrecision 8;timeFormat general;timePrecision 8;runTimeModifiable true;")
w(fall,"system/fvSchemes","ddtSchemes{default steadyState;}gradSchemes{default Gauss linear;grad(U) cellLimited Gauss linear 1;grad(k) cellLimited Gauss linear 1;grad(omega) cellLimited Gauss linear 1;}divSchemes{default none;"+("div(phi,U) bounded Gauss upwind;div(phi,k) bounded Gauss upwind;div(phi,omega) bounded Gauss upwind;" if stufe1 else "div(phi,U) bounded Gauss linearUpwind grad(U);div(phi,k) bounded Gauss upwind;div(phi,omega) bounded Gauss upwind;")+"div((nuEff*dev2(T(grad(U))))) Gauss linear;}laplacianSchemes{default Gauss linear limited 0.33;}interpolationSchemes{default linear;}snGradSchemes{default limited 0.33;}wallDist{method meshWave;}")
w(fall,"system/fvSolution",'solvers{p{solver GAMG;smoother GaussSeidel;tolerance 1e-9;relTol 0.05;}Phi{$p;relTol 0.01;}"(U|k|omega)"{solver smoothSolver;smoother symGaussSeidel;tolerance 1e-10;relTol 0.1;}}SIMPLE{'+('consistent no;' if stufe1 else 'consistent yes;')+'nNonOrthogonalCorrectors 1;}potentialFlow{nNonOrthogonalCorrectors 5;}relaxationFactors{'+('fields{p 0.25;}equations{U 0.6;k 0.4;omega 0.4;}' if stufe1 else 'fields{p 1;}equations{U 0.8;k 0.6;omega 0.6;}')+'}')
if neu:
    for p in glob.glob(fall+"/processor*"):
        for q in os.listdir(p):
            if q.isdigit() or q.startswith("0alt"): shutil.rmtree(os.path.join(p,q))
        shutil.copytree(O,p+"/0")
else:
    # Anstroemung in den vorhandenen Feldern drehen
    open(f"{fall}/system/changeDictionaryDict","w").write("FoamFile{version 2.0;format ascii;class dictionary;object changeDictionaryDict;}\nU{boundaryField{fern{type freestreamVelocity;freestreamValue uniform %s;value uniform %s;}}}\n"%(U,U))
env=dict(os.environ,WM_PROJECT_DIR="/usr/share/openfoam",FOAM_ETC="/usr/share/openfoam/etc",OMPI_ALLOW_RUN_AS_ROOT="1",OMPI_ALLOW_RUN_AS_ROOT_CONFIRM="1")
def lauf(c,log): r=sp.run("mpirun -np 2 "+c+" -parallel > "+log+" 2>&1",shell=True,cwd=fall,env=env).returncode; assert r==0,(c,open(f"{fall}/{log}").read()[-1500:])
if neu: pass
else: lauf("changeDictionary -latestTime -disablePatchGroups","log.chg")
lauf("simpleFoam",f"log.a{al:g}_{V:g}"+("_start" if stufe1 else ""))
