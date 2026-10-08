import json
import sys
from pathlib import Path

def extract_results(folder_path):
    folder = Path(folder_path).resolve()
    outcar_file = folder / "OUTCAR"

    if not outcar_file.exists():
        print(f"ERROR: {outcar_file} doesn't exist!")
        return


    encut = None
    natoms = None
    energy = None
    volume = None
    magmom = 0.0
    converged = False
    volume = None

    with open("OUTCAR", "r") as f:
        for line in f:
            if "ENCUT" in line and encut is None:
                encut = float(line.split()[-1])
            elif "NIONS" in line and natoms is None:
                natoms = int(line.split()[-1])
            elif "energy without entropy" in line:
                energy = float(line.split()[4])
            elif "number of electron" in line and "magnetization" in line:
                magmom = float(line.split()[-1])
            elif "aborting loop because EDIFF is reached" in line:
                converged = True
            elif "volume of cell" in line:
                volume = float(line.split()[-1])
            elif "length of vectors" in line:
                # go to next line
                # split the line
                # Cell Parameters (a, b, c, α, β, γ)
                next_line = next(f)
                a, b, c, alpha, beta, gama = next_line.split() #this is wrong alpha beta gamma are not angles these are reciprocal lattice vectors.
                a, b, c, alpha, beta, gama = float(a), float(b), float(c), float(alpha), float(beta), float(gama)
            elif "external pressure" in line:
                pressure = -float(line.split()[3])/10.0
            elif "E-Fermi" in line:
                line.split()[2]


    result_data = {
        "calc_id": folder.name,
        "energy": round(energy, 6),
        "natoms": natoms,
        "energy_per_atom": round(energy/natoms, 6),
        "volume": round(volume, 4),
        "magmom": round(magmom, 4),
        "encut": encut,
        "converged": converged,
        "cell_parameters": (a, b, c),
        "pressure": pressure
    }

    output_path = folder / f"{folder.name}.json"
    with open(output_path, "w") as f:
            json.dump(result_data, f, indent=4)


if __name__ == "__main__":
    folder_path = sys.argv[1] if len(sys.argv) > 1 else "."
    extract_results(folder_path)
