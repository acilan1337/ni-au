#!/home/wd143750/projects/.venv/bin/python3
from ase.io import read
from ase import Atoms
import numpy as np
import matplotlib
from ase_analysis import extract_incar


#enter into subfolder, loop over subfolders
    atoms = read("OUTCAR", format='vasp-out')
    inputs = extract_incar()
    encut = inputs.get('ENCUT')



print(encut)
