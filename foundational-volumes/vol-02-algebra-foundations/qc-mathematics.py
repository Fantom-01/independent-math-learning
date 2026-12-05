"""Exact arithmetic, symbolic identities, solution sets, and domain checks.

Computational checks complement, but do not replace, editorial review.
Run with .venv/bin/python qc-mathematics.py.
"""
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path
import hashlib
import json
import re
import sympy as s

ROOT = Path(__file__).parent
x,y,a,b,c,p,q,r,t,k,l,w,C,A,u,v,d = s.symbols("x y a b c p q r t k l w C A u v d", real=True)
n = s.Symbol("n", integer=True, positive=True)
F = s.Rational
checks = []
labels = set()
sources = {}
for file in sorted((ROOT / "chapters").glob("*.md")):
    text = file.read_text()
    questions, answers = text.split("<!-- SOLUTIONS -->")
    qlabels = re.findall(r"^- \*\*(\d+\.(?:R\d+|G\d+|\d+)):\*\*", questions, re.M)
    alabels = re.findall(r"^\*\*(\d+\.(?:R\d+|G\d+|\d+))\*\*", answers, re.M)
    assert qlabels == alabels and len(qlabels) == len(set(qlabels)) == 25, file
    assert text.count(r"\[") == text.count(r"\]"), file
    assert text.count(r"\(") == text.count(r"\)"), file
    assert text.count(":::figure ") * 2 == len(re.findall(r"^:::", text, re.M)), file
    labels.update(qlabels)
    sources[file.name] = text
assert len(labels) == 300

def equivalent(actual, expected):
    if isinstance(actual, (tuple,list)) or isinstance(expected, (tuple,list)):
        return len(actual) == len(expected) and all(equivalent(z,w) for z,w in zip(actual,expected))
    if isinstance(actual, s.Set) or isinstance(expected, s.Set):
        return s.simplify(actual) == s.simplify(expected)
    if isinstance(actual, (bool, s.logic.boolalg.BooleanAtom)):
        return actual == expected
    return s.simplify(s.sympify(actual) - s.sympify(expected)) == 0

def check(label, actual, expected, kind="answer"):
    assert label in labels, label
    assert equivalent(actual,expected), (label,actual,expected)
    checks.append({"label":label,"kind":kind})

def rows(chapter, entries):
    for suffix,actual,expected in entries:
        check(f"{chapter}.{suffix}",actual,expected)

def roots(label, expression, expected, exclusions=()):
    found = s.solveset(expression,x,domain=s.S.Reals) - s.FiniteSet(*exclusions)
    check(label,found,expected,"solution set")
    if isinstance(found,s.FiniteSet):
        for value in found:
            assert s.simplify(expression.subs(x,value)) == 0, (label,value)

def excluded(label, denominators, expected, variable=x):
    found = s.S.EmptySet
    for denominator in denominators:
        found |= s.solveset(denominator,variable,domain=s.S.Reals)
    check(label,found,s.FiniteSet(*expected),"excluded values")

def inequalities(label, conditions, expected):
    result = s.reduce_inequalities(conditions,x).as_set().intersect(s.S.Reals)
    check(label,result,expected,"inequality set")

def system(label, equations, expected):
    check(label,s.linsolve(equations,(x,y)),expected,"linear system")

def log_equation(label, args, coefficients, base, rhs, expected):
    combined = s.prod(arg**power for arg,power in zip(args,coefficients))
    candidates = s.solveset(combined-base**rhs,x,domain=s.S.Reals)
    assert isinstance(candidates,s.FiniteSet)
    allowed = s.FiniteSet(*[
        value for value in candidates
        if all(s.simplify(arg.subs(x,value)) > 0 for arg in args)
    ])
    check(label,allowed,expected,"logarithm domain and roots")
    for value in allowed:
        original = sum(power*s.log(arg.subs(x,value),base) for arg,power in zip(args,coefficients))
        assert s.simplify(original-rhs) == 0, (label,value)

def rounded(value,places=3):
    return Decimal(str(s.N(value,30))).quantize(Decimal(1).scaleb(-places),rounding=ROUND_HALF_UP)

rows(1,[
    ("R1",6+3*4,18),("R2",-5+8,3),("R3",F(2,3)+F(1,6),F(5,6)),
    ("G1",3*(-2)**2+2*(-2)-1,7),("G2",800+300*4,2000),
    ("01",5*4+2,22),("02",(-3)**2-4*(-3),21),
    ("03",6*2-2*(-1),14),("04",F(3+8,2),F("5.5")),
    ("05",3*n-5,3*n-5),("06",2*(x+4),2*x+8),
    ("07",(3*2,2**3),(6,8)),("10",(-2)**2,4),
    ("11",(10-4,4-10),(6,-6)),("12",1500*6+200,9200),
    ("13",(F("7.5")*2,2*F("7.5")+4),(15,19)),
    ("14",-5+8,3),("15",3*F(1,2)+1,F(5,2)),
    ("16",(2*(-1+4),2*(-1)+2*4),(6,6)),
    ("17",(2*0+3,2*(0+3)),(3,6)),
    ("19",p+F(15,100)*p,F("1.15")*p),
])
excluded("1.18",[x-2],[2])
roots("1.20",x+x**2-2*x**2,s.FiniteSet(0,1))

rows(2,[
    ("R1",3*(-2)+4,-2),("R2",-7+3,-4),("R3",2*(5+3),16),
    ("G1",(7*a-3+2*a-8,(9*a-11).subs(a,2)),(9*a-11,7)),
    ("G2",4*(x-2)-3*(x+1),x-11),
    ("01",8*x-3*x+6,5*x+6),("02",4*a+3*b-7*a+2*b,-3*a+5*b),
    ("03",6*x**2+2*x-4*x**2+9*x,2*x**2+11*x),
    ("04",5*(2*x-3),10*x-15),("05",3*(x+4)+2*(x-1),5*x+10),
    ("06",7-(2*x-5),12-2*x),("08",-x,(-1)*x),
    ("10",4*(x+3),4*x+12),("11",6*x-(2*x-5),4*x+5),
    ("12",(200+30*n)+(100+20*n),300+50*n),
    ("13",2*(x+3)+2*x,4*x+6),("14",3*(p+50)+100,3*p+250),
    ("15",F(2,3)*x+F(1,6)*x,F(5,6)*x),
    ("16",-3*(2*y+1)+4*(y-2),-2*y-11),("17",2*a*b+3*b*a-a*b,4*a*b),
    ("18",3*(-4+2)-(-4),-2),("19",(3+3,3**2),(6,9)),
    ("20",2*(3*(x-1)+4)-5*(x+2),x-8),
])

rows(3,[
    ("R1",4*x+2*x-5,6*x-5),("R2",3*(x-2),3*x-6),("R3",F(7,2)-F(3,2),2),
])
for suffix,expr,answer in [
    ("G1",7*x+4-(3*x+20),4),("G2",(x-2)/3+1-5,14),
    ("01",x+9-14,5),("02",4*x-7-21,7),("03",5-2*x-17,-6),
    ("04",7*x+3-(4*x+18),5),("05",3*(x-2)-(2*x+5),11),
    ("06",x/4+F(1,2)-3,10),("10",x/2+3-7,8),
    ("12",4*x+300-3100,700),("13",2*x+2*(x+5)-34,6),
    ("14",3*x-8-19,9),("17",(2*x-1)/5-3,8),
    ("18",F("0.4")*x+F("1.2")-F("3.6"),6),
    ("19",2*x/3-F(1,4)-F(5,12),1),
    ("20",4-2*(3-(x-1))-(3*x-7),3),
]:
    roots(f"3.{suffix}",expr,s.FiniteSet(answer))
roots("3.11",4*x+1-(4*x+6),s.S.EmptySet)
roots("3.15",2*(x+4)-(2*x+8),s.S.Reals)
roots("3.16",3*(x+1)-(3*x+4),s.S.EmptySet)

rows(4,[
    ("R1",s.solve(3*x+4-19,x)[0],5),("R2",2*(a+b),2*a+2*b),("R3",18/F("0.6"),30),
    ("G1",s.solve(y-5*x+4,x)[0],(y+4)/5),
    ("G2",s.solve(p-4*x-k*x,x)[0],p/(4+k)),
    ("01",s.solve(y-4*x-9,x)[0],(y-9)/4),
    ("02",s.solve(C-2*p*r,r)[0],C/(2*p)),
    ("03",s.solve(A-b*x/2,x)[0],2*A/b),
    ("04",s.solve(v-u-a*t,u)[0],v-a*t),
    ("05",s.solve(d-v*t,t)[0],d/v),
    ("06",s.solve(y-(x-3)/5,x)[0],5*y+3),
    ("08",s.solve(y-(x+2)/3,x)[0],3*y-2),
    ("10",s.solve(y-2*x-6,x)[0],y/2-3),
    ("11",s.solve(q-a*x-b*x,x)[0],q/(a+b)),
    ("12",(3200-1200)//250,8),("13",45/F("7.5"),6),
    ("14",9000/(F(500)-200),30),
    ("15",s.solve(q-3*x-c*x,x)[0],q/(3+c)),
    ("16",s.solve(p-2*a-2*b,b)[0],p/2-a),
    ("17",(-2-7)/F(3),-3),("18",F(150,60),F("2.5")),
    ("20",s.solve(y*(x+3)-(2*x-1),x)[0],(1+3*y)/(2-y)),
])
excluded("4.G2",[4+k],[-4],k)
excluded("4.05",[v],[0],v)
excluded("4.15",[3+c],[-3],c)
excluded("4.20",[x+3],[-3])
excluded("4.20",[2-y],[2],y)
check("4.20",s.solveset((1+3*y)/(2-y)+3,y,domain=s.S.Reals),s.S.EmptySet,"excluded output never reached")

rows(5,[
    ("R1",-2>-7,True),("R2",s.solve(-3*x-12,x)[0],-4),
    ("R3",2*(x+1)-x,x+2),
    ("11",[z for z in range(0,4) if z<3],[0,1,2]),
    ("12",s.floor(F(4000-500,450)),7),("14",s.ceiling(F(53,8)),7),
    ("19",[z for z in range(-3,4) if -2<=z<2],[-2,-1,0,1]),
])
for suffix,conditions,answer in [
    ("G1",[7-3*x<=16],s.Interval(-3,s.oo)),
    ("G2",[-3<=2*x+1,2*x+1<7],s.Interval.Ropen(-2,3)),
    ("01",[x+4<9],s.Interval.open(-s.oo,5)),
    ("02",[3*x-2>=10],s.Interval(4,s.oo)),
    ("03",[-2*x<8],s.Interval.open(-4,s.oo)),
    ("04",[5-3*x<=14],s.Interval(-3,s.oo)),
    ("05",[2*(x+1)>x+5],s.Interval.open(3,s.oo)),
    ("06",[1<=3*x+4,3*x+4<10],s.Interval.Ropen(-1,2)),
    ("10",[-4*x>=12],s.Interval(-s.oo,-3)),
    ("13",[x>=50,x<80],s.Interval.Ropen(50,80)),
    ("15",[4*x+1<4*x+6],s.S.Reals),
    ("16",[2*x+7<=2*x+3],s.S.EmptySet),
    ("17",[x/3-1>=2],s.Interval(9,s.oo)),
    ("18",[-5<1-2*x,1-2*x<=3],s.Interval.Ropen(-1,3)),
    ("20",[2*x-1>=5,7-x>1],s.Interval.Ropen(3,6)),
    ("19",[s.Abs(x-1)<=2],s.Interval(-1,3)),
]:
    inequalities(f"5.{suffix}",conditions,answer)

rows(6,[
    ("R1",(2**4,2**3),(16,8)),("R2",s.sqrt(49),7),("R3",((-3)**2,-3**2),(9,-9)),
    ("G1",(2*a**3)**2/a**2,4*a**4),
    ("G2",s.sqrt(75)-s.sqrt(12),3*s.sqrt(3)),
    ("01",x**4*x**3,x**7),("02",(2*a**2)**3,8*a**6),
    ("03",12*y**5/(3*y**2),4*y**3),("04",x**-3,1/x**3),
    ("05",s.sqrt(48),4*s.sqrt(3)),("06",s.sqrt(18)+s.sqrt(8),5*s.sqrt(2)),
    ("09",s.sqrt(x**2),s.Abs(x)),("10",(3*x)**2,9*x**2),
    ("11",s.sqrt(9)+s.sqrt(16),7),("12",s.sqrt(50),5*s.sqrt(2)),
    ("13",(3*l)**2,9*l**2),("14",5*2**4,80),
    ("15",s.Integer(25)**F(3,2),125),("16",s.Integer(32)**F(2,5),4),
    ("17",2*s.sqrt(27)-s.sqrt(12),4*s.sqrt(3)),
    ("18",s.sqrt(16*x**2),4*s.Abs(x)),
    ("19",(a**3*b**2)**2/(a*b),a**5*b**3),
    ("20",(x+y)**2-x**2-y**2,2*x*y),
])
excluded("6.G1",[a**2],[0],a)
excluded("6.03",[y**2],[0],y)
excluded("6.04",[x**3],[0])
excluded("6.08",[x],[0])
check("6.06",2/s.sqrt(5),2*s.sqrt(5)/5,"rationalised exact value")
check("6.19",s.solve(a*b,a),[0],"factor restriction a at nonzero b")

rows(7,[
    ("R1",3*(x+4),3*x+12),("R2",x**2*x**3,x**5),("R3",(3*4,3+4),(12,7)),
    ("G1",(x-5)*(x+2),x**2-3*x-10),("G2",x**2-7*x+12,(x-3)*(x-4)),
    ("01",(x+4)*(x+3),x**2+7*x+12),
    ("02",(2*x-3)*(x+5),2*x**2+7*x-15),("03",8*x+12,4*(2*x+3)),
    ("04",15*x**3-10*x**2,5*x**2*(3*x-2)),
    ("05",x**2-49,(x-7)*(x+7)),("06",x**2+7*x+12,(x+3)*(x+4)),
    ("08",x**2+3*x,x*(x+3)),("10",(x+5)**2,x**2+10*x+25),
    ("11",(x-4)*(x+4),x**2-16),
    ("12",(x+2)*(x+5),x**2+7*x+10),
    ("13",(x+3)**2-x**2,6*x+9),("14",6*n+9,3*(2*n+3)),
    ("15",x**2-2*x-15,(x-5)*(x+3)),
    ("16",2*x**2+7*x+3,(2*x+1)*(x+3)),("17",3*x**2-27,3*(x-3)*(x+3)),
    ("18",(2*x**3+4*x-x**3+5,s.degree(x**3+4*x+5,x)),(x**3+4*x+5,3)),
    ("19",a*x+a*y+b*x+b*y,(a+b)*(x+y)),
    ("20",(n+1)**2-n**2,2*n+1),
])

rows(8,[
    ("R1",F(12,18),F(2,3)),("R2",x**2-9,(x-3)*(x+3)),
    ("R3",s.solve(3*x-2-7,x)[0],3),
    ("G1",(x**2-4)/(x+2),x-2),
    ("G2",2/(x-1)+1/(x+1),(3*x+1)/((x-1)*(x+1))),
    ("01",8*x/(12*x),F(2,3)),("02",(x**2-16)/(x-4),x+4),
    ("03",(x**2+5*x+6)/(x+2),x+3),("04",(3/x)*(x**2/6),x/2),
    ("05",1/x+2/x,3/x),("06",1/x+1/(x+2),(2*x+2)/(x*(x+2))),
    ("10",(x+5)/x,1+5/x),("12",(x**2+3*x)/x,x+3),
    ("13",F(120,15),8),
    ("18",(x/(x+1))/(x/(x-2)),(x-2)/(x+1)),
    ("19",3/(x-1)-2/(x+1),(x+5)/((x-1)*(x+1))),
    ("20",(x**2-4)/(x**2+x-6),(x+2)/(x+3)),
])
for suffix,denoms,values in [
    ("G1",[x+2],[-2]),("G2",[x-1,x+1],[-1,1]),
    ("01",[12*x],[0]),("02",[x-4],[4]),("03",[x+2],[-2]),
    ("04",[x,6],[0]),("05",[x],[0]),("06",[x,x+2],[0,-2]),
    ("18",[x+1,x-2,x],[-1,2,0]),("19",[x-1,x+1],[-1,1]),
    ("20",[x**2+x-6],[-3,2]),
]:
    excluded(f"8.{suffix}",denoms,values)
for suffix,expr,answer,banned in [
    ("11",1/(x-2)-x/(x-2),s.FiniteSet(1),(2,)),
    ("14",6000/x-750,s.FiniteSet(8),(0,)),
    ("15",3/(x+1)-2,s.FiniteSet(F(1,2)),(-1,)),
    ("16",2/(x-3)-x/(x-3),s.FiniteSet(2),(3,)),
    ("17",4/(x-2)-2/(x-2),s.S.EmptySet,(2,)),
]:
    roots(f"8.{suffix}",expr,answer,banned)

rows(9,[
    ("R1",s.solve(3*x+2-14,x)[0],4),("R2",2*(5-y),10-2*y),("R3",2*3-1,5),
    ("10",2*(2*x+3*y-7),4*x+6*y-14),
])
for suffix,eqs,pair in [
    ("G1",[y-2*x-1,x+y-10],(3,7)),
    ("G2",[3*x+2*y-16,x-2*y],(4,2)),
    ("01",[x+y-9,x-y-3],(6,3)),("02",[y-3*x+2,x+y-10],(3,7)),
    ("03",[2*x+y-8,x-y-1],(3,2)),("04",[3*x+2*y-12,x+2*y-8],(2,3)),
    ("05",[2*x+3*y-7,3*x-2*y-4],(2,1)),("06",[x+y-1,x-y-4],(F(5,2),-F(3,2))),
    ("11",[2*x+y-11,x-y-1],(4,3)),
    ("12",[x+y-10,500*x+800*y-6800],(4,6)),
    ("13",[x+y-25,x-y-7],(16,9)),("14",[2*x+2*y-30,x-y-3],(9,6)),
    ("17",[x/2+y-5,x-y-1],(4,3)),
    ("18",[F("0.2")*x+F("0.1")*y-F("1.1"),x-y-1],(4,3)),
    ("20",[2*(x+y)-14,3*x-y-9],(4,3)),
]:
    system(f"9.{suffix}",eqs,s.FiniteSet(pair))
system("9.15",[x+y-3,2*x+2*y-8],s.S.EmptySet)
system("9.16",[x-y-2,3*x-3*y-6],s.FiniteSet((y+2,y)))
check("9.19",[(i,j) for i in range(4) for j in range(4) if i+j==3 and 2*i+2*j==6],[(0,3),(1,2),(2,1),(3,0)])

rows(10,[
    ("R1",x**2-5*x+6,(x-2)*(x-3)),("R2",s.sqrt(20),2*s.sqrt(5)),
    ("R3",(x+3)**2,x**2+6*x+9),("07",0**2-4*0,0),
    ("08",s.sqrt(16),4),("14",s.solve((x+2)**2-x**2-28,x)[0],6),
    ("15",s.discriminant(3*x**2+2*x+1,x),-8),
])
for suffix,poly,answer in [
    ("G1",x**2+x-12,[-4,3]),("G2",x**2-4*x-1,[2-s.sqrt(5),2+s.sqrt(5)]),
    ("01",x**2-7*x+12,[3,4]),("02",x**2-9,[-3,3]),("03",x**2+5*x,[-5,0]),
    ("04",(x-1)**2-5,[1-s.sqrt(5),1+s.sqrt(5)]),
    ("05",x**2+4*x-1,[-2-s.sqrt(5),-2+s.sqrt(5)]),
    ("06",2*x**2-x-3,[-1,F(3,2)]),
    ("10",(x-2)*(x+3)-6,[-4,3]),("11",x**2+2*x-5,[-1-s.sqrt(6),-1+s.sqrt(6)]),
    ("12",x*(x+2)-24,[-6,4]),("13",x*(x+1)-56,[-8,7]),
    ("16",x**2-6*x+9,[3]),("17",3*x**2-12,[-2,2]),
    ("18",x**2-2*x-8,[-2,4]),("19",x**2+x-1,[(-1-s.sqrt(5))/2,(-1+s.sqrt(5))/2]),
    ("20",(x+1)**2-3*(x+1),[-1,2]),
]:
    roots(f"10.{suffix}",poly,s.FiniteSet(*answer))
roots("10.09",x**2+1,s.S.EmptySet)
roots("10.15",3*x**2+2*x+1,s.S.EmptySet)

rows(11,[
    ("R1",2**5,32),("R2",s.Integer(10)**-2,F("0.01")),
    ("G2",rounded(s.log(10)/s.log(2)),Decimal("3.322")),
    ("01",s.log(32,2),5),("02",s.solve(x-1-2,x)[0],3),
    ("03",s.log(64,4),3),("04",s.log(F("0.001"),10),-3),
    ("06",s.log(5,3)+s.log(2,3),s.log(10,3)),
    ("07",s.log(F(1,2),2),-1),("09",(s.log(2,2)+s.log(4,2)),3),
    ("10",2**6,64),("12",s.log(1600/F(200),2),3),
    ("13",s.log(F(4,64),F(1,2)),4),
    ("14",rounded(s.log(F("1.5"))/s.log(F("1.1"))),Decimal("4.254")),
    ("14",(10000*F("1.1")**4,10000*F("1.1")**5),(14641,F("16105.10"))),
    ("18",s.log(F(1,8),2),-3),
    ("19",rounded(s.log(12)/s.log(5)),Decimal("1.544")),
    ("20",(4**3,2**(3+3)),(64,64)),
])
roots("11.R3",x**2-2*x-8,s.FiniteSet(-2,4))
log_equation("11.G1",[x+2],[1],3,2,s.FiniteSet(7))
log_equation("11.05",[x+3],[1],2,4,s.FiniteSet(13))
log_equation("11.15",[x-1],[1],3,0,s.FiniteSet(2))
log_equation("11.16",[x,x-2],[1,1],2,3,s.FiniteSet(4))
log_equation("11.17",[x+1,x-1],[1,-1],2,1,s.FiniteSet(3))
check("11.11",s.log((-2)**2,2),2*s.log(abs(-2),2),"negative-input domain example")

rows(12,[
    ("R1",s.solve(3*x+2-20,x)[0],6),("R2",5*2**4,80),
    ("R3",(n+1)**2-n**2,2*n+1),
    ("G1",(12-3*(n-1),12-3*7),(15-3*n,-9)),
    ("G2",4*3**4,324),("01",5+9*3,32),
    ("02",20-4*(n-1),24-4*n),
    ("03",sum(2+3*i for i in range(15)),345),
    ("04",3*2**5,96),("05",(81*F(1,3)**(n-1)).subs(n,3),9),
    ("06",sum(5*2**i for i in range(4)),75),
    ("07",(5-5,F(5,5)),(0,1)),("10",2*3**4,162),
    ("11",sum([7]*5),5*7),
    ("12",(500+9*100,sum(500+100*i for i in range(10))),(1400,9500)),
    ("13",10000*F("1.05")**2,11025),
    ("14",(4*2**5,sum(4*2**i for i in range(6))),(128,252)),
    ("15",s.solve(5*x-1-74,x)[0],15),
    ("16",([2+5*i for i in range(4)],2+5*(n-1)),([2,7,12,17],5*n-3)),
    ("17",3*(-2)**3,-24),("18",2*a+2*b,2*(a+b)),
    ("19",sum(2*i+1 for i in range(1,5)),24),
    ("20",n*(1+(2*n-1))/2,n**2),
])

# Additional checks of example identities and representative model results.
examples = [
    (250*5,1250),(250*8,2000),(500+120*F("3.5"),920),
    (5*x+3-2*x+8,3*x+11),(-2*(3*x-4)+5*(x+1),-x+13),
    (F(1,2)*x+F(3,4)*x,F(5,4)*x),(3*5+5,20),
    (2*(9-3)+5,9+8),(6/F(3)+F(1,2),F(5,2)),
    (700*40,12000+400*40),(800+600*7,5000),
    ((3*x**2)**3,27*x**6),(s.sqrt(72),6*s.sqrt(2)),
    (s.sqrt(50)+s.sqrt(8),7*s.sqrt(2)),(s.Integer(16)**F(3,2),64),
    (s.Integer(27)**F(2,3),9),((x+3)*(x+2),x**2+5*x+6),
    ((2*x-1)*(x+4),2*x**2+7*x-4),
    (12*x**3-8*x**2,4*x**2*(3*x-2)),
    (x**2+6*x+9,(x+3)**2),(6*x**2+11*x+3,(3*x+1)*(2*x+3)),
    (2*x**2-18,2*(x-3)*(x+3)),
    ((x**2-1)/x*x/(x+1),x-1),
    (2/x-3/(x+1),(2-x)/(x*(x+1))),
    (2/(F(5,3)-1),3),(500*6+800*4,6200),
    (2*4+3,11),(4-3,1),(300*6+500*6,4800),
    (x**2+6*x+2,(x+3)**2-7),
    (x**2+3*x,(x+F(3,2))**2-F(9,4)),
    (s.discriminant(x**2+4*x+4,x),0),(5*(5+3),40),
    (rounded(s.log(7)/s.log(3)),Decimal("1.771")),
    (rounded(s.log(F("1.5"))/s.log(F("1.05"))),Decimal("8.310")),
    (7+4*(20-1),83),(20*(7+83)//2,900),(5000*F("1.1")**3,6655),
    (sum(3*2**i for i in range(5)),93),
    ((4+(4-1)*(4-2)*(4-3)),10),
    ((2*a+1)+(2*b+1),2*(a+b+1)),
    (3/s.sqrt(2),3*s.sqrt(2)/2),
]
for actual,expected in examples:
    assert equivalent(actual,expected),(actual,expected)

# Verify finite-sum formulas against direct addition, including special cases.
sequence_checks = 0
for length in range(1,13):
    for first in [-3,0,2,5]:
        for difference in [-2,0,3]:
            direct=sum(first+i*difference for i in range(length))
            formula=F(length,2)*(2*first+(length-1)*difference)
            assert equivalent(direct,formula)
            sequence_checks += 1
        for ratio in [-2,F(1,2),0,1,3]:
            values=[first]
            for i in range(1,length):
                values.append(values[-1]*ratio)
            formula=length*first if ratio==1 else first*(1-ratio**length)/(1-ratio)
            assert equivalent(sum(values),formula)
            sequence_checks += 1

report = {
    "chapters":len(sources),
    "question_solution_pairs":len(labels),
    "indexed_checks":len(checks),
    "distinct_question_labels_checked":len({item["label"] for item in checks}),
    "additional_worked_example_checks":len(examples),
    "finite_sequence_formula_checks":sequence_checks,
    "all_checks_passed":True,
    "limits":"These tests verify recorded results, identities, domains, and solution sets; they do not automatically prove every printed sentence or pedagogical choice.",
    "source_sha256":{name:hashlib.sha256(text.encode()).hexdigest() for name,text in sources.items()},
}
(ROOT/"mathematics-audit.json").write_text(json.dumps(report,indent=2))
print(json.dumps({key:value for key,value in report.items() if key!="source_sha256"},indent=2))
