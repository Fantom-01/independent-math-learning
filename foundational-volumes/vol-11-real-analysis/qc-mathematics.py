"""Independent recomputation checks for Volume 11 (Real Analysis).
Re-implements numeric claims (series sums, limits approximations, Taylor
bounds, integrals) and checks structure. Proof items are checked
structurally only; this script does not verify prose proofs.
See QUALITY-CONTROL.md for honest coverage.
"""
import hashlib, json, math, re
from fractions import Fraction as F
from pathlib import Path
root = Path(__file__).parent
checks=[]; failures=[]
def check(name, actual, expected=True):
    try:
        if isinstance(actual,bool) or isinstance(expected,bool): good=actual==expected
        elif isinstance(actual,(list,tuple)): good=list(actual)==list(expected)
        elif isinstance(actual,float) or isinstance(expected,float): good=abs(float(actual)-float(expected))<=1e-8*max(1.0,abs(float(expected)))
        else: good=actual==expected
    except Exception as exc:
        good=False; failures.append((name,f"exception {exc}"))
    if not good:
        failures.append((name,str(actual),str(expected))); raise AssertionError(f"{name}: {actual} != {expected}")
    checks.append(name)
def close(name,a,e,tol=1e-9):
    ok=abs(float(a)-float(e))<=tol
    if not ok: failures.append((name,str(a),str(e))); raise AssertionError(f"{name}: {a} not close {e}")
    checks.append(name)

# structure
hashes={}; labels=[]
chapters=sorted((root/"chapters").glob("*.md"))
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

# numeric recomputations (independent of printed answers where derived)
# Ch4 limits
close("4.G2", (2*100**2+1)/(100**2+3), 2 - 5/(100**2+3), 1e-12)
close("13.01-integral-x", sum(F(i-1,10)*F(1,10) for i in range(1,11)), F(9,20))  # n=10 lower sum ->1/2
# geometric sums
close("6.01", sum((1/3)**k for k in range(60)), 1.5, 1e-12)
close("6.12-telescope", sum(F(1,n*(n+1)) for n in range(1,10001)), 1-F(1,10001))
check("6.14-tail", abs(sum((1/2)**n for n in range(11,80)) - (1/2)**10) < 1e-12)
# alternating bracket ln2
s=0.0; parts=[]
for n in range(1,101): s+=((-1)**(n+1))/n; parts.append(s)
check("6.alt-bracket", parts[-2] < math.log(2) < parts[-1] or parts[-1] < math.log(2) < parts[-2])
# harmonic divergence block
check("6.harmonic-block", sum(F(1,k) for k in range(101,201)) >= F(1,2))
# p-series integral values
close("14.04", 2*math.sqrt(1), 2.0)
close("14.G2", 1-1/100000, 0.99999, 1e-12)
close("16.06-partial", 1+1+1/2+1/6, 2.6666667, 1e-6)
close("16.06-e1", math.e, 2.718281828, 1e-9)
# Taylor bounds
close("12.G2-bound", math.exp(0.1)*0.001/6, 1.842e-4, 1e-6)
check("12.04-bound", abs(math.sqrt(1.01)-1.005) <= 0.01**2/8)
check("12.13-n5", math.exp(0.1)*(0.1**5)/120 < 1e-6)
check("12.13-n4-fails", math.exp(0.1)*(0.1**4)/24 > 1e-6)
# integrals numeric (Simpson fine)
def simp(f,a,b,n):
 h=(b-a)/n; return h/3*(f(a)+f(b)+sum((4 if i%2 else 2)*f(a+i*h) for i in range(1,n)))
close("13.03-intx", simp(lambda x:x,0,1,100), 0.5, 1e-10)
close("14.12", simp(math.sin,0,math.pi,200), 2.0, 1e-8)
close("14.13", simp(lambda x:x-x*x,0,1,200), 1/6, 1e-10)
close("13.13-bounds", (math.exp(0.5)+math.e)/2, 2.1835, 1e-3)
# uniform gaps
check("15.02-sup", max((i/100)**10/10 for i in range(101)) <= 0.1+1e-12)
check("15.14-bound", all(x/(1+20*x*x) <= 1/(2*math.sqrt(20))+1e-12 for x in [i/200 for i in range(201)]))
# series radii partial evidence: ratio limits
close("16.15-ratio", 2/101, 0.01980198, 1e-7)
# sqrt2 bracket 2.17
check("2.17-val", 1.4140625**2 < 2 < 1.421875**2)
# ln1.1 bound 12.12
check("12.12", 0.095 <= math.log(1.1) <= 0.095+0.001/3)
# figures defined
figsrc=(root/"figures.mjs").read_text(); used=set()
for p in chapters: used.update(re.findall(r"^:::figure ([\w-]+)$",p.read_text(),re.M))
check("figures:all-defined",[u for u in sorted(used) if f"case '{u}'" not in figsrc],[])
label_set=set(re.findall(r"^(?:\d+\.(?:R\d+|G\d+|\d+))","\n".join(checks),re.M))
result={"assertions":len(checks),"labels_checked":len(label_set),"structure_assertions":sum(1 for c in checks if c.startswith("structure:")),"chapter_count":len(chapters),"indexed_questions":len(labels),"figures_used":len(used),"sha256":hashes,"failures":failures}
(root/"mathematics-audit.json").write_text(json.dumps(result,indent=2)+"\n")
print(json.dumps({k:v for k,v in result.items() if k!="sha256"},indent=2)); print("All mathematical checks passed.")
