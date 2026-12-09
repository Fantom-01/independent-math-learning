#!/usr/bin/env python3
"""Numerical-review helpers for Volume 9: convergence orders, quadrature
weights, residuals vs errors, pivoting, and step-size bounds.

Dependency-light: standard library + SymPy (already required by mathkit.py;
no NumPy in the review venv). Float helpers are for *empirical* checks of
printed examples; exact claims (weights, degrees of precision, iteration
matrices) should be redone with SymPy rationals, as shown in quadrature_weights().

Key discipline encoded here:
  - an order read-off needs >= 3 errors in the asymptotic regime and must
    stay above the binary64 roundoff floor (~1e-13 relative);
  - quadrature weights are derived from the moment equations, never trusted
    from print;
  - a small residual is reported separately from a (possibly large) error.

Run directly for a self-test:  python numerkit.py
"""
from __future__ import annotations

import math

import sympy as sp

ROUNDOFF_FLOOR = 1e-13  # relative-error level below which order read-offs are noise


# --------------------------------------------------------------------------
# Convergence orders from error sequences
# --------------------------------------------------------------------------
def observed_orders(errors):
    """Per-step orders p_k = log(e_{k+1}/e_k) / log(e_k/e_{k-1}).

    Returns a list of (k, p_k) for k>=1 where defined (all three errors
    positive and strictly decreasing enough that logs are finite).
    """
    out = []
    for k in range(1, len(errors) - 1):
        e0, e1, e2 = float(errors[k - 1]), float(errors[k]), float(errors[k + 1])
        if e0 <= 0 or e1 <= 0 or e2 <= 0 or e1 == e0:
            continue
        denom = math.log(e1 / e0)
        if denom == 0:
            continue
        out.append((k, math.log(e2 / e1) / denom))
    return out


def estimate_order(errors, floor=ROUNDOFF_FLOOR):
    """Least-squares slope of log e_{k+1} vs log e_k over usable pairs.

    Usable pairs: e_k > floor (relative scale assumed — pass absolute errors
    only if the solution scale is ~1, else pass relative errors) and both
    errors positive. Returns dict(p_hat, constant_C, pairs, used_floor).
    p_hat is None when fewer than 2 usable pairs remain — an order claim
    from one ratio is not evidence.
    """
    pairs = [(math.log(float(errors[k])), math.log(float(errors[k + 1])))
             for k in range(len(errors) - 1)
             if float(errors[k]) > floor and float(errors[k + 1]) > 0]
    if len(pairs) < 2:
        return {"p_hat": None, "constant_C": None, "pairs": len(pairs),
                "note": "fewer than 2 usable error pairs above the roundoff floor"}
    n = len(pairs)
    mx = sum(p[0] for p in pairs) / n
    my = sum(p[1] for p in pairs) / n
    sxx = sum((p[0] - mx) ** 2 for p in pairs)
    if sxx == 0:
        return {"p_hat": None, "constant_C": None, "pairs": n,
                "note": "degenerate errors (no spread in log e_k)"}
    slope = sum((p[0] - mx) * (p[1] - my) for p in pairs) / sxx
    intercept = my - slope * mx
    return {"p_hat": slope, "constant_C": math.exp(intercept), "pairs": n,
            "note": ""}


def check_order(errors, claimed_p, tol=0.35, floor=ROUNDOFF_FLOOR):
    """Compare an empirical order with a claimed one.

    tol is generous (0.35) because pre-asymptotic contamination is common;
    a failure here is a finding to investigate, not automatic proof the book
    is wrong — check the asymptotic-regime caveat in the checklist.
    """
    est = estimate_order(errors, floor=floor)
    obs = observed_orders(errors)
    result = {"claimed_p": claimed_p, "estimate": est, "observed": obs,
              "within_tol": None}
    if est["p_hat"] is not None:
        result["within_tol"] = abs(est["p_hat"] - claimed_p) <= tol
    return result


def halving_ratios(errors):
    """Successive error ratios e_k/e_{k+1} (expect ~4 for O(h^2),
    ~16 for O(h^4) under halving, ~2 for bisection-type halving of width)."""
    return [float(errors[k]) / float(errors[k + 1])
            for k in range(len(errors) - 1) if float(errors[k + 1]) != 0]


# --------------------------------------------------------------------------
# Iteration verifiers (plain callables, float arithmetic)
# --------------------------------------------------------------------------
def newton(f, df, x0, steps):
    """Newton iterates [x0, x1, ..., x_steps]; stops early on df=0."""
    xs = [float(x0)]
    for _ in range(steps):
        x = xs[-1]
        d = df(x)
        if d == 0:
            break
        xs.append(x - f(x) / d)
    return xs


def fixed_point(g, x0, steps):
    xs = [float(x0)]
    for _ in range(steps):
        xs.append(g(xs[-1]))
    return xs


def errors_vs_exact(iterates, exact):
    return [abs(x - float(exact)) for x in iterates]


# --------------------------------------------------------------------------
# Quadrature: exact rational weights from the moment equations
# --------------------------------------------------------------------------
def quadrature_weights(nodes, a, b):
    """Weights w_i (exact rationals) with sum_i w_i x_i^k = int_a^b x^k dx,
    k = 0..n-1, n = len(nodes). Solved with SymPy rationals."""
    def _exact(v):
        return v if isinstance(v, sp.Basic) else sp.Rational(v)

    nodes = [_exact(v) for v in nodes]
    a, b = _exact(a), _exact(b)
    n = len(nodes)
    M = sp.Matrix(n, n, lambda k, i: nodes[i] ** k)
    rhs = sp.Matrix([(b ** (k + 1) - a ** (k + 1)) / (k + 1) for k in range(n)])
    w = M.LUsolve(rhs)
    return [sp.simplify(w[i]) for i in range(n)]


def quadrature_exactness_degree(weights, nodes, a, b, max_deg=12):
    """Largest D such that the rule integrates x^k exactly for all k<=D
    (checked k=0,1,2,... in order; returns first failing k minus 1)."""
    def _exact2(v):
        return v if isinstance(v, sp.Basic) else sp.Rational(v)

    w = [_exact2(v) for v in weights]
    xs = [_exact2(v) for v in nodes]
    a, b = _exact2(a), _exact2(b)
    degree = -1
    for k in range(max_deg + 1):
        approx = sum(wi * xi ** k for wi, xi in zip(w, xs))
        exact = (b ** (k + 1) - a ** (k + 1)) / (k + 1)
        if sp.simplify(approx - exact) != 0:
            break
        degree = k
    return degree


def newton_cotes_nodes(a, b, n_intervals):
    """Equally spaced closed-rule nodes on [a,b] with n_intervals panels."""
    a, b = sp.Rational(a), sp.Rational(b)
    h = (b - a) / n_intervals
    return [a + i * h for i in range(n_intervals + 1)]


# --------------------------------------------------------------------------
# Linear systems: residuals vs errors, conditioning, pivoting
# --------------------------------------------------------------------------
def residual_error_report(A, b, x_hat, x_true=None):
    """A, b, x_hat as nested lists / SymPy matrices. Returns residuals
    r = b - A x_hat, and (if x_true given) errors, with norms in 2 and inf.
    The point of the report: norms of r and of the error need not be close."""
    A = sp.Matrix(A)
    b = sp.Matrix(b)
    xh = sp.Matrix(x_hat)
    r = sp.simplify(b - A * xh)
    out = {
        "residual": [str(v) for v in r],
        "residual_maxabs": max(abs(float(v)) for v in r),
    }
    if x_true is not None:
        xt = sp.Matrix(x_true)
        e = sp.simplify(xh - xt)
        out["error"] = [str(v) for v in e]
        out["error_maxabs"] = max(abs(float(v)) for v in e)
        out["true_residual_maxabs"] = max(abs(float(v)) for v in sp.simplify(b - A * xt))
    return out


def condition_number_2(A):
    """2-norm condition number for small matrices via eigenvalues of A^T A.
    Returns None if the eigen-decomposition fails (singular/invalid)."""
    M = sp.Matrix(A)
    try:
        ATA = M.T * M
        evs = [complex(v) for v in ATA.eigenvals().keys()]
        pos = [abs(v) for v in evs if abs(v) > 0]
        if not pos or len(pos) != len(evs):
            return sp.oo
        return math.sqrt(max(pos) / min(pos))
    except Exception:
        return None


def solve_with_partial_pivoting(A, b):
    """Gaussian elimination with partial pivoting (float). Returns
    (x, pivot_rows) where pivot_rows records the row chosen at each stage.
    Raises ValueError on a zero pivot column."""
    n = len(b)
    M = [[float(A[i][j]) for j in range(n)] + [float(b[i])] for i in range(n)]
    pivot_rows = []
    for col in range(n):
        piv = max(range(col, n), key=lambda r: abs(M[r][col]))
        if M[piv][col] == 0:
            raise ValueError("singular pivot column")
        pivot_rows.append(piv)
        M[col], M[piv] = M[piv], M[col]
        for r in range(col + 1, n):
            factor = M[r][col] / M[col][col]
            for c in range(col, n + 1):
                M[r][c] -= factor * M[col][c]
    x = [0.0] * n
    for i in range(n - 1, -1, -1):
        s = M[i][n] - sum(M[i][j] * x[j] for j in range(i + 1, n))
        x[i] = s / M[i][i]
    return x, pivot_rows


def solve_without_pivoting(A, b):
    """Gaussian elimination in given row order (float). Returns x."""
    n = len(b)
    M = [[float(A[i][j]) for j in range(n)] + [float(b[i])] for i in range(n)]
    for col in range(n):
        if M[col][col] == 0:
            raise ValueError("zero pivot")
        for r in range(col + 1, n):
            factor = M[r][col] / M[col][col]
            for c in range(col, n + 1):
                M[r][c] -= factor * M[col][c]
    x = [0.0] * n
    for i in range(n - 1, -1, -1):
        s = M[i][n] - sum(M[i][j] * x[j] for j in range(i + 1, n))
        x[i] = s / M[i][i]
    return x


# --------------------------------------------------------------------------
# Gradient descent step bounds (quadratic model f = 1/2 x^T H x, mu I <= H <= L I)
# --------------------------------------------------------------------------
def gd_bounds(mu, L):
    """Safe fixed-step range and rates for an L-smooth, mu-strongly-convex
    quadratic. Diverges for alpha > 2/L on the top eigendirection."""
    if not (0 < mu <= L):
        raise ValueError("need 0 < mu <= L")
    kappa = L / mu
    return {
        "kappa": kappa,
        "step_upper_bound_exclusive": 2.0 / L,
        "standard_safe_step": 1.0 / L,
        "optimal_step": 2.0 / (L + mu),
        "rate_at_1_over_L": (kappa - 1) / kappa,          # contraction factor
        "rate_at_optimal": (kappa - 1) / (kappa + 1),
    }


def gd_on_quadratic(diag_H, x0, alpha, steps):
    """Gradient descent on f(x)=1/2 sum H_i x_i^2 (diagonal H). Returns
    iterates; use to exhibit divergence when alpha*max(H) > 2."""
    x = [float(v) for v in x0]
    hist = [list(x)]
    for _ in range(steps):
        x = [x[i] - alpha * diag_H[i] * x[i] for i in range(len(x))]
        hist.append(list(x))
    return hist


# --------------------------------------------------------------------------
# Finite differences: truncation vs roundoff illustration
# --------------------------------------------------------------------------
def central_difference(f, x, h):
    return (f(x + h) - f(x - h)) / (2 * h)


def difference_error_table(f, exact_derivative_at_x, x, hs):
    """(h, approx, abs_error) rows — expect a U-shape (truncation ~h^2
    falling, roundoff ~eps/h rising) for a smooth f."""
    rows = []
    for h in hs:
        approx = central_difference(f, x, h)
        rows.append((h, approx, abs(approx - exact_derivative_at_x)))
    return rows


# --------------------------------------------------------------------------
# Self-test
# --------------------------------------------------------------------------
def _selftest() -> int:
    checks = []

    def expect(name, cond):
        checks.append((name, bool(cond)))

    # Newton on x^2-2 from 1: quadratic order visible above the floor
    xs = newton(lambda t: t * t - 2, lambda t: 2 * t, 1.0, 5)
    errs = errors_vs_exact(xs, math.sqrt(2))
    usable = [e for e in errs if e > 1e-13]
    est = estimate_order(usable)
    expect("Newton order ~2", est["p_hat"] is not None and abs(est["p_hat"] - 2) < 0.3)
    expect("observed orders exist", len(observed_orders(usable)) >= 1)

    # bisection-type widths: ratio 2 each halving; Simpson halving ratio ~16 on smooth f
    widths = [0.5 ** k for k in range(8)]
    expect("halving ratio 2", all(abs(r - 2) < 1e-12 for r in halving_ratios(widths)))

    # quadrature: 1-panel trapezoid nodes [0,1] -> weights 1/2,1/2, degree 1
    # (interpolatory weights on 3 equally spaced nodes are Simpson's, below;
    # composite trapezoid on 2 panels is piecewise, weights 1/4,1/2,1/4
    # by the panel formula h/2*[1,2,1] with h=1/2, not by 3 moment equations)
    trap_nodes = newton_cotes_nodes(0, 1, 1)
    w = quadrature_weights(trap_nodes, 0, 1)
    expect("trapezoid weights", w == [sp.Rational(1, 2), sp.Rational(1, 2)])
    expect("trapezoid degree 1", quadrature_exactness_degree(w, trap_nodes, 0, 1) == 1)

    # Simpson: interpolatory weights on nodes 0, 1/2, 1 -> 1/6, 4/6, 1/6, degree 3
    nodes = newton_cotes_nodes(0, 1, 2)
    ws = quadrature_weights(nodes, 0, 1)
    expect("Simpson weights*panel", ws == [sp.Rational(1, 6), sp.Rational(2, 3), sp.Rational(1, 6)])
    expect("Simpson degree 3", quadrature_exactness_degree(ws, nodes, 0, 1) == 3)

    # Gauss 2-point nodes on [-1,1]: +-1/sqrt(3), weights 1,1, degree 3
    gn = [-1 / sp.sqrt(3), 1 / sp.sqrt(3)]
    gw = quadrature_weights(gn, -1, 1)
    expect("Gauss2 weights 1,1", all(sp.simplify(v - 1) == 0 for v in gw))
    expect("Gauss2 degree 3",
           quadrature_exactness_degree(gw, gn, -1, 1, max_deg=6) == 3)

    # pivoting classic: [[1e-20,1],[1,1]] b=(1,2); exact x ~ (1,1)
    A = [[1e-20, 1.0], [1.0, 1.0]]
    b = [1.0, 2.0]
    x_piv, _ = solve_with_partial_pivoting(A, b)
    x_no = solve_without_pivoting(A, b)
    err_piv = max(abs(x_piv[0] - 1), abs(x_piv[1] - 1))
    err_no = max(abs(x_no[0] - 1), abs(x_no[1] - 1))
    expect("pivoting fixes classic example", err_piv < 1e-6 and err_no > 0.1)

    # residual vs error: near-singular system, small residual big error
    rep = residual_error_report([[1, 1], [1, 1 + 1e-8]], [2, 2 + 1e-8],
                                [0, 2], x_true=[1, 1])
    expect("residual << error possible",
           rep["residual_maxabs"] < 0.01 and rep["error_maxabs"] > 0.5)

    # conditioning: identity kappa=1; diag(1,100) kappa=100; singular -> oo/None
    expect("kappa I", abs(condition_number_2(sp.eye(2)) - 1) < 1e-9)
    expect("kappa diag", abs(condition_number_2(sp.diag(1, 100)) - 100) < 1e-6)

    # GD bounds + divergence beyond 2/L on f = (L/2) x^2 with L=4, alpha=0.75 > 2/4
    gb = gd_bounds(1.0, 4.0)
    expect("GD bounds", gb["kappa"] == 4 and gb["optimal_step"] == 0.4)
    hist = gd_on_quadratic([4.0], [1.0], alpha=0.75, steps=6)
    expect("GD diverges alpha>2/L", abs(hist[-1][0]) > 10)
    hist_ok = gd_on_quadratic([4.0], [1.0], alpha=0.25, steps=20)
    expect("GD converges alpha=1/L", abs(hist_ok[-1][0]) < 1e-6)

    # finite differences U-shape on exp at 1 (exact e)
    rows = difference_error_table(math.exp, math.e, 1.0, [1e-1, 1e-3, 1e-5, 1e-7, 1e-9, 1e-11])
    errs_fd = [r[2] for r in rows]
    expect("FD error U-shape (min interior)",
           errs_fd.index(min(errs_fd)) in (2, 3) and errs_fd[-1] > errs_fd[2])

    # fixed point x = cos x converges linearly (|g'|<1 near root, rate ~0.67,
    # so ~60 steps are needed for 1e-10 — itself a checklist point about rates)
    xs_fp = fixed_point(math.cos, 0.5, 60)
    expect("fixed point cos converges", abs(xs_fp[-1] - 0.7390851332151607) < 1e-10)

    failed = [n for n, ok in checks if not ok]
    print({"tool": "numerkit.py self-test", "checks": len(checks),
           "passed": len(checks) - len(failed), "failed": failed})
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(_selftest())
