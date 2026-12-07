"""Exact and statistical checks of recorded results, examples, and reference tables.

This is not a prose proof verifier. It checks the arithmetic behind selected
answers, the structure of every chapter, and the supplied normal/t tables
against independent numerical evaluation.
"""
import hashlib
import json
import math
import re
from pathlib import Path

import sympy as sp
import scipy.stats as st

root = Path(__file__).parent
checks = []


def check(name, actual, expected=True):
    if isinstance(actual, (list, tuple)) or isinstance(expected, (list, tuple)):
        good = len(actual) == len(expected) and all(
            sp.simplify(sp.sympify(a) - sp.sympify(e)) == 0 for a, e in zip(actual, expected)
        )
    elif isinstance(actual, str) or isinstance(expected, str):
        good = actual == expected
    elif isinstance(actual, bool) or isinstance(expected, bool):
        good = bool(actual) == bool(expected)
    else:
        good = sp.simplify(sp.sympify(actual) - sp.sympify(expected)) == 0
    assert good, f"{name}: {actual} != {expected}"
    checks.append(name)


def close(name, actual, expected, tol=1.5e-4):
    diff = abs(float(actual) - float(expected))
    assert diff <= tol, f"{name}: {actual} != {expected} (diff {diff})"
    checks.append(name)


def mean(xs):
    xs = list(xs)
    return sp.Rational(sum(xs), len(xs))


def median(xs):
    xs = sorted(xs)
    n = len(xs)
    return sp.Rational(xs[n // 2]) if n % 2 else sp.Rational(xs[n // 2 - 1] + xs[n // 2], 2)


def halves_quartiles(xs):
    xs = sorted(xs)
    n = len(xs)
    if n % 2:
        lower, upper = xs[: n // 2], xs[n // 2 + 1:]
    else:
        lower, upper = xs[: n // 2], xs[n // 2:]
    return median(lower), median(upper)


def pop_var(xs):
    m = mean(xs)
    return sum((x - m) ** 2 for x in xs) / len(xs)


def sample_var(xs):
    m = mean(xs)
    return sum((x - m) ** 2 for x in xs) / (len(xs) - 1)


# ---------------------------------------------------------------- structure
chapter_paths = sorted((root / "chapters").glob("*.md"))
check("structure:chapter-count", len(chapter_paths), 16)
labels = []
hashes = {}
headings = [
    "Readiness check",
    "Guided practice",
    "Chapter summary",
    "A. Fluency",
    "B. Understanding",
    "C. Error analysis",
    "D. Applications",
    "E. Transfer and review",
    "F. Optional challenge",
]
for number, path in enumerate(chapter_paths, 1):
    text = path.read_text()
    hashes[path.name] = hashlib.sha256(text.encode()).hexdigest()
    check(f"structure:{number}:filename", path.name.startswith(f"{number:02d}-"))
    q, a = text.split("<!-- SOLUTIONS -->")
    qs = re.findall(r"^- \*\*(\d+\.(?:R\d+|G\d+|\d+)):\*\*", q, re.M)
    ans = re.findall(r"^\*\*(\d+\.(?:R\d+|G\d+|\d+))\*\*", a, re.M)
    check(
        f"structure:{number}:labels",
        qs == ans and len(qs) == 25 and all(x.startswith(f"{number}.") for x in qs),
    )
    rs = [x for x in qs if re.fullmatch(rf"{number}\.R\d+", x)]
    gs = [x for x in qs if re.fullmatch(rf"{number}\.G\d+", x)]
    ns = [x for x in qs if re.fullmatch(rf"{number}\.\d+", x)]
    check(f"structure:{number}:types", (len(rs), len(gs), len(ns)), (3, 2, 20))
    check(f"structure:{number}:inline-delims", text.count("\\("), text.count("\\)"))
    check(
        f"structure:{number}:display-delims",
        len(re.findall(r"^\\\[$", text, re.M)),
        len(re.findall(r"^\\\]$", text, re.M)),
    )
    check(
        f"structure:{number}:figures",
        len(re.findall(r"^:::figure ", text, re.M)),
        len(re.findall(r"^:::$", text, re.M)),
    )
    for heading in headings:
        check(f"structure:{number}:heading:{heading}", heading in q)
    check(f"structure:{number}:title", bool(re.match(rf"^# {number}\. ", text)))
    labels += qs
check("structure:total", len(labels), 400)
check("structure:unique", len(set(labels)), 400)

figure_source = (root / "figures.mjs").read_text()
defined_figures = set(re.findall(r"case '([\w-]+)':", figure_source))
used_figures = set()
for path in chapter_paths:
    used_figures |= set(re.findall(r"^:::figure ([\w-]+)$", path.read_text(), re.M))
check("structure:figures-defined", used_figures <= defined_figures)
check("structure:figures-used", len(used_figures))

# ---------------------------------------------------------------- chapter 1
check("1.R3", mean([4, 6, 8, 10]), 7)
check("1.15", mean([2, 4, 4, 9]), sp.Rational(19, 4))
check("1.16", median([2, 4, 4, 9]), 4)

# ---------------------------------------------------------------- chapter 2
check("2.R2", 8 - 3, 5)
data = [2, 3, 3, 4, 4, 4, 5]
check("2.G1:freq", [data.count(v) for v in sorted(set(data))], [1, 2, 3, 1])
data = [1, 2, 2, 3, 4, 5, 5, 6, 7, 8, 9, 9, 10, 12, 14, 15, 20]
edges = [(1, 4), (5, 8), (9, 12), (13, 16), (17, 20)]
check("2.G2:bins", [sum(lo <= x <= hi for x in data) for lo, hi in edges], [5, 5, 4, 2, 1])
check("2.02", sp.Rational(15, 60), sp.Rational(1, 4))
check("2.03", 4 + 6 + 5, 15)
check("2.17", sp.Rational(0 * 2 + 1 * 5 + 2 * 3, 10), sp.Rational(11, 10))
check("2.18", sp.Rational(2 + 5 + 3, 10), 1)

# ---------------------------------------------------------------- chapter 3
check("3.R1", mean([2, 4, 9]), 5)
check("3.R2", median([3, 8]), sp.Rational(11, 2))
check("3.R3", 9 - 1, 8)
xs = [2, 4, 4, 4, 5, 7]
check("3.G1:mean", mean(xs), sp.Rational(13, 3))
check("3.G1:median", median(xs), 4)
check("3.G1:var", sample_var(xs), sp.Rational(8, 3))
q1, q3 = halves_quartiles(range(1, 9))
check("3.G2:q1", q1, sp.Rational(5, 2))
check("3.G2:median", median(range(1, 9)), sp.Rational(9, 2))
check("3.G2:q3", q3, sp.Rational(13, 2))
check("3.G2:iqr", q3 - q1, 4)
check("3.01", mean([3, 5, 7, 9, 11]), 7)
check("3.02", sp.Rational(2 * 3 + 3 * 4 + 4 * 2, 2 + 3 + 4), sp.Rational(26, 9))
check("3.03", median([1, 2, 4, 7, 9]), 4)
check("3.04", median([14, 16]), 15)
check("3.09:lower-fence", 4 - sp.Rational(3, 2) * sp.Rational(11, 2), -sp.Rational(17, 4))
check("3.09:upper-fence", sp.Rational(19, 2) + sp.Rational(3, 2) * sp.Rational(11, 2), sp.Rational(71, 4))
check("3.09:outlier", 20 > sp.Rational(71, 4), True)
check("3.10", sample_var([1, 2, 3, 4]), sp.Rational(5, 3))
check("3.11", pop_var([1, 2, 3, 4]), sp.Rational(5, 4))
check("3.12", sp.sqrt(sp.Rational(40, 15)), sp.sqrt(sp.Rational(8, 3)))
check("3.15", sp.Rational(70 - 60, 5), 2)
check("3.16", sp.Rational(5, 50) > sp.Rational(8, 100), True)

# ---------------------------------------------------------------- chapter 4
check("4.R1", math.factorial(3), 6)
check("4.R2", sp.Rational(3, 6), sp.Rational(1, 2))
check("4.R3", 1 - sp.Rational(3, 10), sp.Rational(7, 10))
dice = [(a, b) for a in range(1, 7) for b in range(1, 7)]
check("4.G1", sp.Rational(sum(a + b == 7 for a, b in dice), 36), sp.Rational(1, 6))
check("4.G2", math.comb(6, 3), 20)
check("4.01", 2 ** 2, 4)
check("4.02", 3 * 4, 12)
check("4.03", math.perm(5, 2), 20)
check("4.04", math.comb(7, 3), 35)
check("4.05", sp.Rational(5, 8) * sp.Rational(4, 7), sp.Rational(5, 14))
check("4.06", sp.Rational(5, 8) ** 2, sp.Rational(25, 64))
check("4.07", 1 - sp.Rational(1, 4), sp.Rational(3, 4))
check("4.08", 1 - sp.Rational(4, 100), sp.Rational(24, 25))
check("4.09", sp.Rational(2, 10) + sp.Rational(5, 10), sp.Rational(7, 10))
check("4.10", sp.Rational(5, 10) + sp.Rational(4, 10) - sp.Rational(2, 10), sp.Rational(7, 10))
check(
    "4.11",
    sp.Rational(4, 10) + sp.Rational(3, 10) + sp.Rational(2, 10)
    - sp.Rational(1, 10) - sp.Rational(1, 10) - sp.Rational(1, 10) + sp.Rational(5, 100),
    sp.Rational(65, 100),
)
birthday = sp.Rational(365 * 364 * 363, 365 ** 3)
close("4.15:all-different", float(birthday), 0.9918)
close("4.15:match", float(1 - birthday), 0.0082)
check("4.16", math.factorial(4) // math.factorial(2), 12)
check("4.17", math.comb(5, 2) - math.comb(2, 2), 9)
check("4.18", sp.Rational(5, 8) * sp.Rational(3, 7), sp.Rational(15, 56))
check("4.19", 1 - sp.Rational(9, 10) ** 3, sp.Rational(271, 1000))
q = sp.Rational(1, 7)
check("4.20:total", 5 * q + 2 * q, 1)
check("4.20:P6", 2 * q, sp.Rational(2, 7))

# ---------------------------------------------------------------- chapter 5
check("5.R1", sp.Rational(2, 10) / sp.Rational(5, 10), sp.Rational(4, 10))
check("5.R2", sp.Rational(3, 10) * sp.Rational(4, 10), sp.Rational(12, 100))
check("5.G1", sp.Rational(70, 120), sp.Rational(7, 12))
positive = sp.Rational(1, 100) * sp.Rational(99, 100)
total = positive + sp.Rational(99, 100) * sp.Rational(5, 100)
check("5.G2", positive / total, sp.Rational(1, 6))
check("5.01", sp.Rational(70, 120), sp.Rational(7, 12))
check("5.02", sp.Rational(6, 10) * sp.Rational(5, 10), sp.Rational(3, 10))
check(
    "5.03",
    sp.Rational(6, 10) * sp.Rational(2, 100) + sp.Rational(4, 10) * sp.Rational(5, 100),
    sp.Rational(32, 1000),
)
check("5.04", sp.Rational(4, 10) * sp.Rational(5, 10) == sp.Rational(2, 10), True)
check("5.06", sp.Rational(sum(o == ("B", "B") for o in [(a, b) for a in "BG" for b in "BG"] if "B" in o),
                        sum("B" in o for o in [(a, b) for a in "BG" for b in "BG"])), sp.Rational(1, 3))
check(
    "5.07",
    sp.Rational(2, 10) * sp.Rational(9, 10)
    / (sp.Rational(2, 10) * sp.Rational(9, 10) + sp.Rational(8, 10) * sp.Rational(1, 10)),
    sp.Rational(9, 13),
)
check("5.08", sp.Rational(7, 10) * sp.Rational(6, 10), sp.Rational(42, 100))
check("5.09:differ", sp.Rational(4, 7) != sp.Rational(5, 8), True)
check("5.10", sp.Rational(5, 8) * sp.Rational(3, 7) * sp.Rational(4, 6), sp.Rational(5, 28))
check(
    "5.11",
    (sp.Rational(6, 10) * sp.Rational(2, 100))
    / (sp.Rational(6, 10) * sp.Rational(2, 100) + sp.Rational(4, 10) * sp.Rational(5, 100)),
    sp.Rational(375, 1000),
)
check(
    "5.12",
    (sp.Rational(2, 100) * sp.Rational(9, 10))
    / (sp.Rational(2, 100) * sp.Rational(9, 10) + sp.Rational(98, 100) * sp.Rational(1, 10)),
    sp.Rational(18, 116),
)
check("5.13", sp.Rational(99, 594), sp.Rational(1, 6))
check(
    "5.17",
    sp.Rational(2, 10) / (sp.Rational(5, 10) * sp.Rational(4, 10) + sp.Rational(5, 10) * sp.Rational(2, 10)),
    sp.Rational(2, 3),
)
check("5.18", sp.Rational(1, 3) * (sp.Rational(1, 3) + sp.Rational(2, 3) + 1), sp.Rational(2, 3))
check(
    "5.19",
    sp.Rational(5, 8) * sp.Rational(4, 7) + sp.Rational(3, 8) * sp.Rational(5, 7),
    sp.Rational(5, 8),
)

# ---------------------------------------------------------------- chapter 6
check("6.R1", mean([1, 2, 3]), 2)
check("6.R2", sp.Rational(2, 10) + sp.Rational(3, 10) + sp.Rational(5, 10), 1)
check("6.R3", 5 - 2 ** 2, 1)
vals = [0, 1, 2]
probs = [sp.Rational(2, 10), sp.Rational(5, 10), sp.Rational(3, 10)]
expect = sum(x * p for x, p in zip(vals, probs))
second = sum(x * x * p for x, p in zip(vals, probs))
variance = second - expect ** 2
check("6.G1:mean", expect, sp.Rational(11, 10))
check("6.G1:var", variance, sp.Rational(49, 100))
check("6.G1:sd", sp.sqrt(variance), sp.Rational(7, 10))
check("6.G2:mean", 3 * expect + 2, sp.Rational(53, 10))
check("6.G2:sd", 3 * sp.sqrt(variance), sp.Rational(21, 10))
check("6.01", mean([1, 2, 3, 4, 5, 6]), sp.Rational(7, 2))
check("6.02", sp.Rational(15, 8) + 6 * sp.Rational(3, 8), sp.Rational(33, 8))
check("6.03:var", sp.Rational(91, 6) - (sp.Rational(7, 2)) ** 2, sp.Rational(35, 12))
check("6.03:sd", sp.sqrt(sp.Rational(91, 6) - (sp.Rational(7, 2)) ** 2), sp.sqrt(sp.Rational(35, 12)))
check("6.04", 2 * 3 + 5, 11)
check("6.05", 4 * 9, 36)
check("6.06", 2 + 3, 5)
check("6.07", 4 + 9, 13)
check("6.08", 4 + 9, 13)
check("6.09", 4 + 9 + 2 * 2, 17)
check("6.10", 8 - 2 * 3, 2)
check("6.11", sp.Rational(2, 2 * 5), sp.Rational(1, 5))
check("6.12", 3 + 2 ** 2, 7)
check("6.13", 95 * sp.Rational(1, 100) - 5 * sp.Rational(99, 100), -4)
check("6.14:payout", 10_000 * sp.Rational(2, 100), 200)
check("6.14:profit", 250 - 200, 50)
check("6.16:mean", 0 * sp.Rational(7, 10) + 1 * sp.Rational(3, 10), sp.Rational(3, 10))
check("6.16:var", sp.Rational(3, 10) * sp.Rational(7, 10), sp.Rational(21, 100))
check("6.17:mean", 10 * sp.Rational(3, 10), 3)
check("6.17:var", 10 * sp.Rational(21, 100), sp.Rational(21, 10))
check("6.18", sp.Rational(2, 10) + sp.Rational(3, 10), sp.Rational(1, 2))
check("6.19", sp.Rational(2, 100), sp.Rational(1, 50))

# ---------------------------------------------------------------- chapter 7
check("7.R1", math.comb(5, 2), 10)
check("7.R2", sp.Rational(2, 10) ** 2, sp.Rational(1, 25))
check("7.R3", 1 / sp.Rational(2, 10), 5)
check("7.G1", math.comb(5, 2) * sp.Rational(2, 10) ** 2 * sp.Rational(8, 10) ** 3, sp.Rational(2048, 10_000))
check("7.G2", sp.Rational(8, 10) ** 2 * sp.Rational(2, 10), sp.Rational(128, 1000))
check("7.01", sp.Rational(4, 10) * sp.Rational(6, 10), sp.Rational(24, 100))
check("7.02", math.comb(4, 2) * sp.Rational(1, 2) ** 4, sp.Rational(375, 1000))
check("7.03", 1 - sp.Rational(9, 10) ** 3, sp.Rational(271, 1000))
check("7.04", sp.Rational(8, 10) ** 5, sp.Rational(32768, 100_000))
check("7.05:mean", 100 * sp.Rational(3, 10), 30)
check("7.05:var", 100 * sp.Rational(3, 10) * sp.Rational(7, 10), 21)
check(
    "7.08",
    sp.Rational(8, 10) ** 5 + math.comb(5, 1) * sp.Rational(2, 10) * sp.Rational(8, 10) ** 4,
    sp.Rational(73728, 100_000),
)
check("7.09", sp.Rational(8, 10) ** 3 * sp.Rational(2, 10), sp.Rational(1024, 10_000))
check("7.10", 1 / sp.Rational(25, 100), 4)
check("7.11", sp.Rational(8, 10) ** 2, sp.Rational(64, 100))
check("7.14:mean", 20 * sp.Rational(3, 10), 6)
check("7.14:var", 20 * sp.Rational(3, 10) * sp.Rational(7, 10), sp.Rational(42, 10))
check("7.17", 200 * sp.Rational(35, 100), 70)
close("7.18", float(sp.Rational(95, 100) ** 10), 0.5987)
check("7.19", 1000 * sp.Rational(2, 100) * 80, 1600)

# ---------------------------------------------------------------- chapter 8
check("8.R1", sp.exp(0), 1)
k8 = sp.Symbol("k8", integer=True, nonnegative=True)
check("8.R2:var", sp.summation((k8 - 3) ** 2 * sp.exp(-3) * 3 ** k8 / sp.factorial(k8), (k8, 0, sp.oo)), 3)
check("8.R2:sd", sp.sqrt(sp.summation((k8 - 3) ** 2 * sp.exp(-3) * 3 ** k8 / sp.factorial(k8), (k8, 0, sp.oo))), sp.sqrt(3))
check("8.R3", math.comb(10, 2), 45)
close("8.G1:0", math.exp(-2), 0.1353)
close("8.G1:1", 2 * math.exp(-2), 0.2707)
check("8.G2", sp.Rational(math.comb(3, 1) * math.comb(7, 1), math.comb(10, 2)), sp.Rational(7, 15))
close("8.01", math.exp(-4), 0.0183)
close("8.02", 4 * math.exp(-4), 0.0733)
close("8.03", 3 * math.exp(-2), 0.4060)
check("8.04:sd", sp.sqrt(9), 3)
check("8.05:half-hour", 6 * sp.Rational(1, 2), 3)
check("8.05:two-hours", 6 * 2, 12)
check("8.07", 5 * sp.Rational(3, 10), sp.Rational(3, 2))
check("8.08", 5 * sp.Rational(3, 10) * sp.Rational(7, 10) * sp.Rational(5, 9), sp.Rational(7, 12))
check("8.09", math.comb(2, 1) * sp.Rational(1, 2) ** 2 * sp.Rational(1, 2), sp.Rational(1, 4))
check(
    "8.10",
    sp.Rational(math.factorial(5), math.factorial(3)) * sp.Rational(2, 10) * sp.Rational(3, 10) * sp.Rational(5, 10) ** 3,
    sp.Rational(15, 100),
)
check("8.11:mean", mean([1, 2, 3, 4, 5, 6]), sp.Rational(7, 2))
check("8.11:var", pop_var([1, 2, 3, 4, 5, 6]), sp.Rational(35, 12))
close("8.16", math.exp(-1), 0.3679)
close("8.17", 1 - math.exp(-3), 0.9502)
close("8.18", math.exp(-sp.Rational(1, 2)), 0.6065)

# ---------------------------------------------------------------- chapter 9
check("9.R1", sp.Rational(70 - 60, 5), 2)
close("9.05", st.norm.cdf(1.5), 0.9332)
close("9.06", st.norm.cdf(0.5), 0.6915)
close("9.07", st.norm.cdf(2) - st.norm.cdf(-1), 0.8185)
close("9.08", st.norm.ppf(0.90), 1.2816)
check("9.G1:height", (10 - 0) * sp.Rational(1, 10), 1)
check("9.G1:prob", sp.Rational(5 - 2, 10), sp.Rational(3, 10))
check("9.G1:mean", sp.Rational(0 + 10, 2), 5)
close("9.G2:z", (115 - 100) / 15, 1)
close("9.G2:p", st.norm.cdf(1), 0.8413)
close("9.G2:middle", st.norm.cdf(1) - st.norm.cdf(-1), 0.6827)
check("9.01", (8 - 0) * sp.Rational(1, 8), 1)
check("9.02", sp.Rational(10 - 6, 10), sp.Rational(4, 10))
check("9.03", sp.sqrt(sp.Rational(100, 12)), sp.Rational(10) / sp.sqrt(12))
check("9.04", sp.Rational(85 - 70, 10), sp.Rational(3, 2))
close("9.09", 70 + 1.2816 * 8, 80.25, tol=0.01)
close("9.10", st.norm.sf(2), 0.0228)
close("9.11", 2 * st.norm.sf(2), 0.0455)
close("9.12", st.norm.cdf(2) - st.norm.cdf(-2), 0.95, tol=0.005)
close("9.13", st.norm.cdf(1.1) - st.norm.cdf(-1.1), 0.7286)
close("9.17:0", st.norm.cdf(0), 0.5)
close("9.17:1", st.norm.cdf(1), 0.8413)

# ---------------------------------------------------------------- chapter 10
check("10.R1", math.sqrt(25), 5)
check("10.R2", sp.Rational(10) / sp.sqrt(4), 5)
check("10.R3", mean([2, 4, 6]), 4)
close("10.G1", math.sqrt(0.4 * 0.6 / 100), 0.0490)
close("10.G2:p", st.norm.sf(2), 0.0228)
check("10.02", sp.Rational(12) / sp.sqrt(36), 2)
check("10.03", 2 ** 2, 4)
close("10.04", math.sqrt(0.2 * 0.8 / 400), 0.02)
close("10.09", math.sqrt(900 / 999), 0.949, tol=5e-4)
close("10.15:count", math.sqrt(200 * 0.4 * 0.6), 6.928, tol=5e-4)
close("10.15:prop", math.sqrt(0.4 * 0.6 / 200), 0.0346)
close("10.18:sd", 12 / math.sqrt(36), 2)
check("10.19", (20 / 2) ** 2, 100)

# ---------------------------------------------------------------- chapter 11
check("11.R1:low", sp.Rational(5, 10) - sp.Rational(196, 100) * sp.Rational(5, 100), sp.Rational(402, 1000))
check("11.R1:high", sp.Rational(5, 10) + sp.Rational(196, 100) * sp.Rational(5, 100), sp.Rational(598, 1000))
check("11.R2", sp.Rational(5, 10), sp.Rational(1, 2))
margin = 1.96 * math.sqrt(0.4 * 0.6 / 300)
close("11.G1:low", 0.4 - margin, 0.345, tol=1e-3)
close("11.G1:high", 0.4 + margin, 0.455, tol=1e-3)
close("11.G2:low", 50 - 2.131 * 2, 45.74, tol=0.01)
close("11.G2:high", 50 + 2.131 * 2, 54.26, tol=0.01)
check("11.01", sp.Rational(45, 150), sp.Rational(3, 10))
check("11.03", sp.Rational(14, 7), 2)
margin = 1.96 * math.sqrt(0.3 * 0.7 / 200)
close("11.05:low", 0.3 - margin, 0.2365, tol=1e-4)
close("11.05:high", 0.3 + margin, 0.3635, tol=1e-4)
close("11.06:low", 80 - 1.96, 78.04)
close("11.06:high", 80 + 1.96, 81.96)
check("11.10", 2 ** 2, 4)
check("11.11", math.ceil(1.96 ** 2 * 0.25 / 0.03 ** 2), 1068)
check("11.12", math.ceil((1.96 * 10 / 2) ** 2), 97)
close("11.16", math.sqrt(400 / 499), 0.895, tol=1e-3)
check("11.19", sp.Rational(74 - 68, 2), 3)

# ---------------------------------------------------------------- chapter 12
check("12.R1", sp.Rational(52 - 50, 10 / 5), 1)
close("12.R2", 2 * st.norm.sf(1.96), 0.05, tol=5e-4)
check("12.03", sp.Rational(105 - 100, sp.Rational(15, 6)), 2)
close("12.04", 2 * st.norm.sf(2.5), 0.0124)
close("12.05", st.norm.cdf(-1.2), 0.1151)
check("12.13:expected", 20 * sp.Rational(5, 100), 1)
close("12.13:at-least-one", 1 - sp.Rational(95, 100) ** 20, 0.642, tol=5e-4)
close("12.G1:z", (52 - 50) / (10 / 5), 1)
close("12.G1:p", 2 * st.norm.sf(1), 0.3174)

# ---------------------------------------------------------------- chapter 13
check("13.R1", sp.Rational(6, 10) - sp.Rational(4, 10), sp.Rational(2, 10))
check("13.R2", sp.sqrt(sp.Rational(25, 10_000)), sp.Rational(5, 100))
check("13.R3", sp.Rational(30, 100) * 100, 30)
z = (0.6 - 0.4) / math.sqrt(0.5 * 0.5 * (1 / 100 + 1 / 100))
close("13.G1:z", z, 2.83, tol=5e-3)
close("13.G1:p", 2 * st.norm.sf(z), 0.0047, tol=5e-5)
close("13.G2:p", st.chi2.sf(4, 1), 0.0455)
check("13.01", sp.Rational(45, 100) - sp.Rational(30, 100), sp.Rational(15, 100))
check("13.02", sp.Rational(45, 100) / sp.Rational(30, 100), sp.Rational(3, 2))
check(
    "13.03",
    (sp.Rational(45, 100) / sp.Rational(55, 100)) / (sp.Rational(30, 100) / sp.Rational(70, 100)),
    sp.Rational(21, 11),
)
close("13.05", math.sqrt(0.5 * 0.5 / 100 + 0.4 * 0.6 / 100), 0.07)
check("13.06", sp.Rational(100, 200), sp.Rational(1, 2))
check("13.07", sp.Rational(60 * 50, 200), 15)
check("13.08", sp.Rational((30 - 25) ** 2, 25), 1)
check("13.09", (2 - 1) * (3 - 1), 2)
close("13.18:low", 0.2 - 1.96 * 0.07, 0.063, tol=5e-4)
close("13.18:high", 0.2 + 1.96 * 0.07, 0.337, tol=5e-4)

# ---------------------------------------------------------------- chapter 14
check("14.R1", 5 - 2 * 3, -1)
check("14.R2", 1 + 2 * 4, 9)
xs = [1, 2, 3]
ys = [2, 4, 5]
xbar, ybar = mean(xs), mean(ys)
sxx = sum((x - xbar) ** 2 for x in xs)
sxy = sum((x - xbar) * (y - ybar) for x, y in zip(xs, ys))
syy = sum((y - ybar) ** 2 for y in ys)
slope = sxy / sxx
intercept = ybar - slope * xbar
check("14.G1:slope", slope, sp.Rational(3, 2))
check("14.G1:intercept", intercept, sp.Rational(2, 3))
pred = [intercept + slope * x for x in xs]
check("14.G1:predictions", pred, [sp.Rational(13, 6), sp.Rational(11, 3), sp.Rational(31, 6)])
residuals = [y - p for y, p in zip(ys, pred)]
check("14.G1:residuals", residuals, [-sp.Rational(1, 6), sp.Rational(1, 3), -sp.Rational(1, 6)])
sse = sum(r * r for r in residuals)
check("14.G1:sse", sse, sp.Rational(1, 6))
check("14.G1:R2", 1 - sse / syy, sp.Rational(27, 28))
check("14.G1:r", sxy / sp.sqrt(sxx * syy), sp.sqrt(sp.Rational(27, 28)))
check("14.05", sp.Rational(12, 6), 2)
check("14.06", 10 - 2 * 4, 2)
check("14.07", 2 + 3 * 5, 17)
check("14.08", 20 - 17, 3)
check("14.09", 1 + 4 + 1, 6)
check("14.10", 1 - sp.Rational(20, 80), sp.Rational(3, 4))

# ---------------------------------------------------------------- chapter 15
check("15.R1", math.comb(6, 3), 20)
check("15.08", 2 * 3, 6)

# ---------------------------------------------------------------- chapter 16
check("16.R2", sp.Rational(350, 1000), sp.Rational(35, 100))
close("16.02", math.sqrt(0.3 * 0.7 / 1000), 0.0145)

# ---------------------------------------------------------------- reference tables
reference = (root / "reference.md").read_text()

def ten_thousandths(v):
    return math.floor(v * 10000 + 0.5)


normal_rows = re.findall(r"^\| (\d\.\d) \|(.+)\|$", reference, re.M)
normal_entries = 0
for row, cells in normal_rows:
    values = re.findall(r"\.\d{4}", cells)
    if len(values) != 10:
        continue
    for column, value in enumerate(values):
        z = float(row) + column / 100
        check(f"reference:normal:{z:.2f}", ten_thousandths(st.norm.cdf(z)), int(value[1:]))
        normal_entries += 1
check("reference:normal-table-entries", normal_entries, 350)

lines = reference.splitlines()
df_line = next(line for line in lines if line.startswith("| df |"))
t_line = next(line for line in lines if line.startswith("| \\(t_{.975}\\)"))
dfs = [cell.strip() for cell in df_line.strip("|").split("|")][1:]
t_values = [cell.strip() for cell in t_line.strip("|").split("|")][1:]
check("reference:t-columns", len(dfs), len(t_values))
for df, value in zip(dfs, t_values):
    expected = st.norm.ppf(0.975) if df == "∞" else st.t.ppf(0.975, int(df))
    decimals = len(value.split(".")[1]) if "." in value else 0
    close(f"reference:t:{df}", float(value), expected, tol=0.5 * 10 ** (-decimals) + 1e-12)

close("reference:z90", 1.6449, st.norm.ppf(0.95), tol=5e-5)
close("reference:z95", 1.9600, st.norm.ppf(0.975), tol=5e-5)
close("reference:z99", 2.5758, st.norm.ppf(0.995), tol=5e-5)
close("reference:p90", 1.2816, st.norm.ppf(0.90), tol=5e-5)
close("reference:p95", 1.6449, st.norm.ppf(0.95), tol=5e-5)
close("reference:p99", 2.3263, st.norm.ppf(0.99), tol=5e-5)
close("reference:empirical-1sd", st.norm.cdf(1) - st.norm.cdf(-1), 0.68, tol=0.005)
close("reference:empirical-2sd", st.norm.cdf(2) - st.norm.cdf(-2), 0.95, tol=0.005)
close("reference:empirical-3sd", st.norm.cdf(3) - st.norm.cdf(-3), 0.997, tol=0.001)

# ---------------------------------------------------------------- report
question_labels = sorted(
    {re.match(r"^\d+\.(?:R\d+|G\d+|\d+)", name)[0] for name in checks if re.match(r"^\d+\.", name)}
)
report = {
    "passed": True,
    "total_assertions": len(checks),
    "indexed_checks": sum(bool(re.match(r"^\d+\.", name)) for name in checks),
    "distinct_question_labels_checked": len(question_labels),
    "question_labels_checked": question_labels,
    "indexed_questions": len(labels),
    "source_sha256": hashes,
    "limitations": (
        "Selected exact recorded results, symbolic identities, structure checks, "
        "and reference-table values verified numerically. Not automatic verification "
        "of every printed answer or of prose reasoning."
    ),
}
(root / "mathematics-audit.json").write_text(json.dumps(report, indent=2))
print(json.dumps({k: v for k, v in report.items() if k not in ("source_sha256", "question_labels_checked")}, indent=2))
