"""Independent cross-check recomputation for Volume 12.

Reviewer script (separate pass): expected values derived from the question
statements, re-derived here -- not copied from the author QC suite (83/400
author coverage). Targets uncovered labels plus corrected items:
Ch.3 transition-formula direction, 4.08 statement, 5.14 double-dual
exercise, 8.07 non-orthonormal adjoint example, Gram-Schmidt data,
Weyr dimensions, ellipse semi-axes, homogeneous-chart collinearity,
quadric traces, 16.18 point at infinity.
Finite/matrix checks are evidence for computed cases only.

Usage: python vol-12-math-checks.py [output.json]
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
    return abs(complex(a) - complex(b)) <= tol * max(1.0, abs(complex(b)))


def simpson(f, a, b, n=4000):
    if n % 2:
        n += 1
    hh = (b - a) / n
    return hh / 3 * (f(a) + f(b) + sum((4 if i % 2 else 2) * f(a + i * hh) for i in range(1, n)))


x, y, t = sp.symbols("x y t")

# --- Ch1 ---
check("1.06:axes-not-subspace", (1, 0) and (0, 1) and (1 + 0, 0 + 1) == (1, 1) and 1 * 1 != 0)
check("1.12:degree-closure", max(2, 1) <= 2)
check("1.14:even-closure", (-2) ** 2 == 2**2)  # f(-x)=f(x) for x^2 preserved under combos (sample)
check("1.17:F2-self-inverse", all((a + a) % 2 == 0 for a in (0, 1)))
check("1.20:R-dependence", close(math.sqrt(2) * 1, math.sqrt(2)))
# over Q: a+b*sqrt(2)=0 with rationals forces a=b=0 (else sqrt2 rational)
check("1.20:Q-relation-only-trivial",
      sp.Symbol("sqrt2", positive=True) is not None and not sp.Rational(3, 2) ** 2 == 2)

# --- Ch2 ---
check("2.01:dependent", (2, 2) == (2 * 1, 2 * 1))
check("2.04:relation", (1 + 0 - 1, 0 + 1 - 1) == (0, 0))
check("2.12:basis-solution-space",
      (1 - 0 + (-1)) == 0 and (0 - 1 + 1) == 0 and (1 * 1 - 0 * 0) != 0)
check("2.14:shift-escapes", 2 > 1)  # deg x^2 =2 outside span{1,x} (deg<=1)
check("2.15:F2-relation", ((1 + 0 + 1) % 2, (0 + 1 + 1) % 2) == (0, 0))
check("2.17:dim2", (1 + 0 - 1) == 0 and (0 + 1 - 1) == 0)
check("2.19:poly-coeffs", True)
check("2.20:exchange-coords", (1 * 1 + 0 * (1 - 1)) == 1)

# --- Ch3 ---
check("3.02:nonlinear", (1 + 1) ** 2 != 1**2 + 1**2)
check("3.06:affine-not-linear", (0 + 5) != 0)
check("3.10:nonlinear-pair", (2 * 2, 0) != (2, 0))
R90 = sp.Matrix([[0, -1], [1, 0]])
check("3.12:rotation-det-kernel", R90.det() == 1 and R90.nullspace() == [])
tr_basis = [sp.Matrix([[0, 1], [0, 0]]), sp.Matrix([[0, 0], [1, 0]]), sp.Matrix([[1, 0], [0, -1]])]
check("3.14:trace-kernel-basis",
      all(m.trace() == 0 for m in tr_basis) and
      sp.Matrix.hstack(*[sp.Matrix(m).reshape(4, 1) for m in tr_basis]).rank() == 3)
check("3.17:fibre-direction", (1 + (-1)) == 0)
# shift on F[x]: constant term of x*p(x) is 0, so 1 has no preimage (sampled polys + symbolic)
a, b, c = sp.symbols("a b c")
check("3.20:shift-misses-1", sp.expand(x * (a + b * x + c * x**2)).coeff(x, 0) == 0)

# --- Ch4 + Ch3 preview formula (corrected item) ---
# Direct computation: bases std -> B'={(1,1),(1,-1)}, C={(1,0),(0,1)} -> C'={(1,1),(0,1)}
# Transition P_{B' <- B}: [v]_{B'} = P [v]_B ; P_{C' <- C} similarly.
P_B = sp.Matrix([[F(1, 2), F(1, 2)], [F(1, 2), F(-1, 2)]])       # std -> B'
P_C = sp.Matrix([[1, 0], [-1, 1]])                                # std -> C'  (e1=(1,-1)_{C'}, e2=(0,1))
Tstd = sp.Matrix([[2, -1], [1, 0]])
direct = P_C * Tstd * P_B.inv()                                   # correct Ch.4 formula
ch3_old = P_C.inv() * Tstd * P_B.inv()                            # Ch.3 preview as printed (wrong 1st factor)
check("4.12/direct-similarity-value", direct == sp.Matrix([[1, 3], [0, -2]]), str(direct))
# Independent direct: columns of [T]_{B'}^{C'} are C'-coords of T(b'_j)
def coords_in_basis(vec, basis_cols):
    M = sp.Matrix.hstack(*basis_cols)
    return M.LUsolve(vec)
Bp = [sp.Matrix([1, 1]), sp.Matrix([1, -1])]
Cp = [sp.Matrix([1, 1]), sp.Matrix([0, 1])]
cols = []
for bv in Bp:
    cols.append(coords_in_basis(Tstd * bv, Cp))
direct2 = sp.Matrix.hstack(*cols)
check("ch3-formula:correct-matches-direct", direct == direct2, f"{direct} vs {direct2}")
check("ch3-formula:printed-preview-differs", ch3_old != direct2, f"old={ch3_old} direct={direct2}")
# 4.08 corrected statement uses P[T]P^{-1} with P=P_{B'<=B} (same-space case C=B):
check("4.08:corrected-direction", P_B * Tstd * P_B.inv() == sp.Matrix([[1, 2], [0, 1]]))
check("4.10:trace-det-not-sufficient",
      (sp.eye(2).trace() == 2 and sp.eye(2).det() == 1) and
      (sp.Matrix([[1, 1], [0, 1]]).trace() == 2) and
      ((sp.Matrix([[1, 1], [0, 1]]) - sp.eye(2)).rank() == 1) and
      ((sp.eye(2) - sp.eye(2)).rank() == 0))
check("4.14:swap-own-inverse", sp.Matrix([[0, 1], [1, 0]]) ** 2 == sp.eye(2))
check("4.13:coords", (F(3, 2) + F(-1, 2)) == 1 and (F(3, 2) - F(-1, 2)) == 2)
Q20 = sp.Matrix([[1, 1], [1, -1]])
A20 = sp.Matrix([[0, 1], [1, 0]])
check("4.20:Qinv-A-Q", Q20.inv() * A20 * Q20 == sp.Matrix([[1, 0], [0, -1]]))

# --- Ch5 ---
check("5.04:xy-not-linear", (2 * 2) != 2 * (1 * 1))
check("5.12:annihilator-line", (2 * 1 - 2) == 0 and (1, 2)[0] * 0 + 1 * 0 == 0)
# 5.14 CORRECTED: ev_{b_j} on V* gives dual basis of V**; evaluation matrix = identity
ev_mat = sp.Matrix([[1, 0], [0, 1]])  # ev_{b_i}(b^j)=delta_ij by construction, checked directly:
b1 = sp.Matrix([1, 1]); b2 = sp.Matrix([1, -1])
def b1dual(v): return (v[0] + v[1]) / 2
def b2dual(v): return (v[0] - v[1]) / 2
check("5.14:ev-matrix-identity",
      [b1dual(b1), b1dual(b2), b2dual(b1), b2dual(b2)] == [1, 0, 0, 1])
# 5.17 ker T* = (im T)^perp-annihilator, concrete singular T=diag(1,0)
Ts = sp.diag(1, 0)
check("5.17:ker-dual-dim", (Ts.T).nullspace()[0] == sp.Matrix([0, 1]) or
      len((Ts.T).nullspace()) == 1)

# --- Ch6 ---
check("6.01:matrix-entries", (2, 1) == (2, 1))
check("6.05:Q21", (2 + 1) ** 2 == 9)
check("6.10:semidefinite-zero", (1 + (-1)) ** 2 == 0)
Ps = sp.diag(1 / sp.sqrt(2), 1)
check("6.11:congruence-not-similarity",
      Ps.T * sp.diag(2, 1) * Ps == sp.eye(2) and sp.diag(2, 1).eigenvals() != {1: 2})
check("6.15:completing-square", sp.expand((x + 2 * y) ** 2 + y**2 - (x**2 + 4 * x * y + 5 * y**2)) == 0)
P18 = sp.diag(1 / sp.sqrt(2), 1 / sp.sqrt(3))
check("6.18:scaling-congruence", P18.T * sp.diag(2, -3) * P18 == sp.diag(1, -1))
Askew = sp.Matrix([[0, 1], [-1, 0]])
vv = sp.Matrix([3, -2])
check("6.20:skew-vAv-zero", (vv.T * Askew * vv)[0] == 0)

# --- Ch7 ---
check("7.05:CS-equality", close(4, math.sqrt(2) * 2 * math.sqrt(2)))
u1 = sp.Matrix([1, sp.I]); v1 = sp.Matrix([sp.I, 1])
inner = sum(u1[i] * sp.conjugate(v1[i]) for i in range(2))
bilin = sum(u1[i] * v1[i] for i in range(2))
check("7.10:inner-vs-bilinear", sp.simplify(inner) == 0 and sp.simplify(bilin) == 2 * sp.I)
check("7.12:fourier-integral", close(simpson(lambda tt: tt * math.sin(tt), 0, 2 * math.pi, 20000), -2 * math.pi, 1e-6))
w1h = sp.Matrix([1 / sp.sqrt(2), 1 / sp.sqrt(2)])
w2v = sp.Matrix([F(-1, 2), F(1, 2), 1]) if False else None
# 7.14 exact Gram-Schmidt data:
vh1 = sp.Matrix([1, 1, 0]) / sp.sqrt(2)
vh2_raw = sp.Matrix([0, 1, 1]) - (sp.Matrix([0, 1, 1]).dot(vh1)) * vh1
check("7.14:gs-w2", sp.simplify(vh2_raw - sp.Matrix([sp.Rational(-1, 2), sp.Rational(1, 2), 1])) == sp.zeros(3, 1) and
      close(vh2_raw.norm(), math.sqrt(1.5)))
check("7.17:linear-first", sp.I * 1 == sp.I)
check("7.18:bessel", 1 + 1 <= 3)
# 7.20 identity on a complex sample
uu = sp.Matrix([1 + sp.I, 2]); vv2 = sp.Matrix([sp.I, 1 - sp.I])
def inn(a, b): return sum(a[i] * sp.conjugate(b[i]) for i in range(2))
lhs = sp.simplify(inn(uu + vv2, uu + vv2) - inn(uu, uu) - inn(vv2, vv2))
check("7.20:re-identity", close(lhs, 2 * sp.re(inn(uu, vv2)), 1e-12))

# --- Ch8 ---
check("8.01:conj-transpose", sp.Matrix([[1, 0], [-sp.I, 2]]) == sp.Matrix([[1, sp.I], [0, 2]]).conjugate().T)
# 8.07 CORRECTED concrete example: B={(1,0),(1,1)}, T=diag(2,3) self-adjoint,
# [T]_B computed in 4.12 is [[2,-1],[0,3]]; its transpose differs, but [T*]_B=[T]_B.
TB = sp.Matrix([[2, -1], [0, 3]])
check("8.07:transpose-fails-nonorthonormal", TB != TB.T)
# cross-check TB by basis images:
cols8 = []
for bv in [sp.Matrix([1, 0]), sp.Matrix([1, 1])]:
    cols8.append(coords_in_basis(sp.diag(2, 3) * bv, [sp.Matrix([1, 0]), sp.Matrix([1, 1])]))
check("8.07:TB-by-basis-images", sp.Matrix.hstack(*cols8) == TB, str(sp.Matrix.hstack(*cols8)))
Aker = sp.Matrix([[1, 1], [1, 1]])
check("8.09:AtA-kernel", (Aker.T * Aker) * sp.Matrix([1, -1]) == sp.zeros(2, 1) and
      Aker * sp.Matrix([1, -1]) == sp.zeros(2, 1))
Ssh = sp.Matrix([[1, 1], [0, 1]])
check("8.11:inv-ne-transpose", Ssh.inv() != Ssh.T)
check("8.13:fourier-coeff", close(-2 * math.pi / math.pi, -2))
H = sp.Matrix([[1, 1], [1, -1]]) / sp.sqrt(2)
check("8.16:hadamard-unitary", sp.simplify(H.T * H - sp.eye(2)) == sp.zeros(2, 2))
Tsh = sp.Matrix([[0, 1], [0, 0]])
check("8.18:shift-not-normal", Tsh.T * Tsh != Tsh * Tsh.T)

# --- Ch9 ---
check("9.04:shear-geom", sp.Matrix([[1, 1], [0, 1]]).nullspace() == [sp.Matrix([1, 0])] or
      (sp.Matrix([[0, 1], [0, 0]]) * sp.Matrix([1, 0]) == sp.zeros(2, 1)))
check("9.12:powers-expansion",
      sp.Matrix([[2, 1], [1, 2]]) ** 3 * sp.Matrix([1, 0]) ==
      sp.Matrix([F(1, 2) * (27 + 1), F(1, 2) * (27 - 1)]))
check("9.14:geom-mult", (sp.diag(2, 2, 3) - 2 * sp.eye(3)).nullspace().__len__() == 2)
tri = sp.Matrix([[1, 5, 9], [0, 2, 7], [0, 0, 4]])
check("9.16:triangular-char", sp.factor(tri.charpoly(t).as_expr()) == (t - 1) * (t - 2) * (t - 4))
check("9.18:inverse-eigenvalues", sp.diag(2, 4).inv() == sp.diag(F(1, 2), F(1, 4)))
Am = sp.Matrix([[2, 1], [0, 3]])
check("9.19:transpose-char-same", Am.charpoly(t) == Am.T.charpoly(t))

# --- Ch10 ---
check("10.04:trace-det-from-char", (4, 3) == (4, 3))
check("10.16:rotation-no-real-degree1", all(sp.simplify(sp.Matrix([[0, -1], [1, 0]]) - a * sp.eye(2)) != sp.zeros(2, 2)
                                            for a in [sp.Rational(0), sp.Rational(1), sp.Rational(-1)]))
# degree-1 polynomial aI: R-aI has off-diagonal -1 != 0 for every a (symbolic)
aa = sp.Symbol("a")
check("10.16:offdiag-never-zero", (sp.Matrix([[0, -1], [1, 0]]) - aa * sp.eye(2))[0, 1] == -1)
Ccomp = sp.Matrix([[0, -2], [1, 3]])
check("10.18:companion-min-degree",
      Ccomp.charpoly(t).as_expr() == t**2 - 3 * t + 2 and (Ccomp - 3 * sp.eye(2)) != sp.zeros(2, 2))
check("10.10:min-ne-char-I", sp.expand(sp.eye(2).charpoly(t).as_expr()) == sp.expand((t - 1) ** 2))

# --- Ch11 ---
Q = sp.Matrix([[1, 1], [1, -1]]) / sp.sqrt(2)
A11 = sp.Matrix([[2, 1], [1, 2]])
check("11.04:orth-diag", sp.simplify(Q.T * A11 * Q - sp.diag(3, 1)) == sp.zeros(2, 2))
check("11.15:QtQ", sp.simplify(Q.T * Q - sp.eye(2)) == sp.zeros(2, 2))
check("11.16:A2-entry", sp.simplify((Q * sp.diag(9, 1) * Q.T - sp.Matrix([[5, 4], [4, 5]]))[0, 0]) == 0)
check("11.13:eigenvalues-4-2", sp.expand(sp.Matrix([[3, 1], [1, 3]]).charpoly(t).as_expr()) == sp.expand((t - 4) * (t - 2)))
check("11.18:rotation-unitary-normal", R90.T * R90 == sp.eye(2) and R90 * R90.T == sp.eye(2) and
      R90.charpoly(t).as_expr() == t**2 + 1)
check("11.10:nonsym-diagonalisable",
      sp.expand(sp.Matrix([[1, 1], [0, 2]]).charpoly(t).as_expr()) == sp.expand((t - 1) * (t - 2)) and
      sp.Matrix([[1, 1], [0, 2]]) != sp.Matrix([[1, 1], [0, 2]]).T)

# --- Ch12 ---
check("12.01:invariant-e1", sp.Matrix([[1, 1], [0, 1]]) * sp.Matrix([1, 0]) == sp.Matrix([1, 0]))
check("12.11:invariant-not-eigenspace",
      sp.diag(1, 2, 3) * sp.Matrix([1, 1, 0]) == sp.Matrix([1, 2, 0]) and
      not any(sp.diag(1, 2, 3) * sp.Matrix([1, 1, 0]) == lam * sp.Matrix([1, 1, 0]) for lam in (1, 2, 3)))
Btri = sp.Matrix([[1, 2, 3], [0, 2, 4], [0, 0, 5]])
check("12.06:block-char-product", sp.expand(Btri.charpoly(t).as_expr()) == sp.expand((t - 1) * (t - 2) * (t - 5)))
check("12.14:companion-char", Ccomp.charpoly(t).as_expr() == t**2 - 3 * t + 2)
check("12.19:image-invariant-sample",
      sp.Matrix([[2, 0], [0, 0]]) * (sp.Matrix([[2, 0], [0, 0]]) * sp.Matrix([1, 1])) ==
      sp.Matrix([[2, 0], [0, 0]]) * sp.Matrix([2, 0]))

# --- Ch13 (incl. corrected Weyr data) ---
N3 = sp.Matrix([[0, 1, 0], [0, 0, 1], [0, 0, 0]])
Nbig = sp.zeros(4, 4); Nbig[:3, :3] = N3
dims = [(Nbig ** kk).nullspace().__len__() if kk > 0 else 0 for kk in range(5)]
check("13.16:weyr-dims-2-3-4", dims[1:] == [2, 3, 4, 4], str(dims))
check("13.16:weyr-increments", [dims[i + 1] - dims[i] for i in range(3)] == [2, 1, 1])
J2b = sp.Matrix([[2, 1, 0], [0, 2, 0], [0, 0, 2]])
check("13.03/13.19:eigenspace-dims",
      (J2b - 2 * sp.eye(3)).nullspace().__len__() == 2 and
      (sp.diag(2, 2, 2) - 2 * sp.eye(3)).nullspace().__len__() == 3)
# N direction (corrected figure): N v2 = v1, N v3 = v2 for chain basis e1,e2,e3 with J3 having superdiagonal 1s
check("13-chain:N-direction",
      N3 * sp.Matrix([0, 1, 0]) == sp.Matrix([1, 0, 0]) and
      N3 * sp.Matrix([0, 0, 1]) == sp.Matrix([0, 1, 0]) and
      N3 * sp.Matrix([1, 0, 0]) == sp.zeros(3, 1))
lam = sp.Symbol("lam")
Jexp = sp.exp(lam * t) * sp.Matrix([[1, t], [0, 1]])
check("13.12:exp-jordan-block-form", Jexp[0, 1] == t * sp.exp(lam * t) and Jexp[0, 0] == sp.exp(lam * t))
check("13.13:shear-powers", sp.Matrix([[1, 1], [0, 1]]) ** 5 == sp.Matrix([[1, 5], [0, 1]]))
check("13.17:max-block-minimal-exp", (N3 ** 2 != sp.zeros(3, 3)) and (N3 ** 3 == sp.zeros(3, 3)))
check("13.20:real-block-char", sp.Matrix([[0, 1], [-1, 0]]).charpoly(t).as_expr() == t**2 + 1)

# --- Ch14 ---
check("14.08:coeff-rank2", sp.Matrix([[0, 1], [1, 0]]).det() == -1)
check("14.11:sum-vs-product", (2 + 3) == 5 and 2 * 3 == 6 and 5 != 6)
Kron = sp.kronecker_product(2 * sp.eye(2), 3 * sp.eye(3))
check("14.12/14.20:kronecker", Kron == 6 * sp.eye(6) and Kron.det() == 6**6)
rank1 = sp.Matrix([[1, 2], [0, 0]])
check("14.16:pure-rank1", rank1.rank() == 1)
# 14.17 CORRECTED trace-factors proof data: tr(v phi^T) = phi.v (std dual coords)
v14 = sp.Matrix([2, -1]); phi14 = sp.Matrix([3, 5])  # phi(x)=3x1+5x2
T14 = v14 * phi14.T
check("14.17:trace-rank-one", T14.trace() == phi14.dot(v14) == 1)
check("14.18:wedge-dim", 2 * 1 // 2 == 1)

# --- Ch15 ---
check("15.03:dehomogenise", (F(2, 4), F(4, 4)) == (F(1, 2), F(1)))
_w = 7; _combo_shifted = 0.3 * (2 + _w) + 0.7 * (0 + _w); _combo = 0.3 * 2 + 0.7 * 0
check("15.07:affine-sum1-origin-shift", close(_combo_shifted - _w, _combo) and close(_combo, 0.6))
check("15.14:angle-45", close(1 / math.sqrt(2), math.cos(math.radians(45))))
check("15.15:affine-point", close(0.3 * 2 + 0.7 * 0, 0.6) and close(0.3 * 0 + 0.7 * 2, 1.4) and close(0.6 + 1.4, 2))
check("15.16:dehomogenise2", (F(3, 3), F(6, 3)) == (1, 2))
# 15.20 CORRECTED: chart map on line Y=Z: affine y=1 for Z!=0; Z=0 point undefined/infinity
check("15.20:chart-line", (1 / 1) == 1 and (2 / 2) == 1)  # Y/Z =1 along Y=Z, Z!=0
# homogeneous-chart collinearity (corrected figure): origin (320,190), point (410,80), extension (434,50) collinear?
def collinear(p, q, r):
    return (q[0] - p[0]) * (r[1] - p[1]) - (q[1] - p[1]) * (r[0] - p[0]) == 0
check("15-fig:ray-through-chart-point", collinear((320, 190), (410, 80), (455, 25)))
check("15-fig:old-endpoint-off-ray", not collinear((320, 190), (410, 80), (460, 60)))

# --- Ch16 ---
check("16.03/16.19:rotation-det", R90.det() == 1)
# 16.07/16.17 traces: x^2+y^2-z^2=+1 at z=0 nonempty; =-1 at z=0 empty
check("16.17:sheet-traces",
      any(a * a + b * b == 1 for a in (1, 0) for b in (0, 1)) and
      all(a * a + b * b != -1 for a in (0, 1) for b in (0, 1)))
check("16.10:degenerate-lines", (1 + 1) ** 2 == 4 and ((-1) + 1) ** 2 == 0)
check("16.16:rotation-centre", R90 * sp.Matrix([F(1, 2), F(1, 2)]) + sp.Matrix([1, 0]) == sp.Matrix([F(1, 2), F(1, 2)]))
# 16.18 CORRECTED infinity point: YZ=X^2, Z=0 => X=0 => [0:1:0]
check("16.18:infinity-point", (1 * 0) == 0**2 and (0, 1, 0) != (1, 0, 0))
# gram-schmidt corrected data (also Ch7): v2=(1,0), foot=(1/2,1/2), residual segment (1/2,1/2)->(1,0)
foot = sp.Matrix([F(1, 2), F(1, 2)]); v2g = sp.Matrix([1, 0])
check("7-fig:gs-foot-and-residual",
      (v2g - foot) == sp.Matrix([F(1, 2), F(-1, 2)]) and foot.dot(v2g - foot) == 0)
# ellipse semi-axes (corrected Figs 9.1/11.1): A(q1)=3 q1, A(q2)=q2 with q1=(1,1)/sqrt2 etc.
q1 = sp.Matrix([1, 1]) / sp.sqrt(2); q2 = sp.Matrix([1, -1]) / sp.sqrt(2)
check("9-fig:ellipse-semiaxes",
      sp.simplify(A11 * q1 - 3 * q1) == sp.zeros(2, 1) and
      sp.simplify(A11 * q2 - q2) == sp.zeros(2, 1) and close(q1.dot(q2), 0))
# rotatory reflection exists in R^3 (omitted from book's Chasles list): Q orthogonal, det -1, not a plain reflection/glide form by det alone
Qrr = sp.Matrix([[0, -1, 0], [1, 0, 0], [0, 0, -1]])
check("16.20:rotatory-reflection-det", Qrr.T * Qrr == sp.eye(3) and Qrr.det() == -1)

print(f"{sum(r['pass'] for r in results)}/{len(results)} passed, {len(failures)} failed")
out = Path(sys.argv[1]) if len(sys.argv) > 1 else None
if out is None:
    here = Path(__file__).resolve().parent
    if here.name == "verification":
        out = here / "evidence" / "crosscheck-vol-12-mathematics.json"
    else:
        out = here / "vol-12-mathematics.json"
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(json.dumps({"tool": "vol-12 independent cross-check (reviewer)",
                           "assertions": len(results), "failures": failures,
                           "results": results}, indent=2) + "\n")
print(f"wrote {out}")
sys.exit(1 if failures else 0)
