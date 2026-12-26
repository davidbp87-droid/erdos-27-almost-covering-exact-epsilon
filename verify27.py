"""Independent verification for Erdos #27 package.
1) Brute force over ALL residue tuples (no symmetry, no pruning) for
   C=2,N=2,3,4 and C=3/2,N=4,5,6,7: must match claimed optima.
2) Direct period recount of every claimed witness (incl. N=7 upper bound).
3) Negative controls: tampered optimum and tampered witness must fail.
"""
import itertools, math, sys
CLAIMS = {  # (N,Cnum,Cden): (uncovered, L, witness, optimal?)
 (2,2,1):(2,12,{2:0,3:0,4:3},True),
 (3,2,1):(16,60,{3:0,4:1,5:3,6:2},True),
 (4,2,1):(264,840,{4:0,5:0,6:5,7:0,8:2},True),
 (5,2,1):(912,2520,{5:0,6:3,7:5,8:4,9:7,10:2},True),
 (6,2,1):(9960,27720,{6:2,7:3,8:7,9:4,10:1,11:7,12:0},True),
 (7,2,1):(141600,360360,{7:2,8:3,9:1,10:0,11:9,12:5,13:4,14:0},False),
 (4,3,2):(28,60,{4:0,5:0,6:5},True),
 (5,3,2):(120,210,{5:1,6:3,7:5},True),
 (6,3,2):(264,504,{6:1,7:5,8:6,9:8},True),
 (7,3,2):(1488,2520,{7:2,8:2,9:1,10:3},True),
 (8,3,2):(2180,3960,{8:0,9:3,10:9,11:9,12:10},True),
 (9,3,2):(15480,25740,{9:0,10:4,11:3,12:5,13:9},True),
 (10,3,2):(35040,60060,{10:5,11:6,12:8,13:2,14:0,15:4},True),
}
def mods_L(N,cn,cd):
    mods=list(range(N,(cn*N)//cd+1)); L=1
    for m in mods: L=L*m//math.gcd(L,m)
    return mods,L
def recount(N,cn,cd,wit):
    mods,L=mods_L(N,cn,cd)
    assert sorted(wit)==mods, "witness moduli mismatch"
    return sum(1 for t in range(L) if all(t%m!=wit[m] for m in mods)), L
def brute(N,cn,cd):
    mods,L=mods_L(N,cn,cd); best=L+1
    for tup in itertools.product(*[range(m) for m in mods]):
        c=sum(1 for t in range(L) if all(t%m!=tup[i] for i,m in enumerate(mods)))
        if c<best: best=c
    return best
def main():
    ok=True
    for (N,cn,cd),(unc,L,wit,opt) in sorted(CLAIMS.items()):
        c,L2=recount(N,cn,cd,wit)
        good=(c==unc and L2==L); ok&=good
        print(f"recount N={N} C={cn}/{cd}: {c}/{L2} claimed {unc}/{L} "
              f"{'OPTIMAL' if opt else 'upper bound'} {'OK' if good else 'FAIL'}")
    for key in [(2,2,1),(3,2,1),(4,2,1),(4,3,2),(5,3,2),(6,3,2),(7,3,2)]:
        b=brute(*key); good=(b==CLAIMS[key][0]); ok&=good
        print(f"brute   N={key[0]} C={key[1]}/{key[2]}: min={b} claimed={CLAIMS[key][0]} {'OK' if good else 'FAIL'}")
    # negative controls
    c,_=recount(4,2,1,{4:0,5:0,6:5,7:0,8:3})
    print(f"negative control tampered witness recount={c} (must != 264): {'OK' if c!=264 else 'FAIL'}"); ok&=(c!=264)
    print(f"negative control tampered optimum 263 vs brute {brute(4,2,1)}: must differ")
    ok&=(brute(4,2,1)!=263)
    print("PASS" if ok else "FAIL"); sys.exit(0 if ok else 1)
if __name__=='__main__': main()
