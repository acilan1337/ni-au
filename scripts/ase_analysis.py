#!/home/wd143750/projects/.venv/bin/python3
from ase.io import read
from ase import Atoms
import numpy as np


def readoutcar():

    atoms = read('OUTCAR', format='vasp-out')
    traj = read('OUTCAR', index=':', format='vasp-out')
    return atoms,traj

def extract_incar():
    params = {}
    with open('INCAR', 'r') as f:
        for line in f:
            if 'ENCUT' in line and '=' in line:
                params['ENCUT'] = float(line.split('=')[1].split()[0])
            if 'ISMEAR' in line and '=' in line:
                params['ISMEAR'] = int(line.split('=')[1].split()[0])
            if 'SIGMA' in line and '=' in line:
                params['SIGMA'] = float(line.split('=')[1].split()[0])
    return params

def extractdata(inputs, atoms, traj):

    return energy, tot_mag, avg_mags, cell_param, cell_volume, max_force, stress_tensor

def printresults(atoms, traj, inputs):

    print(f"ENCUT  : {inputs.get('ENCUT')} eV")
    print(f"ISMEAR : {inputs.get('ISMEAR')}")
    print(f"SIGMA  : {inputs.get('SIGMA')}")
    print(f"PREC   : {inputs.get('PREC')}")

    print(f"Ionic Steps Taken: {len(traj)}")
    print(f"Max residual force: {np.max(np.linalg.norm(atoms.get_forces(), axis=1)):.4f} eV/Å")

    print(f"Energy : {atoms.get_potential_energy():.6f} eV")
    print("Volume (A^3):", atoms.get_volume())
    a, b, c, alpha, beta, gamma = atoms.cell.cellpar()
    print(f"Cell: a={a:.3f} Å, b={b:.3f} Å, c={c:.3f} Å | α={alpha:.1f}°, β={beta:.1f}°, γ={gamma:.1f}°")
    print(f"Internal Pressure: {-np.mean(atoms.get_stress()[:3]) * 160.21766:.2f} GPa")

    print("Total Magnetization (mu_B):", atoms.get_magnetic_moment())

    symbols = np.array(atoms.get_chemical_symbols())

    if "Ni" in symbols:
        ni_mag = atoms.get_magnetic_moments()[symbols == 'Ni'].mean()
        print(f"Avg Ni Moment: {ni_mag:.3f} μ_B/atom")
    if "Au" in symbols:
        au_mag = atoms.get_magnetic_moments()[symbols == 'Au'].mean()
        print(f"Avg Au Moment: {au_mag:.3f} μ_B/atom")

    all_distances = atoms.get_all_distances(mic=True)
    non_zero_dists = all_distances[all_distances > 0.5]
    print(f"Min Bond Distance (1NN): {non_zero_dists.min():.3f} Å")
    print(f"Avg 1NN Bond Distance  : {non_zero_dists[non_zero_dists < 2.8].mean():.3f} Å")

    print(f"Fermi Energy (E_F): {atoms.calc.get_fermi_level():.4f} eV")

if __name__ == "__main__":
    atoms, traj = readoutcar()
    inputs = extract_incar()
    # energy, tot_mag, avg_mags, cell_param, cell_volume, max_force, stress_tensor = extractdata(inputs, atoms, traj)
    printresults(atoms, traj, inputs)
