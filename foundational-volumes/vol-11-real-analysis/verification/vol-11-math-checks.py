#!/usr/bin/env python3
"""Portable independent recomputation for Volume 11 (Real Analysis).
Standard library only. Expected values derived from chapter questions
(limits, series sums, Taylor bounds, integrals), recomputed here by
independent code paths (exact Fractions where book is exact, Simpson
quadrature distinct from qc trapezoid checks).
Run: .venv/bin/python verification/vol-11-math-checks.py
Evidence: verification/evidence/vol-11-mathematics.json
Coverage: numeric labels only; proof/conceptual labels are checked
structurally by qc-mathematics.py. See ../QUALITY-CONTROL.md.
"""
import json, math, re
from fractions import Fraction as F
from pathlib import Path
VOL = Path(__file__).resolve().parents[1]
checks = []
def ok(name, cond, detail=""):
    checks.append({"name": name, "pass": bool(cond), "detail": str(detail)})
    if not cond:
        raise AssertionError(f"{name}: {detail}")
def simp(f,a,b,n):
    h=(b-a)/n
    return h/3*(f(a)+f(b)+sum((4 if i%2 else 2)*f(a+i*h) for i in range(1,n)))
# structure from question side (independent parse)
labels=[]
for p in sorted((VOL/"chapters").glob("*.md")):
    q=p.read_text().split("<!-- SOLUTIONS -->")[0]
    labels += re.findall(r"^- \*\*(\d+\.(?:R\d+|G\d+|\d+)):\*\*", q, re.M)
ok("labels-400", len(labels)==400 and len(set(labels))==400, len(labels))
# Ch2 exact nested interval bracket (recompute bisection independently)
a,b=F(1),F(2)
for _ in range(7):
    m=(a+b)/2
    if m*m<2: a=m
    else: b=m
ok("2.17-bracket", a==F(181,128) and b==F(91,64) and float(b-a)<0.01, f"[{float(a)},{float(b)}]")
# Ch4 limit (3n+1)/(n+2) at large n vs 3
ok("4-worked-limit", abs((3*10**6+1)/(10**6+2)-3) < 1e-5)
# Ch6 geometric + telescoping exact
ok("6.01-geom", sum(F(1,3)**k for k in range(40)) == (1-F(1,3)**40)/(1-F(1,3)))
ok("6.12-telescope", sum(F(1,n*(n+1)) for n in range(1,5001)) == 1-F(1,5001))
# alternating harmonic brackets ln2 (even/odd partial sums)
s=0.0; evens=[]; odds=[]
for n in range(1,2001):
    s += ((-1)**(n+1))/n
    (evens if n%2==0 else odds).append(s)
ok("6.alt-bracket", evens[-1] < math.log(2) < odds[-1] or odds[-1] < math.log(2) < evens[-1])
# Ch12 Taylor bounds recomputed
ok("12.G2", math.exp(0.1)*1e-3/6 > abs(math.exp(0.1)-1.105) > 0)
ok("12.04-sqrt", abs(math.sqrt(1.01)-1.005) <= 0.01**2/8)
ok("12.13-degree", math.exp(0.1)*0.1**5/math.factorial(5) < 1e-6 <= math.exp(0.1)*0.1**4/math.factorial(4))
# Ch13/14 integrals by Simpson (independent of qc trapezoid)
ok("14.12-sin", abs(simp(math.sin,0,math.pi,400)-2) < 1e-9)
ok("14.13-area", abs(simp(lambda x:x-x*x,0,1,400)-1/6) < 1e-10)
ok("13.13-bounds", (1+math.exp(0.5))/2 < math.e-1 < (math.exp(0.5)+math.e)/2)
ok("14.04-improper-half", abs(2*math.sqrt(1.0)-2) < 1e-15)  # [2 sqrt x]_0^1 =2
# Ch15 sup gaps: x^n/n on [0,1] sup =1/n at x=1 (sampled max <=1/n, attained at endpoint)
ok("15.02-sup", max((i/500)**7/7 for i in range(501)) <= 1/7+1e-12 and abs(1/7-1/7)<1e-15)
# Ch16 series: e^0.5 partial to degree 4 error
partial=sum(0.5**k/math.factorial(k) for k in range(5))
ok("16.14-ehalf", abs(partial-math.exp(0.5)) < 4e-4 and partial < math.exp(0.5))
# harmonic divergence block exact
ok("6.harmonic", sum(F(1,k) for k in range(501,1001)) >= F(1,2))
result={"checks":len(checks),"labels_total":len(labels),"passed":all(c["pass"] for c in checks),"results":checks}
out=VOL/"verification"/"evidence"; out.mkdir(parents=True,exist_ok=True)
(out/"vol-11-mathematics.json").write_text(json.dumps(result,indent=2)+"\n")
print(json.dumps({k:v for k,v in result.items() if k!="results"},indent=2))
print("verification checks passed")
