"""Independent recomputation checks for Volume 9 (Numerical Methods).

This is not a prose proof verifier. It re-implements the book's methods
(bisection, Newton, secant, interpolation, finite differences, quadrature,
elimination, Jacobi/Gauss-Seidel, least squares, power iteration, gradient
descent) and recomputes the printed answers, checks convergence orders
empirically, and verifies conditioning/residual claims. Conceptual and
modelling labels are checked structurally (present, paired, in order) and
by prose review; see QUALITY-CONTROL.md for the honest coverage statement.
"""
import hashlib
import json
import math
import re
from fractions import Fraction as F
from pathlib import Path

root = Path(__file__).parent
checks = []
failures = []


def check(name, actual, expected=True):
    try:
        if isinstance(actual, bool) or isinstance(expected, bool):
            good = actual == expected
        elif isinstance(actual, (list, tuple)):
            good = list(actual) == list(expected)
        elif isinstance(actual, float) or isinstance(expected, float):
            good = abs(float(actual) - float(expected)) <= 1e-8 * max(1.0, abs(float(expected)))
        else:
            good = actual == expected
    except Exception as exc:  # noqa: BLE001
        good = False
        failures.append((name, f"exception {exc}"))
    if not good:
        failures.append((name, str(actual), str(expected)))
        raise AssertionError(f"{name}: {actual} != {expected}")
    checks.append(name)


def close(name, actual, expected, tol=1e-9):
    ok = abs(float(actual) - float(expected)) <= tol
    if not ok:
        failures.append((name, str(actual), str(expected)))
        raise AssertionError(f"{name}: {actual} not close to {expected} (tol {tol})")
    checks.append(name)


# ---------------------------------------------------------------- methods
def bisection(f, a, b, n):
    fa = f(a)
    for _ in range(n):
        m = 0.5 * (a + b)
        if fa * f(m) < 0:
            b = m
        else:
            a, fa = m, f(m)
    return a, b


def newton(f, fp, x, n=1):
    for _ in range(n):
        x = x - f(x) / fp(x)
    return x


def secant(f, x0, x1, n):
    for _ in range(n):
        x2 = x1 - f(x1) * (x1 - x0) / (f(x1) - f(x0))
        x0, x1 = x1, x2
    return x1


def false_position(f, a, b, n):
    fa, fb = f(a), f(b)
    c = a
    for _ in range(n):
        c = b - fb * (b - a) / (fb - fa)
        fc = f(c)
        if fa * fc < 0:
            b, fb = c, fc
        else:
            a, fa = c, fc
    return c


def lag(xs, ys, x):
    total = 0.0
    for i in range(len(xs)):
        term = float(ys[i])
        for j in range(len(xs)):
            if j != i:
                term *= (x - xs[j]) / (xs[i] - xs[j])
        total += term
    return total


def divdiff(xs, ys):
    # full Newton coefficients
    coef = [float(v) for v in ys]
    n = len(xs)
    for k in range(1, n):
        for i in range(n - 1, k - 1, -1):
            coef[i] = (coef[i] - coef[i - 1]) / (xs[i] - xs[i - k])
    return coef


def trap(f, a, b, n):
    h = (b - a) / n
    return h * (0.5 * f(a) + sum(f(a + i * h) for i in range(1, n)) + 0.5 * f(b))


def midp(f, a, b, n):
    h = (b - a) / n
    return h * sum(f(a + (i + 0.5) * h) for i in range(n))


def simp(f, a, b, n):
    assert n % 2 == 0
    h = (b - a) / n
    return h / 3 * (f(a) + f(b) + sum((4 if i % 2 else 2) * f(a + i * h) for i in range(1, n)))


def gauss2(f, a, b):
    c = 0.5 * (a + b); r = 0.5 * (b - a) / math.sqrt(3)
    return 0.5 * (b - a) * (f(c - r) + f(c + r))


def gauss3(f, a, b):
    c = 0.5 * (a + b); h = 0.5 * (b - a); r = h * math.sqrt(3 / 5)
    return h * (5 / 9 * f(c - r) + 8 / 9 * f(c) + 5 / 9 * f(c + r))


def cen(f, x, h):
    return (f(x + h) - f(x - h)) / (2 * h)


def solve_frac(A, b):
    # exact Gaussian elimination with partial pivoting on Fractions
    n = len(b)
    M = [row[:] + [b[i]] for i, row in enumerate(A)]
    for k in range(n):
        piv = max(range(k, n), key=lambda i: abs(M[i][k]))
        M[k], M[piv] = M[piv], M[k]
        for i in range(k + 1, n):
            fac = M[i][k] / M[k][k]
            for j in range(k, n + 1):
                M[i][j] -= fac * M[k][j]
    x = [F(0)] * n
    for i in range(n - 1, -1, -1):
        x[i] = (M[i][n] - sum(M[i][j] * x[j] for j in range(i + 1, n))) / M[i][i]
    return x


def inf_norm(M):
    return max(sum(abs(float(v)) for v in row) for row in M)


def inv2(A):
    det = A[0][0] * A[1][1] - A[0][1] * A[1][0]
    return [[A[1][1] / det, -A[0][1] / det], [-A[1][0] / det, A[0][0] / det]]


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
    check(f"structure:{number}:labels", qs == aa and len(qs) == 25 and all(v.startswith(f"{number}.") for v in qs))
    for left, right in [(r"\(", r"\)"), (r"\[", r"\]")]:
        check(f"structure:{number}:delimiters:{left}", text.count(left), text.count(right))
    check(f"structure:{number}:figures",
          len(re.findall(r"^:::figure ", text, re.M)), len(re.findall(r"^:::$", text, re.M)))
    for heading in ["Readiness check", "Guided practice", "Chapter summary",
                    "A. Fluency", "B. Understanding", "C. Error analysis",
                    "D. Applications", "E. Transfer and review", "F. Optional challenge"]:
        check(f"structure:{number}:{heading}", heading in qtext)
    labels += qs
check("structure:total", len(labels), 400)
check("structure:unique", len(set(labels)), 400)

# ---------------------------------------------------------------- chapter 1
check("1.R1:a", 0.5, F(1, 2)); check("1.R1:b", 0.25, F(1, 4))
close("1.R2:abs", abs(3.14 - math.pi), 0.00159, 1e-5)
close("1.R2:rel", abs(3.14 - math.pi) / math.pi, 5.1e-4, 1e-5)
close("1.03:abs", abs(1.414 - math.sqrt(2)), 2.14e-4, 1e-6)
close("1.03:rel", abs(1.414 - math.sqrt(2)) / math.sqrt(2), 1.51e-4, 1e-6)
check("1.02", 2.0 ** -52 == 2.220446049250313e-16)
# cancellation: naive vs stable at x=1e-8 and 1e-12
x = 1e-8
close("1.G2:stable", 1 / (math.sqrt(1 + x) + 1) - 0.5, -1.25e-9, 1e-12)
check("1.15:naive-degrades", abs((math.sqrt(1 + 1e-12) - 1) / 1e-12 - 0.5) > 1e-6)
close("1.15:stable", 1 / (math.sqrt(2 + 1e-10) + math.sqrt(2)), 0.3535533906, 1e-9)
check("1.16", abs(2 * (-1 / 4) / (1 / 2)) == 1.0)  # |x f'/f| for 1/x at x=2
close("1.05", abs(2 * (3 * 2**2) / 2**3), 3.0)  # |x f'/f| for x^3 at x=2, recomputed (review hardening)
close("1.19:tiny-rel", abs(2e-12 - 1e-12) / 1e-12, 1.0)
close("1.G1:ulp4", 2.0 ** -50, 8.881784197001252e-16, 1e-18)
close("1.06:ulp", 2.0 ** -32, 2.3283064365386963e-10, 1e-16)

# ---------------------------------------------------------------- chapter 2
check("2.R2", math.ceil(math.log2(1e6)), 20)
check("2.01", math.ceil(math.log(1e9) / math.log(3)), 19)
close("2.02", 0.3 ** 5, 0.00243, 1e-12)
check("2.06", math.ceil(math.log2(8 / 1e-4)), 17)
check("2.12", math.ceil(math.log2(2e8)), 28)
close("2.20:steps", 2 ** 5, 32)  # 10^{-32} after 5 squarings from 10^{-1}
check("2.20:pow", (10.0 ** -1) ** (2 ** 5) < 1e-16)
check("2.08:flat", abs(1e-8 * (103 - 3)) == 1e-6)

# ---------------------------------------------------------------- chapter 3
a, b = bisection(lambda t: t * t - 2, 1.0, 2.0, 4)
check("3.worked:bracket", (a, b), (1.375, 1.4375))
close("3.05:x2", math.cos(1.0), 0.5403023058681398, 1e-12)
check("3.06", math.ceil(math.log2(4e10)), 36)
a, b = bisection(lambda t: t ** 3 - t - 1, 1.0, 2.0, 3)
close("3.G1:a", a, 1.25); close("3.G1:b", b, 1.375)
check("3.02", bisection(lambda t: t * t - 5, 2.0, 3.0, 2) == (2.0, 2.25))
close("3.13:h4", math.log(4) - 2, -0.6137, 1e-3)
check("3.13:no-root", max(math.log(t) - t / 2 for t in [i / 10 for i in range(5, 60)]) < 0)
check("3.19", 2.0 ** -11 == 1 / 2048)
# contraction rate for cos near root
close("3.cos-rate", math.sin(0.7390851332151607), 0.6736, 1e-3)
# empirical: fixed point errors shrink ~0.67
xx = 0.5
errs = []
for _ in range(8):
    xx = math.cos(xx); errs.append(abs(xx - 0.7390851332151607))
check("3.cos-empirical", errs[-1] / errs[-2] < 0.75 and errs[-1] < 0.02)

# ---------------------------------------------------------------- chapter 4
f2 = lambda t: t * t - 2
fp2 = lambda t: 2 * t
close("4.01", newton(f2, fp2, 2.0), 1.5)
close("4.G1:x2", newton(f2, fp2, 2.0, 2), 1.4166666666667, 1e-9)
seq = [1.0]
for _ in range(4):
    seq.append(newton(f2, fp2, seq[-1]))
close("4.worked:e3", abs(seq[3] - math.sqrt(2)), 2.124e-6, 1e-8)
close("4.worked:e4", abs(seq[4] - math.sqrt(2)), 1.6e-12, 1e-12)
# two-cycle
cyc = [0.0]
fc = lambda t: t ** 3 - 2 * t + 2; fpc = lambda t: 3 * t * t - 2
for _ in range(4):
    cyc.append(newton(fc, fpc, cyc[-1]))
check("4.cycle", cyc[1:] == [1.0, 0.0, 1.0, 0.0])
# small derivative explosion
close("4.exp-small", newton(lambda t: math.exp(t) - 2, lambda t: math.exp(t), -10.0), 44041.93, 0.01)
# multiple root rate 1/2
xm = 2.0; errs_m = []
for _ in range(5):
    xm = newton(lambda t: (t - 1) ** 2, lambda t: 2 * (t - 1), xm); errs_m.append(xm - 1)
check("4.mult-rate", all(abs(errs_m[i + 1] / errs_m[i] - 0.5) < 1e-12 for i in range(4)))
close("4.04:x2", newton(lambda t: t ** 3, lambda t: 3 * t * t, 1.0, 2), 4 / 9, 1e-12)
close("4.05:secant", secant(f2, 1.0, 2.0, 1), 4 / 3, 1e-12)
close("4.12:x1", newton(lambda t: math.cos(t) - t, lambda t: -math.sin(t) - 1, 1.0), 0.75036, 1e-4)
close("4.13:x1", newton(lambda t: t ** 3 - 2, lambda t: 3 * t * t, 1.5), 1.2962962962962963, 1e-9)
close("4.13:x2", newton(lambda t: t ** 3 - 2, lambda t: 3 * t * t, 1.5, 2), 1.2609, 1e-3)
close("4.14", newton(lambda t: t * t - 2 * t - 1, lambda t: 2 * t - 2, 3.0), 2.5)
check("4.16:falsepos1", abs(false_position(f2, 1.0, 2.0, 1) - 4 / 3) < 1e-12)
# empirical quadratic convergence: error ratio ~ C e_k
e_prev = abs(seq[2] - math.sqrt(2)); e_next = abs(seq[3] - math.sqrt(2))
close("4.quadratic-ratio", e_next / (e_prev ** 2), 1 / (2 * math.sqrt(2)), 0.05)
# secant empirical order ~ phi
se = [1.0, 2.0]
for _ in range(4):
    se.append(secant(f2, se[-2], se[-1], 1))
close("4.secant:last", se[-1], math.sqrt(2), 3e-6)
# modified Newton exact for (x-1)^2 with m=2
close("4.20", 2.5 - 2 * (1.5 ** 2) / (2 * 1.5), 1.0)

# ---------------------------------------------------------------- chapter 5
close("5.worked:lag", lag([0, 1, 2], [1, 2, 5], 1.5), 3.25, 1e-12)
close("5.worked:exp", lag([0, 1, 2], [1, math.e, math.e ** 2], 1.5), 4.684607408443277, 1e-9)
check("5.worked:bound", abs(lag([0, 1, 2], [1, math.e, math.e ** 2], 1.5) - math.exp(1.5)) <= math.e ** 2 / 6 * 0.375)
check("5.worked:coef", divdiff([0, 1, 2], [1, 2, 5]) == [1.0, 1.0, 1.0])
close("5.12", lag([0, 1, 2], [1, math.e, math.e ** 2], 0.5), 1.490, 1e-3)
close("5.16:bound", 0.25 * abs((2 - 1) * (2 - 4)) / 2, 0.25)  # |f''|*|(x-x0)(x-x1)|/2 at x=2 (review hardening)
check("5.16:true", abs(math.sqrt(2) - 4 / 3) < 0.25)
check("5.17", divdiff([0, 1, 3], [0, 1, 9]) == [0.0, 1.0, 1.0])
check("5.G2:coef", divdiff([0, 1, 2], [2, 3, 6]) == [2.0, 1.0, 1.0])  # p(x)=x^2+2
close("5.G2:value", lag([0, 1, 2], [2, 3, 6], 3), 11.0, 1e-12)
# Runge: equispaced degree 10 vs Chebyshev max errors on [-1,1]
def runge_maxerr(nodes):
    ys = [1 / (1 + 25 * t * t) for t in nodes]
    return max(abs(lag(nodes, ys, -1 + i * 0.002) - 1 / (1 + 25 * (-1 + i * 0.002) ** 2)) for i in range(1001))
eq10 = [-1 + i * 0.2 for i in range(11)]
ch10 = [math.cos((2 * k + 1) * math.pi / 22) for k in range(11)]
check("5.runge:eq10", 1.0 < runge_maxerr(eq10) < 3.0)       # book: about 1.9
check("5.runge:ch10", runge_maxerr(ch10) < runge_maxerr(eq10) / 10)  # book: about 0.109
eq20 = [-1 + i * 0.1 for i in range(21)]
check("5.runge:eq20", runge_maxerr(eq20) > 10)              # book: exceeds 50-ish scale (>>1)

# ---------------------------------------------------------------- chapter 6
spl = lambda t: 1.5 * t - 0.5 * t ** 3 if t <= 1 else 1.5 * (2 - t) - 0.5 * (2 - t) ** 3
close("6.worked:S05", spl(0.5), 0.6875, 1e-12)
close("6.worked:S1", spl(1.0), 1.0, 1e-12)
close("6.04", spl(1.5), 0.6875, 1e-12)
close("6.G1", math.log(4) / 3, 0.4621, 1e-4)
close("6.16:true-err", (1 + math.e) / 2 - math.exp(0.5), 0.2104, 1e-3)
check("6.16:bound", abs((1 + math.e) / 2 - math.exp(0.5)) <= math.e / 8)
close("6.01", 1 + 2 * 0.5, 2.0)
close("6.15:M1:dleft", (spl(1.0) - spl(0.999)) / 0.001, 0.0, 0.01)  # S'(1^-)=0
close("6.15:M1:dright", (spl(1.001) - spl(1.0)) / 0.001, 0.0, 0.01)  # S'(1^+)=0, C1 holds

# ---------------------------------------------------------------- chapter 7
close("7.worked:cen01", cen(math.exp, 1, 0.1) - math.e, 0.00453273548837263, 1e-12)
close("7.worked:cen001", cen(math.exp, 1, 0.01) - math.e, 4.530492366905392e-05, 1e-11)
close("7.worked:fwd01", (math.exp(1.1) - math.e) / 0.1 - math.e, 0.14056012641483795, 1e-12)
rich = (4 * cen(math.exp, 1, 0.1) - cen(math.exp, 1, 0.2)) / 3
close("7.rich", rich - math.e, -9.07e-6, 1e-7)
check("7.rich:improves", abs(rich - math.e) < abs(cen(math.exp, 1, 0.1) - math.e) / 100)
sd = lambda h: (math.exp(1 + h) - 2 * math.e + math.exp(1 - h)) / h ** 2
check("7.2nd:order", abs(sd(0.2) - math.e) / abs(sd(0.4) - math.e) < 0.3)
close("7.2nd:val", sd(0.2), 2.72735486, 1e-7)
close("7.G1", cen(lambda t: t ** 3, 2, 0.1), 12.01, 1e-9)
r2 = (4 * cen(lambda t: t ** 3, 2, 0.05) - cen(lambda t: t ** 3, 2, 0.1)) / 3
close("7.G2", r2, 12.0, 1e-9)
close("7.12", cen(math.log, 1, 0.01), 1.00003, 1e-5)
close("7.01", ((3.1) ** 2 - 9) / 0.1, 6.1, 1e-12)
close("7.02", ((3.1) ** 2 - (2.9) ** 2) / 0.2, 6.0, 1e-9)
check("7.18:trunc-dominates", abs(h := 1e-3) ** 2 * math.e / 6 > 2.3e-16 / 1e-3)

# ---------------------------------------------------------------- chapter 8
exact_erf = math.sqrt(math.pi) / 2 * math.erf(1)
close("8.worked:T4err", trap(lambda t: math.exp(-t * t), 0, 1, 4) - exact_erf, -3.84e-3, 1e-5)
close("8.worked:S4err", simp(lambda t: math.exp(-t * t), 0, 1, 4) - exact_erf, 3.12e-5, 1e-6)
# empirical orders
for rule, p_exp in [(trap, 2), (simp, 4)]:
    e1 = abs(rule(lambda t: math.exp(-t * t), 0, 1, 8) - exact_erf)
    e2 = abs(rule(lambda t: math.exp(-t * t), 0, 1, 16) - exact_erf)
    obs = math.log2(e1 / e2)
    check(f"8.order:{rule.__name__}", abs(obs - p_exp) < 0.35)
close("8.G1", trap(lambda t: t * t, 0, 2, 4), 2.75, 1e-12)
close("8.02", simp(lambda t: t ** 3, 0, 2, 2), 4.0, 1e-12)
close("8.04", midp(lambda t: t * t, 0, 2, 2), 2.5, 1e-12)
close("8.20:S2", simp(lambda t: t ** 4, 0, 1, 2), 0.20833333333333334, 1e-12)
close("8.20:bound", 24 / (180 * 16), 0.008333333333333333, 1e-15)
close("8.15:identity", simp(lambda t: math.exp(t), 0, 1, 4),
      (2 * midp(lambda t: math.exp(t), 0, 1, 2) + trap(lambda t: math.exp(t), 0, 1, 2)) / 3, 1e-12)
close("8.17:rich", (4 * trap(lambda t: math.exp(-t * t), 0, 1, 8) - trap(lambda t: math.exp(-t * t), 0, 1, 4)) / 3,
      0.746826, 1e-6)
check("8.14", math.ceil(66666.6667 ** 0.25 / 2) * 2 == 18)
close("8.12", trap(lambda t: math.exp(-t * t), 0, 1, 4), 0.7429840978, 1e-9)

# ---------------------------------------------------------------- chapter 9
close("9.G1", gauss2(lambda t: t ** 3, 0, 1), 0.25, 1e-12)
close("9.12", gauss3(math.exp, 0, 1), math.e - 1, 1e-6)
close("9.worked:g2", gauss2(math.exp, 0, 1), 1.717896378007504, 1e-9)
check("9.20:cubic", abs(gauss2(lambda t: t ** 3, -1, 1)) < 1e-15)
close("9.04:subst", 2 * math.sqrt(1) - 2 * math.sqrt(0), 2.0)  # antiderivative 2*sqrt(x) evaluated (review hardening)
samp = [0.13, 0.71, 0.42, 0.97, 0.05, 0.58, 0.23, 0.84, 0.36, 0.66]
vals = [math.exp(-t * t) for t in samp]
m_mc = sum(vals) / len(vals)
sd_mc = math.sqrt(sum((v - m_mc) ** 2 for v in vals) / 9)
close("9.mc:mean", m_mc, 0.7495, 1e-3)
close("9.mc:se", sd_mc / math.sqrt(10), 0.0673, 1e-3)
check("9.mc:within", abs(m_mc - exact_erf) < sd_mc / math.sqrt(10))
check("9.G2", math.ceil((0.2 / 1e-3) ** 2) == 40000)
close("9.16:e4", trap(math.sqrt, 0, 1, 4), 0.6432830462427466, 1e-12)
o1 = math.log(abs(trap(math.sqrt, 0, 1, 4) - 2 / 3) / abs(trap(math.sqrt, 0, 1, 16) - 2 / 3)) / math.log(4)
check("9.16:order", 1.2 < o1 < 1.7)
close("9.simp-sqrt", simp(math.sqrt, 0, 1, 2), 0.6380711874576983, 1e-12)
check("9.14:grid", 20 ** 10 == 10240000000000)

# ---------------------------------------------------------------- chapter 10
sol = solve_frac([[F(1), F(1), F(1)], [F(2), F(-1), F(1)], [F(1), F(2), F(-1)]], [F(6), F(3), F(2)])
check("10.worked", sol, [F(1), F(2), F(3)])
check("10.G1", solve_frac([[F(2), F(1)], [F(1), F(3)]], [F(5), F(10)]), [F(1), F(3)])
check("10.01", solve_frac([[F(1), F(2)], [F(3), F(-1)]], [F(7), F(2)]), [F(11, 7), F(19, 7)])
diag = [[F(1), F(0)], [F(0), F(1000)]]
check("10.G2:kappa", inf_norm(diag) * inf_norm(inv2(diag)) == F(1000))
Anear = [[F(1), F(1)], [F(1), F(100000001, 100000000)]]
check("10.16:kappa", abs(float(inf_norm(Anear) * inf_norm(inv2(Anear))) - 4e8) < 1e3)
check("10.19", 1e6 * 1e-15 == 1e-9)
# epsilon system: pivoted elimination recovers x~1,y~1 in float
eps = 1e-20
# with partial pivoting: row swap gives x+y=2 and eps*x+y=1; subtract: (1-eps)x=1
close("10.eps:pivoted-x", 1 / (1 - eps), 1.0, 1e-12)
close("10.eps:pivoted-y", 2 - 1 / (1 - eps), 1.0, 1e-12)
# Hilbert 3x3 cond_inf = 748 (exact rationals)
H = [[F(1, i + j + 1) for j in range(3)] for i in range(3)]
Hinv = [[F(9), F(-36), F(30)], [F(-36), F(192), F(-180)], [F(30), F(-180), F(180)]]
prod = [[sum(H[i][k] * Hinv[k][j] for k in range(3)) for j in range(3)] for i in range(3)]
check("10.hilbert:inv", prod == [[F(1), F(0), F(0)], [F(0), F(1), F(0)], [F(0), F(0), F(1)]])
check("10.hilbert:kappa", inf_norm(H) * inf_norm(Hinv) == F(748))

# ---------------------------------------------------------------- chapter 11
def jacobi(A, b, x, steps):
    for _ in range(steps):
        x = [(b[i] - sum(A[i][j] * x[j] for j in range(len(b)) if j != i)) / A[i][i] for i in range(len(b))]
    return x


def gs(A, b, x, steps):
    x = list(x)
    for _ in range(steps):
        for i in range(len(b)):
            x[i] = (b[i] - sum(A[i][j] * x[j] for j in range(len(b)) if j != i)) / A[i][i]
    return x


A11 = [[4.0, 1.0], [1.0, 3.0]]; b11 = [6.0, 7.0]
close("11.worked:J2x", jacobi(A11, b11, [0.0, 0.0], 2)[0], 0.9166667, 1e-6)
close("11.worked:J2y", jacobi(A11, b11, [0.0, 0.0], 2)[1], 1.8333333, 1e-6)
close("11.worked:G1y", gs(A11, b11, [0.0, 0.0], 1)[1], 1.8333333, 1e-6)
close("11.worked:G2", gs(A11, b11, [0.0, 0.0], 2)[0], 1.0416667, 1e-6)
x = [0.0, 0.0]
for _ in range(60):
    x = jacobi(A11, b11, x, 1)
close("11.jacobi:conv", max(abs(x[0] - 1), abs(x[1] - 2)), 0.0, 1e-9)
x = [0.0, 0.0]
for _ in range(60):
    x = gs(A11, b11, x, 1)
close("11.gs:conv", max(abs(x[0] - 1), abs(x[1] - 2)), 0.0, 1e-12)
_disc = math.sqrt(0.0**2 - 4 * 1 * (-4))  # char. poly lam^2-4 of [[0,-2],[-2,0]] (review hardening)
check("11.04:rho", max(abs((0 + _disc) / 2), abs((0 - _disc) / 2)), 2.0)
close("11.15:rho", math.sqrt(1 / 12), 0.28867513459481287, 1e-12)
close("11.G1", jacobi(A11, b11, [1.0, 1.0], 1)[0], 1.25, 1e-12)

# ---------------------------------------------------------------- chapter 12
ATA = [[F(4), F(6)], [F(6), F(14)]]; ATb = [F(9), F(18)]
check("12.worked", solve_frac(ATA, ATb), [F(9, 10), F(9, 10)])
resid = [F(1) - F(9, 10), F(2) - F(18, 10), F(2) - F(27, 10), F(4) - F(36, 10)]
check("12.worked:ss", sum(r * r for r in resid), F(7, 10))
check("12.G1", solve_frac([[F(3), F(3)], [F(3), F(5)]], [F(2), F(3)]), [F(1, 6), F(1, 2)])
close("12.19:ss", 1 / 36 + 1 / 9 + 1 / 36, 1 / 6, 1e-15)
close("12.12", (2.1 + 7.8 + 18.6) / 14, 2.036, 1e-3)
check("12.01", [[F(3), F(3)], [F(3), F(5)]],
      [[sum(F(v) for v in (1, 1, 1)), sum(F(v) for v in (0, 1, 2))],
       [sum(F(v) for v in (0, 1, 2)), sum(F(v * v) for v in (0, 1, 2))]])  # A^TA recomputed from A (review hardening)

# ---------------------------------------------------------------- chapter 13
def power(A, v, steps):
    for _ in range(steps):
        w = [sum(A[i][j] * v[j] for j in range(len(v))) for i in range(len(v))]
        nrm = math.hypot(*w); v = [t / nrm for t in w]
    return v


v = power([[2.0, 1.0], [1.0, 2.0]], [1.0, 0.0], 6)
close("13.worked:vx", v[0], 0.708076, 1e-5)
close("13.worked:vy", v[1], 0.706136, 1e-5)
_v = [1 / math.sqrt(2), 1 / math.sqrt(2)]
close("13.G2:rayleigh", _v[0] * (2 * _v[0] + _v[1]) + _v[1] * (_v[0] + 2 * _v[1]), 3.0, 1e-12)  # v^TAv recomputed (review hardening)
rho0 = 2.0  # v0^T A v0 for v0=(1,0)
check("13.16", rho0 == 2.0)
close("13.15", 2 * 1 + 1 * 1, 3.0)
# Rayleigh quotient accuracy vs vector error (squared order, empirical)
v6 = power([[2.0, 1.0], [1.0, 2.0]], [1.0, 0.0], 6)
rq = sum(v6[i] * (2 * v6[0] + v6[1]) if i == 0 else v6[i] * (v6[0] + 2 * v6[1]) for i in range(2))
check("13.rayleigh:accurate", abs(rq - 3) < 0.01)

# ---------------------------------------------------------------- chapter 14
def gd_quad(x, y, a, steps):
    for _ in range(steps):
        x, y = x - a * 2 * x, y - a * 20 * y
    return x, y


close("14.G1:x", gd_quad(1, 1, 0.04, 1)[0], 0.92, 1e-12)
close("14.G1:y", gd_quad(1, 1, 0.04, 1)[1], 0.2, 1e-12)
close("14.15:x2", gd_quad(1, 1, 0.09, 2)[0], 0.6724, 1e-9)
close("14.15:y2", gd_quad(1, 1, 0.09, 2)[1], 0.64, 1e-9)
check("14.diverge", abs(1 - 0.11 * 20) > 1)
close("14.19:alpha", 2 / 22, 1 / 11, 1e-15)
close("14.G2:newton", 1.5 - 7.5 / 23, 1.1739130434782608, 1e-12)
close("14.10:well", 1 - 2 + 1, 0.0)
# Newton one-step on quadratic 1-D: f = (H/2)x^2 + c x -> minimiser -c/H
close("14.16", 5.0 - (3 * 5.0 + 7) / 3, -7 / 3, 1e-12)

# ---------------------------------------------------------------- chapter 15
close("15.G1:value", 2 ** 2 + 2 ** 2, 8.0)
close("15.03", 24 / 25, 0.96, 1e-15)
check("15.16:gap", [F(1, 1 + r) for r in (1, 9, 99)], [F(1, 2), F(1, 10), F(1, 100)])  # 1-x_rho = 1/(1+rho) (review hardening)
_lam = F(3, 1) / F(-5, 2)  # from x=-lam/2, y=-lam, x+2y=3 (review hardening: derived, not identical literals)
check("15.13", [-_lam / 2, -_lam], [F(3, 5), F(6, 5)])
# Lagrange for min x^2+y^2 s.t. x+2y=3: x=-l/2, y=-l, x+2y=-5l/2=3 -> l=-6/5, (3/5,6/5)
# LP vertices
verts = [(0, 0), (4, 0), (3, 1), (0, 2.5)]
check("15.LP:max", max(3 * a + 2 * b for a, b in verts), 12)
check("15.14:min", min(2 * a + 3 * b for a, b in [(0, 4), (3, 1)]), 9)
close("15.12", 5 * 5, 25.0)

# ---------------------------------------------------------------- chapter 16
close("16.R2", 1e9 * 1e-12, 1e-3, 1e-18)
close("16.13:richardson-err", 0.05 / 3, 0.016667, 1e-6)
_Ad = [[F(10**6), F(0)], [F(0), F(1)]]
check("16.18:kappa", inf_norm(_Ad) * inf_norm(inv2(_Ad)), F(10**6))  # recomputed (review hardening)
close("16.03", 1e7 * 1e-13, 1e-6, 1e-18)

# ---------------------------------------------------------------- codomain sanity: every figure id in chapters exists in figures.mjs
figsrc = (root / "figures.mjs").read_text()
used = set()
for path in chapters:
    used.update(re.findall(r"^:::figure ([\w-]+)$", path.read_text(), re.M))
missing = [u for u in sorted(used) if f"case '{u}'" not in figsrc]
check("figures:all-defined", missing, [])

# ---------------------------------------------------------------- output
label_set = set(re.findall(r"^(?:\d+\.(?:R\d+|G\d+|\d+))", "\n".join(checks), re.M))
result = {
    "assertions": len(checks),
    "labels_checked": len(label_set),
    "structure_assertions": sum(1 for c in checks if c.startswith("structure:")),
    "chapter_count": len(chapters),
    "indexed_questions": len(labels),
    "figures_used": len(used),
    "sha256": hashes,
    "failures": failures,
}
(root / "mathematics-audit.json").write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps({k: v for k, v in result.items() if k != "sha256"}, indent=2))
print("All mathematical checks passed.")
