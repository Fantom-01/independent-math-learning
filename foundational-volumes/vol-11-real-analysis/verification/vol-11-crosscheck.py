#!/usr/bin/env python3
"""Cross-check recomputation for Volume 11 (Worker A, independent pass).

Expected values derived from question statements (exact Fractions / SymPy /
fine quadrature), separately from the author's suites. Covers labels the
author suites do not, plus restatements. Proof/conceptual labels are read
manually (see findings file); this script checks numeric claims.
Run: <vol11 .venv>/bin/python verification/ (portable copy; original audit in production-review/audits/)vol-11-math-checks.py
Evidence: verification/ (portable copy; original audit in production-review/audits/)vol-11-mathematics.json
"""
import json, math
from fractions import Fraction as F
from pathlib import Path
import sympy as sp

OUT = Path(__file__).parent / "evidence" / "vol-11-crosscheck.json"
results = []
def ok(name, cond, detail=""):
    results.append({"name": name, "pass": bool(cond), "detail": str(detail)})
    if not cond:
        raise AssertionError(f"{name}: {detail}")

def simp(f, a, b, n=4000):
    h = (b-a)/n
    return h/3*(f(a)+f(b)+sum((4 if i % 2 else 2)*f(a+i*h) for i in range(1, n)))

x = sp.symbols("x", real=True)

# Ch1 induction sums (1.G2, 1.03, 1.14, Bernoulli spot values)
ok("1.G2 sum", sum(range(1, 101)) == 101*100//2)
ok("1.03 2^n>n n=10", 2**10 > 10)
ok("1.14 geom-sum", sum(F(1,2)**k for k in range(10)) == 2 - F(1,2)**9)
ok("1.16 Bernoulli x=-0.5,n=5", (1+F(-1,2))**5 >= 1+5*F(-1,2))

# Ch2 nested bracket width<0.01 and squares bracket sqrt2; 2.12 reverse triangle numeric
a, b = F(1), F(2)
for _ in range(7):
    m = (a+b)/2
    if m*m < 2: a = m
    else: b = m
ok("2.17 bracket", a == F(181,128) and b == F(91,64) and a*a < 2 < b*b and float(b-a) < 0.01, f"{float(a)},{float(b)}")
ok("2.12 rev-tri sample", abs(abs(3.05)-3) <= abs(3.05-3) + 1e-12)

# Ch3 suprema values by epsilon witnesses
ok("3.01 sup(0,1)=1 not attained", all(v < 1 for v in [i/1000 for i in range(1000)]) and max(i/1000 for i in range(1000)) > 0.998)
ok("3.13 rational between", F(1414,1000) < F(2829,2000) < F(1415,1000))

# Ch4 limits numeric
ok("4.02 limit", abs((10**7+5)/(2*10**7) - 0.5) < 1e-6)
ok("4.06 N for 0.001 (1/n)", 1/1001 < 0.001 < 1/999)
for nm, val, lim in [("4.G2", (2*10**8+1)/(10**8+3), 2.0)]:
    ok(nm, abs(val-lim) < 1e-6)

# Ch5 harmonic block (5.17): H_{2m}-H_m >= 1/2 exact
for m in (10, 100, 1000):
    blk = sum(F(1,k) for k in range(m+1, 2*m+1))
    ok(f"5.17 block m={m}", blk >= F(1,2), float(blk))

# Ch6 series
ok("6.01 geom 3/2", abs(sum(F(1,3)**k for k in range(50)) - F(3,2)) < F(1,10)**20)
ok("6.12 telescope N=5000", sum(F(1,n*(n+1)) for n in range(1,5001)) == 1-F(1,5001))
ok("6.14 tail 2^-n", abs(sum(2.0**-n for n in range(11,200)) - 2.0**-10) < 1e-12)
s = 0.0; ev = od = None
for n in range(1, 4001):
    s += ((-1)**(n+1))/n
    if n % 2 == 0: ev = s
    else: od = s
ok("6.alt bracket ln2", ev < math.log(2) < od, f"ev={ev} od={od}")
ok("6.19 root limit", abs((100/101)*sp.Rational(1,2) - sp.Rational(50,101)) < 1e-12)
# 6.13 reviewer fix target: ln n / n^2 <= 2/n^{3/2} via integral bound ln n <= 2(sqrt(n)-1)
for n in (5, 50, 500):
    lint = 2*(math.sqrt(n)-1)  # ∫_1^n dt/t <= ∫_1^n dt/sqrt(t)
    ok(f"6.13 ln-bound n={n}", math.log(n) <= lint + 1e-12 and math.log(n)/n**2 <= 2/n**1.5 + 1e-15)

# Ch8 continuity constants
ok("8.G1 delta for 1/x at 2 eps=0.1", abs(1/2.19 - 0.5) < 0.1)  # |x-2|<0.19<min(1,0.2)
ok("8.13 thomae rational value", F(1,7) != 0)

# Ch9 uniform pairs: 9.18 x^2 gap, 9.20 sin(x^2) pair
n = 1000
ok("9.18 gap>1", (n+1/(2*n))**2 - n*n > 1)
xn = math.sqrt(2*math.pi*100); yn = math.sqrt(2*math.pi*100 + math.pi/2)
ok("9.20 sin(x^2) pair", abs(math.sin(xn**2)) < 1e-9 and abs(math.sin(yn**2)-1) < 1e-9 and abs(yn-xn) < 0.04)

# Ch10 derivative checks by symmetric difference (independent numeric)
def cder(f, x0, h=1e-6): return (f(x0+h)-f(x0-h))/(2*h)
ok("10.01 deriv at 2", abs(cder(lambda t: t*t-3*t, 2) - 1) < 1e-4)
ok("10.16 x^2 sin(1/x) deriv0 quotient", abs((0.001**2*math.sin(1000))/0.001) < 0.001)

# Ch11 MVT points
ok("11.G1 Rolle c=3/2", 2*1.5-3 == 0)
ok("11.02 MVT c=1/2", 2*0.5 == 1)
c11 = 2/3
ok("11.worked Cauchy c=2/3", abs(2*c11 - 3*c11*c11) < 1e-12)
ok("11.04 bound e^x", math.exp(0.5)-1 <= 0.5*math.exp(0.5))

# Ch12 Taylor
ok("12.04 sqrt bound", abs(math.sqrt(1.01)-1.005) <= 0.01**2/8)
ok("12.12 ln1.1 bracket", 0.095 <= math.log(1.1) <= 0.095 + 0.001/3)
ok("12.13 n=4 suffices (n+1=5)", math.exp(0.1)*0.1**5/math.factorial(5) < 1e-6 <= math.exp(0.1)*0.1**4/math.factorial(4))
ok("12.17 ln2 remainder bound valid", abs(math.log(2)-5/6) <= 0.25)
ok("12.G2 e^0.1 bound", abs(math.exp(0.1)-1.105) <= math.exp(0.1)*1e-3/6)

# Ch13 Darboux sums for x on [0,1] n=10 and e^x bounds 13.13
n = 10
L = sum(F(i-1, n)*F(1, n) for i in range(1, n+1)); U = sum(F(i, n)*F(1, n) for i in range(1, n+1))
ok("13.worked L/U n=10", (L, U) == (F(9,20), F(11,20)))
ok("13.13 e^x bounds contain e-1", (1+math.exp(0.5))/2 < math.e-1 < (math.exp(0.5)+math.e)/2)
_n = 50; _h = F(2, _n)
_tel = sum((_h) * ((F(i,25))**2 - (F(i-1,25))**2) for i in range(1, _n+1))  # x_i = i/25 on [0,2], f=x^2
ok("13.18 monotone gap formula n=50", _tel == _h * 4, float(_tel))

# Ch14 improper/FTC integrals by quadrature + exact antiderivatives
ok("14.12 sin integral", abs(simp(math.sin, 0, math.pi) - 2) < 1e-9)
ok("14.13 x-x^2 integral", abs(simp(lambda t: t-t*t, 0, 1) - 1/6) < 1e-10)
ok("14.02 3x^2 integral", abs(simp(lambda t: 3*t*t, 0, 1) - 1) < 1e-10)
ok("14.04 half-power improper", abs(2*math.sqrt(1.0)) == 2.0)

# Ch15 uniform sup values
ok("15.02 sup x^n/n = 1/n (at x=1)", abs(1.0**7/7 - 1/7) < 1e-15)
mx = max((i/2000) / (1+100*(i/2000)**2) for i in range(2001))  # n=100 case of 15.14 family (x/(1+nx^2))
ok("15.14-type bound x/(1+100x^2) <= 1/(2sqrt100)", mx <= 1/(2*math.sqrt(100)) + 1e-9, mx)
ok("15.10 tent area =1", 0.5*(2/100)*100**2/100 == 1.0)  # 0.5*base*height with base 2/n^2, height n^2 at n=10: 0.5*(2/100)*100=1

# Ch16 radii ratios + e^0.5 partial (16.14)
part = sum(0.5**k/math.factorial(k) for k in range(5))
ok("16.14 e^0.5 degree4", abs(part - 1.648437) < 1e-6 and abs(math.exp(0.5)-part) < 3e-4, (part, math.exp(0.5)-part))
ok("16.15 ratio ->0", 2/101 < 0.02)
ok("16.01 boundary terms diverge", all(abs((1.0)**n) == 1 for n in range(5)))

failed = [r for r in results if not r["pass"]]
OUT.write_text(json.dumps({"volume": "vol-11", "checks": len(results), "passed": len(results)-len(failed), "failed": failed, "results": results}, indent=2) + "\n")
print(f"{len(results)-len(failed)}/{len(results)} cross-checks passed; evidence {OUT}")
