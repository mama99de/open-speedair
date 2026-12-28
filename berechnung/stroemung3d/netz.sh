#!/bin/bash
# bash netz.sh fall
export WM_PROJECT_DIR=/usr/share/openfoam FOAM_ETC=/usr/share/openfoam/etc OMPI_ALLOW_RUN_AS_ROOT=1 OMPI_ALLOW_RUN_AS_ROOT_CONFIRM=1
cd $1 && blockMesh >log.block 2>&1 && surfaceFeatureExtract >log.feat 2>&1 && decomposePar -force >log.dec 2>&1 && mpirun -np 2 snappyHexMesh -overwrite -parallel >log.snappy 2>&1 && mpirun -np 2 checkMesh -parallel >log.check 2>&1; tail -3 log.check; grep -E "^ +cells:|Max skew|Max aspect|non-ortho" log.check
