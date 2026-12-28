"""Netzfall schreiben: python3 netz.py fall geometrie flaeche kante lagen"""
import sys,os,shutil
fall,geo,LF,LK,NL=sys.argv[1],sys.argv[2],*map(int,sys.argv[3:6]); LR=LF
for d in ("0.orig","constant/triSurface","system"): os.makedirs(f"{fall}/{d}",exist_ok=True)
shutil.copy(f"{geo}/flieger.stl",f"{fall}/constant/triSurface/flieger.stl")
H=lambda c,o:"FoamFile{version 2.0;format ascii;class %s;object %s;}\n"%(c,o)
import re
def w(p,o,s,c="dictionary"): open(f"{fall}/{p}/{o}","w").write(H(c,o)+re.sub(r'(?<=[\w)}])(?=[({])',' ',s))
B=.512
w("system","blockMeshDict","""convertToMeters 1;
vertices((0 -5.12 -5.12)(5.12 -5.12 -5.12)(5.12 9.216 -5.12)(0 9.216 -5.12)(0 -5.12 5.12)(5.12 -5.12 5.12)(5.12 9.216 5.12)(0 9.216 5.12));
blocks(hex(0 1 2 3 4 5 6 7)(%d %d %d)simpleGrading(1 1 1));edges();
boundary(sym{type symmetryPlane;faces((0 4 7 3));} fern{type patch;faces((0 1 5 4)(1 2 6 5)(2 3 7 6)(0 3 2 1)(4 5 6 7));});mergePatchPairs();"""%tuple(round(v*float(sys.argv[6])) for v in(10,28,20)))
R={"wing":(LF,LF),"wing_le":(LK,LK),"wing_te":(LK,LK),"tail":(LF,LF),"tail_le":(LK,LK),"tail_te":(LK,LK),"hull":(LR,LR+1),"motor":(LR,LR+1)}
regs="".join("%s{name %s;}"%(k,k) for k in R)
w("system","surfaceFeatureExtractDict",'flieger.stl{extractionMethod extractFromSurface;extractFromSurfaceCoeffs{includedAngle 140;}subsetFeatures{nonManifoldEdges no;openEdges no;}writeObj no;}')
w("system","snappyHexMeshDict",f"""castellatedMesh true;snap true;addLayers true;
geometry{{flieger.stl{{type triSurfaceMesh;name flieger;regions{{{regs}}}}}
 nah{{type searchableBox;min(-1 -0.35 -0.10);max(0.86 0.30 0.16);}} rumpf{{type searchableBox;min(-1 -0.32 -0.07);max(0.06 0.75 0.06);}} heck{{type searchableBox;min(-1 0.52 -0.02);max(0.16 0.85 0.17);}} fluegel{{type searchableBox;min(-1 -0.07 0.00);max(0.815 0.14 0.07);}} weit{{type searchableBox;min(-1 -0.8 -0.5);max(1.2 2.0 0.6);}}}}
castellatedMeshControls{{maxLocalCells 4000000;maxGlobalCells 9000000;minRefinementCells 5;maxLoadUnbalance 0.1;nCellsBetweenLevels 3;
 features({{file "flieger.eMesh";level {LF};}});
 refinementSurfaces{{flieger{{level({LF} {LF});regions{{{''.join('%s{level(%d %d);}'%(k,*v) for k,v in R.items())}}}}}}}
 resolveFeatureAngle 25;
 refinementRegions{{weit{{mode inside;levels((1E15 3));}}nah{{mode inside;levels((1E15 {LF-3}));}}fluegel{{mode inside;levels((1E15 {LF-2}));}}rumpf{{mode inside;levels((1E15 {LF-3}));}}heck{{mode inside;levels((1E15 {LF-2}));}}}}
 locationInMesh(2.013 1.017 2.011);allowFreeStandingZoneFaces false;}}
snapControls{{nSmoothPatch 3;tolerance 2.0;nSolveIter 60;nRelaxIter 5;nFeatureSnapIter 12;implicitFeatureSnap false;explicitFeatureSnap true;multiRegionFeatureSnap false;}}
addLayersControls{{relativeSizes true;layers{{"wing.*|tail.*|hull|motor"{{nSurfaceLayers {NL};}}}}
 expansionRatio 1.25;finalLayerThickness 0.45;minThickness 0.03;nGrow 0;featureAngle 160;slipFeatureAngle 30;nRelaxIter 5;nSmoothSurfaceNormals 1;nSmoothNormals 3;nSmoothThickness 10;maxFaceThicknessRatio 0.6;maxThicknessToMedialRatio 0.35;minMedianAxisAngle 90;nBufferCellsNoExtrude 0;nLayerIter 50;nRelaxedIter 20;}}
meshQualityControls{{maxNonOrtho 65;maxBoundarySkewness 6;maxInternalSkewness 3;maxConcave 80;minVol 1e-16;minTetQuality -1e30;minArea -1;minTwist 0.02;minDeterminant 0.001;minFaceWeight 0.05;minVolRatio 0.01;minTriangleTwist -1;nSmoothScale 4;errorReduction 0.75;relaxed{{maxNonOrtho 75;}}}}
writeFlags();mergeTolerance 1e-7;""")
w("system","decomposeParDict","numberOfSubdomains 2;method hierarchical;hierarchicalCoeffs{n(2 1 1);delta 0.001;order xyz;}" if 1 else "")
w("system","controlDict","application simpleFoam;startFrom latestTime;startTime 0;stopAt endTime;endTime 10;deltaT 1;writeControl timeStep;writeInterval 1000;purgeWrite 1;writeFormat binary;writePrecision 8;timeFormat general;runTimeModifiable true;")
w("system","fvSchemes","ddtSchemes{default steadyState;}gradSchemes{default cellLimited Gauss linear 1;}divSchemes{default none;}laplacianSchemes{default Gauss linear limited 0.5;}interpolationSchemes{default linear;}snGradSchemes{default limited 0.5;}wallDist{method meshWave;}")
w("system","fvSolution","solvers{}")
