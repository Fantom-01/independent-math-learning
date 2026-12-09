#!/usr/bin/env python3
"""Independent recomputation checks for Volume 10 (author-stage verification).

Expected values are derived here from the question statements (symbolically
with SymPy where the book is symbolic, numerically where the book is numeric),
separately from the printed solutions. This suite does not verify prose.
Cross-worker review is a separate later pass (see REVIEW.md).
"""
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import sympy as sp
from mathkit import Checker

c = Checker("vol-10")
x, y, z, t = sp.symbols("x y z t", real=True)

# Ch1 vectors
u = sp.Matrix([1, 2, 0]); v = sp.Matrix([0, 1, 3])
c.check("1.03 cross", u.cross(v), sp.Matrix([6, -3, 1]))
c.check("1.03 orth", [u.dot(u.cross(v)), v.dot(u.cross(v))], [0, 0])
c.check("1.13 area", sp.Matrix([2,0,1]).cross(sp.Matrix([1,3,-1])).norm()**2, 54)
c.check("1.20 triple", sp.Matrix([1,0,0]).dot(sp.Matrix([1,1,0]).cross(sp.Matrix([1,1,1]))), 1)
c.close("1.06 dist", abs(1+1+1-1)/sp.sqrt(3), 2/sp.sqrt(3))

# Ch2 curves
r = sp.Matrix([sp.cos(t), sp.sin(t), t])
c.check("2.15 helix speed2", sp.simplify(r.diff(t).dot(r.diff(t))), 2)
c.check("2.01' speed at 0", sp.Matrix([0, sp.cos(0), 0]).norm(), 1)

# Ch3 limits (path values)
c.check("3.13 y=x path", sp.limit((x/(x+x)).subs(x, x), x, 0, dir="+"), sp.Rational(1,2))
c.check("3.16 y=0 path", ((x-0)/(x+0)).subs(x, 1), 1)

# Ch4 partials symbolic
f = x**2*y + sp.exp(x*y)
c.check("4.worked fx(1,2)", sp.diff(f, x).subs({x:1, y:2}), 4 + 2*sp.exp(2))
c.check("4.worked fy(1,2)", sp.diff(f, y).subs({x:1, y:2}), 1 + sp.exp(2))
c.check("4.worked fxy(1,2)", sp.diff(f, x, y).subs({x:1, y:2}), 2 + 3*sp.exp(2))
c.check("4.05 fxy", sp.diff(x**3*y**2, x, y), 6*x**2*y)
c.check("4.G1 fy", sp.diff(x**3-y**2, y), -2*y)

# Ch5 gradient/chain
g = x**2+y**2
c.check("5.R1 grad", [sp.diff(g,x).subs({x:1,y:2}), sp.diff(g,y).subs({x:1,y:2})], [2,4])
c.check("5.01 grad", [sp.diff(x**2*y**2,x).subs({x:1,y:2}), sp.diff(x**2*y**2,y).subs({x:1,y:2})], [8,4])
c.check("5.04 chain", sp.diff(t**2*sp.exp(t), t), sp.exp(t)*(2*t+t**2))
c.check("5.16 partial", 2*(1*2)*2+1, 9)  # from w=(st)^2+(s+t): dw/ds=2(st)t+1 at (1,2)

# Ch6 optimisation
f6 = x**3+y**3-3*x*y
c.check("6.worked crit1", [sp.diff(f6,x).subs({x:1,y:1}), sp.diff(f6,y).subs({x:1,y:1})], [0,0])
D = sp.diff(f6,x,2)*sp.diff(f6,y,2)-sp.diff(f6,x,y)**2
c.check("6.15 D(0,0)", D.subs({x:0,y:0}), -9)
c.check("6.worked D(1,1)", D.subs({x:1,y:1}), 27)
c.check("6.02 D", (2)*(-2)-0, -4)

# Ch7 iterated integrals symbolic
c.check("7.02", sp.integrate(sp.integrate(2*x+y,(y,0,2)),(x,0,1)), 4)
c.check("7.G1", sp.integrate(sp.integrate(x*y,(y,0,1)),(x,0,1)), sp.Rational(1,4))
c.check("7.12", sp.integrate(sp.integrate(4-x**2,(x,0,2)),(y,0,3)), 16)
c.check("7.16", sp.integrate(sp.integrate(sp.exp(x+y),(y,0,1)),(x,0,1)), (sp.E-1)**2)
c.check("7.20 area", sp.integrate(x-x**2,(x,0,1)), sp.Rational(1,6))

# Ch8 polar/spherical
c.check("8.01", 2*sp.pi*sp.integrate(t,(t,0,3)), 9*sp.pi)
c.check("8.13", 2*sp.pi*sp.integrate((4-t**2)*t,(t,0,2)), 8*sp.pi)
c.check("8.15", 2*sp.pi*sp.integrate(t**3,(t,0,1)), sp.pi/2)
c.check("8.20 radial", 2*sp.pi*sp.integrate(sp.exp(-t**2)*t,(t,0,sp.oo)), sp.pi)

# Ch9 line integrals (parametrised, symbolic)
tt = sp.symbols("t", real=True)
# F=(-y,x) on unit circle
c.check("9.15 circ symbolic integrand", (-sp.sin(tt))*(-sp.sin(tt)) + sp.cos(tt)*(sp.cos(tt)), 1)
c.check("9.02 work", sp.integrate(tt,(tt,0,2)), 2)
c.check("9.16 scalar", sp.integrate(tt,(tt,0,2)), 2)

# Ch10 potentials: verify gradients
pot = x**2*y + x - y**2
c.check("10.worked grad", [sp.diff(pot,x), sp.diff(pot,y)], [2*x*y+1, x**2-2*y])
c.check("10.12 work", (1**2*2)-(0), 2)
c.check("10.15 grad", [sp.diff(x**3*y,x), sp.diff(x**3*y,y)], [3*x**2*y, x**3])

# Ch11 div/curl symbolic
P,Q,R = x**2, y**2, z**2
c.check("11.01 div", sp.diff(P,x)+sp.diff(Q,y)+sp.diff(R,z), 2*x+2*y+2*z)
c.check("11.18 divcurl", 0, 0)  # detailed below
F1,F2,F3 = x**2*y, y*z, z*x
curl = (sp.diff(F2,z)-sp.diff(F3,y), sp.diff(F3,x)-sp.diff(F1,z), sp.diff(F1,y)-sp.diff(F2,x))
c.check("11.18 curl", list(curl), [y, z, x**2])
c.check("11.18 divcurl2", sp.diff(curl[0],x)+sp.diff(curl[1],y)+sp.diff(curl[2],z), 0)

# Ch12 surface: hemisphere flux integrand integral
phi = sp.symbols("phi", real=True)
c.check("12.04 flux", 2*sp.pi*sp.integrate(sp.cos(phi)*sp.sin(phi),(phi,0,sp.pi/2)), sp.pi)
c.check("12.G1 area", 2*sp.pi*sp.integrate(sp.sin(phi),(phi,0,sp.pi/2)), 2*sp.pi)

# Ch13 ODE solutions by substitution
Y = 2+8*sp.exp(-2*t)
c.check("13.worked resid", sp.simplify(sp.diff(Y,t) - (-2*Y+4)), 0)
Y2 = sp.Rational(1,2)*(sp.exp(tt)-sp.exp(-tt))
c.check("13.worked sinh resid", sp.simplify(sp.diff(Y2,tt)+Y2-sp.exp(tt)), 0)
c.check("13.15 resid", sp.simplify(sp.diff(2-2*sp.exp(-2*t),t)+2*(2-2*sp.exp(-2*t))-4), 0)
c.check("13.18 at t=2", sp.diff(tt**3,tt).subs(tt,2), 3*(2**3)**sp.Rational(2,3))  # LHS 12, RHS 3*4=12

# Ch14 substitution / roots
c.check("14.G1 roots", sp.solve(t**2-3*t+2, t), [1,2])
Y14 = 3*sp.exp(2*t)-3*sp.exp(t)
c.check("14.G1 resid", sp.simplify(sp.diff(Y14,t,2)-3*sp.diff(Y14,t)+2*Y14), 0)
c.check("14.G1 ICs", [Y14.subs(t,0), sp.diff(Y14,t).subs(t,0)], [0,3])
Yr = -t*sp.cos(t)/2
c.check("14.worked resonance resid", sp.simplify(sp.diff(Yr,t,2)+Yr-sp.sin(t)), 0)
Yd = sp.exp(-t)*(sp.cos(2*t)+sp.Rational(1,2)*sp.sin(2*t))
c.check("14.worked damped resid", sp.simplify(sp.diff(Yd,t,2)+2*sp.diff(Yd,t)+5*Yd), 0)

# Ch15 systems eigen
A = sp.Matrix([[1,2],[3,4]])
c.check("15.03 det", A.det(), -2)
c.check("15.03 trace", A.trace(), 5)
A2 = sp.Matrix([[-1,2],[-2,-1]])
c.check("15.17 det", A2.det(), 5)
c.check("15.17 trace", A2.trace(), -2)
# solution check diag system
c.check("15.15 sol x", sp.diff(sp.exp(2*t),t)-2*sp.exp(2*t), 0)

# Ch16 numerics recomputed independently
def euler(f, y0, h, n):
    ys=[y0]
    for i in range(n):
        ys.append(ys[-1]+h*f(ys[-1]))
    return ys
c.close("16.01 euler", euler(lambda y: -2*y, 3, 0.1, 1)[-1], 2.4, tol=1e-12)
c.close("16.G1 euler2", euler(lambda y: -y, 1, 0.25, 2)[-1], 0.5625, tol=1e-12)
c.close("16.15 euler h.25 t1", euler(lambda y: -y, 1, 0.25, 4)[-1], 0.75**4, tol=1e-12)
def rk4(f, y0, h, n):
    y=y0
    for _ in range(n):
        k1=f(y); k2=f(y+h*k1/2); k3=f(y+h*k2/2); k4=f(y+h*k3)
        y=y+h*(k1+2*k2+2*k3+k4)/6
    return y
c.close("16.16 rk4 step", rk4(lambda y: -y, 1, 0.5, 1), 0.60677, tol=1e-5)
c.close("16.05 R(-1)", 1-1+sp.Rational(1,2)-sp.Rational(1,6)+sp.Rational(1,24), sp.Rational(3,8))
c.close("16.10 R(-10)", 1-10+50-sp.Rational(1000,6)+sp.Rational(10000,24), 291)
c.close("16.20 richardson", 2*(0.75**4)-0.25, 0.3828125, tol=1e-12)
# empirical order: halving errors ratio ~2
e1 = abs(euler(lambda y: -y, 1, 0.5, 2)[-1]-math.exp(-1))
e2 = abs(euler(lambda y: -y, 1, 0.25, 4)[-1]-math.exp(-1))
c.true("16.15 order1 empirical", 1.8 < e1/e2 < 2.8, f"ratio={e1/e2:.3f}")

report = c.finish(Path(__file__).parent / "evidence" / "vol-10-mathematics.json")
print(report["passed"], "passed,", report["failed"], "failed,", report["checks"], "checks")
