#!/usr/bin/env python3
"""Small exact-check harness for independent mathematical review.

This is deliberately not a prose verifier. A reviewer derives each expected
value from the *question statement* and records it here, separately from the
author's printed solution. The JSON output keeps the evidence for a volume's
review report.

Typical volume check script (in production-review/audits/):

    from mathkit import Checker, binom_pmf, normal_cdf
    c = Checker("vol-06")
    c.check("6.04", binom_pmf(10, 3, 0.2), 0.201326592)
    c.close("6.09", normal_cdf(1.5), 0.9331927987, tol=1e-8)
    c.finish("vol-06-mathematics.json")

Run this file directly to self-test the helpers:
    python mathkit.py
"""
from __future__ import annotations

import json
import math
from pathlib import Path

import sympy as sp


# --------------------------------------------------------------------------
# Core checker
# --------------------------------------------------------------------------
def same(actual, expected, tol: float = 1e-9) -> bool:
    if actual == expected:
        return True
    if isinstance(actual, float) or isinstance(expected, float):
        try:
            return math.isclose(float(actual), float(expected),
                                rel_tol=tol, abs_tol=tol)
        except (TypeError, ValueError):
            pass
    if isinstance(actual, sp.MatrixBase) or isinstance(expected, sp.MatrixBase):
        a, e = sp.Matrix(actual), sp.Matrix(expected)
        return a.shape == e.shape and all(sp.simplify(v) == 0 for v in a - e)
    if isinstance(actual, (list, tuple)) and isinstance(expected, (list, tuple)):
        return len(actual) == len(expected) and all(
            same(a, e, tol) for a, e in zip(actual, expected))
    if isinstance(actual, dict) and isinstance(expected, dict):
        return actual.keys() == expected.keys() and all(
            same(actual[k], expected[k], tol) for k in actual)
    if isinstance(actual, set) and isinstance(expected, set):
        return actual == expected
    if isinstance(actual, (sp.Basic,)) or isinstance(expected, (sp.Basic,)):
        try:
            return sp.simplify(actual - expected) == 0
        except TypeError:
            return actual == expected
    if isinstance(actual, float) or isinstance(expected, float):
        return math.isclose(float(actual), float(expected),
                           rel_tol=tol, abs_tol=tol)
    return actual == expected


class Checker:
    def __init__(self, volume: str, strict: bool = True):
        self.volume = volume
        self.strict = strict
        self.results: list[dict] = []

    def _record(self, name: str, passed: bool, actual, expected,
                note: str, tol: float | None = None) -> bool:
        self.results.append({"name": name, "pass": passed,
                             "actual": repr(actual), "expected": repr(expected),
                             "note": note, "tol": tol})
        return passed

    def check(self, name: str, actual, expected=True, note: str = "") -> bool:
        return self._record(name, same(actual, expected), actual, expected, note)

    def close(self, name: str, actual, expected, tol: float = 1e-9,
              note: str = "") -> bool:
        return self._record(name, same(actual, expected, tol), actual, expected,
                            note, tol)

    def true(self, name: str, condition, note: str = "") -> bool:
        return self._record(name, bool(condition), bool(condition), True, note)

    def raises(self, name: str, fn, exception=Exception, note: str = "") -> bool:
        try:
            fn()
        except exception:
            return self._record(name, True, "raised", exception.__name__, note)
        return self._record(name, False, "did not raise", exception.__name__, note)

    @property
    def failures(self) -> list[dict]:
        return [r for r in self.results if not r["pass"]]

    def summary(self) -> dict:
        return {"volume": self.volume, "checks": len(self.results),
                "passed": len(self.results) - len(self.failures),
                "failed": len(self.failures), "failures": self.failures}

    def finish(self, path: str | Path | None = None) -> dict:
        report = self.summary()
        if path:
            path = Path(path)
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(json.dumps({"summary": {k: report[k] for k in
                                                   ("volume", "checks", "passed", "failed")},
                                        "results": self.results}, indent=2) + "\n")
        if self.strict and self.failures:
            lines = "\n".join(f"  {r['name']}: got {r['actual']}, expected {r['expected']}"
                              for r in self.failures[:15])
            raise AssertionError(f"{len(self.failures)} check(s) failed:\n{lines}")
        return report


# --------------------------------------------------------------------------
# Probability and statistics helpers
# --------------------------------------------------------------------------
def comb(n: int, k: int):
    return sp.binomial(n, k)


def perm(n: int, k: int):
    return sp.factorial(n) / sp.factorial(n - k)


def expectation(pmf: dict, g=lambda x: x):
    return sp.simplify(sum(p * g(x) for x, p in pmf.items()))


def variance(pmf: dict, g=lambda x: x):
    mu = expectation(pmf, g)
    return sp.simplify(expectation(pmf, lambda x: (g(x) - mu) ** 2))


def binom_pmf(n: int, k: int, p):
    return sp.binomial(n, k) * sp.Rational(p) ** k * (1 - sp.Rational(p)) ** (n - k)


def poisson_pmf(k: int, lam):
    return sp.exp(-lam) * lam ** k / sp.factorial(k)


def hypergeom_pmf(population: int, successes: int, draws: int, k: int):
    return (sp.binomial(successes, k)
            * sp.binomial(population - successes, draws - k)
            / sp.binomial(population, draws))


def geometric_pmf(k: int, p, support: str = "trials"):
    """P(first success on trial k), k >= 1, or failures-before-success k >= 0."""
    p = sp.Rational(p)
    return p * (1 - p) ** (k - 1) if support == "trials" else (1 - p) ** k * p


def bayes(prior: list, likelihood: list) -> list:
    joint = [p * q for p, q in zip(prior, likelihood)]
    total = sum(joint)
    return [sp.simplify(j / total) for j in joint]


def normal_pdf(x, mu=0, sigma=1):
    return sp.exp(-((x - mu) ** 2) / (2 * sigma ** 2)) / (sigma * sp.sqrt(2 * sp.pi))


def normal_cdf(x, mu=0, sigma=1):
    z = (x - mu) / sigma
    return sp.Rational(1, 2) * (1 + sp.erf(z / sp.sqrt(2)))


def mean(values):
    return sp.simplify(sum(sp.sympify(v) for v in values) / len(values))


def population_variance(values):
    mu = mean(values)
    return sp.simplify(sum((x - mu) ** 2 for x in values) / len(values))


def sample_variance(values):
    mu = mean(values)
    return sp.simplify(sum((x - mu) ** 2 for x in values) / (len(values) - 1))


def median(values):
    s = sorted(values)
    n = len(s)
    return sp.simplify(s[n // 2] if n % 2 else (s[n // 2 - 1] + s[n // 2]) / 2)


def quantile_median_halves(values):
    """Tukey-style quartiles used by the volume: medians of the two halves."""
    s = sorted(values)
    n = len(s)
    lower, upper = s[: n // 2], s[(n + 1) // 2:]
    return (sp.simplify(median(lower)), sp.simplify(median(upper)))


def correlation(xs, ys):
    mx, my = mean(xs), mean(ys)
    cov = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    return sp.simplify(cov / sp.sqrt(sum((x - mx) ** 2 for x in xs)
                                    * sum((y - my) ** 2 for y in ys)))


def linear_regression(xs, ys):
    """Least-squares slope and intercept for y on x."""
    mx, my = mean(xs), mean(ys)
    slope = sp.simplify(sum((x - mx) * (y - my) for x, y in zip(xs, ys))
                        / sum((x - mx) ** 2 for x in xs))
    return slope, sp.simplify(my - slope * mx)


# --------------------------------------------------------------------------
# Calculus helpers
# --------------------------------------------------------------------------
def d(expr, x, order: int = 1):
    return sp.simplify(sp.diff(expr, x, order))


def integral(expr, x, a=None, b=None):
    if a is None:
        return sp.simplify(sp.integrate(expr, x))
    return sp.simplify(sp.integrate(expr, (x, a, b)))


def limit(expr, x, point, direction="+"):
    return sp.limit(expr, x, point, direction)


def series(expr, x, point=0, order=6):
    return sp.series(expr, x, point, order).removeO()


def critical_points(expr, x, domain=None):
    pts = sp.solveset(sp.diff(expr, x), x, domain=sp.S.Reals if domain is None else domain)
    return sorted(pts, key=float)


def sign_changes(expr, x, points):
    """Signs on the open intervals around sorted points; returns list of signs."""
    pts = [p for p in points]
    test = []
    for a, b in zip([-sp.oo] + pts, pts + [sp.oo]):
        mid = sp.Rational(1, 2) * (a + b) if a not in (-sp.oo,) and b != sp.oo \
            else (a + 1 if a == -sp.oo else b - 1 if b == sp.oo else 0)
        test.append((mid, sp.sign(expr.subs(x, mid))))
    return test


def numeric_derivative(f, x, h=1e-6):
    return (f(x + h) - f(x - h)) / (2 * h)


def numeric_integral(f, a, b, n=20000):
    """Composite Simpson rule; a numerical sanity check, never an exact proof."""
    if n % 2:
        n += 1
    h = (b - a) / n
    total = f(a) + f(b)
    for i in range(1, n):
        total += (4 if i % 2 else 2) * f(a + i * h)
    return total * h / 3


# --------------------------------------------------------------------------
# Self-test
# --------------------------------------------------------------------------
def _selftest() -> int:
    c = Checker("mathkit-selftest")
    x = sp.symbols("x")
    c.check("pmf-sums", sum(binom_pmf(5, k, sp.Rational(1, 3)) for k in range(6)), 1)
    c.check("expectation-binomial", expectation(
        {k: binom_pmf(5, k, sp.Rational(1, 3)) for k in range(6)}), sp.Rational(5, 3))
    c.close("normal-cdf-zero", normal_cdf(0), 0.5)
    c.check("bayes", [sp.Rational(2, 3), sp.Rational(1, 3)],
            bayes([sp.Rational(1, 2)] * 2, [sp.Rational(2, 3), sp.Rational(1, 3)]))
    c.check("derivative", d(x ** 3 - 2 * x, x), 3 * x ** 2 - 2)
    c.check("integral", integral(x, x, 0, 2), 2)
    c.check("limit", limit(sp.sin(x) / x, x, 0), 1)
    c.check("series", series(sp.exp(x), x, 0, 4), 1 + x + x ** 2 / 2 + x ** 3 / 6)
    c.check("sample-variance", sample_variance([2, 4, 4, 4, 5, 5, 7, 9]), sp.Rational(32, 7))
    c.check("median", median([1, 3, 2, 4]), sp.Rational(5, 2))
    c.check("corr-perfect", correlation([1, 2, 3], [2, 4, 6]), 1)
    c.close("simpson", numeric_integral(lambda t: t ** 2, 0, 1), 1 / 3)
    assert same(1, 2) is False, "negative control must fail"
    summary = c.summary()
    print(json.dumps({k: summary[k] for k in ("volume", "checks", "passed", "failed")},
                     indent=2))
    return 0 if summary["failed"] == 0 else 1


if __name__ == "__main__":
    raise SystemExit(_selftest())
