#!/bin/sh
# Reproduce exact optima (C=2: N=2..6; C=3/2: N=4..10) then verify.
# N=6,C=2 takes ~6s; N=10,C=3/2 ~10s. N=7,C=2 is an upper bound only
# (branch and bound did not close in 280s) and is not rerun here.
set -e
cd "$(dirname "$0")"
nice -n 10 python3 solve27.py 2 3 4 5 6 4:3:2 5:3:2 6:3:2 7:3:2 8:3:2 9:3:2 10:3:2
nice -n 10 python3 verify27.py
