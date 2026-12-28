import trimesh,glob,numpy as np
# Hilfsstege und Stege flach auf die groesste ebene Flaeche legen
for f in sorted(glob.glob("/home/claude/cad-a68b/stl_teile/*.stl")):
    t=trimesh.load(f)
    if f.split("/")[-1][:2] in("hv","hh","rs"):
        ar=t.area_faces; n=t.face_normals; best=max(range(len(n)),key=lambda i:ar[(n@n[i])>.99999].sum()); t.apply_transform(trimesh.geometry.align_vectors(n[best],[0,0,-1])); 
        a=t.vertices[:,:2]-t.vertices[:,:2].mean(0); u=np.linalg.svd(a,full_matrices=False)[2][0]; t.apply_transform(trimesh.transformations.rotation_matrix(-np.arctan2(u[1],u[0]),[0,0,1]))
    t.apply_translation(-t.bounds[0]); t.export(f)
    fl=t.area_faces[(t.face_normals[:,2]<-.999)&(t.triangles_center[:,2]<.05)].sum(); ov=t.area_faces[(t.face_normals[:,2]<-.75)&(t.triangles_center[:,2]>.3)].sum()
    print(f.split("/")[-1],t.extents.round(1),t.is_watertight,t.body_count,"Auflage %.0f mm2, Ueberhang %.0f mm2"%(fl,ov))
