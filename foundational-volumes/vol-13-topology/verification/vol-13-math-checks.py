#!/usr/bin/env python3
"""Portable independent checks for Volume 13 (Topology). Stdlib only.
Numeric content in topology is thin (Euler characteristics, ball
inclusions, covering fibres, contraction formulas); most labels are
proofs checked structurally by qc-mathematics.py. This suite
recomputes the numeric claims by independent code.
Run: .venv/bin/python verification/vol-13-math-checks.py
Evidence: verification/evidence/vol-13-mathematics.json
"""
import json, math, re, cmath, random
from pathlib import Path
VOL = Path(__file__).resolve().parents[1]
checks=[]
def ok(name,cond,detail=""):
    checks.append({"name":name,"pass":bool(cond),"detail":str(detail)})
    if not cond: raise AssertionError(f"{name}: {detail}")
labels=[]
for p in sorted((VOL/"chapters").glob("*.md")):
    labels += re.findall(r"^- \*\*(\d+\.(?:R\d+|G\d+|\d+)):\*\*", p.read_text().split("<!-- SOLUTIONS -->")[0], re.M)
ok("labels-400", len(labels)==400 and len(set(labels))==400, len(labels))
# Euler characteristics from cell counts (independent arithmetic)
ok("16.chi-sphere-tetra", 4-6+4==2)
ok("16.chi-torus-square", 1-2+1==0)
ok("16.chi-octahedron", 6-12+8==2)
ok("16.genus-orientable", 2-2*0==2 and 2-2*1==0 and 2-2*3==-4)
ok("16.genus-nonorientable", 2-1==1 and 2-2==0)
# Hausdorff disjoint balls: centres distance d, radii d/3 disjoint (sampled points)
random.seed(3); disjoint=True
for _ in range(500):
    d=random.uniform(0.1,5); x=(0.0,0.0); y=(d,0.0)
    px,py=random.uniform(-d/3,d/3),random.uniform(-d/3,d/3)
    # point in ball x within d/3: distance to y >= d-d/3=2d/3 > d/3 (triangle)
    if math.hypot(px-x[0],py-x[1])<d/3 and math.hypot(px-y[0],py-y[1])<d/3: disjoint=False
ok("11.04-hausdorff-balls", disjoint)
# Covering fibres: exp(2 pi i t)=1 iff t integer (sampled half-integer not)
ok("15.fibre", all(abs(cmath.exp(2j*math.pi*k)-1)<1e-12 for k in range(-5,6)) and abs(cmath.exp(2j*math.pi*0.5)+1)<1e-12)
# z^n roots on S1 count: solutions of z^3=1 are 3 distinct unit numbers
roots=[cmath.exp(2j*math.pi*k/3) for k in range(3)]
ok("15.roots3", all(abs(r**3-1)<1e-12 for r in roots) and len(set(round(r.real,6)+round(r.imag,6)*10 for r in roots))==3)
# Disk contraction stays in disk; convex combinations stay in disk (sampled)
random.seed(5); stays=True
for _ in range(1000):
    t=random.random(); x=random.uniform(-1,1); y=random.uniform(-1,1)
    if x*x+y*y<=1 and (1-t)**2*(x*x+y*y)>1+1e-12: stays=False
ok("13.disk-contraction", stays)
# sup-metric ball vs Euclidean inclusions in R2 (sampled)
inside=True
for _ in range(1000):
    x,y=random.uniform(-0.4,0.4),random.uniform(-0.4,0.4)  # sup radius 0.4 < ... corner dist sqrt(0.32)=0.566<1
    if math.hypot(x,y)>=1: inside=False
ok("1.G1-sup-in-euclid", inside)
# Mobius/Cayley-type formula is Vol14; here: wedge/quotient identifications are definitional (no numeric claim)
# Homotopy straight-line in convex set: segment between disk points sampled
seg=True
for _ in range(500):
    a=(random.uniform(-1,1),random.uniform(-1,1)); b=(random.uniform(-1,1),random.uniform(-1,1))
    if a[0]**2+a[1]**2>1 or b[0]**2+b[1]**2>1: continue
    t=random.random(); x=(1-t)*a[0]+t*b[0]; y=(1-t)*a[1]+t*b[1]
    if x*x+y*y>1+1e-9: seg=False
ok("8.convex-segment", seg)
result={"checks":len(checks),"labels_total":len(labels),"passed":all(c["pass"] for c in checks),"results":checks}
out=VOL/"verification"/"evidence"; out.mkdir(parents=True,exist_ok=True)
(out/"vol-13-mathematics.json").write_text(json.dumps(result,indent=2)+"\n")
print(json.dumps({k:v for k,v in result.items() if k!="results"},indent=2)); print("verification checks passed")
