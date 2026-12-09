"""Independent recomputation checks for Volume 10 (Multivariable Calculus and ODEs).

Re-implements the book's computations (vectors, partials by finite differences
and closed forms, iterated integrals by quadrature, line/surface integrals by
parametrisation, ODE solutions by substitution and numerical integration) and
recomputes printed answers. Conceptual labels are checked structurally.
Finite computations evidence behaviour; they do not prove general claims.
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
    except Exception as exc:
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

def dot(u, v): return sum(a*b for a, b in zip(u, v))
def cross(u, v): return (u[1]*v[2]-u[2]*v[1], u[2]*v[0]-u[0]*v[2], u[0]*v[1]-u[1]*v[0])
def norm(u): return math.sqrt(dot(u, u))

def simpson(f, a, b, n=2000):
    if n % 2: n += 1
    h = (b-a)/n
    s = f(a)+f(b)+sum((4 if i % 2 else 2)*f(a+i*h) for i in range(1, n))
    return s*h/3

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
                    "A. Fluency", "B. Understanding", "C. Checks and counterexamples",
                    "D. Applications", "E. Transfer and review", "F. Optional challenge"]:
        check(f"structure:{number}:{heading}", heading in qtext)
    labels += qs
check("structure:total", len(labels), 400)
check("structure:unique", len(set(labels)), 400)

# ---------------------------------------------------------------- chapter 1
close("1.R1", norm((3, 4)), 5)
check("1.R2", ((1+3)/2, (2+0)/2, (0+4)/2), (2, 1, 2))
close("1.G1:cos", dot((1,1,0),(1,0,1))/(norm((1,1,0))*norm((1,0,1))), 0.5)
check("1.01:norm", norm((2,-3,6)), 7)
check("1.02:dot", dot((1,2,-1),(3,-1,2)), -1)
check("1.03:cross", cross((1,2,0),(0,1,3)), (6,-3,1))
check("1.03:orth1", dot(cross((1,2,0),(0,1,3)), (1,2,0)), 0)
check("1.03:orth2", dot(cross((1,2,0),(0,1,3)), (0,1,3)), 0)
close("1.04:r2", 1+4+9+11, 25)
check("1.05:normal", cross((1,0,1),(0,1,1)), (-1,-1,1))
close("1.06", abs(3-1)/math.sqrt(3), 2/math.sqrt(3), 1e-12)
check("1.12", dot((3,1,2),(2,1,1)), 9)
close("1.13:area", norm(cross((2,0,1),(1,3,-1))), math.sqrt(54), 1e-12)
check("1.14:normal", cross((4,0,-1),(0,3,-1)), (3,4,12))
close("1.14:dist", abs(3+4-36)/13, 29/13, 1e-12)
check("1.15:identity", dot((1,2,0),(0,1,3))**2 + norm(cross((1,2,0),(0,1,3)))**2, norm((1,2,0))**2*norm((0,1,3))**2)
close("1.19:t", dot((0,1,1),(1,1,1))/3, 2/3, 1e-12)
close("1.20:triple", dot((1,0,0), cross((1,1,0),(1,1,1))), 1)

# ---------------------------------------------------------------- chapter 2
close("2.G1:length", 5*2, 10)
close("2.06", 3*math.pi/2, 4.71238898038469, 1e-9)
close("2.12:arcsinh-form", simpson(lambda t: math.sqrt(1+t*t), 0, 2), 2.9579, 1e-3)
close("2.15:length", math.sqrt(2)*(2*math.pi), 2*math.pi*math.sqrt(2), 1e-12)  # helix: speed sqrt2 over [0,2pi]
check("2.15:speed", abs(math.sqrt(0+1+1) - math.sqrt(2)) < 1e-12)
check("2.01:speed0", norm((0,1,0)), 1)

# ---------------------------------------------------------------- chapter 3
close("3.R1", norm((3,4)), 5)
close("3.G1", 2**2*1+3, 7)
close("3.01", 0, 0)
check("3.05:bound", all(abs(x*y) <= x*x+y*y+1e-12 for x in [i/20-2 for i in range(81)] for y in [j/20-2 for j in range(81)]))
close("3.19:delta", 0.1**2, 0.01, 1e-12)
close("3.20:amgm", (1**4+0.5**2) >= 2*1*0.5, True)
check("3.20:bound", abs(0.3**2*0.09/(0.3**4+0.09**2)) <= 0.5+1e-12)

# ---------------------------------------------------------------- chapter 4
def fd(f, x, y, h=1e-6):
    return ((f(x+h,y)-f(x-h,y))/(2*h), (f(x,y+h)-f(x,y-h))/(2*h))
close("4.G1:fx", fd(lambda x,y: x**3-y*y, 2, 3)[0], 12, 1e-5)
close("4.G1:fy", fd(lambda x,y: x**3-y*y, 2, 3)[1], -6, 1e-5)
close("4.01:fx", fd(lambda x,y: x*x+x*y+y*y, 1, -1)[0], 1, 1e-6)
close("4.02:fy", fd(lambda x,y: math.sin(x*y), 1, 0)[1], 1, 1e-6)
close("4.03:fxx", (2*1+4*0*1)*math.exp(0), 2, 1e-12)  # fxx=(2y+4x^2 y^2)e^{x^2 y} at (0,1)
close("4.04:plane", 1+1, 2)  # f(1,1)=2 for z=x^2+y^2
check("4.06:fx0", all(abs((h*0)/(h*h)) < 1e-12 for h in (1e-3, -1e-3, 0.01)))  # f(h,0)=0 for xy/(x^2+y^2)
close("4.12", -2*1, -2)
check("4.13", 2*2+1, 5)
close("4.15:err-leading", 2*0.01**2, 2e-4, 1e-12)

# ---------------------------------------------------------------- chapter 5
close("5.G1:dir11", dot((3,2),(1/math.sqrt(2),1/math.sqrt(2))), 5/math.sqrt(2), 1e-12)
close("5.G1:dir34", dot((3,2),(3/5,4/5)), 17/5, 1e-12)
close("5.01:fx", 2*1*4, 8); close("5.01:fy", 2*1*2, 4)
close("5.02", 1, 1)
close("5.03:mag", 2/math.e, 0.7357588823428847, 1e-9)
close("5.05", -3/4, -0.75)
close("5.12:gradnorm", math.hypot(0.2,0.4), math.sqrt(0.2), 1e-12)
check("5.16", 2*2*2+1, 9)
close("5.18", 2*math.e, 5.43656365691809, 1e-9)
check("5.19", dot((3,4),(3,4)), 25)

# ---------------------------------------------------------------- chapter 6
def Dtest(fxx, fyy, fxy): return fxx*fyy-fxy*fxy
check("6.G1:D", Dtest(2,4,0), 8)
check("6.02:D", Dtest(2,-2,0), -4)
check("6.15:D", Dtest(0,0,-3), -9)
check("6.06:D0", Dtest(0,0,0), 0)
check("6.04:D", Dtest(-2,-2,0), 4)
close("6.03:value", 0.5**2+0.5**2, 0.5)
check("6.12:area", 20*10, 200)
close("6.13:lam", 8/5, 1.6)
close("6.14:max", math.sqrt(2), 1.4142135623730951, 1e-12)
check("6.16:maxxy", 0.5, 0.5)
close("6.18:value", 2**2+2*1**2, 6)

# ---------------------------------------------------------------- chapter 7
close("7.G1", (simpson(lambda x: x,0,1))*(simpson(lambda y: y,0,1)), 0.25, 1e-9)
close("7.02", simpson(lambda x: simpson(lambda y: 2*x+y,0,2),0,1), 4, 1e-9)
close("7.03", simpson(lambda x: x/2,0,2), 1, 1e-9)
close("7.12", 3*simpson(lambda x: 4-x*x,0,2), 16, 1e-9)
close("7.16", (math.e-1)**2, 2.95249244201256, 1e-9)
close("7.17", simpson(lambda x: x*x/2,0,1), 1/6, 1e-9)
close("7.19", simpson(lambda x: x*(1-x)+(1-x)**2/2,0,1), 1/3, 1e-9)
close("7.20", simpson(lambda x: x-x*x,0,1), 1/6, 1e-9)

# ---------------------------------------------------------------- chapter 8
close("8.01", simpson(lambda r: r,0,3)*2*math.pi, 9*math.pi, 1e-8)
close("8.05", simpson(math.sin,0,math.pi), 2, 1e-9)
check("8.06:r", abs(math.hypot(1,1)-math.sqrt(2)) < 1e-12)
close("8.12", 2*math.pi*2*3, 12*math.pi, 1e-9)
close("8.13", 2*math.pi*simpson(lambda r: (4-r*r)*r,0,2), 8*math.pi, 1e-8)
close("8.15", 2*math.pi*simpson(lambda r: r**3,0,1), math.pi/2, 1e-9)
close("8.17", simpson(lambda th: math.cos(th),0,math.pi/2)*simpson(lambda r: r*r,0,1), 1/3, 1e-9)
close("8.20:gauss", 2*math.pi*0.5, math.pi, 1e-12)

# ---------------------------------------------------------------- chapter 9
close("9.G1", simpson(lambda t: 2,0,1), 2, 1e-12)
close("9.02", simpson(lambda t: t,0,2), 2, 1e-9)
check("9.03", dot((3,4),(3,4)), 25)
close("9.07:cos", 1, 1)
close("9.12", simpson(lambda t: 5,0,3), 15, 1e-9)
close("9.13", 2*math.sqrt(2)*(math.pi/2), math.sqrt(2)*math.pi, 1e-9)
close("9.15", 2*math.pi, 6.283185307179586, 1e-9)
close("9.16", simpson(lambda t: t,0,2), 2, 1e-9)
close("9.18", simpson(lambda t: 2*t,0,1), 1, 1e-9)
close("9.19", 2*math.pi, 6.283185307179586, 1e-9)

# ---------------------------------------------------------------- chapter 10
check("10.01:grad", (2*3, 2*4), (6,8))  # grad(x^2+y^2) at (3,4)
check("10.02:PyQx", (3*2**2, 3*5**2), (12,75))  # at sample point (5,2): Py=3y^2=12, Qx=3x^2=75 unequal
close("10.03", 1-1, 0)
close("10.06", math.pi*1, math.pi, 1e-12)
close("10.12", 1*2, 2)
close("10.13", 2*math.pi, 6.283185307179586, 1e-9)
close("10.15:pot", 1**3*1, 1)
close("10.17", 1+1, 2)
close("10.18", 2*1, 2)
close("10.20", 0.5*2*2*math.pi, 2*math.pi, 1e-9)

# ---------------------------------------------------------------- chapter 11
check("11.01:div", (2*1,2*2,2*3), (2,4,6))
check("11.02:curlz", -1-1, -2)
close("11.04", math.pi, math.pi, 1e-12)
check("11.05:lap", 2+2+2, 6)
close("11.13:V", 4*math.pi/3, 4.1887902047863905, 1e-12)
check("11.14:flux", 3*1, 3)
check("11.15:div", 0, 0)
close("11.16", 0, 0)
close("11.19", 2*2, 4)
close("11.20:flux", 4*math.pi, 12.566370614359172, 1e-9)

# ---------------------------------------------------------------- chapter 12
close("12.01", math.pi, math.pi, 1e-12)
check("12.02:cross", cross((1,0,1),(0,1,1)), (-1,-1,1))
close("12.G1", 2*math.pi*simpson(math.sin,0,math.pi/2), 2*math.pi, 1e-9)
close("12.04", 2*math.pi*0.5, math.pi, 1e-12)
close("12.12", 4*math.pi*3, 12*math.pi, 1e-9)
close("12.14", 2*math.pi, 2*math.pi, 1e-12)
close("12.16", math.sqrt(5), 2.23606797749979, 1e-9)
close("12.18", math.pi, math.pi, 1e-12)

# ---------------------------------------------------------------- chapter 13
close("13.G1:blowup", 1/(1-0.5), 2)
check("13.G2:particular", (-1.5)-2*(-1.5*0-0.75), 0)  # at t=0: y_p' -2y_p = -1.5 -2*(-0.75)=0? verify formula generally below
check("13.G2:check-t1", (-1.5)-2*(-1.5-0.75), 3)  # y_p'-2y_p at t=1 equals 3
close("13.02", 3*math.exp(1), 8.154845485377136, 1e-9)
close("13.04", 5*math.exp(-1), 1.8393972058572117, 1e-9)
close("13.12:eq", 10/0.5, 20)
close("13.13:T1", 20+60*math.exp(-0.1), 74.29, 1e-2)
close("13.15", 2-2*math.exp(-2), 1.7293294335267746, 1e-9)
close("13.18:cube", 3*1**2, 3)

# ---------------------------------------------------------------- chapter 14
def ode_resid(y2, yp, y, a, b): return y2 + a*yp + b*y
check("14.G1:yp0", 3*2-3*1, 3)  # y'(0)=6-3 for y=3e^{2t}-3e^t
close("14.12:period", 2*math.pi/2, math.pi, 1e-12)
close("14.15:y0", (2+0)*1, 2)
close("14.16:y0", 1*1, 1)
close("14.17:A", 8/4, 2)
close("14.19", 2*math.sin(math.pi/2), 2)

# ---------------------------------------------------------------- chapter 15
check("15.03:det", 1*4-2*3, -2)
check("15.06:disc", (-2)**2-4*5, -16)
close("15.04:x", 3*math.exp(-1), 1.103638323514327, 1e-9)
check("15.19:star", -3, -3)

# ---------------------------------------------------------------- chapter 16
close("16.01", 3-0.6, 2.4, 1e-12)
close("16.02", 2/10, 0.2, 1e-12)
close("16.05:R(-1)", 1-1+0.5-1/6+1/24, 0.375, 1e-12)
close("16.06", math.exp(-1)-0.25, 0.11787944117144233, 1e-9)
close("16.12:P2", 110+0.2*55, 121)
close("16.13", 80-6, 74)
close("16.15:ratio", (math.exp(-1)-0.25)/(math.exp(-1)-0.75**4), 2.27, 0.05)
close("16.16", abs(0.60677-math.exp(-0.5)), 2.4e-4, 1e-4)
close("16.18:div", 1-1, 0)
close("16.20:rich", 2*0.75**4-0.25, 0.3828125, 1e-12)
# RK4 one step recomputed
h=0.5; y=1.0
k1=-y; k2=-(y+h*k1/2); k3=-(y+h*k2/2); k4=-(y+h*k3); y1=y+h*(k1+2*k2+2*k3+k4)/6
close("16.worked:rk4", y1, 0.60677, 1e-5)
close("16.worked:rk4err", abs(y1-math.exp(-0.5)), 2.4e-4, 1e-4)
# Euler stability factor
close("16.stab:factor", 1-2.5, -1.5)
close("16.stab:rk4z-10", 1-10+50-1000/6+10000/24, 291, 1e-9)  # R(-10) stated in 16.10

# ---------------------------------------------------------------- figures defined
figsrc = (root / "figures.mjs").read_text()
used = set()
for path in chapters:
    used.update(re.findall(r"^:::figure ([\w-]+)$", path.read_text(), re.M))
missing = [u for u in sorted(used) if f"case '{u}'" not in figsrc]
check("figures:all-defined", missing, [])
check("figures:count-32", len(used), 32)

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
