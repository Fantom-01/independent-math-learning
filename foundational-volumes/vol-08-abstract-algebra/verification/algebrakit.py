#!/usr/bin/env python3
"""Finite-structure brute-force helpers for independent review of Volume 8.

Dependency-light: standard library only, plus SymPy for polynomial-over-F_p
work (already required by mathkit.py). Every helper *computes* from the
operation tables / maps supplied by the reviewer; nothing here reads the
book's printed answers. Conventions (permutation composition, ring axioms
checked) are documented per function — the reviewer must match them to the
book's stated conventions before use.

Permutation convention: a permutation of {0,...,n-1} is a tuple p with
p[i] = image of i. compose(p, q) = "p after q": compose(p,q)[i] = p[q[i]].
If the book uses the opposite convention, restate its products in terms of
this compose() (or swap arguments) — never mix conventions inside one check.

Run directly for a self-test:  python algebrakit.py
"""
from __future__ import annotations

import math
from itertools import permutations

import sympy as sp


# --------------------------------------------------------------------------
# Finite groups / rings / fields by brute force
# --------------------------------------------------------------------------
def check_group(elements, op, identity=None):
    """Verify group axioms over all elements. Returns a report dict.

    op(a, b) must return an element of `elements` for closed pairs; a result
    outside the set is recorded as a closure failure (not an exception).
    `identity`, if given, is tested; otherwise candidates are searched.
    Report keys: closure, associative, identity, inverses, abelian,
    failures (list of (kind, witness)), identity_element, inverses_map.
    """
    elems = list(elements)
    eset = set(elems)
    failures = []

    def apply(a, b):
        try:
            r = op(a, b)
        except Exception as exc:  # keep going: record and continue
            failures.append(("operation-error", (a, b, repr(exc))))
            return None
        return r

    closure = True
    for a in elems:
        for b in elems:
            r = apply(a, b)
            if r not in eset:
                closure = False
                failures.append(("closure", (a, b, r)))

    associative = True
    for a in elems:
        for b in elems:
            ab = apply(a, b)
            if ab not in eset:
                continue
            for c in elems:
                left = apply(ab, c)
                bc = apply(b, c)
                right = apply(a, bc) if bc in eset else None
                if left != right:
                    associative = False
                    failures.append(("associativity", (a, b, c, left, right)))
                    break
            if not associative:
                break

    # identity: explicit candidate or search for a two-sided identity
    ident = identity
    if ident is None:
        for cand in elems:
            if all(apply(cand, a) == a and apply(a, cand) == a for a in elems):
                ident = cand
                break
    identity_ok = ident is not None and ident in eset and all(
        apply(ident, a) == a and apply(a, ident) == a for a in elems)
    if not identity_ok:
        failures.append(("identity", ident))

    inverses = {}
    inverses_ok = ident is not None
    if ident is not None:
        for a in elems:
            inv = next((b for b in elems
                        if apply(a, b) == ident and apply(b, a) == ident), None)
            inverses[a] = inv
            if inv is None:
                inverses_ok = False
                failures.append(("inverse", a))

    abelian = all(apply(a, b) == apply(b, a) for a in elems for b in elems)
    is_group = closure and associative and identity_ok and inverses_ok
    return {
        "is_group": is_group,
        "closure": closure,
        "associative": associative,
        "identity_ok": identity_ok,
        "inverses_ok": inverses_ok,
        "abelian": abelian,
        "identity_element": ident,
        "inverses": inverses,
        "failures": failures[:50],
        "failure_count": len(failures),
    }


def check_ring(elements, add, mul, zero=None, one=None, commutative_mul=None):
    """Verify ring axioms by brute force. Returns a report dict.

    Checks: (R,+) abelian group; multiplication associative; distributivity
    both sides; 0*a = a*0 = 0. `commutative_mul` is reported, and required
    only when the caller passes commutative_mul=True (book convention:
    state whether its "ring" demands commutativity and 1).
    one/zero_divisors/integral_domain/field flags are reported separately so
    the reviewer can match them to the book's definitions.
    """
    elems = list(elements)
    additive = check_group(elems, add, identity=zero)
    z = additive["identity_element"] if zero is None else zero

    def apply(f, a, b):
        try:
            return f(a, b)
        except Exception:
            return None

    mul_assoc = True
    distrib = True
    zero_absorb = True
    comm = True
    for a in elems:
        for b in elems:
            if apply(mul, a, b) != apply(mul, b, a):
                comm = False
            for c in elems:
                if apply(mul, apply(mul, a, b), c) != apply(mul, a, apply(mul, b, c)):
                    mul_assoc = False
                if apply(mul, a, apply(add, b, c)) != apply(add, apply(mul, a, b), apply(mul, a, c)):
                    distrib = False
                if apply(mul, apply(add, a, b), c) != apply(add, apply(mul, a, c), apply(mul, b, c)):
                    distrib = False
        if z is not None and (apply(mul, z, a) != z or apply(mul, a, z) != z):
            zero_absorb = False

    has_one = False
    one_el = None
    if z is not None:
        for cand in elems:
            if cand != z and all(apply(mul, cand, a) == a and apply(mul, a, cand) == a
                                  for a in elems):
                has_one, one_el = True, cand
                break

    zero_divisors = []
    if z is not None:
        for a in elems:
            if a == z:
                continue
            for b in elems:
                if b != z and apply(mul, a, b) == z:
                    zero_divisors.append((a, b))

    multiplicative_group = False
    if has_one and z is not None:
        nonzero = [a for a in elems if a != z]
        rep = check_group(nonzero,
                          lambda a, b: apply(mul, a, b), identity=one_el)
        multiplicative_group = bool(rep["is_group"])

    is_ring = bool(additive["is_group"] and mul_assoc and distrib and zero_absorb)
    if commutative_mul:
        is_ring = is_ring and comm
    return {
        "is_ring": is_ring,
        "additive_group": additive["is_group"],
        "mul_associative": mul_assoc,
        "distributive": distrib,
        "zero_absorbs": zero_absorb,
        "mul_commutative": comm,
        "has_one": has_one,
        "one_element": one_el,
        "zero": z,
        "zero_divisors": zero_divisors,
        "integral_domain": bool(is_ring and comm and has_one and not zero_divisors),
        "multiplicative_group_nonzero": multiplicative_group,
        "is_field": bool(is_ring and comm and has_one and z is not None
                         and one_el != z and multiplicative_group),
        "additive_failures": additive["failure_count"],
    }


# --------------------------------------------------------------------------
# Permutations (tuple convention: p[i] = image of i, 0-based)
# --------------------------------------------------------------------------
def compose(p, q):
    """p after q: (p∘q)[i] = p[q[i]]."""
    return tuple(p[q[i]] for i in range(len(q)))


def inv_perm(p):
    inv = [0] * len(p)
    for i, v in enumerate(p):
        inv[v] = i
    return tuple(inv)


def identity_perm(n):
    return tuple(range(n))


def cycle_lengths(p):
    """Lengths of disjoint cycles of p, fixed points included as 1s."""
    n = len(p)
    seen = [False] * n
    lengths = []
    for i in range(n):
        if seen[i]:
            continue
        j, length = i, 0
        while not seen[j]:
            seen[j] = True
            j = p[j]
            length += 1
        lengths.append(length)
    return sorted(lengths, reverse=True)


def cycle_decomposition(p):
    """Disjoint cycles as lists of 0-based points, 1-cycles omitted."""
    n = len(p)
    seen = [False] * n
    cycles = []
    for i in range(n):
        if seen[i] or p[i] == i:
            seen[i] = True
            continue
        cyc, j = [], i
        while not seen[j]:
            seen[j] = True
            cyc.append(j)
            j = p[j]
        cycles.append(cyc)
    return cycles


def perm_order(p):
    order = 1
    for length in cycle_lengths(p):
        order = order * length // math.gcd(order, length)
    return order


def perm_parity(p):
    """+1 even, -1 odd: (-1)^(n - #cycles incl. fixed points)."""
    n_cycles = len(cycle_lengths(p))
    return -1 if (len(p) - n_cycles) % 2 else 1


def perm_sign_by_inversions(p):
    """Independent parity route (one-line notation inversion count)."""
    inv = sum(1 for i in range(len(p)) for j in range(i + 1, len(p)) if p[i] > p[j])
    return -1 if inv % 2 else 1


def all_permutations(n):
    return list(permutations(range(n)))


def subgroup_generated(generators, elements, op, identity):
    """Closure of generators under op and inverses (BFS); elements = group."""
    elems = list(elements)
    eset = set(elems)

    def inv(a):
        return next(b for b in elems if op(a, b) == identity and op(b, a) == identity)

    H = set(generators) | {identity}
    changed = True
    while changed:
        changed = False
        for a in list(H):
            for cand in (inv(a),):
                if cand not in H:
                    H.add(cand)
                    changed = True
            for b in list(H):
                r = op(a, b)
                if r in eset and r not in H:
                    H.add(r)
                    changed = True
    return H


def is_subgroup(H, elements, op, identity):
    H = set(H)
    if identity not in H or not H:
        return False
    rep = check_group(list(H), op, identity=identity)
    return bool(rep["is_group"]) and \
        all(op(a, b) in H for a in H for b in H)


def left_cosets(elements, H, op):
    """Left cosets aH as a list of frozensets, in order of first appearance."""
    H = set(H)
    cosets, seen = [], set()
    for a in elements:
        coset = frozenset(op(a, h) for h in H)
        if coset not in seen:
            seen.add(coset)
            cosets.append(coset)
    return cosets


def is_normal(H, elements, op, identity):
    """aHa^-1 = H for all a (checked elementwise: a h a^-1 in H)."""
    H = set(H)
    elems = list(elements)
    inv = {a: next(b for b in elems if op(a, b) == identity and op(b, a) == identity)
           for a in elems}
    return all(op(op(a, h), inv[a]) in H for a in elems for h in H)


def check_homomorphism(domain, codomain, f, op_domain, op_codomain):
    """f: domain -> codomain. Returns (ok, counterexample or None)."""
    for a in domain:
        for b in domain:
            if f(op_domain(a, b)) != op_codomain(f(a), f(b)):
                return False, (a, b, f(op_domain(a, b)), op_codomain(f(a), f(b)))
    return True, None


def orbit_stabiliser_check(elements, points, act, point):
    """act(g, x). Returns dict with orbit, stabiliser, sizes, product_ok."""
    orbit = {act(g, point) for g in elements}
    stabiliser = {g for g in elements if act(g, point) == point}
    return {
        "orbit": orbit,
        "stabiliser": stabiliser,
        "orbit_size": len(orbit),
        "stabiliser_size": len(stabiliser),
        "group_size": len(list(elements)),
        "product_ok": len(list(elements)) == len(orbit) * len(stabiliser),
    }


# --------------------------------------------------------------------------
# Polynomials mod p, finite fields, RSA (toy-scale, for checking examples)
# --------------------------------------------------------------------------
def is_irreducible_mod_p(expr, symbol, p):
    flag = sp.Poly(expr, symbol, modulus=int(p)).is_irreducible
    return bool(flag() if callable(flag) else flag)


def factor_mod_p(expr, symbol, p):
    return sp.factor(expr, modulus=int(p))


def poly_degree_over(expr, symbol):
    return sp.Poly(expr, symbol).degree()


def rsa_check(p, q, e, messages=None):
    """Toy RSA arithmetic check. Returns dict; no security claim whatsoever.

    Validates: p, q prime; gcd(e, phi)=1; d = e^-1 mod phi exists;
    enc/dec round-trip on `messages` (default: all residues mod n if n<=500).
    """
    p, q, e = int(p), int(q), int(e)
    n = p * q
    phi = (p - 1) * (q - 1)
    g = math.gcd(e, phi)
    report = {"n": n, "phi": phi, "gcd_e_phi": g, "e_coprime": g == 1,
              "p_prime": bool(sp.isprime(p)), "q_prime": bool(sp.isprime(q)),
              "distinct_primes": (p != q and bool(sp.isprime(p)) and bool(sp.isprime(q)))}
    if g == 1:
        d = pow(e, -1, phi)
        report["d"] = d
        report["ed_mod_phi"] = (e * d) % phi
        msgs = list(range(n)) if messages is None and n <= 500 else list(messages or [])
        bad = [m for m in msgs if pow(pow(m, e, n), d, n) != m % n]
        report["roundtrip_checked"] = len(msgs)
        report["roundtrip_failures"] = bad[:20]
        report["roundtrip_ok"] = not bad
    else:
        report["d"] = None
        report["roundtrip_ok"] = False
    return report


# --------------------------------------------------------------------------
# Self-test
# --------------------------------------------------------------------------
def _selftest() -> int:
    checks = []

    def expect(name, cond):
        checks.append((name, bool(cond)))

    # S3 nonabelian, group axioms by brute force
    s3 = all_permutations(3)
    rep = check_group(s3, compose)
    expect("S3 is group", rep["is_group"])
    expect("S3 nonabelian", not rep["abelian"])
    expect("S3 order 6", len(s3) == 6)

    # parity: (12) odd, (12)(34) even, two routes agree on all of S4
    t12 = (1, 0, 2)
    expect("(12) odd", perm_parity(t12) == -1)
    double = (1, 0, 3, 2)
    expect("(12)(34) even", perm_parity(double) == 1)
    expect("parity routes agree S4",
           all(perm_parity(p) == perm_sign_by_inversions(p) for p in all_permutations(4)))

    # order of (123)(45) in S5 = lcm(3,2) = 6 ; inverse reverses
    p = (1, 2, 0, 4, 3)
    expect("order lcm", perm_order(p) == 6)
    expect("p * p^-1 = e", compose(p, inv_perm(p)) == identity_perm(5))

    # Z6 additive group; Z6 ring is not a field (2*3=0); F5 is a field; F4 quotient check below
    z6 = list(range(6))
    add6 = lambda a, b: (a + b) % 6
    mul6 = lambda a, b: (a * b) % 6
    expect("Z6 additive group", check_group(z6, add6)["is_group"])
    r6 = check_ring(z6, add6, mul6)
    expect("Z6 not field, has zero divisors",
           r6["is_ring"] and not r6["is_field"] and (2, 3) in r6["zero_divisors"])
    r5 = check_ring(list(range(5)), lambda a, b: (a + b) % 5, lambda a, b: (a * b) % 5)
    expect("F5 is field", r5["is_field"] and r5["integral_domain"])

    # cosets of {0,2,4} in Z6: index 2, normal (abelian)
    H = {0, 2, 4}
    expect("2H subgroup Z6", is_subgroup(H, z6, add6, 0))
    expect("cosets partition", sorted(sum((len(c) for c in left_cosets(z6, H, add6)), 0) for _ in [0]) == [6])
    expect("abelian => normal", is_normal(H, z6, add6, 0))

    # homomorphism Z -> Z6 reduction, and a non-homomorphism control
    ok, _ = check_homomorphism(range(-6, 7), z6, lambda a: a % 6,
                               lambda a, b: a + b, add6)
    expect("reduction hom", ok)
    bad_ok, _ = check_homomorphism(z6, z6, lambda a: (a * a) % 6, add6, add6)
    expect("squaring not additive hom", not bad_ok)

    # orbit-stabiliser: S3 acting on points, point 0: orbit 3, stabiliser 2
    rep_os = orbit_stabiliser_check(s3, [0, 1, 2], lambda g, x: g[x], 0)
    expect("orbit-stab S3", rep_os["product_ok"] and rep_os["orbit_size"] == 3
           and rep_os["stabiliser_size"] == 2)

    # irreducibility mod p: x^2+x+1 irred over F2; x^2+1 reducible over F5 (root 2,3)
    x = sp.symbols("x")
    expect("x^2+x+1 irred F2", is_irreducible_mod_p(x**2 + x + 1, x, 2))
    expect("x^2+1 reducible F5", not is_irreducible_mod_p(x**2 + 1, x, 5))
    expect("x^2+1 irred F3? no roots mod3 -> irred",
           is_irreducible_mod_p(x**2 + 1, x, 3))

    # RSA toy: p=5,q=11,e=3 -> phi=40, d=27, round-trip all residues mod 55
    rsa = rsa_check(5, 11, 3)
    expect("RSA toy round-trip", rsa["roundtrip_ok"] and rsa["e_coprime"])
    expect("RSA rejects non-coprime e", not rsa_check(5, 11, 2)["e_coprime"])

    # Lagrange-converse control: A4 has no subgroup of order 6 (brute force subsets)
    a4 = [p for p in all_permutations(4) if perm_parity(p) == 1]
    expect("|A4|=12", len(a4) == 12)
    from itertools import combinations
    has_order6 = any(is_subgroup(set(S), a4, compose, identity_perm(4))
                     for S in combinations(a4, 6))
    expect("A4 no subgroup order 6 (converse fails)", not has_order6)

    failed = [n for n, ok in checks if not ok]
    print({"tool": "algebrakit.py self-test", "checks": len(checks),
           "passed": len(checks) - len(failed), "failed": failed})
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(_selftest())
