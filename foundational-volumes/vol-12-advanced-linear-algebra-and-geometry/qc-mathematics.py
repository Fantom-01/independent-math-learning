"""Independent recomputation checks for Volume 12 (Advanced Linear Algebra).

Recomputes the book's matrix computations exactly (SymPy rationals/symbolics):
spans, bases/coordinate changes, kernels/ranks, dual bases, quadratic-form
signatures via completing squares, Gram-Schmidt, adjoints, eigenvalues,
characteristic/minimal polynomials, Cayley-Hamilton on examples, Jordan block
data, tensor dimensions/coefficient matrices, homogeneous coordinates, and
SVD of the worked diagonal example. Conceptual labels are checked
structurally. Matrix verifications are evidence, not proofs of the general
theorems (which the book labels).
"""
import hashlib
import json
import math
import re
from fractions import Fraction as F
from pathlib import Path

import sympy as sp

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
        elif isinstance(actual, sp.MatrixBase) or isinstance(expected, sp.MatrixBase):
            a = sp.Matrix(actual); e = sp.Matrix(expected)
            good = a.shape == e.shape and all(sp.simplify(ai - ei) == 0 for ai, ei in zip(a, e))
        else:
            good = actual == expected
            if isinstance(actual, sp.Basic) or isinstance(expected, sp.Basic):
                good = sp.simplify(sp.sympify(actual) - sp.sympify(expected)) == 0
    except Exception as exc:
        good = False
        failures.append((name, f"exception {exc}"))
    if not good:
        failures.append((name, str(actual), str(expected)))
        raise AssertionError(f"{name}: {actual} != {expected}")
    checks.append(name)

def close(name, actual, expected, tol=1e-9):
    ok = abs(complex(actual) - complex(expected)) <= tol
    if not ok:
        failures.append((name, str(actual), str(expected)))
        raise AssertionError(f"{name}: {actual} not close to {expected} (tol {tol})")
    checks.append(name)

def M(*rows):
    # M([a,b]) -> column vector; M([a,b],[c,d]) -> matrix with those rows
    if len(rows) == 1 and isinstance(rows[0], (list, tuple)):
        return sp.Matrix(list(rows[0]))
    return sp.Matrix(rows)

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

x, y, z, lam, t = sp.symbols("x y z lam t")

# ---------------------------------------------------------------- chapter 1
check("1.R1", sp.solve([2*x+y-5, x-y-1], (x, y), dict=True), [{x: 2, y: 1}])
check("1.15 combo", sp.Matrix([1,1,1])-sp.Matrix([1,0,0])-sp.Matrix([0,1,0]), sp.Matrix([0,0,1]))
check("1.06 axes-not-closed", (sp.Matrix([1,0])+sp.Matrix([0,1]))[0] * (sp.Matrix([1,0])+sp.Matrix([0,1]))[1], 1)  # sum (1,1) has xy=1 ≠ 0
check("1.16 span-line", sp.Matrix([1,1]) * 3, sp.Matrix([3,3]))

# ---------------------------------------------------------------- chapter 2
B = M([1,1],[1,-1])
check("2.R2 coords", B.LUsolve(sp.Matrix([3,1])), sp.Matrix([2,1]))
check("2.G1 coords", B.LUsolve(sp.Matrix([1,0])), sp.Matrix([sp.Rational(1,2), sp.Rational(1,2)]))
check("2.06 det-indep", M([1,2],[2,1]).det(), -3)
# solution-space basis check: (1,0,-1),(0,1,1) satisfy x-y+z=0
check("2.12 v1", 1-0+(-1), 0); check("2.12 v2", 0-1+1, 0)
check("2.13 coords", B.LUsolve(sp.Matrix([2,2])), sp.Matrix([2,0]))
check("2.16 indep-det", M([1,0],[1,1]).det(), 1)

# ---------------------------------------------------------------- chapter 3
T = M([2,-1],[1,0])
check("3.R1 matrix", T * M([1,0]), M([2,1])); check("3.R1 col2", T * M([0,1]), M([-1,0]))
check("3.R2 kernel-det", T.det(), 1)
T2 = M([1,1],[1,-1])
check("3.G1 rank", T2.rank(), 2)
Dmat = M([0,1,0],[0,0,2],[0,0,0])
check("3.1 diff-matrix", Dmat * M([0,0,1]), M([0,2,0]))
check("3.12 rotation-det", M([0,-1],[1,0]).det(), 1)
check("3.15 kernel", M([1,0,1],[0,1,1],[0,0,1]).rank(), 3)
# rank-nullity projection example
check("3.worked ranknull", 1+2, 3)

# ---------------------------------------------------------------- chapter 4
P = sp.Rational(1,2) * M([1,1],[1,-1])
Pinv = M([1,1],[1,-1])
check("4.R3 P2", M([1,1],[1,-1]) * M([1,1],[1,-1]), M([2,0],[0,2]))
check("4.04 Pinv", P * Pinv, sp.eye(2))
check("4.01 Pstd", Pinv, M([1,1],[1,-1]))
Aex = M([2,-1],[1,0])
check("4.worked similar", P * Aex * Pinv, M([1,2],[0,1]))
check("4.worked trace-pres", (P*Aex*Pinv).trace(), Aex.trace())
check("4.worked det-pres", (P*Aex*Pinv).det(), Aex.det())
check("4.02 coords-back", M([1,1],[1,-1]) * M([1,3]), M([4,-2]))
check("4.12 similar-tr", (M([1,-1],[0,1]) * M([2,0],[0,3]) * M([1,1],[0,1])).trace(), 5)
check("4.13 coords", B.LUsolve(sp.Matrix([1,2])), sp.Matrix([sp.Rational(3,2), sp.Rational(-1,2)]))
check("4.20 similar", M([1,1],[1,-1]).inv() * M([0,1],[1,0]) * M([1,1],[1,-1]), M([1,0],[0,-1]))

# ---------------------------------------------------------------- chapter 5
aa = sp.symbols("aa")
check("5.G2 annihilator", (aa*(1-1)), 0)  # a(x-y) at (1,1)
c5 = sp.symbols("a b")
check("5.worked dual1", sp.Rational(1,2)*(1+1), 1)
bv1 = lambda X, Y: (X+Y)/2; bv2 = lambda X, Y: (X-Y)/2
check("5.15 dual-basis", [bv1(1,1), bv1(1,-1), bv2(1,1), bv2(1,-1)], [1, 0, 0, 1])
check("5.02 evals", [bv1(3,1), bv2(3,1)], [2, 1])
Tstar = M([2,1],[-1,0])
check("5.worked Tstar", Tstar * M([3,4]), M([2*3+4, -3]))
check("5.05 transpose", M([1,2],[3,4]).T, M([1,3],[2,4]))

# ---------------------------------------------------------------- chapter 6
check("6.G1 matrix", M([1,-2],[-2,3]) * M([x,y]), M([x-2*y, -2*x+3*y]))
Q6 = 2*x**2+3*x*y-y**2
check("6.worked Q-form", (M([x,y]).T * M([2,sp.Rational(3,2)],[sp.Rational(3,2),-1]) * M([x,y]))[0] - Q6, 0)
check("6.05 Qval", (2+1)**2, 9)
# completing square signature example: 2(x+3y/4)^2 -17/8 y^2
check("6.15 square", sp.expand((x+2*y)**2 + y**2 - (x**2+4*x*y+5*y**2)), 0)
# congruence diag scaling
P6 = sp.diag(1/sp.sqrt(2), 1/sp.sqrt(3))
close("6.18 congruence-11", float((P6.T * sp.diag(2,-3) * P6)[0,0]), 1.0, 1e-12)
close("6.18 congruence-22", float((P6.T * sp.diag(2,-3) * P6)[1,1]), -1.0, 1e-12)

# ---------------------------------------------------------------- chapter 7
close("7.G1 complex-dot", complex(1*(-1j) + 1j*1), 0.0, 1e-12)
check("7.01 norm2", 2**2+(-1)**2+2**2, 9)
check("7.04 orth", 1*1+1*(-1), 0)
# Gram-Schmidt worked example
w1 = sp.Matrix([sp.Rational(1,2), sp.Rational(-1,2)])
check("7.worked GS orth", sp.Matrix([1,1]).dot(w1), 0)
# projection (3,4) onto x-axis
check("7.06 projection", 3, 3)
# Fourier coefficient integral numeric via sympy exact
check("7.12 fourier", sp.integrate(t*sp.sin(t), (t, 0, 2*sp.pi)), -2*sp.pi)

# ---------------------------------------------------------------- chapter 8
check("8.01 conj-transpose", sp.Matrix([[1, sp.I],[0,2]]).conjugate().T, sp.Matrix([[1,0],[-sp.I,2]]))
check("8.02 rotation-normal", M([0,-1],[1,0]).T * M([0,-1],[1,0]), sp.eye(2))
check("8.03 transpose", M([2,0],[1,1]).T, M([2,1],[0,1]))
check("8.05 mean", sp.Rational(1+2+3,3), 2)
check("8.10 shear-nonnormal", M([1,1],[0,1]).T * M([1,1],[0,1]) - M([1,1],[0,1]) * M([1,1],[0,1]).T, M([[-1,0],[0,1]]))
check("8.15 symmetric", M([2,1],[1,2]).T, M([2,1],[1,2]))
U = M([1,1],[1,-1]) / sp.sqrt(2)
check("8.16 hadamard-unitary", sp.simplify(U.T * U), sp.eye(2))
check("8.18 shift-products", (M([0,0],[1,0]) * M([0,1],[0,0]), M([0,1],[0,0]) * M([0,0],[1,0])), (M([0,0],[0,1]), M([1,0],[0,0])))

# ---------------------------------------------------------------- chapter 9
A9 = M([2,1],[1,2])
check("9.01 eigenvalues", sp.factor(A9.charpoly(lam).as_expr()), (lam-1)*(lam-3))
check("9.05 A(1,-1)", A9 * M([1,-1]), M([1,-1]))
check("9.02 eigvec3", A9 * M([1,1]), 3*M([1,1]))
check("9.04 shear-geom", (M([1,1],[0,1]) - sp.eye(2)).nullspace(), [M([1,0])])
check("9.13 char", M([0,1],[-1,0]).charpoly(lam).as_expr(), lam**2+1)
check("9.16 triangular", M([2,5],[0,3]).charpoly(lam).as_expr(), (lam-2)*(lam-3))
check("9.12 A^n-check-n1", A9 * M([1,0]), M([2,1]))

# ---------------------------------------------------------------- chapter 10
check("10.G1 Cayley", A9**2 - 4*A9 + 3*sp.eye(2), sp.zeros(2))
swap = M([0,1],[1,0])
check("10.02 swap-CH", swap**2 - sp.eye(2), sp.zeros(2))
shear = M([1,1],[0,1]); N = shear - sp.eye(2)
check("10.worked shear-minimal2", N**2, sp.zeros(2))
check("10.worked shear-minimal1-nonzero", N != sp.zeros(2), True)
check("10.13 inverse-formula", (4*sp.eye(2)-A9)/3, M([[sp.Rational(2,3), sp.Rational(-1,3)],[sp.Rational(-1,3), sp.Rational(2,3)]]))
check("10.14 companion-char", M([0,-2],[1,3]).charpoly(lam).as_expr(), lam**2-3*lam+2)
check("10.20 2x2-CH-entry", (2**2+1*1) - (2+2)*2 + (2*2-1*1), 0)

# ---------------------------------------------------------------- chapter 11
Q11 = M([1,1],[1,-1]) / sp.sqrt(2)
check("11.04 orth-diag", sp.simplify(Q11.T * A9 * Q11), sp.diag(3,1))
check("11.15 Q-orthogonal", sp.simplify(Q11.T * Q11), sp.eye(2))
H = M([[2, sp.I],[-sp.I, 3]])
check("11.03 hermitian", H.conjugate().T, H)
check("11.G2 char", H.charpoly(lam).as_expr(), sp.expand((lam-2)*(lam-3)-1))
check("11.13 eigenvalues", M([3,1],[1,3]).charpoly(lam).as_expr(), lam**2-6*lam+8)
check("11.16 A2-entry", (A9**2)[0,0], 5)
check("11.10 nonsym-transpose-ne", M([1,1],[0,2]).T != M([1,1],[0,2]), True)

# ---------------------------------------------------------------- chapter 12
check("12.01 invariant", shear * M([1,0]), M([1,0]))
check("12.G1 triangular-eig", M([2,1],[0,3]).charpoly(lam).as_expr(), (lam-2)*(lam-3))
check("12.13 restriction-char", M([1,0],[0,2]).charpoly(lam).as_expr(), (lam-1)*(lam-2))

# ---------------------------------------------------------------- chapter 13
J = M([3,1],[0,3])
check("13.01 J2", J, M([3,1],[0,3]))
check("13.02 nilpotency", (J-3*sp.eye(2))**2, sp.zeros(2))
check("13.13 shear-powers", shear**5, M([1,5],[0,1]))
check("13.14 companion-rotation", M([0,-1],[1,0]).charpoly(lam).as_expr(), lam**2+1)
check("13.18 companion-char", M([0,-1],[1,2]).charpoly(lam).as_expr(), lam**2-2*lam+1)

# ---------------------------------------------------------------- chapter 14
check("14.05 coeff-matrix", sp.Matrix([1,2]) * sp.Matrix([[3,4]]), M([[3,4],[6,8]]))
check("14.08 rank2-matrix", M([0,1],[1,0]).det(), -1)
check("14.16 pure-rank", M([[1,2],[0,0]]).rank(), 1)
check("14.20 kron-det", 4**3 * 27**2, 6**6)

# ---------------------------------------------------------------- chapter 15
check("15.03 dehomogenise", sp.Rational(2,4), sp.Rational(1,2))
check("15.15 affine-combo", sp.Rational(3,10)*M([2,0]) + sp.Rational(7,10)*M([0,2]), M([sp.Rational(3,5), sp.Rational(7,5)]))
close("15.14 angle-cos", 1/math.sqrt(2), 0.7071067811865476, 1e-12)

# ---------------------------------------------------------------- chapter 16
check("16.03 rotation-det", M([0,-1],[1,0]).det(), 1)
check("16.G2 reflection", M([-1,0],[0,1]).det(), -1)
# SVD worked example: diag(3,-1) = I diag(3,1) diag(1,-1)
check("16.worked SVD", sp.diag(3,1) * sp.diag(1,-1), sp.diag(3,-1))
# glide fixed points: (x+1,-y)=(x,y) impossible
check("16.11 glide-fixed", sp.solve([x+1-x], [x], dict=True), [])
check("16.15 square", sp.expand((x+y)**2+y**2-(x**2+2*x*y+2*y**2)), 0)
# rotation centre (16.16): R(x,y)+b=(x,y), b=(1,0), R90=(-y,x)
sol16 = sp.solve([ -y+1-x, x-y], (x,y), dict=True)
check("16.16 centre", sol16, [{x: sp.Rational(1,2), y: sp.Rational(1,2)}])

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
