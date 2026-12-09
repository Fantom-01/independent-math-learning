#!/usr/bin/env python3
"""Portable independent recomputation for Volume 14 (Complex Analysis).
Stdlib only. Contour integrals recomputed by parametrisation with a
different node count/method from qc-mathematics.py; residues extracted
as contour integrals on small circles; real integrals by Simpson
(independent of qc trapezoid ranges).
Run: .venv/bin/python verification/vol-14-math-checks.py
Evidence: verification/evidence/vol-14-mathematics.json
"""
import json, math, re, cmath
from pathlib import Path
VOL = Path(__file__).resolve().parents[1]
checks=[]
def ok(name,cond,detail=""):
    checks.append({"name":name,"pass":bool(cond),"detail":str(detail)})
    if not cond: raise AssertionError(f"{name}: {detail}")
def close(name,a,e,tol=1e-6):
    ok(name, abs(complex(a)-complex(e))<=tol, f"{a} vs {e}")
labels=[]
for p in sorted((VOL/"chapters").glob("*.md")):
    labels += re.findall(r"^- \*\*(\d+\.(?:R\d+|G\d+|\d+)):\*\*", p.read_text().split("<!-- SOLUTIONS -->")[0], re.M)
ok("labels-400", len(labels)==400 and len(set(labels))==400, len(labels))
def contour(f,c,R,n=2000):
    s=0j; h=2*math.pi/n
    for k in range(n):
        t=k*h; z=c+R*cmath.exp(1j*t); s+=f(z)*1j*R*cmath.exp(1j*t)*h
    return s
close("7.01-circle-1/z", contour(lambda z:1/z,0,2), 2j*math.pi, 1e-7)
close("8.worked-e", contour(lambda z:cmath.exp(z)/(z-1),0,2), 2j*math.pi*math.e, 1e-6)
close("11.res-at-i", contour(lambda z:1/(z*z+1),0,2), 0, 1e-6)  # residues cancel
close("11.small-res-0", contour(lambda z:1/(z*(z-1)),0,0.5), -2j*math.pi, 1e-6)
close("11.15-sin/z2", contour(lambda z:cmath.sin(z)/(z*z),0,1), 2j*math.pi, 1e-6)
close("15.f'/f-z2-1", contour(lambda z:2*z/(z*z-1),0,2), 4j*math.pi, 1e-6)
# principal branch values
close("4.Log(1+i)", complex(math.log(abs(1+1j)), cmath.phase(1+1j)), complex(0.5*math.log(2), math.pi/4), 1e-12)
close("5.ii-principal", cmath.exp(1j*(1j*math.pi/2)), math.exp(-math.pi/2), 1e-12)
# exp periodicity / zeros of sin at k pi (sampled)
ok("5.sin-zeros", all(abs(cmath.sin(k*math.pi))<1e-12 for k in range(-3,4)))
ok("5.cos-i", abs(cmath.cos(1j)-math.cosh(1))<1e-12)
# Simpson real integrals (different method from qc)
def simp(f,a,b,n):
    h=(b-a)/n; return h/3*(f(a)+f(b)+sum((4 if i%2 else 2)*f(a+i*h) for i in range(1,n)))
ok("12.pi-simpson", abs(simp(lambda x:1/(x*x+1),-2000,2000,40000)-math.pi)<2e-3)
ok("12.cos-simpson", abs(simp(lambda x:math.cos(x)/(x*x+1),-200,200,20000)-math.pi/math.e)<5e-3)
# Rouche example polynomial factorisation: z^3+10z zeros 0, +- i sqrt10; exactly one inside unit
roots=[0, 1j*math.sqrt(10), -1j*math.sqrt(10)]
ok("15.rouche-example", sum(1 for r in roots if abs(r)<1)==1 and all(abs(r**3+10*r)<1e-12 for r in roots))
# Cayley: upper half-plane -> unit disk (sampled)
import random; random.seed(7); okc=True
for _ in range(500):
    z=complex(random.uniform(-3,3), random.uniform(0.01,3))
    if abs((z-1j)/(z+1j))>=1: okc=False
ok("14.cayley-sampled", okc)
result={"checks":len(checks),"labels_total":len(labels),"passed":all(c["pass"] for c in checks),"results":checks}
out=VOL/"verification"/"evidence"; out.mkdir(parents=True,exist_ok=True)
(out/"vol-14-mathematics.json").write_text(json.dumps(result,indent=2)+"\n")
print(json.dumps({k:v for k,v in result.items() if k!="results"},indent=2)); print("verification checks passed")
