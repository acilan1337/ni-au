#!/home/wd143750/projects/.venv/bin/python3
import json
import matplotlib.pyplot as plt
from pathlib import Path

db_path = Path("~/projects/ni-au/data/database.json").expanduser()

with open(db_path, 'r') as f:
    data = json.load(f)

run_keys = ["LDAUU_0", "LDAUU_2", "LDAUU_6", "encut_380"]

# Sözlükten güvenli veri çekimi (data[k])
tags = [data[k].get('calc_id', k) for k in run_keys]
energy_per_atom = [data[k]['energy_per_atom'] for k in run_keys]
pressures = [data[k].get('pressure', 0.0) for k in run_keys]
magmom = [data[k].get('magmom', 0.0) for k in run_keys]

fig, (ax1, ax2, ax3) = plt.subplots(3, 1, figsize=(8, 10), sharex=True)

# 1. Panel: Bağıl Enerji
ax1.bar(tags, energy_per_atom, color="steelblue", edgecolor="black",
alpha=0.85)
ax1.set_ylabel(r"$energy_per_atom$ [meV/atom]")
ax1.grid(axis="y", linestyle="--", alpha=0.5)

# 2. Panel: Basınç (kB)
ax2.bar(tags, pressures, color="seagreen", edgecolor="black", alpha=0.85)
ax2.set_ylabel("Pressure [kB]")
ax2.grid(axis="y", linestyle="--", alpha=0.5)

# 3. Panel: Manyetik Moment (mu_B)
ax3.bar(tags, magmom, color="crimson", edgecolor="black", alpha=0.85)
ax3.set_ylabel(r"Magmom [$\mu_B$]")
ax3.set_xlabel("Calculation ID")
ax3.grid(axis="y", linestyle="--", alpha=0.5)

plt.xticks(rotation=30, ha="right")
plt.tight_layout()

output_fig = Path("ni_dftu_comparison.png")
plt.savefig(output_fig, dpi=300)
print(f"Grafik kaydedildi: {output_fig}")
