"""Erdos #27 finite partial: exact epsilon_min(N,C) for small N.

epsilon_min(N,C) = minimum, over choices of one residue class modulo m for
each distinct modulus m in [N, C*N] (using every modulus is w.l.o.g.: adding
a congruence cannot increase the uncovered set), of the density of integers
covered by none of the chosen classes.  Density is computed exactly over
one period L = lcm of the moduli.

Method: branch and bound over moduli (descending), uncovered set as a
Python big-int bitmask over the period; translation symmetry fixes the
first assigned residue to 0; lower bound = current uncovered minus, for
each remaining modulus, the largest number of currently uncovered points
any single one of its classes can cover; memoisation on (depth, mask).
Incumbent from deterministic seeded local search.  Exactness rests on this
search exhausting/pruning only by the valid lower bound (see verify27.py
for independent brute-force agreement at small N and witness recounts).
"""
import math, sys, time, random
sys.setrecursionlimit(10000)

def solve(N, Cnum=2, Cden=1, timelimit=600):
    hi = (Cnum * N) // Cden
    mods = list(range(N, hi + 1))
    L = 1
    for m in mods: L = L * m // math.gcd(L, m)
    full = (1 << L) - 1
    masks = {m: [0] * m for m in mods}
    for t in range(L):
        bit = 1 << t
        for m in mods: masks[m][t % m] |= bit
    rng = random.Random(12345 + N)
    def uncovered_count(a):
        u = full
        for m in mods: u &= ~masks[m][a[m]]
        return u.bit_count()
    best = None; besta = None
    for _ in range(30):
        a = {m: rng.randrange(m) for m in mods}
        improved = True
        while improved:
            improved = False
            for m in mods:
                cur = a[m]; bestr = cur; bestc = uncovered_count(a)
                for r in range(m):
                    if r == cur: continue
                    a[m] = r; c = uncovered_count(a)
                    if c < bestc: bestc = c; bestr = r
                a[m] = bestr
                if bestr != cur: improved = True
        c = uncovered_count(a)
        if best is None or c < best: best = c; besta = dict(a)
    print(f"N={N} C={Cnum}/{Cden} mods={mods} L={L} incumbent={best} {besta}", flush=True)
    order = sorted(mods, reverse=True)
    nodes = 0; t0 = time.time(); seen = set(); assign = {}
    def dfs(i, u, uc):
        nonlocal best, besta, nodes
        nodes += 1
        if nodes % 200000 == 0 and time.time() - t0 > timelimit:
            raise TimeoutError
        if i == len(order):
            if uc < best: best = uc; besta = dict(assign)
            return
        s = 0
        for m in order[i:]:
            s += max((u & masks[m][r]).bit_count() for r in range(m))
        if uc - s >= best: return
        key = (i, u)
        if key in seen: return
        seen.add(key)
        m = order[i]
        cand = []
        for r in (range(m) if i > 0 else [0]):
            nu = u & ~masks[m][r]
            cand.append((nu.bit_count(), r, nu))
        cand.sort(key=lambda z: z[0])
        for nuc, r, nu in cand:
            assign[m] = r; dfs(i + 1, nu, nuc); del assign[m]
    try:
        dfs(0, full, L)
        print(f"OPTIMAL N={N} C={Cnum}/{Cden} uncovered={best}/{L} "
              f"density={best/L:.12f} witness={besta} nodes={nodes} "
              f"time={time.time()-t0:.1f}", flush=True)
    except TimeoutError:
        print(f"TIMEOUT N={N} C={Cnum}/{Cden} incumbent={best}/{L} "
              f"witness={besta} nodes={nodes}", flush=True)

if __name__ == '__main__':
    for spec in sys.argv[1:]:
        p = spec.split(':')
        if len(p) > 1: solve(int(p[0]), int(p[1]), int(p[2]))
        else: solve(int(p[0]))
