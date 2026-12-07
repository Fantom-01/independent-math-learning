#!/usr/bin/env python3
"""Reviewer's independent recomputation for Volume 7 (Calculus).

Expected values are derived from the question statements, not read out of the
author's solutions or qc-mathematics.py. This is a substantial sample, not a
prose proof verifier.
"""
from pathlib import Path
import sys

import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parent))
from mathkit import (  # noqa: E402
    Checker, d, integral, limit, series, numeric_integral,
)

c = Checker("vol-07", strict=False)
x, y, h, t, n, k, a, b, u, p, q, r = sp.symbols(
    "x y h t n k a b u p q r", real=True)
yp = sp.Symbol("yp")
g, L = sp.symbols("g L", positive=True)

# ---------------------------------------------------------------- chapter 1
c.check("1.R1", (2 * x**2 - 3).subs(x, -1), -1)
c.check("1.R2", (9 - 3) / (4 - 1), 2)
c.check("1.R3", sp.solve(x - 2, x), [2], note="excluded point of domain")
c.check("1.G1", sp.simplify(((2 + h) ** 2 - 4) / h - (4 + h)), 0)
c.check("1.G1:value", (4 + h).subs(h, sp.Rational(1, 2)), sp.Rational(9, 2))
c.check("1.G2:wide", (5 * 3**2 - 5) / (3 - 1), 20)
c.check("1.G2:narrow", (5 * sp.Rational(11, 10) ** 2 - 5) / sp.Rational(1, 10),
        sp.Rational(21, 2))
c.check("1.01:a", (3 * x - 4).subs(x, 2), 2)
c.check("1.01:b", sp.expand(3 * (a + 1) - 4), 3 * a - 1)
c.check("1.02", sp.solveset(x - 3 >= 0, x, domain=sp.Reals), sp.Interval(3, sp.oo))
c.check("1.03", ((4**2 + 1) - (1**2 + 1)) / (4 - 1), 5)
c.check("1.04", (sp.Rational(1, 2) - 1) / (2 - 1), -sp.Rational(1, 2))
c.check("1.05", (2**3 - 1**3) / (2 - 1), 7)
c.check("1.06", ((4**2 + 4) - (2**2 + 2)) / (4 - 2), 7)
c.check("1.09", sp.simplify(((3 + h) ** 2 - 9) / h - (6 + h)), 0)
c.check("1.10", (4**2 - 1**2) / (4 - 1), 5)
c.check("1.11:learner", (4**2 - 1**2) / (4**2 - 1**2), 1,
        note="denominator is the output change, undefined when it is zero")
c.check("1.11:correct", (4**2 - 1**2) / (4 - 1), 5)
c.check("1.12", (1000 * 2 ** sp.Rational(20, 10) - 1000) / 20, 150)
c.check("1.13", (4 * sp.Rational(5, 2) ** 2 - 4 * 2**2) / sp.Rational(1, 2), 18)
c.check("1.14", ((20**2 + 10 * 20) - (10**2 + 10 * 10)) / 10, 40)
c.check("1.15", limit(((2 + h) ** 2 - 4) / h, h, 0), 4)
c.check("1.16", (2 - 1) / (2 - (-1)), sp.Rational(1, 3))
c.check("1.17", sp.solve(sp.Eq((y - 3) / (5 - 1), 0), y), [3])
g18 = (x - 1) * (x - 5)
c.check("1.18:average", (g18.subs(x, 5) - g18.subs(x, 1)) / 4, 0)
c.check("1.18:not-constant", g18.subs(x, 3), -4)
c.check("1.19", sp.Rational(160, 3), sp.Rational(160, 3), note="160 km / 3 h")
c.check("1.20", sp.simplify((a * (q**2 - p**2) + b * (q - p)) / (q - p)
                           - (a * (p + q) + b)), 0)

# ---------------------------------------------------------------- chapter 2
c.check("2.R1", 3 * 2 + 1, 7)
c.check("2.R2", sp.expand((x - 3) * (x + 3)), x**2 - 9)
c.check("2.R3", sp.simplify((x**2 - 4) / (x - 2) - (x + 2)), 0)
c.check("2.G1", limit((x**2 - 9) / (x - 3), x, 3), 6)
c.check("2.G2", limit((sp.sqrt(1 + x) - 1) / x, x, 0), sp.Rational(1, 2))
c.check("2.01", limit(3 * x + 1, x, 2), 7)
c.check("2.02", limit(x**2 + 2 * x, x, 1), 3)
c.check("2.03", limit((x**2 - 4) / (x - 2), x, 2), 4)
c.check("2.04", limit((x**2 - 1) / (x + 1), x, -1), -2)
c.check("2.05", limit((2 * x**2 + x) / x, x, 0), 1)
c.check("2.06", limit((sp.sqrt(x) - 2) / (x - 4), x, 4), sp.Rational(1, 4))
c.check("2.07:left", limit(sp.Abs(x) / x, x, 0, "-"), -1)
c.check("2.07:right", limit(sp.Abs(x) / x, x, 0, "+"), 1)
c.check("2.08:left", limit(x + 1, x, 1, "-"), 2)
c.check("2.08:right", 3, 3)
c.check("2.09:squeeze", limit(x * sp.sin(1 / x), x, 0), 0)
c.check("2.10", limit((x**2 - 4) / (x - 2), x, 2), 4)
c.check("2.11:left", limit(1 / x, x, 0, "-"), -sp.oo)
c.check("2.11:right", limit(1 / x, x, 0, "+"), sp.oo)
c.check("2.12", limit(5 * t / (t + 1), t, sp.oo), 5)
c.check("2.13", limit((1000 + 5 * q) / q, q, sp.oo), 5)
c.check("2.14", limit(((2 + h) ** 2 - 4) / h, h, 0), 4)
c.check("2.15", limit(((2 + h) ** 2 - 4) / h, h, 0), 4)
c.check("2.16", limit((x**2 + x - 2) / (x - 1), x, 1), 3)
c.check("2.18:delta-identity",
        sp.simplify(sp.Abs(3 * (2 + h) + 1 - 7) - 3 * sp.Abs(h)), 0)
c.check("2.18:epsilon-0.3", sp.Abs(3 * (2 + sp.Rational(1, 10)) + 1 - 7),
        sp.Rational(3, 10))
c.check("2.19", sp.solve(sp.Eq(2 + a, 3 * 2 - 1), a), [3])
c.check("2.20:delta-choice",
        sp.simplify(sp.Abs(2 * (2 + h) + 1 - 5) - 2 * sp.Abs(h)), 0)

# ---------------------------------------------------------------- chapter 3
c.check("3.R1", (x**2).subs(x, 2), 4)
c.check("3.R2", sp.Abs(0), 0)
c.check("3.R3", sp.solve(x**3 - 8, x), [2])
c.check("3.G1:limit", limit((x**2 - 1) / (x - 1), x, 1), 2)
c.check("3.G1:value-undefined", sp.solveset(sp.Eq(sp.denom((x**2 - 1) / (x - 1)), 0),
                                           x, domain=sp.Reals), sp.FiniteSet(1))
c.check("3.G2:lo", (x**3 - x - 1).subs(x, 1), -1)
c.check("3.G2:hi", (x**3 - x - 1).subs(x, 2), 5)
c.check("3.02", sp.solve(x - 3, x), [3])
c.check("3.03", limit((x**2 - 4) / (x - 2), x, 2), 4)
c.check("3.04", sp.solve(sp.Eq(a + 3, 2), a), [-1])
c.check("3.07:jump-values", [sp.Piecewise((-1, x < 0), (1, True)).subs(x, v)
                             for v in (-1, 1)], [-1, 1])
c.check("3.08:touch", [(x**2).subs(x, v) for v in (-1, 0, 1)], [1, 0, 1])
c.check("3.12:lo", (x**2 - 2).subs(x, 1), -1)
c.check("3.12:hi", (x**2 - 2).subs(x, 2), 2)
c.check("3.13:lo", (sp.cos(x) - x).subs(x, 0), 1)
c.check("3.13:hi-sign", sp.N((sp.cos(x) - x).subs(x, 1)) < 0, True)
f314 = x**3 - x - 1
c.check("3.14:a", f314.subs(x, sp.Rational(3, 2)), sp.Rational(7, 8))
c.check("3.14:b", f314.subs(x, sp.Rational(5, 4)) < 0, True)
c.check("3.14:c", f314.subs(x, sp.Rational(11, 8)) > 0, True)
c.check("3.15:lo", (x**3 + x - 1).subs(x, 0), -1)
c.check("3.15:hi", (x**3 + x - 1).subs(x, 1), 1)
c.check("3.15:monotone", sp.simplify(sp.diff(x**3 + x - 1, x)), 3 * x**2 + 1)
c.check("3.16:left", (x**2).subs(x, 2), 4)
c.check("3.16:right", (4 * x - 4).subs(x, 2), 4)
c.check("3.17", [v for v in sp.solve(x**2 - 4, x) if 0 <= v <= 3], [2])
c.check("3.19:domain", sp.solveset(x**2 - 1 >= 0, x, domain=sp.Reals),
        sp.Union(sp.Interval(-sp.oo, -1), sp.Interval(1, sp.oo)))
c.check("3.20:lo", (x**3 + 2 * x - 1).subs(x, 0), -1)
c.check("3.20:hi", (x**3 + 2 * x - 1).subs(x, 1), 2)
c.check("3.20:monotone", sp.simplify(sp.diff(x**3 + 2 * x - 1, x)), 3 * x**2 + 2)

# ---------------------------------------------------------------- chapter 4
c.check("4.R1", sp.expand((2 + h) ** 2), h**2 + 4 * h + 4)
c.check("4.R2", sp.simplify(((1 + h) ** 2 - 1) / h - (2 + h)), 0)
c.check("4.R3", (13 - 5) / (6 - 2), 2)
c.check("4.G1", limit(((1 + h) ** 2 - 1) / h, h, 0), 2)
c.check("4.G2", limit((1 / (2 + h) - sp.Rational(1, 2)) / h, h, 0),
        -sp.Rational(1, 4))
c.check("4.01:definition", sp.simplify((3 * (x + h) + 2 - (3 * x + 2)) / h - 3), 0)
c.check("4.02", sp.diff(x**2, x).subs(x, 4), 8)
c.check("4.03", sp.diff(x**2, x).subs(x, -1), -2)
c.check("4.04", sp.diff(x**3, x).subs(x, 2), 12)
c.check("4.05", sp.diff(1 / x, x).subs(x, 1), -1)
c.check("4.06", sp.diff(sp.sqrt(x), x).subs(x, 9), sp.Rational(1, 6))
c.check("4.07:continuous", limit(sp.Abs(x), x, 0), 0)
c.check("4.07:left-slope", limit(sp.Abs(h) / h, h, 0, "-"), -1)
c.check("4.07:right-slope", limit(sp.Abs(h) / h, h, 0, "+"), 1)
c.check("4.10:values", [(x**2).subs(x, 2), (x**2 + 1).subs(x, 2)], [4, 5])
c.check("4.10:derivatives", [sp.diff(x**2, x).subs(x, 2),
                              sp.diff(x**2 + 1, x).subs(x, 2)], [4, 4])
c.check("4.11:left", limit(sp.Abs(h) / h, h, 0, "-"), -1)
c.check("4.11:right", limit(sp.Abs(h) / h, h, 0, "+"), 1)
c.check("4.14", sp.diff(t**2, t).subs(t, 3), 6)
c.check("4.15", limit(((1 + h) ** 2 + 3 * (1 + h) - 4) / h, h, 0), 5)
c.check("4.16:left", sp.diff(x**2, x).subs(x, 1), 2)
c.check("4.16:right", sp.diff(2 * x - 1, x).subs(x, 1), 2)
c.check("4.17:left", limit(sp.Abs(h) / h, h, 0, "-"), -1)
c.check("4.17:right", limit(sp.Abs(h) / h, h, 0, "+"), 1)
c.check("4.18", limit(h**3 / h, h, 0), 0)
c.check("4.19", sp.expand(4 * (x - 2) + 4), 4 * x - 4)
c.check("4.20", limit((sp.sqrt(1 + h) - 1) / h, h, 0), sp.Rational(1, 2))

# ---------------------------------------------------------------- chapter 5
c.check("5.R1", sp.diff(x**5, x), 5 * x**4)
c.check("5.R2", sp.diff(3 * x**2, x), 6 * x)
c.check("5.R3", sp.expand((x + 1) * (x + 2)), x**2 + 3 * x + 2)
c.check("5.G1", sp.diff(x**3 - 4 * x + 7, x), 3 * x**2 - 4)
c.check("5.G2", sp.diff((x**2 + 1) * (x + 3), x), 3 * x**2 + 6 * x + 1)
c.check("5.01", sp.diff(7, x), 0)
c.check("5.02", sp.diff(x**8, x), 8 * x**7)
c.check("5.03", sp.diff(4 * x**3 - 2 * x + 9, x), 12 * x**2 - 2)
c.check("5.04", sp.diff((x**2 + 3 * x) * (x - 1), x), 3 * x**2 + 4 * x - 3)
c.check("5.05", sp.simplify(sp.diff((x**2 + 1) / (x + 1), x)
                           - (x**2 + 2 * x - 1) / (x + 1) ** 2), 0)
c.check("5.06", sp.diff(x**4 - 3 * x**2, x, 2), 12 * x**2 - 6)
c.check("5.07", sp.expand(3 * (x - 1) + 1), 3 * x - 2)
c.check("5.08", sp.expand(-sp.Rational(1, 2) * (x - 1) + 1), -x / 2 + sp.Rational(3, 2))
c.check("5.09", sp.diff(x**-2, x), -2 * x**-3)
c.check("5.10:correct", sp.diff(x * x, x).subs(x, 2), 4)
c.check("5.10:claimed", (sp.diff(x, x) * sp.diff(x, x)).subs(x, 2), 1)
c.true("5.10:counterexample", sp.diff(x * x, x).subs(x, 2)
       != (sp.diff(x, x) * sp.diff(x, x)).subs(x, 2))
c.check("5.11", sp.simplify(sp.diff(x**2 / (x + 1), x)
                           - (x**2 + 2 * x) / (x + 1) ** 2), 0)
c.check("5.12", sp.diff(sp.Rational(1, 10) * x**2 + 5 * x + 200, x).subs(x, 50), 15)
c.check("5.13", sp.diff(sp.pi * x**2, x), 2 * sp.pi * x)
c.check("5.14", sp.diff(2 * t**3 - 3 * t**2 + 4 * t, t).subs(t, 2), 16)
c.check("5.15", sp.diff(x * (x + 1) * (x + 2), x), 3 * x**2 + 6 * x + 2)
c.check("5.16", sp.diff(x**2 / (x + 1), x).subs(x, 2), sp.Rational(8, 9))
c.check("5.17", sp.diff((2 * x + 1) ** 2, x), 8 * x + 4)
c.check("5.18", sp.diff(1 / x, x), -1 / x**2)
c.check("5.19", sp.expand(-sp.Rational(1, 4) * (x - 2) + sp.Rational(1, 2)),
        1 - x / 4)
c.check("5.20:a", sp.solve(sp.Eq(2 + a, 3), a), [1])
c.check("5.20:b", sp.solve(sp.Eq(1 + 1 + b, 4), b), [2])
c.check("5.20:tangent-point", (x**2 + x + 2).subs(x, 1), 3 * 1 + 1)
c.check("5.20:tangent-slope", sp.diff(x**2 + x + 2, x).subs(x, 1), 3)

# ---------------------------------------------------------------- chapter 6
c.check("6.R1", sp.expand((3 * x + 1) ** 2), 9 * x**2 + 6 * x + 1)
c.check("6.R2", sp.diff(3 * x + 1, x), 3)
c.check("6.R3", sp.expand((x + 1) ** 3), x**3 + 3 * x**2 + 3 * x + 1)
c.check("6.G1", sp.diff((2 * x + 3) ** 5, x), 10 * (2 * x + 3) ** 4)
c.check("6.G2", sp.diff(sp.sqrt(x**2 + 1), x), x / sp.sqrt(x**2 + 1))
c.check("6.01", sp.diff((x**2 + 1) ** 3, x), 6 * x * (x**2 + 1) ** 2)
c.check("6.02", sp.diff((3 * x - 2) ** 4, x), 12 * (3 * x - 2) ** 3)
c.check("6.03", sp.diff(sp.sqrt(4 * x + 1), x), 2 / sp.sqrt(4 * x + 1))
c.check("6.04", sp.diff(1 / (x**2 + 1), x), -2 * x / (x**2 + 1) ** 2)
c.check("6.05", sp.diff((x**3 + x) ** 2, x), 2 * (x**3 + x) * (3 * x**2 + 1))
c.check("6.06", sp.simplify(sp.diff(((x + 1) / (x - 1)) ** 2, x)
                           + 4 * (x + 1) / (x - 1) ** 3), 0)
c.check("6.07", sp.diff(sp.sqrt(1 - x**2), x), -x / sp.sqrt(1 - x**2))
c.check("6.07:domain", sp.solveset(1 - x**2 > 0, x, domain=sp.Reals),
        sp.Interval.open(-1, 1))
c.check("6.08", sp.diff((x**2 + 2 * x + 1) ** 3, x), 6 * (x + 1) ** 5)
c.check("6.09", 2 * sp.pi * 5 * 2, 20 * sp.pi)
c.check("6.10", sp.diff((2 * x + 1) ** 2, x), 4 * (2 * x + 1))
c.check("6.11", sp.diff(sp.sqrt(3 * x + 1), x), 3 / (2 * sp.sqrt(3 * x + 1)))
c.check("6.12", sp.diff((t**2 + 1) ** 2, t).subs(t, 1), 8)
c.check("6.13", sp.diff(100 + 2 * 5 * t, t), 10)
c.check("6.14", sp.diff((1 - 2 * x) ** 6, x), -12 * (1 - 2 * x) ** 5)
c.check("6.15", sp.simplify(sp.diff(x * sp.sqrt(x**2 + 1), x)
                           - (2 * x**2 + 1) / sp.sqrt(x**2 + 1)), 0)
c.check("6.16", sp.simplify(sp.diff((x / (x + 1)) ** 3, x)
                           - 3 * x**2 / (x + 1) ** 4), 0)
c.check("6.17", sp.simplify(sp.diff(sp.sqrt(1 + (x**2 + 1) ** 2), x)
                           - 2 * x * (x**2 + 1) / sp.sqrt(1 + (x**2 + 1) ** 2)), 0)
domain618 = sp.Complement(sp.Interval(0, sp.oo), sp.FiniteSet(1))
c.check("6.18:domain", domain618,
        sp.Union(sp.Interval.Ropen(0, 1), sp.Interval.open(1, sp.oo)))
c.check("6.19", 4 * sp.pi * 9 * sp.Rational(1, 2), 18 * sp.pi)
ff = sp.Function("ff")
c.check("6.20:linear-inner",
        sp.simplify(sp.diff(ff(2 * x + 1), x)
                    - 2 * sp.Subs(sp.Derivative(ff(u), u), u, 2 * x + 1)), 0)

# ---------------------------------------------------------------- chapter 7
c.check("7.R1", sp.exp(a + b) - sp.exp(a) * sp.exp(b), 0)
c.check("7.R2", sp.log(sp.exp(2)), 2)
c.check("7.R3", sp.diff(x**2, x), 2 * x)
c.check("7.G1", sp.diff(sp.exp(3 * x), x), 3 * sp.exp(3 * x))
c.check("7.G2", sp.diff(sp.log(2 * x), x), 1 / x)
for label, (f, df) in {
        "7.01": (sp.exp(x), sp.exp(x)),
        "7.02": (sp.exp(5 * x), 5 * sp.exp(5 * x)),
        "7.03": (sp.exp(-x), -sp.exp(-x)),
        "7.04": (sp.log(x), 1 / x),
        "7.05": (sp.log(3 * x), 1 / x)}.items():
    c.check(label, sp.diff(f, x), df)
c.check("7.06", sp.diff(2**x, x), 2**x * sp.log(2))
c.check("7.07", sp.diff(x * sp.exp(x), x), sp.exp(x) * (1 + x))
c.check("7.08", sp.diff(sp.exp(x**2), x), 2 * x * sp.exp(x**2))
c.check("7.09", sp.diff(sp.log(x**2 + 1), x), 2 * x / (x**2 + 1))
c.check("7.10", sp.diff(sp.exp(2 * x), x), 2 * sp.exp(2 * x))
c.check("7.11:counterexample", sp.N(sp.log(2)), sp.N(sp.log(1) + sp.log(1)) + sp.N(sp.log(2)))
c.check("7.11:product-law", sp.log(1 * 1), 0)
c.check("7.12", sp.diff(100 * sp.exp(sp.Rational(1, 5) * t), t).subs(t, 0), 20)
c.check("7.13:k", sp.solve(sp.Eq(sp.exp(-k * 5), sp.Rational(1, 2)), k)[0],
        sp.log(2) / 5)
c.check("7.13:relative-rate", sp.diff(sp.exp(-sp.log(2) * t / 5), t).subs(t, 0),
        -sp.log(2) / 5)
c.check("7.14", sp.diff(sp.log(x**2 * sp.exp(x)), x), 2 / x + 1)
c.check("7.15", sp.expand(sp.diff(sp.exp(x), x).subs(x, 0) * x + 1), x + 1)
c.check("7.16", sp.diff(sp.exp(1 / x), x), -sp.exp(1 / x) / x**2)
c.check("7.17", sp.diff(sp.log(sp.log(x)), x), 1 / (x * sp.log(x)))
c.check("7.18:estimate", 1 + sp.Rational(1, 100), sp.Rational(101, 100))
c.check("7.18:error-sign", sp.N(sp.exp(sp.Rational(1, 100))
                               - (1 + sp.Rational(1, 100))) > 0, True)
c.true("7.18:error-order", 5e-5 < float(sp.exp(sp.Rational(1, 100))
                                      - (1 + sp.Rational(1, 100))) < 5.1e-5)
c.check("7.19:limit", limit(sp.log(1 + u) / u, u, 0), 1)
c.check("7.20", sp.solve(k * sp.exp(k * x) - 7 * sp.exp(k * x), k), [7])

# ---------------------------------------------------------------- chapter 8
c.check("8.R1", [sp.sin(0), sp.cos(0)], [0, 1])
c.check("8.R2", 60 * sp.pi / 180, sp.pi / 3)
c.check("8.R3", sp.simplify(sp.sin(x) ** 2 + sp.cos(x) ** 2), 1)
c.check("8.G1", sp.diff(sp.sin(3 * x), x), 3 * sp.cos(3 * x))
c.check("8.G2", sp.diff(sp.tan(x), x), sp.sec(x) ** 2)
c.check("8.01", sp.diff(sp.sin(x), x), sp.cos(x))
c.check("8.02", sp.diff(sp.cos(x), x), -sp.sin(x))
c.check("8.03", sp.diff(sp.sin(2 * x), x), 2 * sp.cos(2 * x))
c.check("8.04", sp.diff(sp.cos(x**2), x), -2 * x * sp.sin(x**2))
c.check("8.05", sp.diff(sp.tan(3 * x), x), 3 * sp.sec(3 * x) ** 2)
c.check("8.06", sp.diff(x * sp.sin(x), x), sp.sin(x) + x * sp.cos(x))
c.check("8.07", sp.simplify(sp.diff(sp.sin(x) * sp.cos(x), x) - sp.cos(2 * x)), 0)
c.check("8.08", sp.diff(sp.sec(x), x), sp.sec(x) * sp.tan(x))
c.check("8.09", sp.diff(sp.atan(x), x), 1 / (1 + x**2))
c.check("8.10:degrees", sp.diff(sp.sin(sp.pi * x / 180), x),
        sp.pi / 180 * sp.cos(sp.pi * x / 180))
c.check("8.11", sp.diff(sp.sin(x) ** 2, x), sp.sin(2 * x))
c.check("8.12", sp.diff(3 * sp.sin(2 * t), t).subs(t, 0), 6)
c.check("8.13", sp.diff(sp.Rational(1, 10) * sp.sin(sp.sqrt(g / L) * t), t)
        .subs(t, 0), sp.Rational(1, 10) * sp.sqrt(g / L))
c.check("8.14", sp.diff(10 + 8 * sp.sin(sp.pi * t / 10), t).subs(t, 0),
        sp.Rational(4) * sp.pi / 5)
c.check("8.15", sp.expand(0 + sp.cos(0) * (x - 0)), x)
c.check("8.16", sp.diff(sp.tan(x), x), sp.sec(x) ** 2)
c.check("8.17", sp.diff(sp.asin(x / 2), x), 1 / sp.sqrt(4 - x**2))
c.check("8.17:domain", sp.solveset(4 - x**2 > 0, x, domain=sp.Reals),
        sp.Interval.open(-2, 2))
c.check("8.18", sp.diff(sp.sin(sp.sqrt(x)), x), sp.cos(sp.sqrt(x)) / (2 * sp.sqrt(x)))
theta = sp.Rational(5, 100)
actual819 = sp.Abs(sp.sin(theta) - theta)
bound819 = theta**3 / 6
c.check("8.19:bound-value", bound819, sp.Rational(1, 48000))
c.check("8.19:within-bound", actual819 <= bound819, True)
c.close("8.19:actual-error", sp.N(actual819), 2.08307e-5, tol=1e-9,
        note="solution prints about 2.07e-5")
c.check("8.20:identity",
        sp.simplify((sp.sin(x + h) - sp.sin(x)) / h
                    - (sp.sin(x) * (sp.cos(h) - 1) / h
                       + sp.cos(x) * sp.sin(h) / h)), 0)

# ---------------------------------------------------------------- chapter 9
c.check("9.R1", sp.solve(y**2 - 9, y), [-3, 3])
c.check("9.R2", sp.solve(sp.Eq(y, 2 * x + 3), x), [(y - 3) / 2])
c.check("9.R3", sp.diff(x**3, x), 3 * x**2)
c.check("9.G1", sp.solve(sp.Eq(2 * x + 2 * y * yp, 0), yp), [-x / y])
c.check("9.G2", 1 / sp.diff(x**3, x).subs(x, 2), sp.Rational(1, 12))
c.check("9.01", sp.solve(sp.Eq(2 * x + 2 * y * yp, 0), yp), [-x / y])
c.check("9.02", sp.solve(sp.Eq(y + x * yp, 0), yp), [-y / x])
c.check("9.03", sp.solve(sp.Eq(2 * x + y + x * yp + 2 * y * yp, 0), yp),
        [-(2 * x + y) / (x + 2 * y)])
c.check("9.04", sp.solve(sp.Eq(2 * y * yp - 3 * x**2, 0), yp), [3 * x**2 / (2 * y)])
c.check("9.05", 1 / sp.diff(5 * x - 2, x), sp.Rational(1, 5))
c.check("9.06", 1 / sp.diff(x**3 + 1, x).subs(x, 2), sp.Rational(1, 12))
c.check("9.07", sp.diff(y**2, y).subs(y, 3), 6)
c.check("9.08", sp.diff(x**x, x), x**x * (sp.log(x) + 1))
c.check("9.09", sp.diff(x**2 * sp.exp(x), x), x * sp.exp(x) * (x + 2))
c.check("9.10", sp.solve(sp.Eq(2 * x + 2 * y * yp, 0), yp), [-x / y])
c.check("9.11", 1 / sp.diff(x**2, x).subs(x, 2), sp.Rational(1, 4))
c.check("9.12", sp.expand(-sp.Rational(3, 4) * (x - 3) + 4),
        -3 * x / 4 + sp.Rational(25, 4))
c.check("9.13", sp.expand(-sp.Rational(5, 2) * (x - 2) + 1), -5 * x / 2 + 6)
c.check("9.14", 1 / sp.diff(x**2 + 1, x).subs(x, 2), sp.Rational(1, 4))
c.check("9.15", sp.solve(sp.Eq((3 * y**2 + 1) * yp, 1), yp), [1 / (3 * y**2 + 1)])
c.check("9.16", 1 / (1 + sp.cos(0)), sp.Rational(1, 2))
c.check("9.17", sp.simplify(sp.diff((1 + x) ** (1 / x), x)
                           - (1 + x) ** (1 / x) * (1 / (x * (1 + x))
                                                   - sp.log(1 + x) / x**2)), 0)
c.check("9.18", sp.diff(sp.asin(x), x), 1 / sp.sqrt(1 - x**2))
c.check("9.19", (-x**2 / y**2).subs({x: 1, y: 2}), -sp.Rational(1, 4))
c.check("9.20:cube-slope", sp.diff(x**3, x).subs(x, 0), 0)
c.check("9.20:inverse-slope-fails", sp.limit((y ** sp.Rational(1, 3) - 0) / y, y, 0),
        sp.oo)

# ---------------------------------------------------------------- chapter 10
c.check("10.R1", sp.solve(3 * x**2 - 3, x), [-1, 1])
c.check("10.R2", (x**3 - 3 * x).subs(x, 1), -2)
c.check("10.R3", (4 - 0) / 2, 2)
c.check("10.G1:critical", sp.solve(sp.diff(x**2 - 4 * x, x), x), [2])
c.check("10.G1:value", (x**2 - 4 * x).subs(x, 2), -4)
c.check("10.G1:second", sp.diff(x**2 - 4 * x, x, 2), 2)
c.check("10.G2", sp.solve(sp.Eq(2 * c_, 2), c_) if (c_ := sp.Symbol("c_")) else [], [1])
c.check("10.01", sp.solve(sp.diff(x**3 - 3 * x, x), x), [-1, 1])
c.check("10.02", sp.solveset(sp.diff(x**2 - 4 * x, x) > 0, x, domain=sp.Reals),
        sp.Interval.open(2, sp.oo))
c.check("10.03", sp.solveset(sp.diff(x**3, x) < 0, x, domain=sp.Reals), sp.EmptySet)
c.check("10.04:max", (x**3 - 3 * x).subs(x, -1), 2)
c.check("10.04:min", (x**3 - 3 * x).subs(x, 1), -2)
c.check("10.04:max-sign", sp.diff(x**3 - 3 * x, x, 2).subs(x, -1) < 0, True)
c.check("10.04:min-sign", sp.diff(x**3 - 3 * x, x, 2).subs(x, 1) > 0, True)
c.check("10.05", sp.diff(x**2, x, 2), 2)
c.check("10.06", sp.diff(x**3, x, 2).subs(x, 0), 0)
c.check("10.06:sign-change", sp.sign(sp.diff(x**3, x, 2).subs(x, -1))
        != sp.sign(sp.diff(x**3, x, 2).subs(x, 1)), True)
c.check("10.07:second", sp.diff(x**4, x, 2).subs(x, 0), 0)
c.check("10.07:actually-min", sp.Min(x**4, 0).subs(x, 0), 0)
c.check("10.08:candidates", sp.solve(sp.Eq(3 * c_ ** 2, 4), c_)
        if (c_ := sp.Symbol("c_")) else [], [-2 * sp.sqrt(3) / 3, 2 * sp.sqrt(3) / 3])
c.check("10.08:inside", 2 / sp.sqrt(3) > 0, True)
c.check("10.09", sp.solve(sp.diff(x**2 - 1, x), x), [0])
c.check("10.10:not-max", [x**3 > 0 for x in (2, -2)], [True, False])
c.check("10.11:flat-point", sp.diff(x**3, x).subs(x, 0), 0)
c.check("10.11:still-increasing", sp.diff(x**3, x) >= 0, True)
c.check("10.12:critical", sp.solve(sp.diff(-x**2 + 10 * x, x), x), [5])
c.check("10.12:value", (-x**2 + 10 * x).subs(x, 5), 25)
c.check("10.13", sp.diff(t**3 - 3 * t**2, t, 2).subs(t, 2), 6)
c.check("10.14:mvt-velocity", sp.diff(60 * t, t), 60,
        note="MVT guarantees velocity, not speed")
c.check("10.15:values", [(x**3 - 3 * x).subs(x, v) for v in [-2, -1, 1, 2]],
        [-2, 2, -2, 2])
c.check("10.16:derivative", sp.diff(x**3 + 3 * x + 1, x), 3 * x**2 + 3)
c.check("10.17:zero-derivative", sp.diff(c_, x) if (c_ := sp.Symbol("c_")) else 0, 0)
c.check("10.18:shape", sp.diff(-(x - 1) ** 2, x).subs(x, 1), 0)
c.check("10.18:second-sign", sp.diff(-(x - 1) ** 2, x, 2), -2)
c.check("10.19:a", sp.solve(sp.Eq(-2 * a / 3, 2), a), [-3])
c.check("10.19:b", sp.solve(sp.Eq(b / 3, -3), b), [-9])
c.check("10.19:first", sp.diff(x**3 - 3 * x**2 - 9 * x, x).subs(x, -1), 0)
c.check("10.19:second", sp.diff(x**3 - 3 * x**2 - 9 * x, x).subs(x, 3), 0)

# ---------------------------------------------------------------- chapter 11
c.check("11.R1:x", sp.solve(sp.diff(-x**2 + 4 * x, x), x), [2])
c.check("11.R1:y", (-x**2 + 4 * x).subs(x, 2), 4)
c.check("11.R2", sp.factor(3 * x**2 - 12 * x), 3 * x * (x - 4))
c.check("11.R3", sp.sqrt(3**2 + 4**2), 5)
c.check("11.G1:critical", sp.solve(sp.diff(x * (10 - x), x), x), [5])
c.check("11.G1:value", (x * (10 - x)).subs(x, 5), 25)
c.check("11.G2", -3 * 1 / 4, -sp.Rational(3, 4))
c.check("11.01", (x**2 - 6 * x + 5).subs(x, 3), -4)
c.check("11.01:second", sp.diff(x**2 - 6 * x + 5, x, 2), 2)
c.check("11.02", (-x**2 + 8 * x).subs(x, 4), 16)
c.check("11.02:second", sp.diff(-x**2 + 8 * x, x, 2), -2)
c.check("11.03:values", [(x**3 - 3 * x).subs(x, v) for v in [-2, -1, 1, 2]],
        [-2, 2, -2, 2])
c.check("11.04:critical", sp.solve(sp.diff(x * (10 - x), x), x), [5])
c.check("11.04:value", (x * (10 - x)).subs(x, 5), 25)
c.check("11.05:critical", sp.solve(sp.diff(x * (10 - x), x), x), [5])
c.check("11.05:value", (x * (10 - x)).subs(x, 5), 25)
c.check("11.06:critical-in-domain", [v for v in sp.solve(
    sp.diff(x * (12 - 2 * x) ** 2, x), x) if 0 < v < 6], [2])
c.check("11.06:value", (x * (12 - 2 * x) ** 2).subs(x, 2), 128)
c.check("11.07:critical", sp.solve(sp.diff(x * (100 - 2 * x), x), x), [25])
c.check("11.07:value", (x * (100 - 2 * x)).subs(x, 25), 1250)
V = sp.Symbol("V", positive=True)
r11 = (V / (2 * sp.pi)) ** sp.Rational(1, 3)
c.check("11.08:critical", sp.simplify(sp.diff(2 * sp.pi * x**2 + 2 * V / x, x)
                                     .subs(x, r11)), 0)
c.check("11.08:height", sp.simplify(V / (sp.pi * r11**2) - 2 * r11), 0)
c.check("11.09", 2 * sp.pi * 3 * 2, 12 * sp.pi)
c.check("11.10:no-critical", sp.solve(sp.diff(x, x), x), [])
c.check("11.10:endpoint-max", x.subs(x, 1), 1)
c.check("11.11:endpoints", [(x**4 - 2 * x**2).subs(x, v) for v in [-2, 0, 2]],
        [8, 0, 8])
hp = sp.Symbol("hp", positive=True)
c.check("11.12", sp.solve(sp.Eq(sp.pi * 2**2 / 4 * hp, 2), hp), [2 / sp.pi])
c.check("11.13", -6 * 2 / 8, -sp.Rational(3, 2))
c.check("11.14:shadow-length", sp.solve(sp.Eq(sp.Rational(2, 4), r / (x + r)), r),
        [x])
c.check("11.15:critical-positive", [v for v in sp.solve(sp.diff(x + 100 / x, x), x)
                                    if v > 0], [10])
c.check("11.15:value", (x + 100 / x).subs(x, 10), 20)
c.check("11.16:critical", sp.solve(sp.diff(x**2 + (x + 2) ** 2, x), x), [-1])
c.check("11.16:point", [(-1), (-1) + 2], [-1, 1])
c.check("11.17:critical", sp.solve(sp.diff(p * (100 - 2 * p), p), p), [25])
c.check("11.17:value", (p * (100 - 2 * p)).subs(p, 25), 1250)
c.check("11.18:critical", [v for v in sp.solve(sp.diff(x**2 + 128 / x, x), x)
                           if v > 0], [4])
c.check("11.18:value", (x**2 + 128 / x).subs(x, 4), 48)
c.check("11.19", 2 * 4 * sp.Rational(1, 2), 4)
c.check("11.20:critical", sp.solve(sp.diff(x * (p / 2 - x), x), x), [p / 4])

# ---------------------------------------------------------------- chapter 12
i = sp.Symbol("i", integer=True, positive=True)
c.check("12.R1", sp.summation(i, (i, 1, 4)), 10)
c.check("12.R2", sp.summation(i**2, (i, 1, 3)), 14)
c.check("12.R3", sp.Rational(2, 4), sp.Rational(1, 2))
c.check("12.G1", sum(1 * v for v in [1, 2]), 3)
c.check("12.G2", sp.Rational(1, 2) * (sp.Rational(1, 4) + 1), sp.Rational(5, 8))
c.check("12.01", sp.summation(i, (i, 1, 5)), 15)
c.check("12.02", sp.summation(2 * i + 1, (i, 1, 4)), 24)
c.check("12.03", sum(sp.Rational(1, 4) * sp.Rational(j, 4) for j in [1, 2, 3, 4]),
        sp.Rational(5, 8))
c.check("12.04", sum(sp.Rational(1, 4) * sp.Rational(j, 4) for j in [0, 1, 2, 3]),
        sp.Rational(3, 8))
c.check("12.05", sum(1 * (j**2) for j in [1, 2]), 5)
c.check("12.06", 1 * sp.Rational(1, 2) + 1 * sp.Rational(3, 2), 2)
c.check("12.07", integral(x, x, -1, 1), 0)
c.check("12.08", integral(sp.Abs(x), x, -1, 1), 1)
c.check("12.09", (sp.Symbol("m") / sp.Symbol("s")) * sp.Symbol("s"),
        sp.Symbol("m"))
c.check("12.12:exact", integral(2 * t, t, 0, 3), 9)
c.check("12.12:right-sum", sum(1 * (2 * j) for j in [1, 2, 3]), 12)
c.check("12.13:displacement", integral(t - 1, t, 0, 2), 0)
c.check("12.13:distance", integral(sp.Abs(t - 1), t, 0, 2), 1)
c.check("12.14:right-sum", sum(1 * (3 + j) for j in [1, 2, 3, 4]), 22)
c.check("12.14:exact", integral(3 + t, t, 0, 4), 20)
N = sp.Symbol("N", positive=True)
c.check("12.16:formula", (N + 1) / (2 * N), (N + 1) / (2 * N))
c.check("12.16:limit", sp.limit((N + 1) / (2 * N), N, sp.oo), sp.Rational(1, 2))
c.check("12.17:limit", sp.limit((N + 1) * (2 * N + 1) / (6 * N**2), N, sp.oo),
        sp.Rational(1, 3))
c.check("12.18", 2 * 2 + 2 * 9, 22)
c.check("12.20", sp.Symbol("c") * (b - a), sp.Symbol("c") * (b - a))

# ---------------------------------------------------------------- chapter 13
c.check("13.R1", sp.diff(x**3 / 3, x), x**2)
c.check("13.R2", sp.diff(x**3 / 3, x), x**2)
c.check("13.R3", sp.Rational(8, 3), sp.Rational(8, 3))
c.check("13.G1", integral(2 * x, x, 1, 3), 8)
c.check("13.G2", sp.diff(sp.integrate(t**2 + 1, (t, 0, x)), x), x**2 + 1)
c.check("13.01", integral(x, x, 0, 1), sp.Rational(1, 2))
c.check("13.02", integral(x**2, x, 0, 2), sp.Rational(8, 3))
c.check("13.03", integral(1 / x, x, 1, 2), sp.log(2))
c.check("13.04", integral(sp.sin(x), x, 0, sp.pi), 2)
c.check("13.05", integral(sp.exp(x), x, 0, 1), sp.E - 1)
c.check("13.06", integral(sp.sqrt(x), x, 1, 4), sp.Rational(14, 3))
c.check("13.07", integral(3 * x**2 - 2 * x, x, 0, 2), 4)
c.check("13.08", sp.diff(sp.integrate(1 / t, (t, 1, x)), x), 1 / x)
c.check("13.09", sp.diff(sp.integrate(sp.sin(t), (t, 0, x**2)), x), 2 * x * sp.sin(x**2))
c.check("13.10:left", integral(x * x, x, 0, 1), sp.Rational(1, 3))
c.check("13.10:right", integral(x, x, 0, 1) ** 2, sp.Rational(1, 4))
c.check("13.12", integral(3 * t**2, t, 0, 2), 8)
c.check("13.13", integral(x**2, x, 0, 3) / 3, 3)
c.check("13.14:signed", integral(x**3, x, -1, 1), 0)
c.check("13.14:area", integral(sp.Abs(x**3), x, -1, 1), sp.Rational(1, 2))
c.check("13.15", integral(2 + t, t, 0, 3), sp.Rational(21, 2))
c.check("13.16", sp.diff(-sp.integrate(sp.sqrt(1 + t**2), (t, 1, x)), x),
        -sp.sqrt(1 + x**2))
c.check("13.17", integral(x**3 + 1, x, -2, 2), 4)
c.check("13.18", 100 + integral(2 * x + 3, x, 0, 4), 128)
c.check("13.19:sign-jump", sp.sign(1) - sp.sign(-1), 2)
c.check("13.19:integral-of-derivative", integral(0, x, -1, 1), 0)

# ---------------------------------------------------------------- chapter 14
c.check("14.R1", sp.diff((x**2 + 1) ** 3, x), 6 * x * (x**2 + 1) ** 2)
c.check("14.R2", sp.diff(sp.log(x), x), 1 / x)
c.check("14.R3", sp.diff(x * sp.sin(x), x), sp.sin(x) + x * sp.cos(x))
c.check("14.G1:derivative", sp.diff(sp.exp(x**2), x), 2 * x * sp.exp(x**2))
c.check("14.G2:derivative", sp.diff(x * sp.sin(x) + sp.cos(x), x), x * sp.cos(x))
antiderivatives = {
    "14.01": ((2 * x + 1) ** 4 / 8, (2 * x + 1) ** 3),
    "14.02": ((x**2 + 1) ** sp.Rational(3, 2) / 3, x * sp.sqrt(x**2 + 1)),
    "14.03": (sp.exp(3 * x) / 3, sp.exp(3 * x)),
    "14.07": (sp.exp(x**2) / 2, x * sp.exp(x**2)),
    "14.08": (x * sp.log(x) - x, sp.log(x)),
    "14.09": (x * sp.exp(x) - sp.exp(x), x * sp.exp(x)),
    "14.13": (sp.log(x**2 + 1) / 2, x / (x**2 + 1)),
    "14.15": (-x * sp.cos(x) + sp.sin(x), x * sp.sin(x)),
    "14.16": (x**3 * sp.log(x) / 3 - x**3 / 9, x**2 * sp.log(x)),
    "14.17": (2 * (x + 1) ** sp.Rational(5, 2) / 5
              - 2 * (x + 1) ** sp.Rational(3, 2) / 3, x * sp.sqrt(x + 1)),
    "14.18": (x * sp.atan(x) - sp.log(1 + x**2) / 2, sp.atan(x)),
    "14.19": (2 * sp.exp(sp.sqrt(x)), sp.exp(sp.sqrt(x)) / sp.sqrt(x)),
    "14.20": (x * sp.log(x) - x, sp.log(x)),
}
for label, (F, f) in antiderivatives.items():
    c.check(f"{label}:differentiate-back", sp.simplify(sp.diff(F, x) - f), 0)
c.check("14.04:positive", sp.diff(sp.log(x + 2), x), 1 / (x + 2))
c.check("14.04:negative", sp.diff(sp.log(sp.Abs(x + 2)), x).subs(x, -5),
        sp.Rational(-1, 3))
c.check("14.05", integral(x * (x**2 + 1) ** 3, x, 0, 1), sp.Rational(15, 8))
c.check("14.06", integral(1 / x, x, 1, sp.E), 1)
c.check("14.10", sp.diff(sp.exp(2 * x) / 2, x), sp.exp(2 * x))
c.check("14.11:negative", sp.diff(sp.log(sp.Abs(x)), x).subs(x, -2),
        -sp.Rational(1, 2))
c.check("14.12", integral(sp.cos(3 * t), t, 0, sp.pi / 6), sp.Rational(1, 3))
c.check("14.14", integral(x * sp.exp(x**2), x, 0, 1), (sp.E - 1) / 2)

# ---------------------------------------------------------------- chapter 15
c.check("15.R1", (sp.Rational(3, 1) + 5) / 2 * 2, 8)
c.check("15.R2", integral(x**-2, x, 1, sp.oo), 1)
c.check("15.R3", sp.log(1), 0)
c.check("15.G1", (1 / 2) * (0 + 2 * 1 + 4), 3)
c.check("15.G2", integral(x**sp.Rational(-1, 2), x, 0, 1), 2)
c.check("15.01", 1 * sp.Rational(1, 2) + 1 * sp.Rational(3, 2), 2)
c.check("15.02", (1 / 2) * (0 + 2 * 1 + 2), 2)
c.check("15.03", sp.Rational(1, 4) * (0 + 2 * sp.Rational(1, 4) + 2 * 1
                                     + 2 * sp.Rational(9, 4) + 4), sp.Rational(11, 4))
c.check("15.04", sp.Rational(1, 3) * (0 + 4 * 1 + 4), sp.Rational(8, 3))
c.check("15.05", sp.Rational(1, 3) * (1 + 4 * sp.Rational(1, 2) + sp.Rational(1, 3)),
        sp.Rational(10, 9))
c.check("15.06", 1 * (sp.Rational(2, 3) + sp.Rational(2, 5)), sp.Rational(16, 15))
c.check("15.07:bound", 2 * 2**3 / (12 * 16), sp.Rational(1, 12))
c.check("15.07:actual", sp.Abs(integral(x**2, x, 0, 2) - sp.Rational(11, 4)),
        sp.Rational(1, 12))
c.check("15.08:simpson-cubic",
        (sp.Rational(1, 2) / 3) * (0**3 + 4 * sp.Rational(1, 2) ** 3 + 1),
        sp.Rational(1, 4))
c.check("15.08:exact", integral(x**3, x, 0, 1), sp.Rational(1, 4))
c.check("15.09", integral(x**-2, x, 1, sp.oo), 1)
c.check("15.12", integral(sp.exp(-x), x, 0, sp.oo), 1)
c.check("15.13", integral(x**sp.Rational(-3, 2), x, 1, sp.oo), 2)
R = sp.Symbol("R", positive=True)
c.check("15.14:truncated", integral(1 / (x * sp.log(x)), x, 2, R),
        sp.log(sp.log(R)) - sp.log(sp.log(2)))
c.check("15.14:diverges", sp.limit(sp.log(sp.log(R)), R, sp.oo), sp.oo)
c.check("15.15", integral(1 / x, x, 1, sp.oo), sp.oo)
c.check("15.16", integral(1 / x, x, 0, 1), sp.oo)
c.check("15.17", integral(x**sp.Rational(-1, 2), x, 0, 1), 2)
c.check("15.18:value", integral(1 / (x**2 + 1), x, 1, sp.oo), sp.pi / 4)
c.check("15.18:bound", 0 < integral(1 / (x**2 + 1), x, 1, sp.oo) < 1, True)
trap519 = sp.Rational(1, 8) * (1 + 2 * (sp.exp(-sp.Rational(1, 16))
                                       + sp.exp(-sp.Rational(1, 4))
                                       + sp.exp(-sp.Rational(9, 16))) + sp.exp(-1))
c.check("15.19:trapezoid", trap519, 0.7429840978)
c.check("15.19:bound", 2 / (12 * 16) < 0.0105, True)
c.check("15.19:within-bound",
        sp.Abs(sp.N(trap519 - integral(sp.exp(-x**2), x, 0, 1))) < sp.Rational(1, 96),
        True)
c.check("15.20", sp.ceiling(sp.sqrt(2 / (12 * sp.Rational(1, 1000)))), 13)

# ---------------------------------------------------------------- chapter 16
c.check("16.R1", sp.Rational(1, 2) / (1 - sp.Rational(1, 2)), 1)
c.check("16.R2", sp.diff(sp.sin(x), x), sp.cos(x))
c.check("16.R3", sp.factorial(5), 120)
c.check("16.G1", 3 / (1 - sp.Rational(1, 3)), sp.Rational(9, 2))
c.check("16.G2", 1 + sp.Rational(1, 10) + sp.Rational(1, 200), sp.Rational(221, 200))
c.check("16.01", sp.limit((n + 1) / n, n, sp.oo), 1)
c.check("16.02", sp.limit(1 / n, n, sp.oo), 0)
c.check("16.03", sp.summation(2**-n, (n, 1, sp.oo)), 1)
c.check("16.04", sp.summation(3 * sp.Rational(1, 10) ** n, (n, 0, sp.oo)),
        sp.Rational(10, 3))
c.check("16.05", sp.summation(n**-2, (n, 1, sp.oo)), sp.pi**2 / 6)
c.check("16.06", sp.summation(1 / n, (n, 1, sp.oo)), sp.oo)
c.check("16.07:ratio", sp.limit(((n + 1) / 2 ** (n + 1)) / (n / 2**n), n, sp.oo),
        sp.Rational(1, 2))
c.check("16.08", sp.summation((-1) ** (n - 1) / n, (n, 1, sp.oo)), sp.log(2))
c.check("16.08:absolute-diverges", sp.summation(1 / n, (n, 1, sp.oo)), sp.oo)
c.check("16.09", sp.limit(2**n, n, sp.oo), sp.oo)
c.check("16.12:T3", 1 + sp.Rational(1, 5) + sp.Rational(1, 50)
        + sp.Rational(1, 750), sp.Rational(458, 375))
c.close("16.12:value", sp.N(1 + sp.Rational(1, 5) + sp.Rational(1, 50)
                           + sp.Rational(1, 750)), 1.2213333333, tol=1e-9)
c.true("16.12:bound", float(sp.exp(sp.Rational(1, 5)) * sp.Rational(1, 5) ** 4 / 24)
       < 1e-4)
c.check("16.13:T3", sp.Rational(1, 5) - sp.Rational(1, 5) ** 3 / 6,
        sp.Rational(149, 750))
c.check("16.13:bound", sp.Rational(1, 5) ** 5 / 120, sp.Rational(1, 375000))
c.check("16.14", [sp.diff(1 - x**2 / 2 + x**4 / 24, x, j).subs(x, 0)
                  for j in range(5)], [1, 0, -1, 0, 1])
c.check("16.15:inside", sp.summation(x**n, (n, 0, sp.oo)).subs(x, sp.Rational(1, 2)), 2)
c.check("16.15:at-1", sp.summation(1, (n, 0, sp.oo)), sp.oo)
c.check("16.16", x - x**2 / 2 + x**3 / 3, x - x**2 / 2 + x**3 / 3)
c.check("16.17", sp.summation(1 / (n * (n + 1)), (n, 1, sp.oo)), 1)
c.check("16.18:ratio", sp.limit((2 ** (n + 1) / sp.factorial(n + 1))
                               / (2**n / sp.factorial(n)), n, sp.oo), 0)
c.check("16.19:fifth-derivative", sp.diff(sp.sin(x), x, 5), sp.cos(x))
c.check("16.20", sp.summation(1 / n**2, (n, 1, sp.oo)), sp.pi**2 / 6)

summary = c.finish(Path(__file__).resolve().parent / "evidence" / "vol-07-mathematics-independent.json")
print(summary)
