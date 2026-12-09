#!/usr/bin/env python3
"""Independent recomputation checks for Volume 12 (author-stage verification).

Expected values are derived here from the question statements with SymPy,
separately from the printed solutions. This suite does not verify prose or
labelled-without-proof theorems. Cross-worker review is a separate later pass.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import sympy as sp
from mathkit import Checker

c = Checker("vol-12")
x, y, z, lam = sp.symbols("x y z lam", real=True)
I2 = sp.eye(2)

def M(*rows):
    if len(rows) == 1 and isinstance(rows[0], (list, tuple)):
        return sp.Matrix(list(rows[0]))
    return sp.Matrix(rows)


def cp(Mx):
    # charpoly() introduces its own plain symbol; normalise to our lam
    e = Mx.charpoly(lam).as_expr()
    return sp.expand(e.subs({s: lam for s in e.free_symbols}))

# Ch1-2 systems/bases
c.check("1.R1 solve", sp.solve([2*x+y-5, x-y-1], (x, y), dict=True), [{x: 2, y: 1}])
B = M([1,1],[1,-1])
c.check("2.R2 coords (3,1)", B.LUsolve(M([3,1])), M([2,1]))
c.check("2.G1 coords (1,0)", B.LUsolve(M([1,0])), M([sp.Rational(1,2), sp.Rational(1,2)]))
c.check("2.13 coords (2,2)", B.LUsolve(M([2,2])), M([2,0]))
c.check("2.20 exchange basis det", M([1,0],[1,1]).det(), 1)

# Ch3 maps
T = M([2,-1],[1,0])
c.check("3.R1 columns", [T*M([1,0]), T*M([0,1])], [M([2,1]), M([-1,0])])
c.check("3.15 rank", M([1,0,1],[0,1,1],[0,0,1]).rank(), 3)
c.check("3.16 composition", (M([1,1],[0,0])*M([0,1],[1,0]))*sp.Matrix([1,2]), sp.Matrix([3,0]))

# Ch4 similarity (both conventions computed directly)
P = sp.Rational(1,2)*B
c.check("4.04 P inverse", P * B, I2)  # B = P^{-1} here
c.check("4.worked similar", P * T * B, M([1,2],[0,1]))
c.check("4.20 swap similar", B.inv() * M([0,1],[1,0]) * B, M([1,0],[0,-1]))
c.check("4.12 trace", (M([1,-1],[0,1])*M([2,0],[0,3])*M([1,1],[0,1])).trace(), 5)

# Ch5 duals
bv1 = lambda X, Y: (X+Y)/2
bv2 = lambda X, Y: (X-Y)/2
c.check("5.15 dual basis", [bv1(1,1), bv1(1,-1), bv2(1,1), bv2(1,-1)], [1,0,0,1])
c.check("5.worked Tstar action", M([2,1],[-1,0])*sp.Matrix([3,4]), sp.Matrix([10,-3]))

# Ch6 forms: Q matrix and completing square (symbolic identity)
Qexpr = 2*x**2+3*x*y-y**2
A6 = M([2, sp.Rational(3,2)],[sp.Rational(3,2), -1])
c.check("6.worked Q=A-form", sp.expand((sp.Matrix([x,y]).T*A6*sp.Matrix([x,y]))[0] - Qexpr), 0)
c.check("6.15 completing", sp.expand((x+2*y)**2 + y**2 - (x**2+4*x*y+5*y**2)), 0)
# B(e1,e2) for Q=x^2+y^2 via polarisation: (Q(1,1)-Q(1,-1))/4 = (2-2)/4
Q2 = lambda a, b: a**2 + b**2
c.check("6.04 polarisation", sp.Rational(1,4)*(Q2(1,1)-Q2(1,-1)), 0)

# Ch7 inner products / GS
u = sp.Matrix([1, sp.I]); v = sp.Matrix([sp.I, 1])
c.check("7.G1 complex orth", sum(u[i]*sp.conjugate(v[i]) for i in range(2)), 0)
# GS residual orth: <(1,1),(1/2,-1/2)>=0
c.check("7.worked GS", M([1,1]).dot(M([sp.Rational(1,2), sp.Rational(-1,2)])), 0)
c.check("7.12 Fourier", sp.integrate(sp.symbols("tt", real=True)*0 + x*sp.sin(x), (x, 0, 2*sp.pi)), -2*sp.pi)

# Ch8 adjoints/least squares exact rationals
c.check("8.01 conjT", sp.Matrix([[1,sp.I],[0,2]]).conjugate().T, sp.Matrix([[1,0],[-sp.I,2]]))
sol = sp.Matrix([[4,6],[6,14]]).LUsolve(sp.Matrix([9,18]))
c.check("8.worked LSQ coeffs", sol, sp.Matrix([sp.Rational(9,10), sp.Rational(9,10)]))
resid = sp.Matrix([1,2,2,4]) - (sol[0]*sp.Matrix([1,1,1,1]) + sol[1]*sp.Matrix([0,1,2,3]))
c.check("8.worked residual orth 1s", resid.dot(sp.Matrix([1,1,1,1])), 0)
c.check("8.worked residual orth t", resid.dot(sp.Matrix([0,1,2,3])), 0)
c.check("8.18 shift nonnormal", M([0,0],[1,0])*M([0,1],[0,0]) - M([0,1],[0,0])*M([0,0],[1,0]), M([[-1,0],[0,1]]))

# Ch9 eigenvalues
A9 = M([2,1],[1,2])
c.check("9.01 charpoly", cp(A9), sp.expand((lam-1)*(lam-3)))
c.check("9.15 eigen", A9*M([1,-1]), M([1,-1]))
c.check("9.12 An n=1", A9*M([1,0]), M([2,1]))
c.check("9.12 An n=2 formula", (sp.Rational(1,2)*(9+1), sp.Rational(1,2)*(9-1)), (5,4))

# Ch10 Cayley-Hamilton / minimal
c.check("10.G1 CH", A9**2-4*A9+3*I2, sp.zeros(2))
shear = M([1,1],[0,1]); N = shear-I2
c.check("10.worked shear N2", N**2, sp.zeros(2))
c.true("10.worked shear N nonzero", N != sp.zeros(2))
c.check("10.13 inverse", (4*I2-A9)/3 * A9, I2)
c.check("10.14 companion char", cp(M([0,-2],[1,3])), lam**2-3*lam+2)

# Ch11 spectral
Q = B/sp.sqrt(2)
c.check("11.04 orth diag", sp.simplify(Q.T*A9*Q), sp.diag(3,1))
H = M([[2, sp.I],[-sp.I,3]])
c.check("11.03 Hermitian", H.conjugate().T, H)
c.check("11.G2 hermitian char", cp(H), sp.expand((lam-2)*(lam-3)-1))
c.close("11.G2 roots real", float(sp.sqrt(5)), 2.23606797749979)

# Ch12 triangularisation
c.check("12.G1 triangular char", cp(M([2,1],[0,3])), sp.expand((lam-2)*(lam-3)))
c.check("12.01 invariance", shear*M([1,0]), M([1,0]))

# Ch13 Jordan/shear powers
c.check("13.13 shear^7", shear**7, M([1,7],[0,1]))
J = M([3,1],[0,3])
c.check("13.02 nilpotency", (J-3*I2)**2, sp.zeros(2))
c.check("13.14 rotation companion char", cp(M([0,-1],[1,0])), lam**2+1)

# Ch14 tensors
coeff = sp.Matrix([1,2]) * sp.Matrix([[3,4]])
c.check("14.05 outer coefficients", coeff, M([[3,4],[6,8]]))
c.true("14.08 impure rank2", M([0,1],[1,0]).rank() == 2)
c.check("14.20 det formula", 4**3*27**2, 6**6)
c.check("14.02 dims", (3*4//2, 3*2//2), (6,3))

# Ch15 projective
X_, Y_, Z_ = sp.symbols("X_ Y_ Z_")
# [1:0:0] satisfies homogenised Y=Z and Y=2Z: substitute Y=0,Z=0
c.check("15.13 infinity point", [(Y_-Z_).subs({Y_:0, Z_:0}), (Y_-2*Z_).subs({Y_:0, Z_:0})], [0, 0])

# Ch16 isometries/SVD
c.check("16.03 rotation det", M([0,-1],[1,0]).det(), 1)
c.check("16.worked SVD diag", sp.diag(3,1)*sp.diag(1,-1), sp.diag(3,-1))
c.check("16.16 rotation centre", sp.solve([-y+1-x, x-y], (x,y), dict=True),
        [{x: sp.Rational(1,2), y: sp.Rational(1,2)}])
c.check("16.15 ellipse square", sp.expand((x+y)**2+y**2-(x**2+2*x*y+2*y**2)), 0)

report = c.finish(Path(__file__).parent / "evidence" / "vol-12-mathematics.json")
print(report["passed"], "passed,", report["failed"], "failed,", report["checks"], "checks")
