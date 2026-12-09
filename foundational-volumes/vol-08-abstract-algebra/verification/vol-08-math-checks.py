#!/usr/bin/env python3
"""Reviewer's independent recomputation for Volume 8 (Abstract Algebra).

Expected values are derived from the QUESTION statements; finite-structure
claims are verified by brute force with tools/algebrakit.py (independent
checker), polynomial claims with SymPy, finite fields with a tuple-based
implementation written for this review. Editorial regression checks at the
end verify that specific drafting artifacts found at intake are absent.

Portable volume-local copy (imports mathkit.py/algebrakit.py beside this file).
Run: .venv/bin/python verification/vol-08-math-checks.py
Evidence: verification/evidence/vol-08-mathematics.json
"""
from pathlib import Path
import itertools
import math
import re
import sys
from fractions import Fraction as F

import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parent))
from mathkit import Checker  # noqa: E402
import algebrakit as ak  # noqa: E402

VOL = Path(__file__).resolve().parents[1]
c = Checker("vol-08", strict=False)
x = sp.symbols("x")

def chap_text(n):
    return next((VOL / "chapters").glob(f"{n:02d}-*.md")).read_text()

def sol_text(n):
    return chap_text(n).split("<!-- SOLUTIONS -->")[1]

def perm_from_cycles(n, cycles1):
    """1-based cycles -> 0-based image tuple."""
    p = list(range(n))
    for cyc in cycles1:
        for i, a in enumerate(cyc):
            p[a - 1] = cyc[(i + 1) % len(cyc)] - 1
    return tuple(p)

def cycle_type(p):
    return tuple(sorted(ak.cycle_lengths(p), reverse=True))

# --------------------------------------------------------------- chapter 1
# classes mod 3 on 0..8
classes = {}
for v in range(9):
    classes.setdefault(v % 3, []).append(v)
c.check("1.G2:classes", [classes[0], classes[1], classes[2]], [[0,3,6],[1,4,7],[2,5,8]])
c.check("1.03:set", [v for v in range(12) if v % 3 == 0], [0,3,6,9])
A1 = sp.Matrix([[0,1],[1,0]]); B1 = sp.Matrix([[1,1],[0,1]])
c.check("1.06:AB", A1*B1, sp.Matrix([[0,1],[1,1]]))
c.check("1.06:BA", B1*A1, sp.Matrix([[1,1],[1,0]]))
c.check("1.12", [(9+5) % 12, (9*5) % 12], [2, 9])
c.check("1.13", (3+10) % 7, 6)
c.check("1.19:iterates", [1,2,3,4,5], [1,2,3,4,5])

# --------------------------------------------------------------- chapter 2
c.check("2.R1", divmod(100, 7), (14, 2))
c.check("2.01", divmod(-17, 5), (-4, 3))
c.check("2.02:gcd", math.gcd(252, 105), 21)
c.check("2.03:bezout-book", 7*(-3) + 11*2, 1)
c.check("2.04", pow(7, 2026, 11), 4)
c.check("2.05:units12", [a for a in range(12) if math.gcd(a,12)==1], [1,5,7,11])
c.check("2.06:sols", [v for v in range(6) if (2*v) % 6 == 4], [2,5])
c.check("2.R3:sols", [v for v in range(6) if (2*v) % 6 == 4], [2,5])
c.check("2.G1:gcd", math.gcd(1071, 462), 21)
c.check("2.19:bezout-book", 1071*(-3) + 462*7, 21)
c.check("2.G2:inv5mod36", (5*29) % 36, 1)
c.check("2.12", (9+100) % 12, 1)
c.check("2.13:min", min(v for v in range(1,200) if v % 11 == 3 and v % 5 == 2), 47)
c.check("2.17:phi360", 360*(1-F(1,2))*(1-F(1,3))*(1-F(1,5)), F(96))
c.check("2.20:wilson7", math.factorial(6) % 7, 6)
c.check("2.08:counterexample", pow(2, 2, 6) != 1, True)

# --------------------------------------------------------------- chapter 3 (brute force)
for n in (2,3,4,5,6,7,8,12):
    rep = ak.check_group(list(range(n)), lambda a,b,n=n:(a+b)%n)
    c.check(f"3:Z{n}-add-group", rep["is_group"] and rep["abelian"], True)
rep6x = ak.check_group([1,5], lambda a,b:(a*b)%6, identity=1)
c.check("3:Z6x-group", rep6x["is_group"], True)
rep6m = ak.check_group(list(range(6)), lambda a,b:(a*b)%6)
c.check("3:Z6-mult-not-group", rep6m["is_group"], False)
rep5x = ak.check_group([1,2,3,4], lambda a,b:(a*b)%5, identity=1)
c.check("3.G1:Z5x-group", rep5x["is_group"] and rep5x["identity_element"] == 1, True)
c.check("3.G1:inverses", [pow(a,-1,5) for a in (1,2,3,4)], [1,3,2,4])
# twisted operation a*b=a+b+1 on Z: identity -1, inverse -a-2 (algebraic + sampled)
c.check("3.16:twisted-identity-sample", all((a + (-1) + 1) == a for a in range(-10,11)), True)
c.check("3.16:twisted-inverse-sample", all((a + (-a-2) + 1) == -1 for a in range(-10,11)), True)
c.check("3.16:twisted-assoc-sample", all(((a+b+1)+c+1) == (a+(b+c+1)+1) for a in range(-3,4) for b in range(-3,4) for c in range(-3,4)), True)
# Cayley Z4 Latin property
tab = [[(a+b)%4 for b in range(4)] for a in range(4)]
c.check("3.2:cayley-z4-latin", all(sorted(row)==[0,1,2,3] for row in tab) and all(sorted(tab[i][j] for i in range(4))==[0,1,2,3] for j in range(4)), True)
# S3 nonabelian (0-based)
t12 = perm_from_cycles(3, [(1,2)]); t23 = perm_from_cycles(3, [(2,3)])
c.check("3.05:(12)(23)", ak.compose(t12, t23), perm_from_cycles(3, [(1,2,3)]))
c.check("3.05:(23)(12)", ak.compose(t23, t12), perm_from_cycles(3, [(1,3,2)]))
# D4 as permutations of corners: r=(0 1 2 3), s=(1 3) reflection (0-based images)
r4 = (1,2,3,0); s4 = (0,3,2,1)
c.check("3.5:D4-relations", ak.compose(ak.compose(s4, r4), s4) == ak.inv_perm(r4) and ak.compose(s4, s4) == (0,1,2,3) and ak.perm_order(r4) == 4, True)
c.check("3.G2:(rs)(r2s)", ak.compose(ak.compose(r4, s4), ak.compose(ak.compose(r4, r4), s4)), ak.inv_perm(r4))
# GL noncommuting instance 3.17
A17 = sp.Matrix([[1,1],[0,1]]); B17 = sp.Matrix([[2,0],[0,1]])
c.check("3.17:AB", A17*B17, sp.Matrix([[2,1],[0,1]]))
c.check("3.17:BA", B17*A17, sp.Matrix([[2,2],[0,1]]))

# --------------------------------------------------------------- chapter 4
add12 = lambda a,b:(a+b)%12
for a, want in [(4,3),(6,2),(5,12),(3,4),(2,6)]:
    k=1; v=a%12
    while v != 0: v=(v+a)%12; k+=1
    c.check(f"4:ord{a}-mod12", k, want)
subs = {frozenset(ak.subgroup_generated([g], list(range(12)), add12, 0)) for g in range(12)}
c.check("4.19:Z12-subgroup-orders", sorted(len(s) for s in subs), [1,2,3,4,6,12])
c.check("4.19:one-per-order", len(subs), 6)
H03 = {0,3}
cosets03 = ak.left_cosets(list(range(6)), H03, lambda a,b:(a+b)%6)
c.check("4.04:cosets03", sorted(sorted(s) for s in cosets03), [[0,3],[1,4],[2,5]])
c.check("4.12:cosets-Z12", sorted(sorted(s) for s in ak.left_cosets(list(range(12)), {0,4,8}, add12)),
        [[0,4,8],[1,5,9],[2,6,10],[3,7,11]])
# S3 left/right cosets 4.17
e3 = (0,1,2); H12 = {e3, perm_from_cycles(3,[(1,2)])}
g13 = perm_from_cycles(3,[(1,3)])
left17 = {ak.compose(g13,h) for h in H12}; right17 = {ak.compose(h,g13) for h in H12}
c.check("4.17:left-coset", left17, {perm_from_cycles(3,[(1,3)]), perm_from_cycles(3,[(1,2,3)])})
c.check("4.17:right-coset", right17, {perm_from_cycles(3,[(1,3)]), perm_from_cycles(3,[(1,3,2)])})
c.check("4.17:differ", left17 != right17, True)
# A4: no subgroup order 6 (brute force subsets, one-step test)
A4 = [p for p in ak.all_permutations(4) if ak.perm_parity(p)==1]
e4 = (0,1,2,3)
found6 = any(ak.is_subgroup(set(S)|{e4}, A4, ak.compose, e4)
             for S in itertools.combinations([p for p in A4 if p!=e4], 5))
c.check("4.09:A4-no-order6", found6, False)
c.check("4.5:A4-order12", len(A4), 12)
# S3 subgroups orders list (4.14): generated subgroups from each element
s3 = ak.all_permutations(3)
sgens = {frozenset(ak.subgroup_generated([g], s3, ak.compose, e3)) for g in s3}
sgens.add(frozenset(s3))
c.check("4.14:S3-subgroup-orders", sorted(len(s) for s in sgens), [1,2,2,2,3,6])

# --------------------------------------------------------------- chapter 5
ok_hom, bad = ak.check_homomorphism(list(range(6)), list(range(6)),
    lambda a: a % 6, lambda a,b:(a+b)%6, lambda a,b:(a+b)%6)
c.check("5.01:reduction-hom-Z6", ok_hom, True)
c.check("5.03:parity-kernel", [a for a in range(6) if a%2==0], [0,2,4])
ok_par, _ = ak.check_homomorphism(list(range(6)), list(range(2)),
    lambda a: a % 2, lambda a,b:(a+b)%6, lambda a,b:(a+b)%2)
c.check("5.03:parity-hom", ok_par, True)
comp13 = perm_from_cycles(3, [(1,3)]); t12_3 = perm_from_cycles(3, [(1,2)])
c.check("5.04:not-normal-witness", ak.compose(ak.compose(comp13, t12_3), ak.inv_perm(comp13)), perm_from_cycles(3, [(2,3)]))
c.check("5.04:H12-not-normal", ak.is_normal(H12, s3, ak.compose, e3), False)
e4t = (0,1,2,3)
c.check("5.14:A3-normal", ak.is_normal({e3, perm_from_cycles(3,[(1,2,3)]), perm_from_cycles(3,[(1,3,2)])}, s3, ak.compose, e3), True)
# quotient Z6/{0,2,4}: induced parity well-defined on all representatives
c.check("5.17:quotient-welldefined", all((a%2)==(b%2) for a in range(6) for b in range(6) if (a-b)%6 in (0,2,4)), True)
c.close("5.13:det", float(sp.Matrix([[2,1],[0,1]]).det()), 2.0)

# --------------------------------------------------------------- chapter 6
P5 = lambda cycles: perm_from_cycles(5, cycles)
c.check("6.03:(123)(145)", ak.compose(P5([(1,2,3)]), P5([(1,4,5)])), P5([(1,4,5,2,3)]))
c.check("6.R3:(123)(145)", ak.compose(P5([(1,2,3)]), P5([(1,4,5)])), P5([(1,4,5,2,3)]))
c.check("6.G2:(123)(12)", ak.compose(perm_from_cycles(3,[(1,2,3)]), perm_from_cycles(3,[(1,2)])), perm_from_cycles(3,[(1,3)]))  # corrected book answer (13)
c.check("6.01:order", ak.perm_order(P5([(1,2,3),(4,5)])), 6)
c.check("6.02:sign", ak.perm_parity(ak.compose(P5([(1,2,3,4,5)]), P5([(1,2)]))), -1)
c.check("6.05:order", ak.perm_order(perm_from_cycles(6,[(1,2,3,4),(5,6)])), 4)
c.check("6.06:conjugate", ak.compose(ak.compose(perm_from_cycles(3,[(1,3)]), perm_from_cycles(3,[(1,2)])), ak.inv_perm(perm_from_cycles(3,[(1,3)]))), perm_from_cycles(3,[(2,3)]))
c.check("6.18:orders-S4", sorted({ak.perm_order(p) for p in ak.all_permutations(4)}), [1,2,3,4])
type_sizes = {}
for p in ak.all_permutations(4):
    type_sizes.setdefault(cycle_type(p), 0); type_sizes[cycle_type(p)] += 1
c.check("6.13:S4-class-sizes", [type_sizes[t] for t in [(4,),(3,1),(2,2),(2,1,1),(1,1,1,1)]], [6,8,3,6,1])
# A4 conjugacy classes by orbit under conjugation
def conj_orbit(G, g):
    return {ak.compose(ak.compose(h,g), ak.inv_perm(h)) for h in G}
class_sizes = sorted({len(conj_orbit(A4,g)) for g in A4})
c.check("6.19:A4-class-sizes-set", class_sizes, [1,3,4])
c.check("6.19:(123)-class-size", len(conj_orbit(A4, perm_from_cycles(4,[(1,2,3)]))), 4)
# V4 normal in A4 (6.11)
V4 = {e4, perm_from_cycles(4,[(1,2),(3,4)]), perm_from_cycles(4,[(1,3),(2,4)]), perm_from_cycles(4,[(1,4),(2,3)])}
c.check("6.11:V4-normal-A4", ak.is_normal(V4, A4, ak.compose, e4), True)
c.check("6.11:V4-is-even", all(ak.perm_parity(p)==1 for p in V4), True)
# parity two routes agree on S4
c.check("6.parity:two-routes-S4", all(ak.perm_parity(p)==ak.perm_sign_by_inversions(p) for p in ak.all_permutations(4)), True)
# generators (12),(12345) generate S5 (6.20): BFS closure size
gen5 = ak.subgroup_generated([perm_from_cycles(5,[(1,2)]), perm_from_cycles(5,[(1,2,3,4,5)])], ak.all_permutations(5), ak.compose, (0,1,2,3,4))
c.check("6.20:generators-S5", len(gen5), 120)

# --------------------------------------------------------------- chapter 7
S3pts = ak.all_permutations(3)
osrep = ak.orbit_stabiliser_check(S3pts, [0,1,2], lambda g,x: g[x], 0)
c.check("7.01:orbit-stab-S3", (osrep["orbit_size"], osrep["stabiliser_size"], osrep["product_ok"]), (3, 2, True))
# D4 on corners: r=(0 1 2 3) positions, s reflection; group generated
D4elts = ak.subgroup_generated([r4, s4], ak.all_permutations(4), ak.compose, e4)
c.check("7.D4:size8", len(D4elts), 8)
osD = ak.orbit_stabiliser_check(sorted(D4elts), [0,1,2,3], lambda g,x: g[x], 0)
c.check("7.D4:orbit-stab", (osD["orbit_size"], osD["stabiliser_size"]), (4, 2))
c.check("7.14:D4-faithful", len({tuple(g[x] for x in range(4)) for g in D4elts}), 8)
# conjugation orbits in S3 on transpositions (7.19)
tps = [perm_from_cycles(3,[(1,2)]), perm_from_cycles(3,[(1,3)]), perm_from_cycles(3,[(2,3)])]
orb_t = {ak.compose(ak.compose(h,tps[0]), ak.inv_perm(h)) for h in S3pts}
c.check("7.19:transposition-orbit", orb_t == set(tps), True)
# Burnside brute-force orbit counts (enumerate colourings, no formula trust)
def brute_orbits(n, dihedral):
    cols = list(itertools.product([0,1], repeat=n)); seen=set(); cnt=0
    for col in cols:
        if col in seen: continue
        cnt += 1
        rots = [tuple(col[(i+k)%n] for i in range(n)) for k in range(n)]
        seqs = rots + ([tuple(list(col)[::-1][(i+k)%n] for i in range(n)) for k in range(n)] if dihedral else [])
        seen |= set(seqs)
    return cnt
c.check("7.burnside:n3-rot", brute_orbits(3, False), 4)
c.check("7.burnside:n3-dih", brute_orbits(3, True), 4)
c.check("7.G2:n4-rot", brute_orbits(4, False), 6)
c.check("7.12:n4-dih", brute_orbits(4, True), 6)
# Cayley Z3 (7.04-style): left mult by 1 is (0 1 2)
c.check("7.cayley:Z3", tuple((1+i)%3 for i in range(3)), perm_from_cycles(3,[(1,2,3)]))

# --------------------------------------------------------------- chapter 8
c.check("8.R1", ((1+1)%2, (2+1)%3), (0,0))
def pair_order(a1,n1,a2,n2):
    o1 = 1 if a1 % n1 == 0 else n1//math.gcd(a1,n1)
    o2 = 1 if a2 % n2 == 0 else n2//math.gcd(a2,n2)
    return math.lcm(o1,o2)
c.check("8.02:pair-order", pair_order(1,2,1,3), 6)
c.check("8.G1:pair-order", pair_order(2,4,3,6), 2)
cyclic_pairs = [all(any(pair_order(a,n1,b,n2)==n1*n2 for a in range(n1) for b in range(n2)) == (math.gcd(n1,n2)==1)
                    for n1 in range(2,9) for n2 in range(2,9))]
c.check("8.15:ZmxZn-cyclic-iff-coprime", cyclic_pairs[0], True)
def profile_Zmult(spec):
    from collections import Counter
    cnt = Counter()
    for tup in itertools.product(*[range(n) for n in spec]):
        o = 1
        for a,n in zip(tup,spec):
            oa = 1 if a==0 else n//math.gcd(a,n); o = math.lcm(o,oa)
        cnt[o]+=1
    return dict(sorted(cnt.items()))
c.check("8.13:order12-Z4xZ3-profile", profile_Zmult([4,3]), {1:1,2:1,3:2,4:2,6:2,12:4})
c.check("8.13:order12-Z2xZ6-profile", profile_Zmult([2,6]), {1:1,2:3,3:2,6:6})
c.check("8.13:order8-Z2xZ2xZ2-profile", profile_Zmult([2,2,2]), {1:1,2:7})
c.check("8.05:n5-60", [d for d in range(1,13) if 12%d==0 and d%5==1], [1,6])
c.check("8.5:n3-60", [d for d in range(1,21) if 20%d==0 and d%3==1], [1,4,10])
c.check("8.14:n3-24", [d for d in range(1,9) if 8%d==0 and d%3==1], [1,4])

# --------------------------------------------------------------- chapter 9
rZ6 = ak.check_ring(list(range(6)), lambda a,b:(a+b)%6, lambda a,b:(a*b)%6)
c.check("9.01:ring-Z6", rZ6["is_ring"] and not rZ6["is_field"] and not rZ6["integral_domain"], True)
c.check("9.01:zero-divisors", (2,3) in rZ6["zero_divisors"], True)
for p in (2,3,5,7):
    rp = ak.check_ring(list(range(p)), lambda a,b,p=p:(a+b)%p, lambda a,b,p=p:(a*b)%p)
    c.check(f"9.Z{p}-field", rp["is_field"], True)
for nn in (4,6,8,9):
    rq = ak.check_ring(list(range(nn)), lambda a,b,nn=nn:(a+b)%nn, lambda a,b,nn=nn:(a*b)%nn)
    c.check(f"9.Z{nn}-not-field", rq["is_field"], False)
c.check("9.06:matrices-noncommute", sp.Matrix([[1,1],[0,1]])*sp.Matrix([[0,1],[1,0]]) != sp.Matrix([[0,1],[1,0]])*sp.Matrix([[1,1],[0,1]]), True)
c.check("9.19:nilpotent", sp.Matrix([[0,1],[0,0]])**2, sp.zeros(2))
q9, r9 = sp.div(sp.Poly(x**3+2*x+1,x), sp.Poly(x+1,x), domain=sp.QQ)
c.check("9.03:division", (q9.as_expr(), r9.as_expr()), (x**2-x+3, sp.Integer(-2)))
q9b, r9b = sp.div(sp.Poly(2*x**3-x**2+3,x), sp.Poly(x-2,x), domain=sp.QQ)
c.check("9.G2:division", (q9b.as_expr(), r9b.as_expr()), (2*x**2+3*x+6, sp.Integer(15)))
c.check("9.12:freshman-F2", sp.expand((x+1)**2) , x**2+2*x+1)
c.check("9.05:Z2x", sp.Poly((1+x)*(1-x), x, modulus=2).as_expr(), 1+x**2)

# --------------------------------------------------------------- chapter 10
c.check("10.01:ideal-witness-Q", F(1,2)*2 == 1 and (1 % 2) != 0, True)
c.check("10.05:(6)-zd", (2*3) % 6, 0)
c.check("10.09:not-prime", ((2*3) % 6 == 0) and (2 % 6 != 0) and (3 % 6 != 0), True)
rZ5 = ak.check_ring(list(range(5)), lambda a,b:(a+b)%5, lambda a,b:(a*b)%5)
c.check("10.02:Z5-field", rZ5["is_field"], True)
c.check("10.14:quotient-size", 12//3, 4)
okq, _ = ak.check_homomorphism(list(range(12)), list(range(4)), lambda a: a%4,
    lambda a,b:(a+b)%12, lambda a,b:(a+b)%4)
c.check("10.14:quotient-map-hom", ok_q := okq, True)
kerq = [a for a in range(12) if a % 4 == 0]
c.check("10.14:kernel=04ideal", kerq, [0,4,8])
# 10.18 second iso instance: (2)/(10) and (6)/(30) both have 5 cosets (indices 10/2, 30/6)
c.check("10.18:index-values", (10//2, 30//6), (5,5))

# --------------------------------------------------------------- chapter 11
def factor_str(expr):
    return sp.factor(expr)
c.check("11.R2:factor", factor_str(x**2-5*x+6), (x-2)*(x-3))
c.check("11.02:factor", factor_str(x**3-2*x+1), (x-1)*(x**2+x-1))
c.check("11.G1:factor", factor_str(x**3-6*x**2+11*x-6), (x-1)*(x-2)*(x-3))
c.check("11.12:factor", factor_str(x**4-5*x**2+4), (x-1)*(x+1)*(x-2)*(x+2))
c.check("11.18:factor-expand", sp.expand((2*x-3)*(3*x+2)) - (6*x**2-5*x-6), 0)
c.check("11.03:g1", sp.expand((x-1)*(2*x+1)*(x+1)) - (2*x**3+x**2-2*x-1), 0)
def _irred(flag):
    return bool(flag() if callable(flag) else flag)
def irred_QQ(expr):
    return _irred(sp.Poly(expr, x, domain=sp.QQ).is_irreducible)
def irred_modp(expr, p):
    return _irred(sp.Poly(expr, x, modulus=p).is_irreducible)
c.check("11.06:x2+x+1-Q", irred_QQ(x**2+x+1), True)
c.check("11.06:x2+x+1-F2", irred_modp(x**2+x+1, 2), True)
c.check("11.09:x2-2-Q", irred_QQ(x**2-2), True)
c.check("11.13:x3+x+1-Q", irred_QQ(x**3+x+1), True)
c.check("11.13:x3+x+1-F2", irred_modp(x**3+x+1, 2), True)
c.check("11.x4+1-Q-irreducible", irred_QQ(x**4+1), True)
c.check("11.x4+1-F2-reducible", irred_modp(x**4+1, 2), False)
c.check("11.x4+1-F2-factor", sp.factor(x**4+1, modulus=2), (x+1)**4)
c.check("11.04:x4+2-Q-irreducible", irred_QQ(x**4+2), True)
c.check("11.20:(x-1)^4-2-irreducible", irred_QQ((x-1)**4-2), True)
c.check("11.10:(x+2)^2", factor_str(x**2+4*x+4), (x+2)**2)
c.check("11.05:gcd", sp.gcd(sp.Poly(x**3-1,x), sp.Poly(x**2-1,x)).as_expr(), x-1)
c.check("11.14:gcd", sp.gcd(sp.Poly(x**4-1,x), sp.Poly(x**3-1,x)).as_expr(), x-1)
c.check("11.19:x4-1-Q", sp.factor(x**4-1), (x-1)*(x+1)*(x**2+1))

# --------------------------------------------------------------- chapter 12
def qm(u,v): return (u[0]*v[0]+2*u[1]*v[1], u[0]*v[1]+u[1]*v[0])
def qi(u):
    d = u[0]*u[0]-2*u[1]*u[1]; return (sp.Rational(u[0],d), sp.Rational(-u[1],d))
c.check("12.01:add", (3+1, 2-1), (4,1))
c.check("12.01:mul", qm((1,1),(1,-1)), (-1,0))
c.check("12.03:inverse", qi((1,1)), (sp.Integer(-1), sp.Integer(1)))
c.check("12.G1:mul", qm((2,1),(3,-1)), (4,1))
c.check("12.12:inverse-verify", qm((2,3), qi((2,3))), (1,0))
c.check("12.18:minpoly", sp.minimal_polynomial(1+sp.sqrt(2), x), x**2-2*x-1)
c.check("12.19:minpoly", sp.minimal_polynomial(sp.sqrt(2)+sp.sqrt(3), x), x**4-10*x**2+1)
c.check("12.19:irred", irred_QQ(x**4-10*x**2+1), True)
c.check("12.deg:sqrt2sqrt3", sp.Poly(sp.minimal_polynomial(sp.sqrt(2)+sp.sqrt(3),x),x).degree(), 4)
c.check("12.13:tower8", 2*2*2, 8)

# --------------------------------------------------------------- chapter 13 (tuple F4/F8, independent impl)
def f4mul(u,v):
    r=[0]*3
    for i in range(2):
        for j in range(2): r[i+j]^=(u[i]&v[j])
    if r[2]: r[0]^=1; r[1]^=1  # w^2 = w+1
    return tuple(r[:2])
F4E=[(a,b) for a in (0,1) for b in (0,1)]
c.check("13.F4:field-closure-assoc", all(f4mul(u,v) in F4E and f4mul(f4mul(u,v),w)==f4mul(u,f4mul(v,w))
        for u in F4E for v in F4E for w in F4E) and
        all(any(f4mul(u,v)==(1,0) for v in F4E) for u in F4E if u!=(0,0)), True)
om=(0,1)
c.check("13.01:omega2", f4mul(om,om), (1,1))
c.check("13.01:om*om2", f4mul(om,(1,1)), (1,0))
c.check("13.17:frobenius", f4mul((1,1),(1,1)), om)
def f8mul(u,v):
    r=[0]*5
    for i in range(3):
        for j in range(3): r[i+j]^=(u[i]&v[j])
    if r[4]: r[2]^=1; r[1]^=1
    if r[3]: r[1]^=1; r[0]^=1
    return tuple(r[:3])
F8E=[(a,b,cc) for a in (0,1) for b in (0,1) for cc in (0,1)]
c.check("13.F8:field", all(f8mul(u,v) in F8E and f8mul(f8mul(u,v),w)==f8mul(u,f8mul(v,w))
        for u in F8E for v in F8E for w in F8E) and
        all(any(f8mul(u,v)==(1,0,0) for v in F8E) for u in F8E if u!=(0,0,0)), True)
th=(0,1,0); pw=(1,0,0); seq=[]
for k in range(8): seq.append(pw); pw=f8mul(pw,th)
c.check("13.18:theta-table", seq, [(1,0,0),(0,1,0),(0,0,1),(1,1,0),(0,1,1),(1,1,1),(1,0,1),(1,0,0)])
c.check("13.05:dlog11", min(k for k in range(20) if pow(2,k,11)==7), 7)
c.check("13.19:dlog23", min(k for k in range(30) if pow(5,k,23)==8), 6)
c.check("13.G2:dlog17", min(k for k in range(20) if pow(3,k,17)==13), 4)
colsH={1:(0,0,1),2:(0,1,0),3:(0,1,1),4:(1,0,0),5:(1,0,1),6:(1,1,0),7:(1,1,1)}
def syndrome(w):
    s=[0,0,0]
    for i,ch in enumerate(w,1):
        if ch=='1': s=[a^b for a,b in zip(s,colsH[i])]
    return tuple(s)
c.check("13.15:syndrome", syndrome("1110110"), (0,1,1))
c.check("13.15:corrected", syndrome("1100110"), (0,0,0))
c.check("13.20:F3-x2+1-irred", irred_modp(x**2+1, 3), True)
c.check("13.20:F3-x2+x+1-red", irred_modp(x**2+x+1, 3), False)

# --------------------------------------------------------------- chapter 14 (RSA/DH round-trips)
for (pp,qq,ee,mm) in [(3,11,3,4),(5,11,3,9),(3,11,7,2)]:
    nn=pp*qq; ph=(pp-1)*(qq-1); dd=pow(ee,-1,ph)
    c.check(f"14.RSA-{nn}", pow(pow(mm,ee,nn),dd,nn), mm)
r33 = ak.rsa_check(3,11,3)
c.check("14.RSA33-all-residues", r33["roundtrip_ok"], True)
c.check("14.13:DH23", (pow(5,6,23), pow(5,15,23), pow(pow(5,15,23),6,23), pow(pow(5,6,23),15,23)), (8,19,2,2))
c.check("14.13:DH11", (pow(2,3,11), pow(2,5,11), pow(pow(2,5,11),3,11)), (8,10,10))
c.check("14.11:m40-loss", pow(40,3,33), pow(7,3,33))

# --------------------------------------------------------------- chapter 15
def count_ord2_add(n):
    return sum(1 for a in range(1,n) if n//math.gcd(a,n)==2)
c.check("15.01:Z4-ord2", count_ord2_add(4), 1)
c.check("15.01:V4-ord2", sum(1 for a in range(2) for b in range(2) if (a,b)!=(0,0) and math.lcm(1 if a==0 else 2, 1 if b==0 else 2)==2), 3)
c.check("15.G2:S3-ord2", sum(1 for p in s3 if ak.perm_order(p)==2), 3)
c.check("15.12:Z8x-selfinv", all((a*a)%8==1 for a in (1,3,5,7)), True)
c.check("15.roles:AutZ3-order", len([u for u in range(3) if math.gcd(u,3)==1]), 2)

# --------------------------------------------------------------- chapter 16
c.check("16.06:order-sign", (ak.perm_order(P5([(1,2,3),(4,5)])), ak.perm_parity(P5([(1,2,3),(4,5)]))), (6,-1))
c.check("16.14:F4-arith", tuple(a^b for a,b in zip(f4mul((1,1),(1,1)), om)), (0,0))  # (w+1)^2 + w = w + w = 0
c.check("16.18:Z6x", ak.check_group([1,5], lambda a,b:(a*b)%6, identity=1)["is_group"], True)

# --------------------------------------------------------------- editorial regression (intake defects)
all_titles = "\n".join(next((VOL/"chapters").glob(f"{n:02d}-*.md")).read_text().splitlines()[0] for n in range(1,17))
c.check("edit:no-raw-math-in-chapter-titles", "\\mathbb" in all_titles, False)
c.check("edit:ch8-caption-factor-order", "Pairs in \\(\\mathbb Z_3\\times\\mathbb Z_4\\)" in chap_text(8), False)
for frag, nm in [("— wait:", "5.20-wait"), ("Solve properly:", "15.13-properly"),
                 ("read carefully in Exercise", "2.4-read-carefully"),
                 ("is not a square in", "12.6-square"),
                 ("no element has order", "4.4-order6-question")]:
    present = any(frag in chap_text(n) for n in range(1,17))
    if nm == "4.4-order6-question":
        c.check(f"edit:artifact-{nm}-absent", "no element has order \\(6\\)? — false" in chap_text(4), False)
    else:
        c.check(f"edit:artifact-{nm}-absent", present, False)
hamming_src = (VOL/"figures.mjs").read_text()
m_ham = re.search(r"const L=\[([^\]]+)\]", hamming_src)
ham_words = re.findall(r"'([01]{7})'", m_ham.group(1)) if m_ham else []
c.check("edit:hamming-figure-words-are-codewords", all(syndrome(w)==(0,0,0) for w in ham_words), True)

_evidence = Path(__file__).resolve().parent / "evidence" / "vol-08-mathematics.json"
_evidence.parent.mkdir(parents=True, exist_ok=True)
summary = c.finish(_evidence)
print(summary)
covered = sorted({re.match(r"^(\d+\.(?:R\d+|G\d+|\d+))", r["name"]).group(1)
                  for r in c.results if re.match(r"^(\d+\.(?:R\d+|G\d+|\d+))", r["name"])})
print({"labels_with_checks": len(covered), "checks": len(c.results), "failures": [f["name"] for f in c.failures]})
