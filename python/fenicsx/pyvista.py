import numpy
domain = mesh.create_unit_square(MPI.COMM_WORLD, 8, 8, mesh.CellType.quadrilateral)
readline.write_history_file('test.py')
exit()
from dolfin impodrt *
from dolfin import *
import readline
from __future__ import print_function
from fenics import *
quit()
from dolfin import *
quit()
from fenics import *
qui()
quit()
from pathlib import Path
from mpi4py import MPI
from petsc4py.PETSc import ScalarType
import numpy as np
import ufl
from dolfinx import fem, io, mesh, plot
from dolfinx.fem.petsc import LinearProblem
msh = mesh.create_rectangle(
	comm=MPI.COMM_WORLD,
	points=((0.0, 0.0), (2.0, 1.0)),
	n=(32, 16),
	cell_type=mesh.CellType.triangle,
)
V = fem.functionspace(msh, ("Lagrange", 1))
quit()
import readline
import sys
from pathlib import Path
from mpi4py import MPI
from mpi4py import MPI
quit()
import readline
import sys
print("명령행 인자:")
for arg in sys.argv:
	print(arg)
quit()
readline.get_history_length()
import readline
readline.get_history_length()
import sys
for arg in sys.argv:
	print(arg)
end
for arg in sys.argv:
	print(arg)
readline.get_history_length()
print("asdf")
readline.get_history_length()
history_truncate_file()
readline.write_history_file('test_readline')
readline.history_truncate_file()
readline.history_truncate_file('test_readline')
quit()
import pyvista as pv
quit()
import pyvista as pv
with h5py.File("poisson.h5","r") as f:
	print(list(f.keys()))
	points = f["points"][:]
quit()
import pyvista as pv
cy1 = pv.Cylinder()
arrow = pv.Arrow()
sphere = pv.Sphere()
plane = pv.Plane()
line = pv.Line()
box = pv.Box()
cone = pv.Cone()
poly = pv.Polygon()
disc = pv.Disc()
pl = pv.Plotter(shape=(3,3))
pl.add_mesh(cyl, color="tan", show_edges=True)
pl.add_mesh(cy1, color="tan", show_edges=True)
pl.show()
pl.add_mesh(arrow, color="tan", show_edges=True)
p1.subplot(0,1)
pl.subplot(0,1)
pl.show()
pl.subplot(0,1)
pl.add_mesh(arrow, color="tan", show_edges=True)
pl.subplot(0, 2)
pl.show()
quit()
pl.subplot(1, 0)
pl.add_mesh(plane, color="tan", show_edges=True)
sphere= pv.Sphere()
import pyvista as pv
sphere = pv.Sphere()
pl.add_mesh(sphere, color="blue", show_edges+True)
pl.add_mesh(sphere, color="tan", show_edges+True)
pv.Plotter(shape=(0,0)).add_mesh(sphere, color="tan", show_edges=True)
quit()
import pyvista as pv
sphere = pv.Sphere()
pl = pv.Plotter()
pl.add_mesh(sphere, color="tan", show_edges=True)
pl.show()
dataset = examples.download_saddle_surface()
mesh = examples.download_saddle_surface()
quit()
import pyvista as pv
from pyvista import examples
dataset = examples.download_saddle_surface()
dataset.plot()
import numpy as np
clear()
clean()
clear_console()
quit()
import numpy as np
import pyvist as pv
import pyvista as py
points = np.random.rand(100, 3)
mesh = pv.PolyData(points)
points = np.random.rand(100, 3)
import pyvista as pv
mesh = pv.PolyData(points)
mesh.plot(point_size=10, style='points', color='tan')
from pyvista import examples
mesh = examples.load_hexbeam()
cpos = [(1, 2, 3),
	    (1, 2, 3),
	    (1, 2, 3)]
pl = pv.Plotter()
pl.add_mesh(mesh, show_edges=True, color='white')
pl.add_points(mesh.points, color='red', point_size=20)
pl.camera_position = cpos
pl.show()
quit()
from pyvista import examples
mesh = examples.load_hexbeam()
cpos =	[(6.20, 3.00, 7.50),
		(0.16, 0.13, 2.65),
		(-0.28, 0.94, -0.21)]
pl = pv.Plotter()
import numpy as np
import pyvista as pv
pl = pv.Plotter()
pl.add_mesh(mesh, show_edges=True, color='white')
pl.add_points(mesh.points, color='red', point_size=20)
pl.camera_position = cpos
pl.show()
mesh = examples.load_hexbeam()
pl = pv.Plotter()
pl.add_mesh(mesh, show_edges=True, color='blue')
pl.add_points(mesh.points, color='green', point_size=20)
single_cell = mesh.extract_cells(mesh.n_cells-1)
pl.add_mesh(single_cell, color='pink', edge_color='blue', line_width=5, show_edges=True)
pl.camera_position=[(6.20, 3.00, 7.50),
			(0.16, 0.13, 2.65),
			(-0.28, 0.94, -0.21)]
pl.show()
mesh.point_data['point values
mesh.point_data['point values'] = mp.arange(mesh.n_points, dtype=float)
mesh.point_data['point values'] = np.arange(mesh.n_points, dtype=float)
mesh.plot(scalars='point values', cpos=cpos, show_edges=True)
mesh.cell_data['my cel values'] = np.arange(mesh.n_cells)
mesh.plot(scalars='m c valu', cpos=cpos, show_edges=True)
mesh.plot(scalars='my cell value', cpos=cpos, show_edges=True)
mesh.plot(scalars='my cell values', cpos=cpos, show_edges=True)
mesh.cell_data['cell values'] = np.arange(mesh.n_cells)
mesh.plot(scalars='cell values', cpos=cpos, show_edges=True)
quit()
import pyvista as pv
from pyvista import wxamples
from pyvista import examples
uni = examples.load_uniform()
pl = pv.Plotter(shape=(1,2), border=True)
pl.add_mesh(uni, scalars='Spatial Point Data', show_edges=True)
pl.subplot(0, 1)
pl.add_mesh(uni, scalars='Spatial Cell Data', show_edges=True)
pl.show()
cube = py.cube()
cube = pv.Cube()
cube.cell_data['scalars_Cube0'] = range(6)
other_cube = cube.copy()
other_cube.point_data['scalars_Cube0'] = range(8)
pl = pv.Plotter(shape=(1, 2), border_width=1)
pl.add_mesh(cube, cmap='coolwarm')
pl.subplot(0,1)
pl.add_mesh(other_cube, cmap='coolwarm')
pl.show()
cube = pv.Cube()
cube.cell_data['myscalars'] = range(6)
other_cube = cube.copy()
other_cube.point_data['myscalars'] = range(8)
pl = pv.Plotter(shape=(1, 2), border_width=1)
pl.add_mesh(cube, cmap='coolwarm')
pl.subplot(0,1)
pl.add_mesh(other_cube, cmap='coolwarm')
pl.show()
mesh = pv.Cube()
import pyvista as pv
from pyvista import examples
mesh = pv.Wavelet()
pl = pv.Plotter()
pl.add_mesh(mesh)
pl.show()
readline.write_history_file('pyvista.py')
import readline
readline.write_history_file('pyvista.py')
