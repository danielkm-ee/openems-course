#!/usr/bin/env bash
# env.sh -- source this before working on the course
export PATH="$HOME/opt/openEMS/bin:$PATH"
source "$HOME/opt/openEMS/venv/bin/activate"
export OMP_NUM_THREADS=1   # keep NumPy from fighting openEMS for cores
