#!/home/wd143750/projects/.venv/bin/python3
import json
import matplotlib.pyplot as plt

with open('data/database.json', 'r') as f:
    data = json.load(f)

encuts = [item['encut'] for item in data.values()]
energies = [item['energy'] for item in data.values()]

plt.scatter(encuts, energies)
plt.xlabel('ENCUT')
plt.ylabel('Energy')

plt.savefig('encut-tests.png')
