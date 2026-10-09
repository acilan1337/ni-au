#!/bin/bash
#SBATCH --job-name=sqs_gen
#SBATCH --time=0:20:00
#SBATCH --output=sqs_job_%j.out
#SBATCH --account=p0026598
#SBATCH --mail-type=BEGIN,END,FAIL
#SBATCH --mail-user=elit.acilan@rwth-aachen.de
#SBATCH --partition=c25ms
module load Python/3.12.3
source ~/projects/.venv/bin/activate

# sqsgen run -i *.json for singular

for f in *.json; do
    base=$(basename "$f" .json)
    sqsgen run -i "$f"
    sqsgen output -o "${base}.mpack" structure -f poscar
    mkdir -p "$base"
    mv sqs-0-0.poscar "${base}/POSCAR"
    mv "$f" "${base}/"
    mv "${base}.mpack" "${base}/"
    echo "Generated POSCAR for $base"
done
