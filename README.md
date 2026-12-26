# Erdős problem #27 — exact ε_min(N,C) for small N (finite partial result)

## Problem
An ε-almost covering system is a set of distinct moduli with one residue
class chosen for each, covering all but density ε of the integers. Erdős
asked whether some constant C>1 works for every ε,N with all moduli in
[N,CN]. **This is already settled in the literature (answer: no)** —
disproved by Filaseta–Ford–Konyagin–Pomerance–Yu (2007); see also
Balister–Bollobás–Morris–Sahasrabudhe–Tiba (2022). Nothing here is a
complete solution and no prize is claimed.

## Finite claim
Define ε_min(N,C) = minimum uncovered density using distinct moduli in
[N,CN] (using every modulus in the interval is w.l.o.g.). Exact values,
computed by exhaustive branch and bound over one period:

C=2:  N=2: 2/12 = 1/6 ≈ 0.166667
      N=3: 16/60 = 4/15 ≈ 0.266667
      N=4: 264/840 = 11/35 ≈ 0.314286
      N=5: 912/2520 = 38/105 ≈ 0.361905
      N=6: 9960/27720 = 83/231 ≈ 0.359307
      N=7: ≤ 141600/360360 = 1180/3003 ≈ 0.392940  (UPPER BOUND only;
           branch and bound did not close in 280 s; witness in results)
C=3/2: N=4: 28/60 = 7/15 ≈ 0.466667
       N=5: 120/210 = 4/7 ≈ 0.571429
       N=6: 264/504 = 11/21 ≈ 0.523810
       N=7: 1488/2520 = 62/105 ≈ 0.590476
       N=8: 2180/3960 = 109/198 ≈ 0.550505
       N=9: 15480/25740 = 86/143 ≈ 0.601399
       N=10: 35040/60060 = 584/1001 ≈ 0.583417

For comparison the averaging bound gives ε_min(N,C) ≤ Π_{N≤m≤CN}(1−1/m),
which for C=2 telescopes to (N−1)/(2N) (e.g. 5/12 ≈ 0.4167 at N=6, vs the
exact 0.3593). Witness residue choices are in results27.txt / verify27.py.

## Prior work and novelty caveat (checked 2026-12-26)
The problem itself is solved (above); this package is only a finite exact
table. Searches on 2026-12-26 located: no erdosproblemaday submission for
#27; no Zenodo/DataCite December-2026 claim; OEIS description search found
A160560 ("almost covering numbers", a different definition; page and Links
checked, no interval-moduli table located). These are dated searches, not
proof of priority: small-N values of this kind may exist in the literature
or be folklore. No absolute novelty is claimed.

## Verification
- solve27.py: branch and bound (bitmask period, translation symmetry,
  valid covering lower bound, memoisation); exactness rests on exhaustive
  search with only valid pruning.
- verify27.py (independent): brute force over ALL residue tuples for
  C=2,N=2,3,4 and C=3/2,N=4,5,6,7 agrees; direct period recount of every
  witness incl. the N=7 upper bound; negative controls (tampered witness
  recounts to 288≠264; tampered optimum 263 rejected by brute force).
- Clean-copy run of ./run.sh: PASS (results27.txt).

## Files
solve27.py, verify27.py, run.sh, results27.txt, SUBMISSION.md, SHA256SUMS.
