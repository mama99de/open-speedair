import vtk,numpy as np,sys
from vtk.util.numpy_support import vtk_to_numpy as v2n
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt, matplotlib.tri as T
def load(f):
    r=vtk.vtkXMLUnstructuredGridReader(); r.SetFileName(f); r.Update(); t=vtk.vtkDataSetTriangleFilter(); t.SetInputConnection(r.GetOutputPort()); t.Update(); u=t.GetOutput()
    P=v2n(u.GetPoints().GetData()); c=v2n(u.GetCells().GetConnectivityArray()).reshape(-1,3); pd=u.GetPointData()
    return P,c,{pd.GetArrayName(i):v2n(pd.GetArray(i)) for i in range(pd.GetNumberOfArrays())}
