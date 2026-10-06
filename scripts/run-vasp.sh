#!/usr/bin/zsh

### Job name
#SBATCH --job-name=Ni_encut_test
#SBATCH --output=vasp_job_%j.out
#SBATCH --account=p0026598
#SBATCH --mail-type=BEGIN,END,FAIL
#SBATCH --mail-user=elit.acilan@rwth-aachen.de

### walltime is given in D-HH:MM:SS
#SBATCH --time=0-2:00:00

###  "nodes * ntasks-per-node" processes, number of mpi tasks.
# c25ms = 192 core, 1940 MiB
# c25ml = 192 core, 3960 MiB
# c23ms = 96 core, 2540 MiB
# c23mm = 96 core, 5210 MiB


#SBATCH --partition=c25ms
#SBATCH --nodes=1
#SBATCH --ntasks-per-node=96
### SBATCH --exclusive

### load the VASP module 6.4.3 is the default
module load VASP/6.4.3

### start the VASP MPI binary
$MPIEXEC vasp_std
