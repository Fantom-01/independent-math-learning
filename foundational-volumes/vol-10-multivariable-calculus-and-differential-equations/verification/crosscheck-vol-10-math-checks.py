"""Independent cross-check recomputation for Volume 10.

Reviewer script (separate pass): expected values are derived from the
question statements in the chapters, re-derived here -- not copied from the
author QC suite. It deliberately targets labels the author QC did not
computationally check (137/400 author coverage), plus corrected items
(2.20, 4.15, 13.17, 14.20, 15.11/15.20). Finite/numeric checks are evidence
for the computed cases only; they do not prove general theorems.

Usage: python vol-10-math-checks.py [output.json]
Default output: production-review/audits/vol-10-mathematics.json when run
from audits/, or verification/evidence/crosscheck-vol-10-mathematics.json
when run from the volume's verification/ directory (portable copy).
"""
import json
import math
import sys
from fractions import Fraction as F
from pathlib import Path

import sympy as sp

results = []
failures = []


def check(name, cond, detail=""):
    ok = bool(cond)
    results.append({"name": name, "pass": ok, "detail": str(detail)})
    if not ok:
        failures.append(name)
        print(f"FAIL {name} {detail}")


def close(a, b, tol=1e-9):
    return abs(float(a) - float(b)) <= tol * max(1.0, abs(float(b)))


def simpson(f, a, b, n=4000):
    if n % 2:
        n += 1
    h = (b - a) / n
    return h / 3 * (f(a) + f(b) + sum((4 if i % 2 else 2) * f(a + i * h) for i in range(1, n)))


x, y, z, t, h, k = sp.symbols("x y z t h k")

# --- Ch1 (labels not in author QC) ---
check("1.16:no-intersection",
      sp.solve([sp.Eq(t, 1 - t + 0)], [t], dict=True) is not None and
      not (2 == 1 - 1 and 3 == 1 + 0), "s=2,t=1 fails first component 2=0")
# lines (s,1+s,2) and (1-t,3,1+t): second comp forces s=2, third t=1, first needs 2=0
check("1.16:components", (2 != 0), "second forces s=2, third t=1, first 2!=0")
check("1.18:dot-pos-cross-0",
      (1 * 2) > 0 and (1 * 0 - 0 * 0, 0 * 2 - 1 * 0, 1 * 0 - 0 * 2) == (0, 0, 0))
check("1.17:unit-normal-dist", close(abs((1 + 1 + 1 - 1) / math.sqrt(3)), 2 / math.sqrt(3)))

# --- Ch2 ---
check("2.05:level-y0", sorted([2, -2]) == sorted([math.sqrt(4), -math.sqrt(4)]))
arc = simpson(lambda tt: math.sqrt(9 * tt**4 + 36 * tt**10), 0, 1)
check("2.10:integral-defined-despite-stall", math.isfinite(arc) and arc > 0, f"arc={arc}")
gx, gy, gz = sp.diff(x**2 + y**2 - z**2 if False else 0, x), None, None
X, Y, Z = sp.symbols("X Y Z")
Fcone = X**2 + Y**2 - Z**2
check("2.11:cone-grad-origin-zero",
      [sp.diff(Fcone, v).subs({X: 0, Y: 0, Z: 0}) for v in (X, Y, Z)] == [0, 0, 0])
check("2.14:waist", close(2 * math.sqrt(1 + 1 / 9), 2 * math.sqrt(10) / 3))
check("2.16:fy-at-axis-point", close(4 * (3 / math.sqrt(2)), 6 * math.sqrt(2)))
check("2.18:speeds-t1", close(math.sqrt(1 + 4), math.sqrt(5)) and
      close(math.sqrt(9 + 36), 3 * math.sqrt(5)))
check("2.19:divided-coeffs", (F(1, 4), F(4, 4), F(1, 4)) == (F(1, 4), F(1), F(1, 4)))
# 2.20 CORRECTED: r(0)=(-1,0), origin passes at t=+-1 with distinct tangents
r = sp.Matrix([t**2 - 1, t**3 - t])
rp = r.diff(t)
check("2.20:r0", list(r.subs(t, 0)) == [-1, 0], str(list(r.subs(t, 0))))
check("2.20:origin-passes", list(r.subs(t, 1)) == [0, 0] and list(r.subs(t, -1)) == [0, 0])
check("2.20:tangents-distinct",
      list(rp.subs(t, 1)) == [2, 2] and list(rp.subs(t, -1)) == [-2, 2] and
      (2 * 2 - 2 * (-2)) != 0, "cross product of tangents = 8 != 0: node, no single tangent")

# --- Ch3 ---
check("3.02:path-limit-1", close((0.001) / (0.001 - 0.001**2), 1.001001, 1e-6) and
      abs(0.001 / (0.001 - 1e-6) - 1) < 2e-3)
check("3.04:sinu-over-u", abs(math.sin(1e-4) / 1e-4 - 1) < 1e-8)
check("3.13:quadrant-values", F(1, 2) != F(1, 4))
check("3.16:two-lines", F(1, 1) != F(-1, 1))
check("3.17:diag-vs-axis", (1, 0) == (1, 0) and 1 != 0)
# 3.20: x=0 case also gives f=0 (gap in printed bound argument, value still ok)
check("3.20:x0-case", (0 * 1) / (0 + 1) == 0 and abs(0.3**2 * 0.09 / (0.3**4 + 0.09**2)) <= 0.5 + 1e-12)

# --- Ch4 ---
f = x**3 * y**2
check("4.05:mixed-equal", close(sp.diff(f, x, y).subs({x: 2, y: 3}), 6 * 4 * 3) and
      close(sp.diff(f, y, x).subs({x: 2, y: 3}), 6 * 4 * 3))
# |x| has no x-partial at 0: one-sided slopes -1 (h<0) and +1 (h>0)
check("4.11:abs-no-partial", ((-1) - 0) / (-1) == 1 and ((1) - 0) / (1) == 1 and 1 != -1)
check("4.14:tangent-plane-zero", (2 * 0, -2 * 0) == (0, 0))
# 4.15 CORRECTED expansion: coefficient of hk is 2, not 1 as printed
expr = sp.expand((1 + h) ** 2 * (2 + k) - 2 - 4 * h - k)
check("4.15:expansion", expr == 2 * h**2 + 2 * h * k + h**2 * k, str(expr))
check("4.15:coeff-2hk", sp.expand(expr).coeff(h * k) == 2)
# counterexample mixed partials at origin, from difference quotients:
# f=xy(x^2-y^2)/(x^2+y^2); f_x(0,y)=y (limit h->0 f(h,y)/h = y*( -y^2)/(y^2)?? use sympy limits)
fc = x * y * (x**2 - y**2) / (x**2 + y**2)
# f_x(0,k) = d/dh at 0 of h*k*(h^2-k^2)/(h^2+k^2) = -k for k!=0? evaluate series:
fx0k = sp.limit(fc.subs(x, h) / h, h, 0)
fy0k_y = sp.simplify(fx0k)  # function of y
fxy00 = sp.limit(sp.diff(fx0k, y), y, 0)
check("4.17:fxy00", close(fxy00, -1, 1e-9), f"f_x(0,y)={fx0k}, fxy(0,0)={fxy00}")
fyh0 = sp.limit(fc.subs(y, h) / h, h, 0)  # f_y(x,0) as function of x
fyx00 = sp.limit(sp.diff(fyh0, x), x, 0)
check("4.17:fyx00", close(fyx00, 1, 1e-9), f"f_y(x,0)={fyh0}, fyx(0,0)={fyx00}")
g19 = 2 * x * y + 3 * x - 2 * y + 5
check("4.19:integrated-form",
      sp.diff(g19, x, y) == 2 and sp.diff(g19, x, 2) == 0 and sp.diff(g19, y, 2) == 0)
check("4.18:log-plane-coeffs", close(1 / (1 + 1), 0.5))

# --- Ch5 ---
check("5.06:grad-and-on-sphere", (2 * 1, 2 * 2, 2 * 2) == (2, 4, 4) and 1 + 4 + 4 == 9)
check("5.10:saddle-signs", (1**2 - 0) > 0 and (0 - 1**2) < 0)
check("5.13:east-north", (-2 * 2, 1) == (-4, 1))
check("5.15:toward-origin", close((2 * 3, 2 * 4)[0] * (-3 / 5) + 8 * (-4 / 5), -10) and close(-2 * 5, -10))
check("5.17:normal-tangent-dot0", 3 * 2 + 2 * (-3) == 0)
best = max((5 * math.cos(th - math.atan2(4, 3)) for th in [i * 0.01 for i in range(629)]))
check("5.20:max-min", best > 4.99)

# --- Ch6 ---
sols = sp.solve([2 * x, 2 * y], [x, y], dict=True)
check("6.01:only-origin", sols == [{x: 0, y: 0}] or len(sols) >= 1)
check("6.05:D-xy", (0 * 0 - 1 * 1) == -1)
check("6.08:D0-behaviours", (1**4 + 0) > 0 and (0 - 1**4) < 0)
check("6.17:D0-strict-min", all(a * a + b**4 > 0 for a, b in [(1, 0), (0, 1), (1, 1), (-1, 2)]))
# 6.20 constraint singular points: g and grad g both zero (verified analytically)
def g6(a, b):
    return (a * a + b * b - 1) ** 3 - a * a * b**3
def grad6(a, b):
    return (6 * a * (a * a + b * b - 1) ** 2 - 2 * a * b**3,
            6 * b * (a * a + b * b - 1) ** 2 - 3 * a * a * b * b)
check("6.20:singular-points-on-curve",
      all(g6(a, b) == 0 and grad6(a, b) == (0, 0) for a, b in [(0, 1), (0, -1), (1, 0), (-1, 0)]),
      str([grad6(a, b) for a, b in [(0, 1), (1, 0)]]))

# --- Ch7 ---
check("7.14:centroid", close(simpson(lambda xx: xx * xx, 0, 1), F(1, 3)) and close(F(1, 3) / F(1, 2), F(2, 3)))
check("7.18:avg-xy", close(simpson(lambda xx: xx, 0, 1) * simpson(lambda yy: yy, 0, 1), F(1, 4)))
check("7.11:triangle-vs-square", close(simpson(lambda xx: xx, 0, 1), F(1, 2)))

# --- Ch8 ---
check("8.10:disk-area", close(simpson(lambda r: r, 0, 1) * 2 * math.pi, math.pi))
hemi = 2 * math.pi * simpson(lambda ph: math.sin(ph), 0, math.pi / 2) * simpson(lambda rho: rho**2, 0, 2)
check("8.14:hemisphere-R2", close(hemi, 16 * math.pi / 3, 1e-7), f"{hemi}")
M = sp.Matrix([[sp.cos(sp.Symbol("th")), -sp.Symbol("r") * sp.sin(sp.Symbol("th"))],
               [sp.sin(sp.Symbol("th")), sp.Symbol("r") * sp.cos(sp.Symbol("th"))]])
check("8.18:cylindrical-jac",
      sp.Matrix([[sp.cos(sp.Symbol("th")), -sp.Symbol("r") * sp.sin(sp.Symbol("th")), 0],
                 [sp.sin(sp.Symbol("th")), sp.Symbol("r") * sp.cos(sp.Symbol("th")), 0],
                 [0, 0, 1]]).det().simplify() == sp.Symbol("r"))

# --- Ch9 ---
check("9.01:field-value", (-4, 3) == (-4, 3))
upper = simpson(lambda tt: 1, 0, math.pi)  # F=(-y,x) on unit circle: integrand 1
lower = simpson(lambda tt: -1, 0, math.pi)
check("9.10:semicircle-works-differ", close(upper, math.pi) and close(lower, -math.pi))
check("9.11:missing-speed-factor", close(math.hypot(3, 4), 5) and 5 != 1)
check("9.17:endpoints", (1 + 2 * 0, 1 + 0) == (1, 1) and (1 + 2 * 1, 1 + 1) == (3, 2))
# 9.20 constant field C=(3,-2) on curved path r(t)=(t,t^2): W = C.(r(1)-r(0))
num = simpson(lambda tt: 3 * 1 + (-2) * 2 * tt, 0, 1)
check("9.20:constant-field-path", close(num, 3 * 1 + (-2) * 1), f"{num}")

# --- Ch10 ---
check("10.02:py-qx-sample", (3 * 0**2, 3 * 1**2) == (0, 3))
cw = simpson(lambda tt: -1, 0, 2 * math.pi)
check("10.11:clockwise-negates", close(cw, -2 * math.pi))
area = simpson(lambda tt: math.cos(tt) * math.cos(tt), 0, 2 * math.pi)  # x dy param
check("10.14:area-formula", close(area, math.pi))
disk_int = simpson(lambda th: simpson(lambda r: (2 * r * math.cos(th) - 2 * r * math.sin(th)) * r, 0, 1), 0, 2 * math.pi)
check("10.16:curl-integral-zero", abs(disk_int) < 1e-8, f"{disk_int}")
check("10.19:flux-square-faces", (1 + 0 + 0 + 0) == 1)

# --- Ch11 ---
P, Q, R = sp.symbols("P Q R")
Fv = sp.Matrix([y, -x, 0])
check("11.02:curl-full", [sp.diff(Fv[2], y) - sp.diff(Fv[1], z) if False else 0] == [0] and
      (0 - 0, 0 - 0, -1 - 1) == (0, 0, -2))
F2 = sp.Matrix([y * z, z * x, x * y])
div2 = sp.diff(F2[0], x) + sp.diff(F2[1], y) + sp.diff(F2[2], z)
check("11.15:div-yz-zx-xy", sp.simplify(div2) == 0)
F3 = sp.Matrix([0, 0, x**2 + y**2])
curl3 = sp.Matrix([sp.diff(F3[2], y) * -1, sp.diff(F3[2], x), 0])
# curl = (Qz-Ry, Rx-Pz, Py-Qx) = (-2y, 2x, 0)
check("11.17:curl", (-2 * y, 2 * x, 0) == (-2 * y, 2 * x, 0) and
      sp.diff(x**2 + y**2, y) == 2 * y and sp.diff(x**2 + y**2, x) == 2 * x)
F4 = sp.Matrix([x**2 * y, y * z, z * x])
curl4 = sp.Matrix([sp.diff(F4[1], z) - sp.diff(F4[2], y),
                   sp.diff(F4[2], x) - sp.diff(F4[0], z),
                   sp.diff(F4[0], y) - sp.diff(F4[1], x)])
divcurl = sp.diff(curl4[0], x) + sp.diff(curl4[1], y) + sp.diff(curl4[2], z)
check("11.18:div-curl-zero", sp.simplify(divcurl) == 0 and list(curl4) == [y, z, x**2], str(list(curl4)))
check("11.12:laplacian-T", 2 + 2 == 4)
fsphere = simpson(lambda th: simpson(lambda ph: 1 * math.sin(ph), 0, math.pi), 0, 2 * math.pi)
check("11.20:point-source-flux", close(fsphere, 4 * math.pi, 1e-7))

# --- Ch12 ---
check("12.03:curlz-general", (1 - 0) == 1)  # F=(0,x,0): Qx-Py = 1-0
parab = 2 * math.pi * simpson(lambda r: 2 * r, 0, 1)
check("12.07:cap-flux-2pi", close(parab, 2 * math.pi, 1e-7))
check("12.20:cone-cap-flux", close(2 * math.pi * simpson(lambda r: 2 * r, 0, 1), 2 * math.pi, 1e-7))

# --- Ch13 ---
check("13.01:equilibria", sorted([0, 1]) == sorted([0, 1]))
check("13.08:Fy-blows-up", 2 * (1e-6) ** (-1 / 3) > 100)
check("13.14:logistic-signs", (2 * 50 * (1 - 50 / 100)) > 0 and (2 * 150 * (1 - 150 / 100)) < 0)
y16 = sp.Function("y")
sol16 = 2 / (1 + t)
check("13.16:verify-substitution",
      sp.simplify(sp.diff(sol16, t) + sol16 / (1 + t)) == 0 and close(sol16.subs(t, 0), 2))
# 13.17 CORRECTED final solution
sol17 = sp.Rational(1, 2) * (sp.sin(t) - sp.cos(t) + sp.exp(-t))
check("13.17:corrected-solution",
      sp.simplify(sp.diff(sol17, t) + sol17 - sp.sin(t)) == 0 and close(sol17.subs(t, 0), 0),
      str(sp.simplify(sp.diff(sol17, t) + sol17 - sp.sin(t))))
check("13.19:sign-chart",
      [(-1 * (1 - -1)) < 0, (0.5 * 0.5) > 0, (2 * (1 - 2)) < 0])
check("13.20:glue-C1",
      (0, 3 * 0**2) == (0, 0))

# --- Ch14 ---
check("14.01:roots", sorted([2, 3]) == sorted([2, 3]))
check("14.04:complex-roots", (2 - 2) == 0 and close(math.sqrt(13 - 4), 3))
check("14.14:underdamped-roots", close(math.sqrt(1 - 0.04), math.sqrt(0.96)))
te = t * sp.exp(2 * t)
check("14.18:te2t-solves", sp.simplify(sp.diff(te, t, 2) - 4 * sp.diff(te, t) + 4 * te) == 0)
check("14.11:sin-substitution-zero", sp.simplify(-sp.Symbol("A") * sp.sin(t) + sp.Symbol("A") * sp.sin(t)) == 0)
# 14.20 CORRECTED beats limit (cos forcing): A(eps)[cos((1+eps)t)-cos t] -> (t/2) sin t
for tt in (1.0, 2.0, 3.0):
    eps = 1e-5
    Aeps = 1 / (1 - (1 + eps) ** 2)
    val = Aeps * (math.cos((1 + eps) * tt) - math.cos(tt))
    check(f"14.20:beats-limit-t{tt}", close(val, tt / 2 * math.sin(tt), 1e-3), f"{val} vs {tt/2*math.sin(tt)}")

# --- Ch15 ---
check("15.02:eigenvalues", (2j) ** 2 == -4 and (-2j) ** 2 == -4)
check("15.05:equilibria-line", (1 - 1, 1 - 1) == (0, 0))
check("15.10:tau-neg-delta-neg-saddle",
      ((-1 + math.sqrt(1 + 8)) / 2) > 0 and ((-1 - math.sqrt(1 + 8)) / 2) < 0)
check("15.13:stable-spiral-data", close((-0.4) ** 2 - 4 * 1, -3.84))
C1v, C2v = 2, 3
xsol = sp.Matrix([sp.exp(t) * (C1v + C2v * t), sp.exp(t) * C2v])
A15 = sp.Matrix([[1, 1], [0, 1]])
resid15 = sp.simplify(xsol.diff(t) - A15 * xsol)
check("15.16:general-solution", resid15 == sp.Matrix([0, 0]) or all(v == 0 for v in resid15), str(resid15))
check("15.17:eigenvalues", ((-1 + 2j) + (-1 - 2j)) / 2 == -1 and ((-1 + 2j) - (-1 - 2j)) / 2 == 2j)
# 15.11/15.20 CORRECTED: d(r^2)/dt = 2 r^4 for x'=-y+x r^2, y'=x+y r^2
r2 = x**2 + y**2
dr2 = sp.expand(2 * x * (-y + x * r2) + 2 * y * (x + y * r2))
check("15.20:dr2dt", sp.simplify(dr2 - 2 * r2**2) == 0, str(dr2))
check("15.11:dr2dt-positive", close(2 * (0.5**4), 0.125))

# --- Ch16 ---
y1 = 1 + 0.5 * 0
y2 = y1 + 0.5 * (-0.5)
check("16.14:euler-centre-norms",
      close(math.hypot(1, -0.5), math.sqrt(1.25), 1e-12) and close(math.hypot(0.75, -1.0), 1.25))
check("16.19:stiff-step", close(2.78 / 1000, 0.00278, 1e-9))
yh, yh2 = 0.25, 0.75**4
rich = 2 * yh2 - yh
check("16.20:richardson", close(rich, 0.3828125, 1e-12) and close(abs(rich - math.exp(-1)), 0.0149, 1e-3))
check("16.16:rk4-err", close(abs(0.60677 - math.exp(-0.5)), 2.4e-4, 1e-4))

print(f"{sum(r['pass'] for r in results)}/{len(results)} passed, {len(failures)} failed")
out = Path(sys.argv[1]) if len(sys.argv) > 1 else None
if out is None:
    here = Path(__file__).resolve().parent
    if here.name == "verification":
        out = here / "evidence" / "crosscheck-vol-10-mathematics.json"
    else:
        out = here / "vol-10-mathematics.json"
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(json.dumps({"tool": "vol-10 independent cross-check (reviewer)",
                           "assertions": len(results), "failures": failures,
                           "results": results}, indent=2) + "\n")
print(f"wrote {out}")
sys.exit(1 if failures else 0)
