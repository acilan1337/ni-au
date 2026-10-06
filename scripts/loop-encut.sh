#!/bin/bash
for encut in 320 350 380 410 440; do

    folder_name="encut_${encut}"
    mkdir $folder_name
    cp base/{KPOINTS,POSCAR,POTCAR} "$folder_name"


    grep -v "ENCUT" "base/INCAR" > "$folder_name/INCAR"

    echo "ENCUT = $encut" >> "$folder_name/INCAR"

    cd "$folder_name"
    sbatch ~/projects/scripts/run-vasp.sh
    cd ..
done
