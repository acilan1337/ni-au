#!/home/wd143750/projects/.venv/bin/python3
import json
import matplotlib.pyplot as plt
from pathlib import Path

db_path = Path("~/projects/ni-au/data/database.json").expanduser()

with open(db_path, 'r') as f:
    data = json.load(f)

run_keys = ["LDAUU_0", "LDAUU_2", "LDAUU_6", "encut_410",
    "cohesive_base", "cohesive_ldau_0", "cohesive_ldau_2", "cohesive_ldau_6"]

for k in run_keys:
    energy_per_atom = data[k]['energy_per_atom']
    print(f"{k}: {energy_per_atom}")
