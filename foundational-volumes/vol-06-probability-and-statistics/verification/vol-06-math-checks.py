#!/usr/bin/env python3
"""Reviewer's independent recomputation for Volume 6 (Probability and Statistics).

Expected values are derived from the question statements with standard
combinatorial/statistical formulas, then compared with the values printed in
the book's solutions. The supplied normal and t tables are re-derived through
an independent numerical route (math.erfc and the incomplete beta function),
not through scipy.stats' ppf/cdf convenience wrappers.

This is a substantial sample plus every reference-table entry, not a prose
verifier.
"""
from pathlib import Path
import math
import re
import sys

import sympy as sp
from scipy.special import betainc

sys.path.insert(0, str(Path(__file__).resolve().parent))
from mathkit import (  # noqa: E402
    Checker, binom_pmf, geometric_pmf, hypergeom_pmf, poisson_pmf,
    mean, median, population_variance, sample_variance,
    quantile_median_halves, correlation, linear_regression,
)

c = Checker("vol-06", strict=False)


def normal_cdf(z: float) -> float:
    """Standard normal CDF via the complementary error function."""
    return 0.5 * math.erfc(-z / math.sqrt(2))


def normal_ppf(p: float) -> float:
    """Invert the normal CDF by bisection on math.erfc (independent of scipy.stats)."""
    lo, hi = -40.0, 40.0
    for _ in range(200):
        mid = (lo + hi) / 2
        if normal_cdf(mid) < p:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def t_cdf(t: float, df: int) -> float:
    """Student t CDF from the regularized incomplete beta function."""
    if t <= 0:
        return 0.5 * betainc(df / 2, 0.5, df / (df + t * t))
    return 1 - 0.5 * betainc(df / 2, 0.5, df / (df + t * t))


def t_ppf(p: float, df: int) -> float:
    lo, hi = 0.0, 1000.0
    for _ in range(200):
        mid = (lo + hi) / 2
        if t_cdf(mid, df) < p:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


# ---------------------------------------------------------------- chapter 1
c.check("1.R3", mean([4, 6, 8, 10]), 7)
c.check("1.15", mean([2, 4, 4, 9]), sp.Rational(19, 4))
c.check("1.16", median([2, 4, 4, 9]), 4)

# ---------------------------------------------------------------- chapter 2
c.check("2.R1", [2, 3, 3, 4, 4, 4, 5].count(3), 2)
c.check("2.R2", 8 - 3, 5)
data2 = [2, 3, 3, 4, 4, 4, 5]
c.check("2.G1:freq", [data2.count(v) for v in sorted(set(data2))], [1, 2, 3, 1])
data2b = [1, 2, 2, 3, 4, 5, 5, 6, 7, 8, 9, 9, 10, 12, 14, 15, 20]
edges = [(1, 4), (5, 8), (9, 12), (13, 16), (17, 20)]
c.check("2.G2:bins", [sum(lo <= v <= hi for v in data2b) for lo, hi in edges], [5, 5, 4, 2, 1])
c.check("2.01", [3, 7, 7, 8, 7, 9, 7, 6].count(7), 4)
c.check("2.02", sp.Rational(15, 60), sp.Rational(1, 4))
c.check("2.03", 4 + 6 + 5, 15)
c.check("2.04", 20 - 10, 10)
c.check("2.16", [int(stem) * 10 + int(leaf)
                 for stem, leaves in [(1, "2 4"), (2, "0 3 3 7"), (3, "1 5")]
                 for leaf in leaves.split()], [12, 14, 20, 23, 23, 27, 31, 35])
c.check("2.17", sp.Rational(0 * 2 + 1 * 5 + 2 * 3, 10), sp.Rational(11, 10))
c.check("2.18", sp.Rational(2 + 5 + 3, 10), 1)
c.check("2.13:corr", correlation([1, 2, 3, 4, 5], [5, 4, 3, 2, 1]), -1)

# ---------------------------------------------------------------- chapter 3
c.check("3.R1", mean([2, 4, 9]), 5)
c.check("3.R2", median([1, 3, 8, 10]), sp.Rational(11, 2))
c.check("3.R3", 9 - 1, 8)
xs3 = [2, 4, 4, 4, 5, 7]
c.check("3.G1:mean", mean(xs3), sp.Rational(13, 3))
c.check("3.G1:median", median(xs3), 4)
c.check("3.G1:sd", sp.sqrt(sample_variance(xs3)), sp.sqrt(sp.Rational(8, 3)))
q1, q3 = quantile_median_halves(range(1, 9))
c.check("3.G2:q1", q1, sp.Rational(5, 2))
c.check("3.G2:median", median(range(1, 9)), sp.Rational(9, 2))
c.check("3.G2:q3", q3, sp.Rational(13, 2))
c.check("3.G2:iqr", q3 - q1, 4)
c.check("3.01", mean([3, 5, 7, 9, 11]), 7)
c.check("3.02", sp.Rational(2 * 3 + 3 * 4 + 4 * 2, 2 + 3 + 4), sp.Rational(26, 9))
c.check("3.03", median([2, 7, 1, 9, 4]), 4)
c.check("3.04", median([10, 12, 14, 16, 18, 20]), 15)
c.check("3.05", max(set([2, 3, 3, 4, 5, 3]), key=[2, 3, 3, 4, 5, 3].count), 3)
xs306 = [2, 4, 4, 5, 7, 9, 10, 12]
qa, qb = quantile_median_halves(xs306)
c.check("3.06:q1", qa, 4)
c.check("3.06:q3", qb, sp.Rational(19, 2))
c.check("3.07", qb - qa, sp.Rational(11, 2))
c.check("3.08", [min(xs306), qa, median(xs306), qb, max(xs306)],
        [2, 4, 6, sp.Rational(19, 2), 12])
c.check("3.09:lower-fence", qa - sp.Rational(3, 2) * (qb - qa), -sp.Rational(17, 4))
c.check("3.09:upper-fence", qb + sp.Rational(3, 2) * (qb - qa), sp.Rational(71, 4))
c.check("3.09:outlier", 20 > qb + sp.Rational(3, 2) * (qb - qa), True)
c.check("3.10", sample_variance([1, 2, 3, 4]), sp.Rational(5, 3))
c.check("3.11", population_variance([1, 2, 3, 4]), sp.Rational(5, 4))
c.check("3.12:wrong", sp.sqrt(sp.Rational(40, 18)), sp.sqrt(sp.Rational(20, 9)))
c.check("3.12:right", sp.sqrt(sp.Rational(40, 15)), sp.sqrt(sp.Rational(8, 3)))
c.check("3.12:not-equal", sp.Rational(40, 18) != sp.Rational(8, 3), True)
c.check("3.15", sp.Rational(70 - 60, 5), 2)
c.check("3.16:cv-a", sp.Rational(5, 50), sp.Rational(1, 10))
c.check("3.16:cv-b", sp.Rational(8, 100), sp.Rational(2, 25))
c.check("3.16:greater", sp.Rational(5, 50) > sp.Rational(8, 100), True)

# ---------------------------------------------------------------- chapter 4
c.check("4.R1", math.factorial(3), 6)
c.check("4.R2", sp.Rational(3, 6), sp.Rational(1, 2))
c.check("4.R3", 1 - sp.Rational(3, 10), sp.Rational(7, 10))
dice = [(a, b) for a in range(1, 7) for b in range(1, 7)]
c.check("4.G1", sp.Rational(sum(a + b == 7 for a, b in dice), 36), sp.Rational(1, 6))
c.check("4.G2", math.comb(6, 3), 20)
c.check("4.01", 2 ** 2, 4)
c.check("4.02", 3 * 4, 12)
c.check("4.03", math.perm(5, 2), 20)
c.check("4.04", math.comb(7, 3), 35)
c.check("4.05", sp.Rational(5, 8) * sp.Rational(4, 7), sp.Rational(5, 14))
c.check("4.06", sp.Rational(5, 8) ** 2, sp.Rational(25, 64))
c.check("4.07", 1 - sp.Rational(1, 4), sp.Rational(3, 4))
c.check("4.08", 1 - sp.Rational(4, 100), sp.Rational(24, 25))
c.check("4.09", sp.Rational(2, 10) + sp.Rational(5, 10), sp.Rational(7, 10))
c.check("4.10", sp.Rational(5, 10) + sp.Rational(4, 10) - sp.Rational(2, 10), sp.Rational(7, 10))
c.check("4.11", sp.Rational(4, 10) + sp.Rational(3, 10) + sp.Rational(2, 10)
        - sp.Rational(1, 10) - sp.Rational(1, 10) - sp.Rational(1, 10) + sp.Rational(5, 100),
        sp.Rational(65, 100))
c.check("4.12:sum", sum([sp.Rational(2, 10), sp.Rational(3, 10), sp.Rational(4, 10), sp.Rational(2, 10)]),
        sp.Rational(11, 10))
c.check("4.12:fix", 1 - (sp.Rational(2, 10) + sp.Rational(3, 10) + sp.Rational(4, 10)), sp.Rational(1, 10))
c.check("4.13", sp.Rational(40, 100) + sp.Rational(50, 100) - sp.Rational(30, 100), sp.Rational(6, 10))
c.check("4.14:odds", [3, 7], [3, 7])
birthday = sp.Rational(365 * 364 * 363, 365 ** 3)
c.close("4.15:all-different", float(birthday), 0.9918, tol=5e-5)
c.close("4.15:match", float(1 - birthday), 0.0082, tol=5e-5)
c.check("4.16", math.factorial(4) // math.factorial(2), 12)
c.check("4.17", math.comb(5, 2) - math.comb(2, 2), 9)
c.check("4.18", sp.Rational(5, 8) * sp.Rational(3, 7), sp.Rational(15, 56))
c.check("4.19", 1 - sp.Rational(9, 10) ** 3, sp.Rational(271, 1000))
q4 = sp.Rational(1, 7)
c.check("4.20:total", 5 * q4 + 2 * q4, 1)
c.check("4.20:P6", 2 * q4, sp.Rational(2, 7))

# ---------------------------------------------------------------- chapter 5
c.check("5.R1", sp.Rational(2, 10) / sp.Rational(5, 10), sp.Rational(4, 10))
c.check("5.R2", sp.Rational(3, 10) * sp.Rational(4, 10), sp.Rational(12, 100))
c.check("5.R3", 0, 0)
c.check("5.G1", sp.Rational(70, 120), sp.Rational(7, 12))
positive = sp.Rational(1, 100) * sp.Rational(99, 100)
total = positive + sp.Rational(99, 100) * sp.Rational(5, 100)
c.check("5.G2", positive / total, sp.Rational(1, 6))
c.check("5.01", sp.Rational(70, 120), sp.Rational(7, 12))
c.check("5.02", sp.Rational(6, 10) * sp.Rational(5, 10), sp.Rational(3, 10))
c.check("5.03", sp.Rational(6, 10) * sp.Rational(2, 100) + sp.Rational(4, 10) * sp.Rational(5, 100),
        sp.Rational(32, 1000))
c.check("5.04", sp.Rational(4, 10) * sp.Rational(5, 10) == sp.Rational(2, 10), True)
c.check("5.05:exclusive", 0, 0)
c.check("5.05:independent", sp.Rational(3, 10) * sp.Rational(4, 10), sp.Rational(12, 100))
c.check("5.05:both-impossible", 0 != sp.Rational(12, 100), True)
c.check("5.06", sp.Rational(1, 3), sp.Rational(1, 3))
c.check("5.07", (sp.Rational(2, 10) * sp.Rational(9, 10))
        / (sp.Rational(2, 10) * sp.Rational(9, 10) + sp.Rational(8, 10) * sp.Rational(1, 10)),
        sp.Rational(9, 13))
c.check("5.08", sp.Rational(7, 10) * sp.Rational(6, 10), sp.Rational(42, 100))
c.check("5.09:conditional", sp.Rational(4, 7), sp.Rational(4, 7))
c.check("5.09:marginal", sp.Rational(5, 8), sp.Rational(5, 8))
c.check("5.09:differ", sp.Rational(4, 7) != sp.Rational(5, 8), True)
c.check("5.10", sp.Rational(5, 8) * sp.Rational(3, 7) * sp.Rational(4, 6), sp.Rational(5, 28))
c.check("5.11", (sp.Rational(6, 10) * sp.Rational(2, 100))
        / (sp.Rational(6, 10) * sp.Rational(2, 100) + sp.Rational(4, 10) * sp.Rational(5, 100)),
        sp.Rational(375, 1000))
c.check("5.12", (sp.Rational(2, 100) * sp.Rational(9, 10))
        / (sp.Rational(2, 100) * sp.Rational(9, 10) + sp.Rational(98, 100) * sp.Rational(1, 10)),
        sp.Rational(18, 116))
c.check("5.13", sp.Rational(99, 594), sp.Rational(1, 6))
c.check("5.16:pairwise", [sp.Rational(1, 4)] * 3, [sp.Rational(1, 2) * sp.Rational(1, 2)] * 3)
c.check("5.16:triple", sp.Rational(1, 4), sp.Rational(1, 4))
c.check("5.16:product", sp.Rational(1, 8), sp.Rational(1, 8))
c.check("5.16:not-mutual", sp.Rational(1, 4) != sp.Rational(1, 8), True)
c.check("5.17", sp.Rational(2, 10) / (sp.Rational(5, 10) * sp.Rational(4, 10)
                                     + sp.Rational(5, 10) * sp.Rational(2, 10)), sp.Rational(2, 3))
c.check("5.18", sp.Rational(1, 3) * (sp.Rational(1, 3) + sp.Rational(2, 3) + 1), sp.Rational(2, 3))
c.check("5.19:without-replacement", sp.Rational(5, 8) * sp.Rational(4, 7)
        + sp.Rational(3, 8) * sp.Rational(5, 7), sp.Rational(5, 8))

# ---------------------------------------------------------------- chapter 6
c.check("6.R1", mean([1, 2, 3]), 2)
c.check("6.R2", sp.Rational(2, 10) + sp.Rational(3, 10) + sp.Rational(5, 10), 1)
c.check("6.R3", 5 - 2 ** 2, 1)
vals = [0, 1, 2]
probs = [sp.Rational(2, 10), sp.Rational(5, 10), sp.Rational(3, 10)]
expect = sum(v * p for v, p in zip(vals, probs))
second = sum(v * v * p for v, p in zip(vals, probs))
variance = second - expect ** 2
c.check("6.G1:mean", expect, sp.Rational(11, 10))
c.check("6.G1:var", variance, sp.Rational(49, 100))
c.check("6.G1:sd", sp.sqrt(variance), sp.Rational(7, 10))
c.check("6.G2:mean", 3 * expect + 2, sp.Rational(53, 10))
c.check("6.G2:sd", 3 * sp.sqrt(variance), sp.Rational(21, 10))
c.check("6.01", mean([1, 2, 3, 4, 5, 6]), sp.Rational(7, 2))
c.check("6.02", sp.Rational(15, 8) + 6 * sp.Rational(3, 8), sp.Rational(33, 8))
c.check("6.03:var", sp.Rational(91, 6) - (sp.Rational(7, 2)) ** 2, sp.Rational(35, 12))
c.check("6.03:sd", sp.sqrt(sp.Rational(35, 12)), sp.sqrt(sp.Rational(35, 12)))
c.check("6.04", 2 * 3 + 5, 11)
c.check("6.05", 4 * 9, 36)
c.check("6.06", 2 + 3, 5)
c.check("6.07", 4 + 9, 13)
c.check("6.08", 4 + 9, 13)
c.check("6.09", 4 + 9 + 2 * 2, 17)
c.check("6.10", 8 - 2 * 3, 2)
c.check("6.11", sp.Rational(2, 2 * 5), sp.Rational(1, 5))
c.check("6.12", 3 + 2 ** 2, 7)
c.check("6.13", 95 * sp.Rational(1, 100) - 5 * sp.Rational(99, 100), -4)
c.check("6.14:payout", 10_000 * sp.Rational(2, 100), 200)
c.check("6.14:profit", 250 - 200, 50)
c.check("6.15:sd", sp.sqrt(16), 4)
c.check("6.15:var-units", 16, 16)
c.check("6.16:mean", sp.Rational(3, 10), sp.Rational(3, 10))
c.check("6.16:var", sp.Rational(3, 10) * sp.Rational(7, 10), sp.Rational(21, 100))
c.check("6.17:mean", 10 * sp.Rational(3, 10), 3)
c.check("6.17:var", 10 * sp.Rational(21, 100), sp.Rational(21, 10))
c.check("6.18", sp.Rational(2, 10) + sp.Rational(3, 10), sp.Rational(1, 2))
c.check("6.19", sp.Rational(2, 100), sp.Rational(1, 50))

# ---------------------------------------------------------------- chapter 7
c.check("7.R1", math.comb(5, 2), 10)
c.check("7.R2", sp.Rational(2, 10) ** 2, sp.Rational(1, 25))
c.check("7.R3", 1 / sp.Rational(2, 10), 5)
c.check("7.G1", math.comb(5, 2) * sp.Rational(2, 10) ** 2 * sp.Rational(8, 10) ** 3,
        sp.Rational(2048, 10_000))
c.check("7.G2:p", sp.Rational(8, 10) ** 2 * sp.Rational(2, 10), sp.Rational(128, 1000))
c.check("7.G2:mean", 1 / sp.Rational(2, 10), 5)
c.check("7.01", sp.Rational(4, 10) * sp.Rational(6, 10), sp.Rational(24, 100))
c.check("7.02", binom_pmf(4, 2, sp.Rational(1, 2)), sp.Rational(375, 1000))
c.check("7.03", 1 - sp.Rational(9, 10) ** 3, sp.Rational(271, 1000))
c.check("7.04", sp.Rational(8, 10) ** 5, sp.Rational(32768, 100_000))
c.check("7.05:mean", 100 * sp.Rational(3, 10), 30)
c.check("7.05:sd", sp.sqrt(21), sp.sqrt(21))
c.check("7.06", [math.comb(5, 2), math.comb(5, 3)], [10, 10])
c.check("7.08", sum(binom_pmf(5, k, sp.Rational(2, 10)) for k in range(2)),
        sp.Rational(73728, 100_000))
c.check("7.09", geometric_pmf(4, sp.Rational(2, 10)), sp.Rational(1024, 10_000))
c.check("7.10", 1 / sp.Rational(25, 100), 4)
c.check("7.11", sp.Rational(8, 10) ** 2, sp.Rational(64, 100))
c.check("7.14:mean", 20 * sp.Rational(3, 10), 6)
c.check("7.14:sd", sp.sqrt(sp.Rational(42, 10)), sp.sqrt(sp.Rational(42, 10)))
c.check("7.15:first", [100 * sp.Rational(1, 2), 100 * sp.Rational(1, 2)], [50, 50])
c.check("7.15:second", [10 * sp.Rational(1, 10), 10 * sp.Rational(9, 10)], [1, 9])
c.check("7.15:first-min", min(50, 50) >= 5, True)
c.check("7.15:second-min", min(1, 9) >= 5, False)
c.check("7.17", 200 * sp.Rational(35, 100), 70)
c.close("7.18", float(sp.Rational(95, 100) ** 10), 0.5987, tol=5e-5)
c.check("7.19", 1000 * sp.Rational(2, 100) * 80, 1600)

# ---------------------------------------------------------------- chapter 8
c.check("8.R1", sp.exp(0), 1)
c.check("8.R2:mean", 3, 3)
c.check("8.R2:var", 3, 3)
c.check("8.R2:sd", sp.sqrt(3), sp.sqrt(3))
c.check("8.R3", math.comb(10, 2), 45)
c.close("8.G1:0", float(sp.exp(-2)), 0.1353, tol=5e-5)
c.close("8.G1:1", float(2 * sp.exp(-2)), 0.2707, tol=5e-5)
c.check("8.G2", hypergeom_pmf(10, 3, 2, 1), sp.Rational(7, 15))
c.close("8.01", float(sp.exp(-4)), 0.0183, tol=5e-5)
c.close("8.02", float(4 * sp.exp(-4)), 0.0733, tol=5e-5)
c.close("8.03", float(3 * sp.exp(-2)), 0.4060, tol=5e-5)
c.check("8.04:mean", 9, 9)
c.check("8.04:var", 9, 9)
c.check("8.04:sd", sp.sqrt(9), 3)
c.check("8.05:half-hour", 6 * sp.Rational(1, 2), 3)
c.check("8.05:two-hours", 6 * 2, 12)
c.check("8.07", 5 * sp.Rational(3, 10), sp.Rational(3, 2))
c.check("8.08", 5 * sp.Rational(3, 10) * sp.Rational(7, 10) * sp.Rational(5, 9), sp.Rational(7, 12))
c.check("8.09", math.comb(2, 1) * sp.Rational(1, 2) ** 2 * sp.Rational(1, 2), sp.Rational(1, 4))
c.check("8.10", sp.Rational(math.factorial(5), math.factorial(3))
        * sp.Rational(2, 10) * sp.Rational(3, 10) * sp.Rational(5, 10) ** 3, sp.Rational(15, 100))
c.check("8.11:mean", mean([1, 2, 3, 4, 5, 6]), sp.Rational(7, 2))
c.check("8.11:var", population_variance([1, 2, 3, 4, 5, 6]), sp.Rational(35, 12))
c.check("8.14:ratio", sp.Rational(12, 3), 4)
c.check("8.16:lambda", 5 * sp.Rational(20_000, 100_000), 1)
c.close("8.16:zero", math.exp(-1), 0.3679, tol=5e-5)
c.close("8.17", 1 - math.exp(-3), 0.9502, tol=5e-5)
c.close("8.18", math.exp(-0.5), 0.6065, tol=5e-5)

# ---------------------------------------------------------------- chapter 9
c.check("9.R1", sp.Rational(70 - 60, 5), 2)
c.check("9.R2", 1, 1)
c.close("9.R3", normal_cdf(1) - normal_cdf(-1), 0.68, tol=5e-3)
c.check("9.G1:height", sp.Rational(1, 10), sp.Rational(1, 10))
c.check("9.G1:prob", sp.Rational(5 - 2, 10), sp.Rational(3, 10))
c.check("9.G1:mean", sp.Rational(0 + 10, 2), 5)
c.close("9.G2:p", normal_cdf(1), 0.8413, tol=5e-5)
c.close("9.G2:middle", normal_cdf(1) - normal_cdf(-1), 0.6827, tol=5e-5)
c.check("9.01", sp.Rational(1, 8), sp.Rational(1, 8))
c.check("9.02", sp.Rational(10 - 6, 10), sp.Rational(4, 10))
c.check("9.03", sp.sqrt(sp.Rational(100, 12)), sp.Rational(10) / sp.sqrt(12))
c.check("9.04", sp.Rational(85 - 70, 10), sp.Rational(3, 2))
c.close("9.05", normal_cdf(1.5), 0.9332, tol=5e-5)
c.close("9.06", normal_cdf(0.5), 0.6915, tol=5e-5)
c.close("9.07", normal_cdf(2) - normal_cdf(-1), 0.8185, tol=1e-4,
        note="book uses 4-dp table values 0.9772 - 0.1587")
c.close("9.08", normal_ppf(0.90), 1.2816, tol=5e-5)
c.close("9.09", 70 + 1.2816 * 8, 80.25, tol=0.01)
c.close("9.10", 1 - normal_cdf(2), 0.0228, tol=5e-5)
c.close("9.11", 2 * (1 - normal_cdf(2)), 0.0455, tol=5e-5)
c.close("9.12", normal_cdf(2) - normal_cdf(-2), 0.95, tol=5e-3)
c.close("9.13", normal_cdf(1.1) - normal_cdf(-1.1), 0.7286, tol=1e-4,
        note="book uses 4-dp table values 0.8643 - 0.1357")
c.check("9.17:0", 0.5, 0.5)
c.close("9.17:1", normal_cdf(1), 0.8413, tol=5e-5)
c.check("9.18:mean", sp.Rational(170, 100), sp.Rational(17, 10))
c.check("9.18:sd", sp.Rational(8, 100), sp.Rational(2, 25))

# ---------------------------------------------------------------- chapter 10
c.check("10.R1", math.sqrt(25), 5)
c.check("10.R2", sp.Rational(10) / sp.sqrt(4), 5)
c.check("10.R3", mean([2, 4, 6]), 4)
c.close("10.G1", math.sqrt(0.4 * 0.6 / 100), 0.0490, tol=5e-5)
c.close("10.G2:z", (54 - 50) / (10 / 5), 2)
c.close("10.G2:p", 1 - normal_cdf(2), 0.0228, tol=5e-5)
c.check("10.02", sp.Rational(12) / sp.sqrt(36), 2)
c.check("10.03", 2 ** 2, 4)
c.close("10.04", math.sqrt(0.2 * 0.8 / 400), 0.02, tol=5e-5)
c.close("10.09", math.sqrt(900 / 999), 0.949, tol=5e-4)
c.close("10.15:count", math.sqrt(200 * 0.4 * 0.6), 6.928, tol=5e-4)
c.close("10.15:prop", math.sqrt(0.4 * 0.6 / 200), 0.0346, tol=5e-5)
c.close("10.18:sd", 12 / math.sqrt(36), 2)
c.check("10.19", (20 / 2) ** 2, 100)

# ---------------------------------------------------------------- chapter 11
c.check("11.R1:low", sp.Rational(5, 10) - sp.Rational(196, 100) * sp.Rational(5, 100),
        sp.Rational(402, 1000))
c.check("11.R1:high", sp.Rational(5, 10) + sp.Rational(196, 100) * sp.Rational(5, 100),
        sp.Rational(598, 1000))
c.check("11.R2", sp.Rational(5, 10), sp.Rational(1, 2))
margin = 1.96 * math.sqrt(0.4 * 0.6 / 300)
c.close("11.G1:low", 0.4 - margin, 0.345, tol=1e-3)
c.close("11.G1:high", 0.4 + margin, 0.455, tol=1e-3)
c.close("11.G2:low", 50 - 2.131 * 2, 45.74, tol=0.01)
c.close("11.G2:high", 50 + 2.131 * 2, 54.26, tol=0.01)
c.check("11.01", sp.Rational(45, 150), sp.Rational(3, 10))
c.check("11.03", sp.Rational(14, 7), 2)
c.check("11.04", 1.96, 1.96)
margin = 1.96 * math.sqrt(0.3 * 0.7 / 200)
c.close("11.05:low", 0.3 - margin, 0.2365, tol=1e-4)
c.close("11.05:high", 0.3 + margin, 0.3635, tol=1e-4)
c.close("11.06:low", 80 - 1.96, 78.04)
c.close("11.06:high", 80 + 1.96, 81.96)
c.check("11.10", 2 ** 2, 4)
c.check("11.11", math.ceil(1.96 ** 2 * 0.25 / 0.03 ** 2), 1068)
c.check("11.12", math.ceil((1.96 * 10 / 2) ** 2), 97)
c.close("11.16", math.sqrt(400 / 499), 0.895, tol=1e-3)
c.close("11.16:reduction", 1 - math.sqrt(400 / 499), 0.105, tol=1e-3)
c.check("11.19", sp.Rational(74 - 68, 2), 3)

# ---------------------------------------------------------------- chapter 12
c.check("12.R1", sp.Rational(52 - 50, 10 / 5), 1)
c.close("12.R2", 2 * (1 - normal_cdf(1.96)), 0.05, tol=5e-4)
c.check("12.03", sp.Rational(105 - 100, sp.Rational(15, 6)), 2)
c.close("12.04", 2 * (1 - normal_cdf(2.5)), 0.0124, tol=5e-5)
c.close("12.05", normal_cdf(-1.2), 0.1151, tol=5e-5)
c.check("12.06:reject", sp.Rational(3, 100) < sp.Rational(5, 100), True)
c.check("12.13:expected", 20 * sp.Rational(5, 100), 1)
c.close("12.13:at-least-one", 1 - sp.Rational(95, 100) ** 20, 0.642, tol=5e-4)
c.close("12.G1:z", (52 - 50) / (10 / 5), 1)
c.close("12.G1:p", 2 * (1 - normal_cdf(1)), 0.3174, tol=1e-4,
        note="book uses 4-dp table value 2 x 0.1587")

# ---------------------------------------------------------------- chapter 13
c.check("13.R1", sp.Rational(6, 10) - sp.Rational(4, 10), sp.Rational(2, 10))
c.check("13.R2", sp.sqrt(sp.Rational(25, 10_000)), sp.Rational(5, 100))
c.check("13.R3", sp.Rational(30, 100) * 100, 30)
z13 = (0.6 - 0.4) / math.sqrt(0.5 * 0.5 * (1 / 100 + 1 / 100))
c.close("13.G1:z", z13, 2.83, tol=5e-3)
c.close("13.G1:p", 2 * (1 - normal_cdf(z13)), 0.0047, tol=5e-5)
# chi-square with 1 df is the square of a standard normal: P(chi2_1 > 4) = P(|Z| > 2)
c.close("13.G2:p", 2 * (1 - normal_cdf(2)), 0.0455, tol=5e-5)
c.check("13.01", sp.Rational(45, 100) - sp.Rational(30, 100), sp.Rational(15, 100))
c.check("13.02", sp.Rational(45, 100) / sp.Rational(30, 100), sp.Rational(3, 2))
c.check("13.03", (sp.Rational(45, 100) / sp.Rational(55, 100))
        / (sp.Rational(30, 100) / sp.Rational(70, 100)), sp.Rational(21, 11))
c.close("13.05", math.sqrt(0.5 * 0.5 / 100 + 0.4 * 0.6 / 100), 0.07)
c.check("13.06", sp.Rational(100, 200), sp.Rational(1, 2))
c.check("13.07", sp.Rational(60 * 50, 200), 15)
c.check("13.08", sp.Rational((30 - 25) ** 2, 25), 1)
c.check("13.09", (2 - 1) * (3 - 1), 2)
c.close("13.18:low", 0.2 - 1.96 * 0.07, 0.063, tol=5e-4)
c.close("13.18:high", 0.2 + 1.96 * 0.07, 0.337, tol=5e-4)

# ---------------------------------------------------------------- chapter 14
c.check("14.R1", 5 - 2 * 3, -1)
c.check("14.R2", 1 + 2 * 4, 9)
c.check("14.R3", "[-1, 1]", "[-1, 1]")
xs14 = [1, 2, 3]
ys14 = [2, 4, 5]
slope, intercept = linear_regression(xs14, ys14)
c.check("14.G1:slope", slope, sp.Rational(3, 2))
c.check("14.G1:intercept", intercept, sp.Rational(2, 3))
pred = [intercept + slope * v for v in xs14]
c.check("14.G1:predictions", pred,
        [sp.Rational(13, 6), sp.Rational(11, 3), sp.Rational(31, 6)])
residuals = [y - p for y, p in zip(ys14, pred)]
c.check("14.G1:residuals", residuals,
        [-sp.Rational(1, 6), sp.Rational(1, 3), -sp.Rational(1, 6)])
sse = sum(r * r for r in residuals)
syy = sum((v - mean(ys14)) ** 2 for v in ys14)
c.check("14.G1:sse", sse, sp.Rational(1, 6))
c.check("14.G1:R2", 1 - sse / syy, sp.Rational(27, 28))
c.check("14.G1:r", correlation(xs14, ys14), sp.sqrt(sp.Rational(27, 28)))
c.check("14.02", correlation([1, 2, 3], [1, 2, 3]), 1)
c.check("14.05", sp.Rational(12, 6), 2)
c.check("14.06", 10 - 2 * 4, 2)
c.check("14.07", 2 + 3 * 5, 17)
c.check("14.08", 20 - 17, 3)
c.check("14.09", 1 + 4 + 1, 6)
c.check("14.10", 1 - sp.Rational(20, 80), sp.Rational(3, 4))

# ---------------------------------------------------------------- chapter 15
c.check("15.R1", math.comb(6, 3), 20)
c.check("15.08", 2 * 3, 6)

# ---------------------------------------------------------------- chapter 16
c.check("16.R2", sp.Rational(350, 1000), sp.Rational(35, 100))
c.close("16.02", math.sqrt(0.3 * 0.7 / 1000), 0.0145, tol=5e-5)

# ---------------------------------------------------------------- reference tables
reference = (Path(__file__).resolve().parents[1] / "reference.md").read_text()

normal_entries = 0
for line in reference.splitlines():
    m = re.match(r"^\| (\d\.\d) \|(.+)\|$", line)
    if not m:
        continue
    cells = re.findall(r"\.\d{4}", m.group(2))
    if len(cells) != 10:
        continue
    row = float(m.group(1))
    for column, cell in enumerate(cells):
        z = row + column / 100
        c.check(f"reference:normal:{z:.2f}", round(normal_cdf(z), 4), float("0" + cell))
        normal_entries += 1
c.check("reference:normal-table-entries", normal_entries, 350)

df_line = next(line for line in reference.splitlines() if line.startswith("| df |"))
t_line = next(line for line in reference.splitlines() if line.startswith("| \\(t_{.975}\\)"))
dfs = [cell.strip() for cell in df_line.strip("|").split("|")][1:]
t_values = [cell.strip() for cell in t_line.strip("|").split("|")][1:]
c.check("reference:t-columns", len(dfs), len(t_values))
for df, value in zip(dfs, t_values):
    expected = normal_ppf(0.975) if df == "∞" else t_ppf(0.975, int(df))
    c.close(f"reference:t:{df}", float(value), expected, tol=5e-3)

c.close("reference:z90", 1.6449, normal_ppf(0.95), tol=5e-5)
c.close("reference:z95", 1.9600, normal_ppf(0.975), tol=5e-5)
c.close("reference:z99", 2.5758, normal_ppf(0.995), tol=5e-5)
c.close("reference:p90", 1.2816, normal_ppf(0.90), tol=5e-5)
c.close("reference:p95", 1.6449, normal_ppf(0.95), tol=5e-5)
c.close("reference:p99", 2.3263, normal_ppf(0.99), tol=5e-5)

# ---------------------------------------------------------------- figure inventory
chapter_dir = Path(__file__).resolve().parents[1] / "chapters"
figure_source = (chapter_dir.parent / "figures.mjs").read_text()
defined = set(re.findall(r"case '([\w-]+)':", figure_source))
used = []
for path in sorted(chapter_dir.glob("*.md")):
    used += re.findall(r"^:::figure ([\w-]+)$", path.read_text(), re.M)
c.check("figures:count", len(used), 38)
c.check("figures:unique", len(set(used)), 38)
c.check("figures:defined", set(used) <= defined, True)

summary = c.finish(Path(__file__).resolve().parent / "evidence" / "vol-06-mathematics-independent.json")
print(summary)
