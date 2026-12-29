#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
python3 exchange_naturality.py
python3 natural_processes.py
python3 matrix_sectors.py
python3 absolute_fibre.py

expect_rejection() {
    local tool=$1 mode=$2 expected=$3 result status
    if result=$(python3 "$tool" "--red-$mode"); then
        printf '%s\n' "Unexpected success for $mode" >&2
        exit 1
    else
        status=$?
    fi
    if [[ $status != 1 || ${result##*$'\n'} != "$expected FAIL:"* ]]; then
        printf '%s\n' "Unexpected failure for $mode" "$result" >&2
        exit 1
    fi
    printf '%s\n' "Rejected $tool --red-$mode at $expected"
}

expect_rejection exchange_naturality.py small G0
expect_rejection natural_processes.py creation G1
expect_rejection natural_processes.py transpose G3
expect_rejection matrix_sectors.py central G1
expect_rejection matrix_sectors.py row G2
expect_rejection absolute_fibre.py inverse G2
expect_rejection absolute_fibre.py trivial G3
expect_rejection absolute_fibre.py local G3
expect_rejection absolute_fibre.py setting G4
expect_rejection absolute_fibre.py positive G7
