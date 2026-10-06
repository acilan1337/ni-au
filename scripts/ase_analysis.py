#!/home/wd143750/projects/.venv/bin/python3

from ase.io import read
from ase import Atoms
import numpy as np


# Read the last step of your OUTCAR
# index = -1.
# for initial step index = 1
atoms = read('OUTCAR', format='vasp-out')

# Extract key properties
print("Energy (eV):", atoms.get_potential_energy())

print("Total Magnetization (mu_B):", atoms.get_magnetic_moment())

print("Cell parameters [a, b, c, alpha, beta, gamma]:",
  atoms.cell.cellpar())

print("Volume (A^3):", atoms.get_volume())

# Forces on all atoms (Nx3 array in eV/Å)
forces = atoms.get_forces()

# Maximum force on any single atom
fmax = np.max(np.linalg.norm(forces, axis=1))
print(f"Max residual force: {fmax:.4f} eV/Å")

# Stress tensor in Voigt notation: [xx, yy, zz, yz, xz, xy]
# ASE outputs stress in eV/Å^3 (1 eV/Å^3 = 160.21766 GPa)
stress = atoms.get_stress()
stress_gpa = stress * 160.21766
s_xx, s_yy, s_zz, s_yz, s_xz, s_xy = stress_gpa

print(f" Normal Stresses : xx = {s_xx:+8.3f} | yy = {s_yy:+8.3f} | zz = {s_zz:+8.3f}")
print(f" Shear Stresses  : yz = {s_yz:+8.3f} | xz = {s_xz:+8.3f} | xy = {s_xy:+8.3f}")

# Hydrostatic Pressure in GPa (negative trace / 3)
pressure_gpa = -np.mean(stress[:3]) * 160.21766
print(f"Internal Pressure: {pressure_gpa:.2f} GPa")

calc = atoms.calc

# Fermi energy in eV
e_fermi = calc.get_fermi_level()
print(f"Fermi Energy (E_F): {e_fermi:.4f} eV")

# Read all steps as a list of Atoms objects
# trajectory = read('OUTCAR', index=':')
# print(f"Total ionic steps completed: {len(trajectory)}")
# Extract how energy evolved step-by-step
# energies = [step.get_potential_energy() for step in trajectory]
# Extract volume evolution
# volumes = [step.get_volume() for step in trajectory]
