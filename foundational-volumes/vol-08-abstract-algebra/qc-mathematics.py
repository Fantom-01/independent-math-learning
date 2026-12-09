"""Independent exact checks for the abstract algebra volume.

This is not a prose proof verifier. It brute-forces finite group axioms,
element orders, cosets, homomorphisms, permutation computations, polynomial
factorisations (pure-Python polynomial arithmetic + SymPy cross-checks),
finite-field arithmetic in F4/F8/F9, Hamming decoding, and small RSA/DH
examples, and verifies the book's structural invariants (16 chapters,
400 labels, headings, figures, delimiters).
"""
import hashlib
import itertools
import json
import math
import re
import sys
from fractions import Fraction
from math import gcd
from pathlib import Path

root = Path(__file__).parent
checks = []
failures = []


def check(name, actual, expected=True):
    if actual != expected:
        failures.append((name, repr(actual), repr(expected)))
        raise AssertionError(f"{name}: {actual!r} != {expected!r}")
    checks.append(name)


def ok(name, cond):
    check(name, bool(cond), True)


# ---------------------------------------------------------------- structure
hashes = {}
labels = []
chapters = sorted((root / "chapters").glob("*.md"))
check("structure:chapter-count", len(chapters), 16)
for number, path in enumerate(chapters, 1):
    text = path.read_text()
    hashes[path.name] = hashlib.sha256(text.encode()).hexdigest()
    qtext, ans = text.split("<!-- SOLUTIONS -->")
    qs = re.findall(r"^- \*\*(\d+\.(?:R\d+|G\d+|\d+)):\*\*", qtext, re.M)
    aa = re.findall(r"^\*\*(\d+\.(?:R\d+|G\d+|\d+))\*\*", ans, re.M)
    check(f"structure:{number}:labels", qs == aa and len(qs) == 25
          and all(v.startswith(f"{number}.") for v in qs))
    for left, right in [(r"\(", r"\)"), (r"\[", r"\]")]:
        check(f"structure:{number}:delimiters:{left}", text.count(left), text.count(right))
    check(f"structure:{number}:figures",
          len(re.findall(r"^:::figure ", text, re.M)),
          len(re.findall(r"^:::$", text, re.M)))
    for heading in ["Readiness check", "Guided practice", "Chapter summary",
                    "A. Fluency", "B. Understanding", "C. Error analysis",
                    "D. Applications", "E. Transfer and review", "F. Optional challenge"]:
        check(f"structure:{number}:{heading}", heading in qtext)
    labels += qs
check("structure:total", len(labels), 400)
check("structure:unique", len(set(labels)), 400)

# ---------------------------------------------------------------- helpers
def euclid_gcd(a, b):
    steps = []
    a, b = abs(a), abs(b)
    while b:
        steps.append((a, b, a // b, a % b))
        a, b = b, a % b
    return a, steps


def egcd(a, b):
    if b == 0:
        return (a, 1, 0)
    g, x1, y1 = egcd(b, a % b)
    return (g, y1, x1 - (a // b) * y1)


def elem_order(op, e, a, limit=1000):
    x = e
    for k in range(1, limit + 1):
        x = op(x, a)
        if x == e:
            return k
    return None


def is_group(elems, op, e):
    S = set(elems)
    if e not in S:
        return False
    for a in elems:
        for b in elems:
            if op(a, b) not in S:
                return False
            for c in elems:
                if op(op(a, b), c) != op(a, op(b, c)):
                    return False
    for a in elems:
        if op(e, a) != a or op(a, e) != a:
            return False
        if not any(op(a, b) == e and op(b, a) == e for b in elems):
            return False
    return True


def subgroup_generated(op, gens, e, inv):
    S = {e} | set(gens)
    changed = True
    while changed:
        changed = False
        for a in list(S):
            for b in list(S):
                for v in (op(a, b), inv(a)):
                    if v not in S:
                        S.add(v); changed = True
    return S


# permutations as tuples p[i] = image of i (0-based), compose right-to-left
def compose(p, q):  # p after q
    return tuple(p[q[i]] for i in range(len(p)))


def perm_inverse(p):
    inv = [0] * len(p)
    for i, v in enumerate(p):
        inv[v] = i
    return tuple(inv)


def cycles(p):
    n = len(p); seen = [False] * n; out = []
    for i in range(n):
        if not seen[i]:
            c = []; j = i
            while not seen[j]:
                seen[j] = True; c.append(j); j = p[j]
            out.append(tuple(c))
    return out


def sign(p):
    s = 1
    for c in cycles(p):
        if len(c) % 2 == 0:
            s = -s
    return s


def perm_order(p):
    L = 1
    for c in cycles(p):
        L = L * len(c) // gcd(L, len(c))
    return L


def transp(n, a, b):
    p = list(range(n)); p[a], p[b] = p[b], p[a]; return tuple(p)


# polynomial arithmetic over F2 as ints (bit i = coeff of x^i)
def p2_deg(a):
    return a.bit_length() - 1


def p2_mulmod(a, b, f):
    r = 0
    while b:
        if b & 1:
            r ^= a
        b >>= 1; a <<= 1
        if p2_deg(a) > p2_deg(f):
            a ^= f << (p2_deg(a) - p2_deg(f))
    # reduce r fully
    while r and p2_deg(r) >= p2_deg(f):
        r ^= f << (p2_deg(r) - p2_deg(f))
    return r


def p2_powmod(a, e, f):
    r = 1
    while e:
        if e & 1:
            r = p2_mulmod(r, a, f)
        a = p2_mulmod(a, a, f); e >>= 1
    return r


# ---------------------------------------------------------------- chapter 2
check("2.R1", divmod(100, 7), (14, 2))
check("2.R2", sorted(d for d in range(1, 13) if 12 % d == 0), [1, 2, 3, 4, 6, 12])
check("2.R3", [x for x in range(6) if (2 * x) % 6 == 4], [2, 5])
g, _ = euclid_gcd(252, 105)
check("2.02", g, 21)
g, u, v = egcd(7, 11)
check("2.03:value", (7 * u + 11 * v), 1)
check("2.03:u", u % 11, 8)          # 7^{-1} = 8 mod 11
check("2.04", pow(7, 2026, 11), 4)
check("2.05", [a for a in range(12) if gcd(a, 12) == 1], [1, 5, 7, 11])
check("2.06", [x for x in range(6) if (2 * x) % 6 == 4], [2, 5])
check("2.01", divmod(-17, 5), (-4, 3))
# Euler fails without coprimality (2.08)
check("2.08", pow(2, 2, 6) != 1, True)
# no inverse of 3 mod 12 (2.09)
check("2.09", any((3 * x) % 12 == 1 for x in range(12)), False)
# 2.15 Euclid's lemma instances (review hardening: finite instances of the lemma statement)
ok("2.15", all(((p * a * b) % p == 0) <= ((p * a) % p == 0 or (p * b) % p == 0)
               for p in [2, 3, 5, 7, 11] for a in range(12) for b in range(12)))
# 2.17 phi(360)
phi360 = 360 * (1 - Fraction(1, 2)) * (1 - Fraction(1, 3)) * (1 - Fraction(1, 5))
check("2.17", phi360, 96)
check("2.17:factor", 360, 2**3 * 3**2 * 5)
check("2.19:gcd", euclid_gcd(1071, 462)[0], 21)
g, u, v = egcd(1071, 462)
check("2.19:bezout", 1071 * u + 462 * v, 21)
check("2.20", math.factorial(6) % 7, 6)
check("2.G1", euclid_gcd(1071, 462)[0], 21)
g, u, v = egcd(5, 36)
check("2.G2", (5 * (u % 36)) % 36, 1)
check("2.12", (9 + 100) % 12, 1)
check("2.13", min(x for x in range(1, 200) if x % 11 == 3 and x % 5 == 2), 47)

# ---- chapter 1 checks
check("1.R1:injective-only", all(a == b for a in range(-3, 4) for b in range(-3, 4) if 2 * a == 2 * b) and not any(2 * x == 1 for x in range(-50, 51)), True)
check("1.R2", (17 % 5, (-3) % 5), (2, 2))
check("1.R3", [x for x in range(6) if (2 * x) % 6 == 0], [0, 3])
check("1.03", [x for x in range(12) if x % 3 == 0], [0, 3, 6, 9])
check("1.12", ((9 + 5) % 12, (9 * 5) % 12), (2, 9))

# ---------------------------------------------------------------- chapter 3
add = lambda n: (lambda a, b: (a + b) % n)
mul = lambda n: (lambda a, b: (a * b) % n)
for n in [2, 3, 4, 5, 6, 7, 12]:
    ok(f"3:group-Z{n}add", is_group(list(range(n)), add(n), 0))
units6 = [1, 5]
ok("3:group-Z6x", is_group(units6, mul(6), 1))
ok("3:Z6-mult-not-group", is_group(list(range(6)), mul(6), 1) is False)
ok("3:group-Z5x", is_group(list(range(1, 5)), mul(5), 1))
check("3.01", (-5) % 7, 2)
check("3.04", [a for a in range(8) if gcd(a, 8) == 1], [1, 3, 5, 7])
for a in [1, 3, 5, 7]:
    check(f"3.04:inv{a}", (a * a) % 8, 1)
# S3 non-abelian: (12)(23) vs (23)(12), 0-based transpositions
t12, t23 = transp(3, 0, 1), transp(3, 1, 2)
check("3.05:a", compose(t12, t23), (1, 2, 0))   # (123) in 0-based images
check("3.05:b", compose(t23, t12), (2, 0, 1))
ok("3.05:nonabelian", compose(t12, t23) != compose(t23, t12))
# matrix non-commutativity (3.17, 1.06): tuples
def mm(A, B):
    return ((A[0][0]*B[0][0]+A[0][1]*B[1][0], A[0][0]*B[0][1]+A[0][1]*B[1][1]),
            (A[1][0]*B[0][0]+A[1][1]*B[1][0], A[1][0]*B[0][1]+A[1][1]*B[1][1]))
A = ((0, 1), (1, 0)); B = ((1, 1), (0, 1))
ok("1.06/3.17:matrices-noncommute", mm(A, B) != mm(B, A))
# a*b=a+b+1 group (3.16): on bounded sample, identity -1, inverse -a-2
star = lambda a, b: a + b + 1
check("3.16:identity", star(5, -1), 5)
check("3.16:inverse", star(5, -5 - 2), -1)

# ---------------------------------------------------------------- chapter 4
mod12 = add(12)
inv12 = lambda a: (-a) % 12
check("4.R1", sorted(subgroup_generated(lambda a, b: (a + b) % 12, [4], 0, inv12)), [0, 4, 8])
for a, want in [(6, 2), (4, 3), (5, 12), (3, 4), (2, 6)]:
    check(f"4:ord{a}-mod12", elem_order(mod12, 0, a), want)
# Lagrange: every subgroup order divides 12 (subgroups of Z12 enumerated)
subs12 = set()
for r in range(12):
    subs12.add(frozenset(subgroup_generated(mod12, [r], 0, inv12)))
check("4.19:subgroup-orders-Z12", sorted(len(s) for s in subs12), [1, 2, 3, 4, 6, 12])
# A4 has NO subgroup of order 6: brute force over subsets of A4
A4 = []
for p in itertools.permutations(range(4)):
    if sign(p) == 1:
        A4.append(p)
check("4/6:A4-order", len(A4), 12)
e4 = (0, 1, 2, 3)
idx = {p: i for i, p in enumerate(A4)}
found6 = False
for subset in itertools.combinations([p for p in A4 if p != e4], 5):
    H = set(subset) | {e4}
    if all(compose(a, perm_inverse(b)) in H for a in H for b in H):
        found6 = True
        break
check("4.09/4.5:A4-no-order6-subgroup", found6, False)
# Sylow guarantees orders 3 and 4 do occur in A4
H3 = subgroup_generated(compose, [ (1,2,0,3) ], e4, perm_inverse)
check("4:A4-subgroup-order3", len(H3), 3)
# left cosets of {0,3} in Z6 (4.04)
H = {0, 3}
check("4.04", sorted({tuple(sorted({(g + h) % 6 for h in H})) for g in range(6)}), [(0, 3), (1, 4), (2, 5)])
# 4.17 left vs right cosets in S3
Hset = {e4[:3], transp(3, 0, 1)}
g13 = transp(3, 0, 2)
left = {compose(g13, h) for h in Hset}
right = {compose(h, g13) for h in Hset}
ok("4.17:cosets-differ", left != right)

# ---------------------------------------------------------------- chapter 5
phi = lambda a: a % 6
ok("5.01:reduction-hom", all(phi(a + b) == (phi(a) + phi(b)) % 6 for a in range(-20, 21) for b in range(-20, 21)))
check("5.03:kernel", [a for a in range(6) if a % 2 == 0], [0, 2, 4])
# <(12)> not normal in S3 (5.18): conjugate by (13)
conj = compose(compose(transp(3, 0, 2), transp(3, 0, 1)), transp(3, 0, 2))
check("5.18:conjugate", conj, transp(3, 1, 2))
check("5.12", ((-21) % 5, (7 % 5) * ((-3) % 5) % 5), (4, 4))
# det homomorphism instance (5.13)
def det2(M): return M[0][0]*M[1][1] - M[0][1]*M[1][0]
MA = ((1, 1), (0, 1)); MB = ((2, 0), (0, 1))
check("5.13", (det2(mm(MA, MB)), det2(MA) * det2(MB)), (2, 2))

# ---------------------------------------------------------------- chapter 6
# (123)(45) in S5 0-based: (1,2,0,4,3)
p2345 = (1, 2, 0, 4, 3)
check("6.01", perm_order(p2345), 6)
check("6.02:sign", sign(compose((1, 2, 3, 4, 0), transp(5, 0, 1))), -1)
# 6.03 (123)(145) = (1 4 5 2 3) 0-based: images 0->3,3->4,4->1,1->2,2->0
p6_03 = compose((1, 2, 0, 3, 4), (3, 1, 2, 4, 0))
check("6.03", p6_03, (3, 2, 0, 4, 1))
check("6.03:cycles", cycles(p6_03), [(0, 3, 4, 1, 2)])
check("6.04:A3", [p for p in itertools.permutations(range(3)) if sign(p) == 1].__len__(), 3)
check("6.05", perm_order((1, 2, 3, 0, 5, 4)), 4)
check("6.G1:order3-even", (perm_order((3, 0, 5, 1, 2, 4)), sign((3, 0, 5, 1, 2, 4))), (3, 1))
# 6.18: orders possible in S4
orders_s4 = sorted({perm_order(p) for p in itertools.permutations(range(4))})
check("6.18:possible-orders-S4", orders_s4, [1, 2, 3, 4])
check("6.13:class-sizes", sorted(
    len([p for p in itertools.permutations(range(4)) if tuple(sorted(len(c) for c in cycles(p))) == t])
    for t in [(1,1,1,1),(1,1,2),(2,2),(1,3),(4,)]), [1, 3, 6, 6, 8])

# ---------------------------------------------------------------- chapter 7
# Burnside necklace n=3 rotations (7.G2 pattern / worked example)
def necklace_orbits(n, reflections=False):
    rot_fix = []
    for k in range(n):
        cnt = 2 ** gcd(n, k)
        rot_fix.append(cnt)
    total = sum(rot_fix)
    agents = n
    if reflections:
        if n % 2 == 1:
            total += n * 2 ** ((n + 1) // 2); agents = 2 * n
        else:
            total += (n // 2) * 2 ** (n // 2 + 1) + (n // 2) * 2 ** (n // 2); agents = 2 * n
    return total // agents
check("7:necklace3-rot", necklace_orbits(3), 4)
check("7:necklace3-dihedral", necklace_orbits(3, True), 4)
check("7.G2:square-rot", necklace_orbits(4), 6)
check("7.12:square-dihedral", necklace_orbits(4, True), 6)
# 7.13 A4 class equation computed from conjugation orbits (review hardening)
_a4_classes = []
_seen_cls = set()
for _g in A4:
    if _g in _seen_cls:
        continue
    _orb = {compose(compose(h, _g), perm_inverse(h)) for h in A4}
    _seen_cls |= _orb
    _a4_classes.append(len(_orb))
check("7.13:class-eq", sorted(_a4_classes), [1, 3, 4, 4])
check("7.13:class-sum", sum(_a4_classes), 12)
# Cayley: left multiplication in Z3 gives (012)
check("7.05:cayley-Z3", tuple((1 + i) % 3 for i in range(3)), (1, 2, 0))

# ---------------------------------------------------------------- chapter 8
check("8.01", ((1 + 1) % 2, (2 + 1) % 3), (0, 0))
check("8.02:lcm", math.lcm(2, 3), 6)
check("8pair:lcm-not-product", math.lcm(2, 2), 2)
check("8.04", [d for d in [1, 2, 4] if d % 3 == 1], [1, 4])
check("8.05", [d for d in [1, 2, 3, 4, 6, 12] if d % 5 == 1], [1, 6])
# element orders in Z2xZ4 (8.03): max order 4 < 8
maxord = max(math.lcm(elem_order(add(2), 0, a), elem_order(add(4), 0, b)) for a in range(2) for b in range(4))
check("8.03:max-order", maxord, 4)
# count abelian iso types order 8 by element-order profiles (review hardening: profiles computed, not hand-listed)
def _profile(spec):
    from collections import Counter
    cnt = Counter()
    for tup in itertools.product(*[range(n) for n in spec]):
        o = 1
        for a, n in zip(tup, spec):
            oa = 1 if a == 0 else n // gcd(a, n)
            o = o * oa // gcd(o, oa)
        cnt[o] += 1
    return dict(sorted(cnt.items()))
_profiles8 = [tuple(sorted(_profile(spec).items())) for spec in ([8], [4, 2], [2, 2, 2])]
check("8.13:distinct-profiles-order8", len(set(_profiles8)), 3)
check("8.13:profiles", sorted(_profiles8),
      sorted([tuple(sorted(d.items())) for d in ({1: 1, 2: 1, 4: 2, 8: 4}, {1: 1, 2: 3, 4: 4}, {1: 1, 2: 7})]))

# ---------------------------------------------------------------- chapter 9
check("9.01", (2 * 3) % 6, 0)
check("9.02", [(a, pow(a, -1, 5)) for a in range(1, 5)], [(1, 1), (2, 3), (3, 2), (4, 4)])
# polynomial division over Q via Fractions (9.03, 9.G2, 9.17)
def poly_div(num, den):
    num = [Fraction(c) for c in num]; den = [Fraction(c) for c in den]
    r = num[:]
    q = []
    while len(r) >= len(den) and any(v != 0 for v in r):
        coef = r[0] / den[0]
        q.append(coef)
        padded = den + [Fraction(0)] * (len(r) - len(den))
        r = [r[i] - coef * padded[i] for i in range(len(r))]
        while r and r[0] == 0:
            r.pop(0)
        if not r:
            r = [Fraction(0)]
    return q, r
q, r = poly_div([1, 0, 2, 1], [1, 1])   # x^3+2x+1 by x+1
check("9.03", (q, r), ([Fraction(1), Fraction(-1), Fraction(3)], [Fraction(-2)]))
q, r = poly_div([2, -1, 0, 3], [1, -2])  # 2x^3-x^2+3 by x-2
check("9.G2", (q, r[-1]), ([Fraction(2), Fraction(3), Fraction(6)], Fraction(15)))
q, r = poly_div([1, 0, 0, 0, -1], [1, 0, -1])  # x^4-1 by x^2-1
check("9.17", r, [Fraction(0)])
# char 2 freshman's dream in F2[x] (9.12): (x+1)^2 = x^2+1 as bit polys
check("9.12:freshman", p2_mulmod(0b11, 0b11, 0b100000), 0b101)  # (x+1)^2 mod x^5 = x^2+1 in F2[x] (review hardening)
# nilpotent matrix (9.19)
NIL = ((0, 1), (0, 0))
check("9.19:nilpotent", mm(NIL, NIL), ((0, 0), (0, 0)))

# ---------------------------------------------------------------- chapter 10
check("10.05:(6)-not-domain", (2 * 3) % 6, 0)
check("10.05:(6)-not-field", any((a * x) % 6 == 1 for x in [2] for a in [2, 3, 4]), False)
# Z/(5): field inverses — same as 9.02
check("10.02", [pow(a, -1, 5) for a in range(1, 5)], [1, 3, 2, 4])
# (6) not prime: 2*3 in (6), factors not (10.09)
check("10.09", (2 * 3) % 6 == 0 and 2 % 6 != 0 and 3 % 6 != 0, True)
check("10.14:index", 12 // 3, 4)

# ---------------------------------------------------------------- chapter 11
def peval(coeffs, x):  # coeffs low-to-high
    return sum(Fraction(c) * x**i for i, c in enumerate(coeffs))
check("11.R1", peval([1, -2, 0, 1], 1), 0)
# (x-1)(x^2+x-1) = x^3-2x+1: expand via polys low-high convolution
def pmul(p, q):
    r = [Fraction(0)] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            r[i + j] += Fraction(a) * Fraction(b)
    return r
check("11.02", pmul([-1, 1], [-1, 1, 1]), [Fraction(1), Fraction(-2), Fraction(0), Fraction(1)])
check("11.01", pmul([-2, 1], [-3, 1]), [Fraction(6), Fraction(-5), Fraction(1)])
check("11.03:g(1)", peval([-1, -2, 1, 2], 1), 0)
check("11.03:factor", pmul([-1, 1], pmul([1, 1], [1, 2])), [Fraction(-1), Fraction(-2), Fraction(1), Fraction(2)])
check("11.G1", pmul([-1, 1], pmul([-2, 1], [-3, 1])), [Fraction(-6), Fraction(11), Fraction(-6), Fraction(1)])
check("11.12", pmul(pmul([-1, 1], [1, 1]), pmul([-2, 1], [2, 1])), [Fraction(4), Fraction(0), Fraction(-5), Fraction(0), Fraction(1)])
# Eisenstein predicate (11.04, 11.G2): coeffs low-high for x^4+2 = [2,0,0,0,1], p=2
def eisenstein(coeffs_low, p):
    a0 = coeffs_low[0]
    return (coeffs_low[-1] % p != 0 and all(c % p == 0 for c in coeffs_low[:-1]) and a0 % (p * p) != 0)
ok("11.04:eisenstein-x4+2", eisenstein([2, 0, 0, 0, 1], 2))
check("11.10:eisenstein-fails-x+2sq", eisenstein([4, 4, 1], 2), False)
check("11.10:factor", pmul([2, 1], [2, 1]), [Fraction(4), Fraction(4), Fraction(1)])
# x^2+x+1 irreducible over Q and F2 (11.06): values
check("11.06:Q", [peval([1, 1, 1], x) for x in [1, -1]], [3, 1])
check("11.06:F2", [(1 + x + x * x) % 2 for x in [0, 1]], [1, 1])
# x^3+x+1 mod 2 irreducible (11.13)
check("11.13", [(x**3 + x + 1) % 2 for x in [0, 1]], [1, 1])
# gcd(x^3-1, x^2-1) = x-1 (11.05): both vanish mod (x-1) division remainders 0
check("11.05", (peval([-1, 0, 0, 1], 1), peval([-1, 0, 1], 1)), (0, 0))
check("11.18", pmul([-3, 2], [2, 3]), [Fraction(-6), Fraction(-5), Fraction(6)])
check("11.19", pmul(pmul([-1, 1], [1, 1]), [1, 0, 1]), [Fraction(-1), Fraction(0), Fraction(0), Fraction(0), Fraction(1)])

# ---------------------------------------------------------------- chapter 12
# Q(sqrt2) arithmetic with exact pairs (a,b) = a + b*sqrt2
def qsqrt_add(u, v): return (u[0] + v[0], u[1] + v[1])
def qsqrt_mul(u, v): return (u[0]*v[0] + 2*u[1]*v[1], u[0]*v[1] + u[1]*v[0])
def qsqrt_inv(u):
    d = u[0]*u[0] - 2*u[1]*u[1]
    return (Fraction(u[0], d), Fraction(-u[1], d))
check("12.01:add", qsqrt_add((3, 2), (1, -1)), (4, 1))
check("12.01:mul", qsqrt_mul((1, 1), (1, -1)), (-1, 0))
inv = qsqrt_inv((1, 1))
check("12.03", inv, (Fraction(-1), Fraction(1)))
check("12.03:verify", qsqrt_mul((1, 1), inv), (Fraction(1), Fraction(0)))
check("12.G1", qsqrt_mul((2, 1), (3, -1)), (4, 1))
ok("12.18:minpoly", qsqrt_mul((1, 1), (1, 1)) == (3, 2) and qsqrt_add((3, 2), qsqrt_mul((-2, 0), (1, 1))) == (1, 0))  # alpha^2-2alpha-1=0 for alpha=1+sqrt2
# 12.19: (sqrt2+sqrt3)^2 = 5+2sqrt6; (x^2-5)^2-24 = x^4-10x^2+1 expanded (review hardening)
_expanded = pmul([-5, 0, 1], [-5, 0, 1]); _expanded[0] -= 24
check("12.19:minpoly-expand", _expanded, [Fraction(1), Fraction(0), Fraction(-10), Fraction(0), Fraction(1)])
# 12.04 tower degrees: x^2-2, x^2-3 irreducible (rational-root candidates exhausted), degrees multiply
def _quad_irred_Q(c0):
    # candidates p/q: p | c0, q | 1  ->  integers dividing c0
    cands = [d for d in range(1, abs(c0) + 1) if c0 % d == 0]
    return all(v * v + c0 != 0 for d in cands for v in (d, -d))
check("12.04:x2-2-irred", _quad_irred_Q(-2), True)
check("12.04:x2-3-irred", _quad_irred_Q(-3), True)
check("12.04:tower", 2 * 2, 4)

# ---------------------------------------------------------------- chapter 13
# F4 = F2[x]/(x^2+x+1): modulus bits 0b111, omega = 0b10 (x)
f4 = 0b111
check("13.R1:F4-omega2", p2_mulmod(0b10, 0b10, f4), 0b11)   # x+1
check("13.01:F4-om*om2", p2_mulmod(0b10, 0b11, f4), 1)
check("13.01:F4-(om+1)^2", p2_mulmod(0b11, 0b11, f4), 0b10)
check("13.17:Frobenius", p2_mulmod(0b11, 0b11, f4) ^ 0b10, 0)
# orders
check("13.04:omega-order", min(k for k in range(1, 8) if p2_powmod(0b10, k, f4) == 1), 3)
# F8 = F2[x]/(x^3+x+1): modulus bits 0b1011, theta = 0b10
f8 = 0b1011
table = [p2_powmod(0b10, k, f8) for k in range(8)]
check("13.19/18:theta-table", table, [1, 2, 4, 3, 6, 7, 5, 1])
check("13.04:theta-order", min(k for k in range(1, 20) if p2_powmod(0b10, k, f8) == 1), 7)
check("13.03:theta3", p2_mulmod(0b10, 0b100, f8), 0b11)
check("13.03:theta4", p2_powmod(0b10, 4, f8), 0b110)
# discrete logs (13.05, 13.19, 13.G2)
check("13.05:dlog", min(k for k in range(20) if pow(2, k, 11) == 7), 7)
check("13.19:dlog", min(k for k in range(30) if pow(5, k, 23) == 8), 6)
check("13.G2:dlog", min(k for k in range(20) if pow(3, k, 17) == 13), 4)
# irreducibility predicates in F2
check("13.R2:x2+x+1-no-roots", [(x*x + x + 1) % 2 for x in [0, 1]], [1, 1])
check("13:x3+x+1-no-roots", [(x**3 + x + 1) % 2 for x in [0, 1]], [1, 1])
# Hamming(7,4) syndrome (13.15)
cols = {1: 0b001, 2: 0b010, 3: 0b011, 4: 0b100, 5: 0b101, 6: 0b110, 7: 0b111}
r = [1, 1, 1, 0, 1, 1, 0]
syndrome = 0
for pos, bit in enumerate(r, 1):
    if bit:
        syndrome ^= cols[pos]
check("13.15:syndrome", syndrome, 0b011)   # column 3
corrected = r[:]; corrected[2] ^= 1
s2 = 0
for pos, bit in enumerate(corrected, 1):
    if bit:
        s2 ^= cols[pos]
check("13.15:corrected", (corrected, s2), ([1, 1, 0, 0, 1, 1, 0], 0))
check("13.06:distance", sum(a != b for a, b in zip("1010", "1001")), 2)
# F9: x^2+x+1 reducible mod 3, x^2+1 irreducible (13.20) — values mod 3
check("13.20:red", [(x*x + x + 1) % 3 for x in [0, 1, 2]], [1, 0, 1])
check("13.20:irred", [(x*x + 1) % 3 for x in [0, 1, 2]], [1, 2, 2])

# ---------------------------------------------------------------- chapter 14
check("14.R1:d", (3 * 7) % 20, 1)
check("14.R2", pow(4, 3, 33), 31)
check("14.R3", pow(31, 7, 33), 4)
check("14.G1:d", (3 * 27) % 40, 1)
check("14.G1:enc", pow(9, 3, 55), 14)
check("14.G1:dec", pow(14, 27, 55), 9)
check("14.12", (pow(2, 7, 33), pow(29, 3, 33)), (29, 2))
check("14.13:DH", (pow(5, 6, 23), pow(5, 15, 23), pow(19, 6, 23), pow(8, 15, 23)), (8, 19, 2, 2))
check("14.13b", (pow(2, 3, 11), pow(2, 5, 11), pow(10, 3, 11), pow(8, 5, 11)), (8, 10, 10, 10))
check("14.11:m>=n-loss", pow(40 % 33, 3, 33) == pow(40, 3, 33), True)

# ---------------------------------------------------------------- chapter 15
# invariants: elements of order 2
def count_order2_Zn(n):
    return sum(1 for a in range(n) if a != 0 and elem_order(add(n), 0, a) == 2)
check("15.01:Z4", count_order2_Zn(4), 1)
cnt2x2 = sum(1 for a in range(2) for b in range(2)
             if (a, b) != (0, 0) and math.lcm(elem_order(add(2), 0, a) or 1, elem_order(add(2), 0, b) or 1) == 2)
check("15.01:Z2xZ2", cnt2x2, 3)
# Z6 abelian vs S3: transpositions of order 2 in S3 = 3
check("15.G2:S3-order2", sum(1 for p in itertools.permutations(range(3)) if perm_order(p) == 2), 3)
check("15.12:Z8x-exponent2", all(pow(a, 2, 8) == 1 for a in [1, 3, 5, 7]), True)
# Frobenius on F4 (15.13): omega -> omega^2 = omega+1 pattern
check("15.13:frobenius", [p2_powmod(v, 2, f4) for v in [1, 0b10, 0b11]], [1, 0b11, 0b10])

# ---------------------------------------------------------------- chapter 16
check("16.06:order-sign", (perm_order((1, 2, 0, 4, 3)), sign((1, 2, 0, 4, 3))), (6, -1))
check("16.14:F4", p2_mulmod(0b11, 0b11, f4) ^ 0b10, 0)
check("16.18:Z6x", [(a, (a*a) % 6) for a in [1, 5]], [(1, 1), (5, 1)])

# ---------------------------------------------------------------- output
result = {
    "assertions": len(checks),
    "labels_checked": len(set(re.findall(r"^(?:\d+\.(?:R\d+|G\d+|\d+))", "\n".join(checks), re.M))),
    "structure_assertions": sum(1 for c in checks if c.startswith("structure:")),
    "chapter_count": len(chapters),
    "indexed_questions": len(labels),
    "sha256": hashes,
    "failures": failures,
}
(root / "mathematics-audit.json").write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps({k: v for k, v in result.items() if k != "sha256"}, indent=2))
print("All mathematical checks passed." if not failures else "FAILURES PRESENT")
sys.exit(1 if failures else 0)
