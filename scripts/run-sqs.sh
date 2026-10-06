#!/bin/bash
#SBATCH --job-name=sqs_gen
#SBATCH --time=00:30:00
#SBATCH --output=sqs_job_%j.out
#SBATCH --account=p0026598
#SBATCH --mail-type=BEGIN,END,FAIL
#SBATCH --mail-user=elit.acilan@rwth-aachen.de


module load Python/3.12.3
source ~/projects/.venv/bin/activate

sqsgen run -i *.json
