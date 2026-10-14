#!/home/wd143750/projects/.venv/bin/python3
import json
import matplotlib.pyplot as plt
from pathlib import Path

db_path = Path("~/projects/ni-au/data/database.json").expanduser()

with open(db_path, 'r') as f:
    data = json.load(f)

filtered = [
    item for item in data.values()
    if item.get("converged") is True and item.get("composition") ==
{"Ni": 32, "Au": 32}
]

tags = [item['calc_id'] for item in filtered]
energyperatom = [item['energy_per_atom'] for item in filtered]

min_energy = min(energyperatom)
delta_energies = [(e - min_energy) * 1000 for e in energyperatom]
magmoms = [item.get("magmom", 0.0) for item in filtered]

fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10, 8), sharex=True)

bars1 = ax1.bar(tags, delta_energies, color="steelblue",
edgecolor="black", alpha=0.85)

ax1.set_ylabel(rf"$\Delta E$ [meV/atom]" + "\n" + rf"($E_\mathrm{{ref}} = {min_energy:.4f}$ eV/at)", fontsize=11)
ax1.set_title(r"$\mathrm{Ni}_{32}\mathrm{Au}_{32}$ Benchmark Summary", fontsize=14)
ax1.grid(axis="y", linestyle="--", alpha=0.5)

if max(delta_energies) > 0:
    ax1.set_ylim(0, max(delta_energies) * 1.25)

for bar, e_real, d_e in zip(bars1, energyperatom, delta_energies):
    if abs(d_e) < 1e-5:
        label = f"Ref\n({e_real:.4f} eV)"
    else:
        label = f"+{d_e:.2f} meV\n({e_real:.4f} eV)"

    ax1.annotate(label,
                    xy=(bar.get_x() + bar.get_width() / 2, bar.get_height()),
                    xytext=(0, 4), textcoords="offset points",
                    ha="center", va="bottom", fontsize=8.5, fontweight="medium")

bars2 = ax2.bar(tags, magmoms, color="crimson", edgecolor="black", alpha=0.85)
ax2.set_ylabel(r"Total Magnetization [$\mu_B$]", fontsize=12)
ax2.set_xlabel("Calculation ID", fontsize=12)
ax2.grid(axis="y", linestyle="--", alpha=0.5)

if max(magmoms) > 0:
    ax2.set_ylim(0, max(magmoms) * 1.2)

for bar in bars2:
    h = bar.get_height()
    ax2.annotate(f"{h:.2f}",
                    xy=(bar.get_x() + bar.get_width() / 2, h),
                    xytext=(0, 3), textcoords="offset points",
                    ha="center", va="bottom", fontsize=9)

plt.xticks(rotation=30, ha="right")
plt.tight_layout()

output_fig = Path("ni32au32_benchmark.png")
plt.savefig(output_fig, dpi=300)
