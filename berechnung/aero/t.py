import aerosandbox as asb, xf, numpy as np, warnings; warnings.filterwarnings("ignore")
for n in ["mh54","mh32","mh30","rg15","rg14","hd45","hq1510","mh42","mh43","mh44","mh46","ag03","ag10","s8066","e220"]:
    a=asb.Airfoil(n)
    if a.coordinates is None: print(n,"fehlt");continue
    a=a.repanel(100); p=xf.polar(a.coordinates,900000,cls=(0,.4,.05),M=.25)
    k=a.get_aero_from_neuralfoil(alpha=p[:,0] if len(p) else 0,Re=9e5,mach=.25,model_size="xlarge")
    print(n,"t=%.4f c=%.4f"%(a.max_thickness(),a.max_camber()),[ (round(r[1],2),round(r[2]*1e4,1)) for r in p[::2]],np.round(np.atleast_1d(k["CD"])[::2]*1e4,1),"cm",p[0,4] if len(p) else None)
