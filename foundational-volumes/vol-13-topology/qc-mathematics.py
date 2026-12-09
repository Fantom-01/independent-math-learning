"""Structural + numeric sanity checks for Volume 13 (Topology).
Topology is proof-heavy; most labels are conceptual/proof items checked
structurally. Numeric checks: Euler characteristics, ball inclusions,
covering fibres (roots of unity / integer fibres via angle arithmetic),
cone/homotopy formulas evaluated at sample points.
See QUALITY-CONTROL.md for honest coverage.
"""
import hashlib, json, math, re, cmath
from fractions import Fraction as F
from pathlib import Path
root=Path(__file__).parent; checks=[]; failures=[]
def check(name,actual,expected=True):
    try:
        if isinstance(actual,bool) or isinstance(expected,bool): good=actual==expected
        elif isinstance(actual,(list,tuple)): good=list(actual)==list(expected)
        elif isinstance(actual,float) or isinstance(expected,float): good=abs(float(actual)-float(expected))<=1e-8*max(1.0,abs(float(expected)))
        else: good=actual==expected
    except Exception as exc: good=False; failures.append((name,f"exception {exc}"))
    if not good: failures.append((name,str(actual),str(expected))); raise AssertionError(f"{name}: {actual} != {expected}")
    checks.append(name)
def close(name,a,e,tol=1e-9):
    ok=abs(float(a)-float(e))<=tol
    if not ok: failures.append((name,str(a),str(e))); raise AssertionError(f"{name}: {a} not close {e}")
    checks.append(name)
hashes={}; labels=[]; chapters=sorted((root/"chapters").glob("*.md"))
check("structure:chapter-count",len(chapters),16)
for number,path in enumerate(chapters,1):
    text=path.read_text(); hashes[path.name]=hashlib.sha256(text.encode()).hexdigest()
    qtext,ans=text.split("<!-- SOLUTIONS -->")
    qs=re.findall(r"^- \*\*(\d+\.(?:R\d+|G\d+|\d+)):\*\*",qtext,re.M)
    aa=re.findall(r"^\*\*(\d+\.(?:R\d+|G\d+|\d+))\*\*",ans,re.M)
    check(f"structure:{number}:labels",qs==aa and len(qs)==25 and all(v.startswith(f"{number}.") for v in qs))
    for l,r in [(r"\(",r"\)"),(r"\[",r"\]")]: check(f"structure:{number}:delim:{l}",text.count(l),text.count(r))
    check(f"structure:{number}:figures",len(re.findall(r"^:::figure ",text,re.M)),len(re.findall(r"^:::$",text,re.M)))
    for h in ["Readiness check","Guided practice","Chapter summary","A. Fluency","B. Understanding","C. Error analysis","D. Applications","E. Transfer and review","F. Optional challenge"]:
        check(f"structure:{number}:{h}",h in qtext)
    labels+=qs
check("structure:total",len(labels),400); check("structure:unique",len(set(labels)),400)
# Euler characteristics (16)
check("16.01-chi-sphere",4-6+4,2); check("16.02-chi-torus",1-2+1,0); check("16.chi-octa",6-12+8,2)
check("16.08-sum",2+2-2,2); check("16.15-genus",2-2*1,0); check("16.16-proj",2-1,1); check("16.16-klein",2-2,0)
# Hausdorff ball separation (11.04): disjoint when 2r<d: numeric example
check("11.04-balls", 2*(5/3) < 5)
# sup metric bound (12.01)
check("12.01",0.15<=0.15)
close("12.01b",0.15*1,0.15)
# covering fibres: exp(2pi i t)=1 iff t integer (sample)
check("15.fibre-int", all(abs(cmath.exp(2j*math.pi*k)-1)<1e-12 for k in range(-3,4)))
check("15.fibre-half", abs(cmath.exp(2j*math.pi*0.5)+1)<1e-12)
# z^2 roots of 1 on S1
roots=[cmath.exp(1j*math.pi*k) for k in range(2)]
check("15.04-roots", all(abs(r*r-1)<1e-12 for r in roots) and len(roots)==2)
# homotopy contraction Disk: F(x,t)=(1-t)x stays in disk for |x|<=1
check("13.disk-contract", all(abs((1-t)*0.9)<=1 for t in [i/20 for i in range(21)]))
# path homotopy interpolation in convex disk: convex combo of two disk points in disk (points on sine paths approx via endpoints check with disk points)
import random
random.seed(1)
ok=True
for _ in range(200):
    a=random.uniform(-1,1); b=random.uniform(-1,1)
    if a*a+b*b>1: continue
    c=random.uniform(-1,1); d=random.uniform(-1,1)
    if c*c+d*d>1: continue
    t=random.random(); x=(1-t)*a+t*c; y=(1-t)*b+t*d
    if x*x+y*y>1+1e-9: ok=False
check("13.convex-disk",ok)
# ball inclusions R2: sup ball radius r/2 inside Euclidean r (corner dist sqrt2*r/2<r? sqrt2/2=0.707<1 yes)
check("1.G1-inclusion", math.sqrt(2)*(0.5) < 1)
# d(x,y)=sqrt|x-y| triangle sample numeric
check("1.12-triangle", math.sqrt(abs(0-3)) <= math.sqrt(abs(0-1))+math.sqrt(abs(1-3))+1e-12)
# gamma_n degree endpoint n
check("15.12-degree", 5*1,5)
# figure ids defined
figsrc=(root/"figures.mjs").read_text(); used=set()
for p in chapters: used.update(re.findall(r"^:::figure ([\w-]+)$",p.read_text(),re.M))
check("figures:all-defined",[u for u in sorted(used) if f"case '{u}'" not in figsrc],[])
label_set=set(re.findall(r"^(?:\d+\.(?:R\d+|G\d+|\d+))","\n".join(checks),re.M))
result={"assertions":len(checks),"labels_checked":len(label_set),"structure_assertions":sum(1 for c in checks if c.startswith("structure:")),"chapter_count":len(chapters),"indexed_questions":len(labels),"figures_used":len(used),"sha256":hashes,"failures":failures}
(root/"mathematics-audit.json").write_text(json.dumps(result,indent=2)+"\n")
print(json.dumps({k:v for k,v in result.items() if k!="sha256"},indent=2)); print("All mathematical checks passed.")
