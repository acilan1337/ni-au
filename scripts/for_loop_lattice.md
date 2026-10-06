for a in 3.44 3.46 3.48 3.50 3.52 3.54 3.56 3.58 3.60
do
cat>POSCAR<<EOF
fcc:
${a}
0.5 0.5 0.0
0.0 0.5 0.5
0.5 0.0 0.5
Ni
64
Direct
...
EOF
done




AND THEN
mpirun -np 2 vasp_std
en = $(awk 'F = {print $0}' OSZICAR)
echo $a $en >> loop_lattice.dat
