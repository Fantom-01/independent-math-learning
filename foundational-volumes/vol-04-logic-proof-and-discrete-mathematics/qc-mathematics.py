"""Reproducible finite checks, not an automatic proof verifier."""
import hashlib
import itertools as it
import json
import math
import re
from pathlib import Path
from fractions import Fraction
import sympy as sp

root = Path(__file__).parent
checks = {}
def check(group, condition):
    assert condition, group
    checks[group] = checks.get(group, 0) + 1

labels = []
hashes = {}
for chapter in sorted((root / "chapters").glob("*.md")):
    text = chapter.read_text()
    hashes[chapter.name] = hashlib.sha256(text.encode()).hexdigest()
    q, a = text.split("<!-- SOLUTIONS -->")
    qs = re.findall(r"^- \*\*(\d+\.(?:R\d+|G\d+|\d+)):\*\*", q, re.M)
    ans = re.findall(r"^\*\*(\d+\.(?:R\d+|G\d+|\d+))\*\*", a, re.M)
    check("structure", qs == ans and len(qs) == 25)
    check("structure", text.count(r"\(") == text.count(r"\)"))
    check("structure", text.count(r"\[") == text.count(r"\]"))
    check("structure", len(re.findall(r"^:::figure ", text, re.M)) == len(re.findall(r"^:::$", text, re.M)))
    for name in ["Readiness check", "Guided practice", "Chapter summary", "A. Fluency", "B. Understanding", "C. Error analysis", "D. Applications", "E. Transfer and review", "F. Optional challenge"]:
        check("structure", name in q)
    labels.extend(qs)
check("structure", len(labels) == len(set(labels)) == 400)

implies = lambda p,q: not p or q
rows = list(it.product([True,False], repeat=2))
check("printed_truth_columns", [implies(p,q) for p,q in rows] == [True,False,True,True])
check("printed_truth_columns", [p==q for p,q in rows] == [True,False,False,True])
for p,q,r in it.product([False,True], repeat=3):
    check("logic_exhaustive", implies(p,q) == implies(not q,not p))
    check("logic_exhaustive", (not(p and q)) == ((not p) or (not q)))
    check("logic_exhaustive", (not(p or q)) == ((not p) and (not q)))
    check("logic_exhaustive", implies(implies(p,q) and implies(q,r), implies(p,r)))

U=set(range(4))
subsets=[{x for x in U if mask & (1<<x)} for mask in range(16)]
for A,B,C in it.product(subsets, repeat=3):
    check("set_identities_exhaustive", A-(B|C) == (A-B)&(A-C))
    check("set_identities_exhaustive", U-(A|B) == (U-A)&(U-B))
    check("set_identities_exhaustive", len(A|B|C) == len(A)+len(B)+len(C)-len(A&B)-len(A&C)-len(B&C)+len(A&B&C))

k,n = sp.symbols("k n", integer=True)
for expression in [
    (2*k+1)**2-(4*k*k+4*k+1),
    k*(k+1)/2+k+1-(k+1)*(k+2)/2,
    k*k+2*k+1-(k+1)**2,
    2*(2**k-1)+1-(2**(k+1)-1),
]:
    check("symbolic_identities", sp.simplify(expression) == 0)

recorded = [
    (math.comb(7,3),35),(26**4,456976),(10*9*8*7,5040),
    (9*9*8*7,4536),(math.factorial(5)//4,30),
    (math.comb(4,3)*math.comb(3,2),12),(8+7+6-3-2-2+1,15),
    (math.gcd(84,30),6),(math.gcd(105,42),21),
    (4*252-5*198,18),(-84+3*30,6),
    (2*3*5*7*11*13+1,30031),(59*509,30031),
    ((47+68)%9,7),((47*68)%9,1),(pow(3,13,7),3),
    (pow(5,-1,26),21),(21*7%26,17),(5*4+3,23),
    (Fraction(1,2)**2,Fraction(1,4)),(100*99//2,4950),
    (16*4+16,80),(math.ceil(23/6),4),
]
for actual, expected in recorded:
    check("recorded_numerical_results", actual == expected)
for m in range(2,30):
    for a in range(-30,31):
        check("modular_inverse_finite_checks", (math.gcd(a,m)==1) == any(a*u%m==1 for u in range(m)))
check("modular_equations", [x for x in range(6) if 2*x%6==2] == [1,4])
check("modular_equations", [x for x in range(15) if x%3==2 and x%5==3] == [8])
check("modular_equations", [x for x in range(6) if x%2==1 and x%3==2] == [5])

def gcd_loop(a,b):
    x,y=a,b
    while y:
        before=y
        x,y=y,x%y
        check("euclid_invariant", math.gcd(x,y)==math.gcd(a,b))
        check("euclid_measure", 0<=y<before)
    return x
for a,b in it.product(range(31), repeat=2):
    if a or b:
        check("euclid_result", gcd_loop(a,b)==math.gcd(a,b))

for size in range(7):
    for A in it.product([-2,0,3], repeat=size):
        s,i=0,0
        while i<size:
            check("sum_invariant", s==sum(A[:i]) and 0<=i<=size)
            s+=A[i]; i+=1
        check("sum_result", s==sum(A))
        if A:
            best,i=A[0],1
            while i<size:
                check("maximum_invariant", best==max(A[:i]))
                if A[i]>best: best=A[i]
                i+=1
            check("maximum_result", best==max(A))

graph_count=0
for size in range(1,6):
    pairs=list(it.combinations(range(size),2))
    for mask in range(1<<len(pairs)):
        E=[e for j,e in enumerate(pairs) if mask&(1<<j)]
        degree=[sum(v in edge for edge in E) for v in range(size)]
        check("graph_handshake_exhaustive", sum(degree)==2*len(E))
        check("graph_parity_exhaustive", sum(d%2 for d in degree)%2==0)
        if size>=2:
            check("graph_repeated_degree_exhaustive", len(set(degree))<size)
        seen={0}
        while True:
            nxt=seen|{v for edge in E for v in edge if any(u in seen for u in edge)}
            if nxt==seen: break
            seen=nxt
        if len(seen)==size and len(E)==size-1:
            # Every edge must be a bridge in these connected n-1-edge graphs.
            for removed in E:
                reached={0}
                while True:
                    nxt=reached|{v for edge in E if edge!=removed for v in edge if any(u in reached for u in edge)}
                    if nxt==reached: break
                    reached=nxt
                check("tree_bridge_finite_checks", len(reached)<size)
        graph_count+=1

for size in range(21):
    check("counting_identity", sum(math.comb(size,j) for j in range(size+1))==2**size)
    check("sum_formula", sum(range(size+1))==size*(size+1)//2)
    check("odd_sum_formula", sum(2*j-1 for j in range(1,size+1))==size**2)
    check("induction_inequality_samples", 2**size>=size+1 and 3**size>=size+1)
    check("asymptotic_witness_samples", 5*max(1,size)+9<=14*max(1,size))

report={"passed": True,"checks_by_category":checks,"total_assertions":sum(checks.values()),"finite_graphs_checked":graph_count,"indexed_questions":len(labels),"source_sha256":hashes,"limitations":"Finite tests and selected symbolic/numerical results; not a proof of unbounded claims or automatic verification of every printed answer."}
(root/"mathematics-audit.json").write_text(json.dumps(report,indent=2))
print(json.dumps({k:v for k,v in report.items() if k!="source_sha256"},indent=2))
