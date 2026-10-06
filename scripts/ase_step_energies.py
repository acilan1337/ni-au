#!/home/wd143750/projects/.venv/bin/python3
import sys
import os
import numpy as np
from ase.io import read

filename = sys.argv[1] if len(sys.argv) > 1 else 'OUTCAR'

if not os.path.exists(filename):
    print(f"Error: {filename} does not exist in current directory.")
    sys.exit(1)

# 1. Safely read trajectory
try:
    trajectory = read(filename, index=':', format='vasp-out')
except Exception as e:
    print(f"Warning: Could not parse full trajectory ({e}). Trying to read last available step...")
    try:
        trajectory = [read(filename, index=-1, format='vasp-out')]
    except Exception:
        print("Error: OUTCAR appears to be empty or corrupted before any step completed.")
        sys.exit(1)

if not trajectory:
    print("No steps found in OUTCAR.")
    sys.exit(0)

num_atoms = len(trajectory[0])

# 2. Extract valid energies safely (ignoring steps killed mid-write)
valid_steps = []
energies = []

for idx, step in enumerate(trajectory):
    try:
        E = step.get_potential_energy()
        energies.append(E)
        valid_steps.append(idx)
    except Exception:
        # Step was interrupted mid-calculation
        break

total_valid = len(energies)

if total_valid == 0:
    print("Calculation was interrupted before the first ionic step finished.")
    sys.exit(0)

energies = np.array(energies)

# 3. Handle single-step / static calculations
if total_valid == 1:
    print(f"Only 1 completed step found (Static SCF or initial step).")
    print(f"Total Energy: {energies[0]:.6f} eV ({energies[0]/num_atoms:.6f} eV/atom)")
    sys.exit(0)

# 4. Handle multi-step relaxations
delta_E = np.diff(energies)

print("=" * 65)
print(f" Completed Ionic Steps: {total_valid} | Atoms: {num_atoms}")
print("-" * 65)
print(f"{'Step':<6} {'Total Energy (eV)':<20} {'ΔE (eV)':<15} {'ΔE/atom (meV)':<15}")
print("-" * 65)

# Initial step
print(f"{0:<6} {energies[0]:<20.6f} {'---':<15} {'---':<15}")

# Steps 1 to N
for i in range(len(delta_E)):
    dE = delta_E[i]
    dE_per_atom_mev = (dE / num_atoms) * 1000.0
    print(f"{i+1:<6} {energies[i+1]:<20.6f} {dE:<+15.6f} {dE_per_atom_mev:<+15.3f}")

print("=" * 65)
