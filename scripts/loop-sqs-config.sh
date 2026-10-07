#!/bin/bash
TOTAL=64

for n_au in 4 8 16 24 32 48 56 60; do
    n_ni=$((TOTAL - n_au))
    filename="sqs_Ni${n_ni}_Au${n_au}.json"

    cat << EOF > "$filename"
{
    "structure": {
        "lattice": [
            [0.0, 1.76, 1.76],
            [1.76, 0.0, 1.76],
            [1.76, 1.76, 0.0]
        ],
        "coords": [
            [0.0, 0.0, 0.0]
        ],
        "species": ["Ni"],
        "supercell": [4, 4, 4]
    },
    "iterations": 1e6,
    "shell_weights": {
        "1": 1.0,
        "2": 0.5,
        "3": 0.25
    },
    "composition": {
        "Ni": $n_ni,
        "Au": $n_au
    },
    "max_results_per_objective": 10
}
EOF

    echo "created: $filename"
done
