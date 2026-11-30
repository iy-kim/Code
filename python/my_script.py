import PySpice.Logging.Logging as Logging
logger = Logging.setup_logging()
from Pyspice.Doc.ExampleTools import find_libraries
from PySpice.Doc.ExampleTools import find_libraries
from PySpice.Probe.Plot import plot
from PySpice.Spice.Library import SpiceLibrary
from PySpice.Spice.Netlist import Circuit, SubCircuit, SubCircuitFactory
from PySpice.Unit import *
class Level2(SubCircuitFactory):
	__name__= 'level2'
	__nodes__= ('d4', 'g4', 'v4')
	def __init__(self):
		super().__init__()
		self.M(1, 'd4', 'g4', 'v4', 'v4', model='NMOS', w=1e-5, l=3.5e-7)
class Level1(SubCircuitFactory):
	__name__= 'level1'
	__nodes__= ('d3', 'g3', 'v3')
	def __init__(self):
		super().__init__()
		self.X('mos2', 'level2', 'd3', 'g3', 'v3')
		self.subcircuit(Level2())
circuit = Circuit('Tx output characteristics')
circuit.V('dd', 'd1', circuit.gnd, 2)
circuit.V('ss', 'vsss', circuit.gnd, 0)
circuit.V('sig', 'g1', 'vsss', 0)
circuit.X('mos1', 'level1', 'd1', 'g1', 'vsss')
if True:
	circuit.subcircuit(Level1())
else:
	subcircuit_level2 = SubCircuit('level2', 'd4', 'g4', 'v4')
	subcircuit_level2.M(1, 'd4', 'g4', 'v4', 'v4', model='NMOS', w=1e-5, l=3.5e-7)
	
	subcircuit_level1 = SubCircuit('level1', 'd3', 'g3', 'v3')
	subcircuit_level1.X('mos2', 'level2', 'd3', 'g3', 'v3')
	subcircuit_level1.subcircuit(subcircuit_level2)
quit()
import devsim
quit()
import dolfinx
print(
	f"DOLFINx version: {dolfinx.__version__} based on GIT commit: {dolfinx.git_commit_hash} of https://github.com/FEniCS/dolfinx/"
)
from dolfinx.fem import functionspace
from ufl import div, grad
import numpy as np
print(functionspace, div, grad, np)
quit()
import fenics
quit()
2+2
(50-5.0*6) / 4
8/ 5.0
17/3
17/3.0
17//3.0
17%3
5*3+2
5**2
2**7
width=20
height=5*9
width*height
n
3*3.75/1.5
7.0/2
import readline
2+2
50-5*6
(50-5.0*6)/4
8/5.0
the_world_is_flat=1
	if the_world_is_flat:
the_world_is_flat=1
if the_world_is_flat:
	print"be careful not to fall off!"
	print("be careful not to fall off!")
	print('be careful not to fall off!')
the_world_is_flat = True
if the_world_is_flat:
	print("Be carefl not to fall off!")
spam=1
text="# comment"
2+2
17/3
17//3
17%3
5*3+2
5**2
2**7
5^2
widht = 20
height = 5*9
width^height
width**height
8*2-3
tax = 12.5/10
price = 100.50
price*tax
price+_
_+1
round(_,2)
tail(_,2)
round(_,2)
proof(_,2)
ground(_,2)
below(_,2)
roof(_,2)
root(_,2)
squart(_,2)
round(_,2)
'doesn\*\*\''
'doesne#'
'doesne$'
'doesne%'
'doesne''
'doesne\''
'doesne\"'
'doesne;'
s='line1\nline2'
pirnt(s)
s
print(s)
s
print("""\
Usage: thingy [OPTIONS]
	-h 		Display this usage message
	-H hostname 	Hostname to connect to
""")
print("""\
Usage: thingy [OPTIONS]
	-H hostname 	Hostname to connect to
	-h 		Display this usage message
""")
3+5j
from fractions import Fraction
Fraction(16, -10)
fraction(-10,2)
Fraction(-10,2)
Fraction(123)
Fraction(123/2)
Fraction(123,2)
Fraction(123,3)
(-7)%4
Decimal(-7) % Decimal(4)
from decimal import Decimal
Decimal('-3.14').as_integer_ratio()
Decimal(-7) % Decimal(4)
compare(1,2)
Decimal.compare(1,2)
Decimal(1,2).compare()
decimal('12.0').compare_total(Decimal('12'))
Decimal('12.0').compare_total(Decimal('12'))
Decimal('11.0').compare_total(Decimal('12'))
Decimal('11').compare_total(Decimal('12'))
Decimal('13').compare_total(Decimal('12'))
Decimal('12').compare_total(Decimal('12'))
Decimal('12.0').compare_total(Decimal('12'))
Decimal('13.0').compare_total(Decimal('12'))
Decimal('11.').compare_total(Decimal('12'))
Decimal('12.').compare_total(Decimal('12'))
Decimal('12.0').compare_total(Decimal('12'))
Decimal('12.0').compare_total(Decimal('12.0'))
Decimal('12.0').compare_total(Decimal('12'))
Decimal('3+2j').confugate()
Decimal('3').confugate()
Decimal('3').conjugate()
Decimal('3+2j').conjugate()
Decimal('3+2').conjugate()
Decimal(3+2j).conjugate()
Decimal(3).conjugate()
Decimal('3').conjugate()
Decimal('3').copy_abs()
Decimal('3.123').copy_abs()
from complex
import complex
from complex import Complex
import complex
complex(1,2)
1+2j
_.confugate()
_.conjugate()
import fenics
readline.write_history_file('my_script.py')
