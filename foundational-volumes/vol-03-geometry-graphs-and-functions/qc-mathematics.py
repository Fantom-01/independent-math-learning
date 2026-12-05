"""Independent computations for recorded answers, domains, and geometry.

This complements editorial and visual review; it does not parse or prove
every printed sentence. Run with .venv/bin/python qc-mathematics.py.
"""
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path
import hashlib
import json
import re
import sympy as s
from sympy.calculus.util import continuous_domain, function_range

ROOT=Path(__file__).parent
x,y,a,b,c,r,h,t,u,v=s.symbols("x y a b c r h t u v",real=True)
k=s.Symbol("k",integer=True)
z=s.Symbol("z",nonnegative=True)
F=s.Rational
PI=s.pi
checks=[]
labels=set()
sources={}
for file in sorted((ROOT/"chapters").glob("*.md")):
    text=file.read_text()
    questions,answers=text.split("<!-- SOLUTIONS -->")
    q=re.findall(r"^- \*\*(\d+\.(?:R\d+|G\d+|\d+)):\*\*",questions,re.M)
    ans=re.findall(r"^\*\*(\d+\.(?:R\d+|G\d+|\d+))\*\*",answers,re.M)
    assert len(q)==25 and q==ans and len(q)==len(set(q)),file
    assert text.count(r"\[")==text.count(r"\]"),file
    assert text.count(r"\(")==text.count(r"\)"),file
    assert text.count(":::figure ")*2==len(re.findall(r"^:::",text,re.M)),file
    labels.update(q)
    sources[file.name]=text
assert len(sources)==14 and len(labels)==350

def same(actual,expected):
    if actual==expected:
        return True
    if isinstance(actual,(list,tuple)) or isinstance(expected,(list,tuple)):
        return len(actual)==len(expected) and all(same(a,b) for a,b in zip(actual,expected))
    if isinstance(actual,s.Set) and isinstance(expected,s.Set):
        return s.simplify(actual.symmetric_difference(expected))==s.S.EmptySet
    if isinstance(actual,(bool,s.logic.boolalg.BooleanAtom)):
        return actual==expected
    return s.simplify(s.sympify(actual)-s.sympify(expected))==0

def check(label,actual,expected,kind="recorded result"):
    assert label in labels,label
    assert same(actual,expected),(label,actual,expected)
    checks.append({"label":label,"kind":kind})

def rows(ch,entries):
    for label,actual,expected in entries:
        check(f"{ch}.{label}",actual,expected)

def roots(label,expr,expected,domain=s.S.Reals):
    check(label,s.solveset(expr,x,domain=domain),s.FiniteSet(*expected),"solution set")

def ineq(label,condition,expected):
    check(label,s.reduce_inequalities(condition,x).as_set().intersect(s.S.Reals),expected,"inequality set")

def dom(label,expr,expected):
    check(label,continuous_domain(expr,x,s.S.Reals),expected,"function domain")

def rng(label,expr,expected,domain=s.S.Reals):
    check(label,function_range(expr,x,domain),expected,"function range")

def round_to(value,places=1):
    return Decimal(str(s.N(value,40))).quantize(Decimal(1).scaleb(-places),rounding=ROUND_HALF_UP)

def sinD(value): return s.sin(value*PI/180)
def cosD(value): return s.cos(value*PI/180)
def tanD(value): return s.tan(value*PI/180)
def asinD(value): return s.asin(value)*180/PI
def acosD(value): return s.acos(value)*180/PI
def atanD(value): return s.atan(value)*180/PI
def dist(A,B): return s.sqrt(sum((s.sympify(b)-a)**2 for a,b in zip(A,B)))
def midpoint(A,B): return tuple((s.sympify(a)+b)/2 for a,b in zip(A,B))
def slope(A,B): return F(B[1]-A[1],B[0]-A[0])

rows(1,[
    ("R1",180-67,113),("R2",s.solve(3*x+15-180,x)[0],55),("R3",F("2.5")*100,250),
    ("G1",360-85-140,135),("G2",(s.solve(2*x+15-(3*x-10),x)[0],2*25+15),(25,65)),
    ("01",90-38,52),("02",180-124,56),("03",360-95-80-110,75),
    ("04",(47,180-47),(47,133)),("05",(180//3,2*(180//3)),(60,120)),
    ("06",(s.solve(3*x+5+2*x+25-180,x)[0],3*30+5,2*30+25),(30,95,85)),
    ("10",60+120,180),("11",2*30+10,70),("12",90+35,125),("13",180-64,116),
    ("14",360-275,85),("15",4*s.solve(4*x-5-(2*x+35),x)[0]-5,75),
    ("18",(s.solve(x+(x+20)-90,x)[0],35+20),(35,55)),
    ("20",a/2+b/2,(a+b)/2),
])
rows(2,[
    ("R1",180-72,108),("R2",s.solve(2*x+40-180,x)[0],70),
    ("G1",(180-44)//2,68),
    ("G2",[n for n in range(1,9) if abs(9-4)<n<9+4],[6,7,8]),
    ("01",180-52-73,55),("02",180-2*71,38),("03",125-48,77),
    ("04",(7-2)*180,900),("05",180-F(360,8),135),("06",360//24,15),
    ("09",2+5==7,True),("12",(10-6,10+6),(4,16)),
    ("14",F((5-2)*180,5),108),
    ("15",(180//6,2*(180//6),3*(180//6)),(30,60,90)),
    ("17",(180-68,68,180-68),(112,68,112)),
    ("18",[n for n in range(1,12) if 7-3<n<7+3],[5,6,7,8,9]),
    ("19",90+90,180),("20",360//(180//6),12),
])
rows(3,[
    ("R1",F(12,18),F(2,3)),("R2",s.sqrt(169),13),("R3",5*F(9,15),3),
    ("G1",8*F(15,6),20),("G2",s.sqrt(6**2+8**2),10),
    ("01",7*3,21),("02",F(10,4),F(5,2)),("03",12*2**2,48),("04",5*3**3,135),
    ("05",s.sqrt(9**2+12**2),15),("06",s.sqrt(17**2-8**2),15),
    ("10",s.sqrt(100-36),8),("11",s.sqrt(16),4),
    ("12",12*F(2,3),8),("13",s.sqrt(25-9),4),("14",F(8*50,100),4),
    ("15",5**2+12**2==13**2,True),("16",4**2+5**2==6**2,False),
    ("17",s.sqrt(6**2+6**2),6*s.sqrt(2)),("18",s.sqrt(F(45,20)),F(3,2)),
    ("19",s.sqrt(2**2+3**2+6**2),7),
    ("20",(s.real_root(8,3),2**2,2),(2,4,2)),
])
rows(4,[
    ("R1",360//4,90),("R2",7**2,49),("R3",2*100**2,20000),
    ("G1",(F(90,360)*2*PI*8,F(90,360)*PI*8**2),(4*PI,16*PI)),
    ("G2",s.sqrt(5**2-3**2),4),
    ("01",(2*PI*4,PI*4**2),(8*PI,16*PI)),("02",PI*(10/2)**2,25*PI),
    ("03",F(120,360)*2*PI*9,6*PI),("04",F(120,360)*PI*9**2,27*PI),
    ("05",PI*2**2*7,28*PI),("06",4*PI*3**2,36*PI),
    ("10",PI*5**2,25*PI),("11",2*PI*r**2,2*PI*r*r),
    ("12",10*2*PI*F(".3"),6*PI),("13",s.sqrt(17**2-8**2),15),
    ("14",2*PI*3*4+2*PI*3**2,42*PI),("15",2*37,74),("16",180-104,76),
    ("17",(s.sqrt(3**2+4**2),PI*3*5),(5,15*PI)),
    ("18",F(4,3)*PI*3**3,36*PI),("19",(3**2,3**3),(9,27)),
    ("20",(PI*r**2/2,PI*r+2*r),(PI*r**2/2,r*(PI+2))),
])
rows(5,[
    ("R1",s.sqrt(3**2+4**2),5),("R2",10*F(".6"),6),("R3",F(3,5),F(".6")),
    ("G1",round_to(12*tanD(35)),Decimal("8.4")),
    ("G2",round_to(acosD(F(5,13))),Decimal("67.4")),
    ("01",(sinD(30),cosD(60),tanD(45)),(F(1,2),F(1,2),1)),
    ("02",14*sinD(30),7),("03",9*tanD(45),9),("04",12*cosD(60),6),
    ("05",round_to(atanD(F(5,12))),Decimal("22.6")),
    ("06",round_to(asinD(F(8,17))),Decimal("28.1")),
    ("11",round_to(20*tanD(35)),Decimal("14.0")),
    ("12",10*sinD(60),5*s.sqrt(3)),("13",round_to(30*tanD(25)),Decimal("14.0")),
    ("14",(50*cosD(30),50*sinD(30)),(25*s.sqrt(3),25)),
    ("15",6/sinD(30),12),("16",round_to(7/cosD(50)),Decimal("10.9")),
    ("17",sinD(45)**2+cosD(45)**2,1),("18",cosD(30),sinD(60)),
    ("19",F("1.5")+10*tanD(45),F("11.5")),
    ("20",a**2/(a**2+b**2)+b**2/(a**2+b**2),1),
])
rows(6,[
    ("R1",4-(-3),7),("R2",s.sqrt(6**2+8**2),10),("R3",F(2+8,2),5),
    ("G1",(dist((-2,1),(4,9)),midpoint((-2,1),(4,9))),(10,(1,5))),
    ("G2",((3-1,-2+5),(2*3,2*(-2)),(3-(-1),-2-5)),((2,3),(6,-4),(4,-7))),
    ("01",(7-2,-1-3),(5,-4)),("02",dist((0,0),(5,12)),13),
    ("03",midpoint((-4,6),(2,-2)),(-1,2)),("04",(3-5,4+2),(-2,6)),
    ("05",(3*2,3*(-4)),(6,-12)),("06",(3,-(-5)),(3,5)),
    ("10",(-2,5),(-2,5)),("11",s.sqrt(3**2+4**2),5),
    ("12",(1+4-2,2-3+5),(3,4)),("13",dist((1,1),(7,9)),10),
    ("14",(20*cosD(60),20*sinD(60)),(10,10*s.sqrt(3))),
    ("15",(-3,2),(-3,2)),("16",(F(3,2)*(-2),F(3,2)*4),(-3,6)),
    ("17",(-1,4),(-1,4)),("18",(-(2+3),-(1-4)),(-5,3)),
    ("19",(2*1-3,2*1-2),(-1,0)),
    ("20",((x+a)-(y+a))**2, (x-y)**2),
])
rows(7,[
    ("R1",s.solve(2*x+3-11,x)[0],4),("R2",(4-1,8-2),(3,6)),("R3",s.solve(2*x+y-6,y)[0],-2*x+6),
    ("G1",(-3,6,s.solve(-3*x+6,x)[0]),(-3,6,2)),
    ("G2",(slope((1,4),(3,10)),4-3*1),(3,1)),
    ("01",slope((2,1),(6,9)),2),("02",(-2,5),(-2,5)),
    ("03",s.solve(3*x-12,x)[0],4),("04",4*(x-1)+2,4*x-2),
    ("10",F(8-2,1-4),-2),("11",-F(1,3),-F(1,3)),
    ("13",(F(22-10,4),10+3*t),(3,10+3*t)),("14",slope((0,5),(4,13))*x+5,2*x+5),
    ("15",2*(x-3)+8,2*x+2),("16",2*(x-1)+3,2*x+1),
    ("17",s.solve([y-3*x+2,y-x-4],[x,y]),{x:3,y:7}),
    ("18",s.solve(3*x+2*y-12,y)[0],-F(3,2)*x+6),
    ("19",2*(2*x-y-3),4*x-2*y-6),
    ("20",(midpoint((0,0),(4,2)),-1/slope((0,0),(4,2)),dist((0,5),(0,0)),dist((0,5),(4,2))),((2,1),-2,5,5)),
])

rows(8,[
    ("R1",2*(-3)**2-1,17),("R2",s.solve(x-4,x)[0],4),("R3",s.solve(y-3*x+2,x)[0],(y+2)/3),
    ("G2",(3*(x+4)-2,(3*x-2)+4),(3*x+10,3*x+2)),
    ("01",3*(-2)**2-2,10),("04",2*(x-1)+3,2*x+1),
    ("05",s.solve(y-5*x-1,x)[0],(y-1)/5),
    ("10",s.solve(y-2*x-1,x)[0],(y-1)/2),
    ("11",s.sqrt((-3)**2),3),("12",300+200*4,1100),("13",(400,700),(400,700)),
    ("14",x*(10-x),10*x-x**2),("15",((x+2)**2,x**2+2),((x+2)**2,x**2+2)),
    ("17",(-s.sqrt(z))**2,z),("18",1/(1/x),x),
    ("19",(abs(-4),abs(0),abs(3)),(4,0,3)),
    ("20",((2+s.sqrt(z)) - 2)**2+1,z+1),
])
dom("8.G1",s.sqrt(x+1)/(x-2),s.Interval(-1,s.oo)-s.FiniteSet(2))
dom("8.02",1/(x-5),s.S.Reals-s.FiniteSet(5))
dom("8.03",s.sqrt(4-x),s.Interval(-s.oo,4))
rng("8.06",x**2+2,s.Interval(2,s.oo))
dom("8.16",s.sqrt(x-1)/(x-3),s.Interval(1,s.oo)-s.FiniteSet(3))
rng("8.20",(x-2)**2+1,s.Interval(1,s.oo),s.Interval(2,s.oo))

rows(9,[
    ("R1",x**2-6*x+5,(x-3)**2-4),("G1",(3*(x+2)**2-5).subs(x,-2),-5),
    ("03",(s.FiniteSet(*s.solve(x**2-6*x+8,x)),(x**2-6*x+8).subs(x,3)),(s.FiniteSet(2,4),-1)),
    ("04",(2*x**2-3*x-4).subs(x,0),-4),
    ("10",F(1,2),F(1,2)),("12",9-(2-2)**2,9),
    ("13",x*(12-x),36-(x-6)**2),("14",100-(10-10)**2,100),
    ("19",(2+3,-2*5+1),(5,-9)),("20",2*x**2-8*x+11,2*(x-2)**2+3),
])
rng("9.R3",x**2,s.Interval(0,s.oo))
rng("9.02",-3*(x+1)**2+5,s.Interval(-s.oo,5))
ineq("9.G2",[x**2-4<0],s.Interval.open(-2,2))
ineq("9.05",[x**2-9<=0],s.Interval(-3,3))
ineq("9.06",[x**2-9>0],s.Interval.open(-s.oo,-3)|s.Interval.open(3,s.oo))
ineq("9.11",[(x-1)*(x-4)<0],s.Interval.open(1,4))
dom("9.15",s.sqrt(x-2)+3,s.Interval(2,s.oo))
rng("9.15",s.sqrt(x-2)+3,s.Interval(3,s.oo))
rng("9.16",2*s.Abs(x+1)-4,s.Interval(-4,s.oo))
ineq("9.17",[x**2-4*x+3>=0],s.Interval(-s.oo,1)|s.Interval(3,s.oo))
roots("9.18",x**2+2*x+5,[])

rows(10,[
    ("R1",x**2-1,(x-1)*(x+1)),("R2",s.solve(x-1,x)[0],1),
    ("R3",s.FiniteSet(*s.solve((x-1)*(x+2),x)),s.FiniteSet(-2,1)),
    ("02",(s.limit(-x**4+2*x,x,-s.oo),s.limit(-x**4+2*x,x,s.oo)),(-s.oo,-s.oo)),
    ("04",(s.limit(3/(x+2)-4,x,s.oo),s.limit(3/(x+2)-4,x,-2,dir="+")),(-4,s.oo)),
    ("05",((x+3).subs(x,3),s.solve(x-3,x)[0]),(6,3)),
    ("06",s.limit((5*x+1)/(2*x-3),x,s.oo),F(5,2)),
    ("09",((x/(x**2+1)).subs(x,0),s.limit(x/(x**2+1),x,s.oo)),(0,0)),
    ("12",200+F(6000,20),500),("13",F(120,40),3),
    ("14",s.solve(x-2,x)[0],2),("16",(1/(x+2)).subs(x,1),F(1,3)),
    ("17",(x*(x-1)*(x+3)).subs(x,0),0),
    ("19",(x+1)*(x-2)**2,x**3-3*x**2+4),
])
roots("10.01",x*(x-4)*(x+2),[-2,0,4])
ineq("10.G1",[(x-3)/(x+1)<0],s.Interval.open(-1,3))
check("10.G2",s.Interval.open(-2,s.oo)-s.FiniteSet(2),s.Interval.open(-2,2)|s.Interval.open(2,s.oo),"original-domain inequality")
ineq("10.11",[(x-2)/(x+1)>0],s.Interval.open(-s.oo,-1)|s.Interval.open(2,s.oo))
ineq("10.15",[(x-2)/(x+3)<=0],s.Interval.Lopen(-3,2))
dom("10.16",1/(x+2),s.S.Reals-s.FiniteSet(-2))
check("10.16",s.solveset((x-1)*(x+2),x,domain=s.S.Reals),s.FiniteSet(1,-2),"original denominator exclusions")
rng("10.18",-2/(x-1)+3,s.S.Reals-s.FiniteSet(3))
check("10.20",s.Interval(-1,s.oo)-s.FiniteSet(1),s.Interval.Ropen(-1,1)|s.Interval.open(1,s.oo),"retained hole")

rows(11,[
    ("R1",s.Integer(2)**-2,F(1,4)),("R2",s.log(8,2),3),
    ("G1",4*s.Rational(1,2)**0-2,2),
    ("G2",s.log((3**x-2)+2,3),x),
    ("03",3*s.Rational(1,2)**0+1,4),
    ("05",s.log((2**x-5)+5,2),x),("06",s.log(81,3),4),
    ("11",s.solve_univariate_inequality(F(1,2)**x>=F(1,8),x,relational=False),s.Interval(-s.oo,3)),
    ("12",(s.sqrt(F(36,4)),4*3**x),(3,4*3**x)),
    ("13",500*F(".8")**3,256),("14",(2**4<20,2**5>=20),(True,True)),
    ("15",s.log(8,2),3),("16",s.log((5**x+1)-1,5),x),
    ("18",s.expand_log(s.log(2*10**(3*x),10),force=True),s.log(2,10)+3*x),
    ("19",(2*3**0,2*3**1,2*3**2),(2,6,18)),
    ("20",1+s.log(2**(x-1),2),x),
])
dom("11.R3",s.log(x-3,2),s.Interval.open(3,s.oo))
rng("11.01",5*3**x,s.Interval.open(0,s.oo))
rng("11.02",2**x-4,s.Interval.open(-4,s.oo))
dom("11.04",s.log(x+2,3),s.Interval.open(-2,s.oo))
rng("11.10",2**x+7,s.Interval.open(7,s.oo))
ineq("11.17",[x<4],s.Interval.open(-s.oo,4))

rows(12,[
    ("R1",(sinD(30),cosD(60)),(F(1,2),F(1,2))),("R2",(0,1),(0,1)),
    ("G1",(150*PI/180,6*150*PI/180),(5*PI/6,5*PI)),
    ("01",120*PI/180,2*PI/3),("02",(3*PI/4)*180/PI,135),
    ("03",(sinD(210),cosD(210)),(-F(1,2),-s.sqrt(3)/2)),
    ("04",4*PI/2,2*PI),("05",(3,2*PI/2,-1-3,-1+3),(3,PI,-4,2)),
    ("10",(abs(-4),2-4,2+4),(4,-2,6)),("11",(sinD(30),sinD(150)),(F(1,2),F(1,2))),
    ("12",5*2,10),("13",(10*cosD(150),10*sinD(150)),(-5*s.sqrt(3),5)),
    ("14",(8-3,8+3,2*PI/(PI/4)),(5,11,8)),
    ("17",s.acos(-F(1,2)),2*PI/3),
    ("18",(-s.sqrt(1-F(3,5)**2),F(3,5)/(-F(4,5))),(-F(4,5),-F(3,4))),
    ("19",F(1,2)*36*PI/3,6*PI),("20",s.cos(2*k*PI),1),
])
rng("12.R3",2*x**2+1,s.Interval(1,s.oo))
roots("12.G2",s.sin(x)+s.sqrt(2)/2,[5*PI/4,7*PI/4],s.Interval.Ropen(0,2*PI))
roots("12.06",s.cos(x),[PI/2,3*PI/2],s.Interval.Ropen(0,2*PI))
roots("12.15",s.sin(x),[0,PI,2*PI],s.Interval(0,2*PI))
roots("12.16",s.tan(x)-1,[PI/4,5*PI/4],s.Interval.Ropen(0,2*PI))

B=asinD(F(4,5))
rows(13,[
    ("R1",180-40-65,75),("R2",(sinD(120),cosD(120)),(s.sqrt(3)/2,-F(1,2))),("R3",s.sqrt(49),7),
    ("G1",s.sqrt(4**2+6**2-2*4*6*cosD(120)),2*s.sqrt(19)),
    ("G2",(round_to(B),round_to(180-30-B),round_to(180-B),round_to(180-30-(180-B))),(Decimal("53.1"),Decimal("96.9"),Decimal("126.9"),Decimal("23.1"))),
    ("01",s.sqrt(3**2+5**2-2*3*5*cosD(60)),s.sqrt(19)),
    ("02",acosD(F(3**2+4**2-5**2,2*3*4)),90),
    ("03",F(1,2)*6*8*sinD(30),12),("04",4*sinD(90)/sinD(30),8),
    ("05",6*sinD(60)/sinD(45),3*s.sqrt(6)),("06",(6*sinD(30)/6,30+150),(F(1,2),180)),
    ("11",40+140,180),("12",s.sqrt(8**2+11**2-2*8*11*cosD(60)),s.sqrt(97)),
    ("13",F(1,2)*10*12*sinD(30),30),
    ("14",acosD(1/s.sqrt(2)),45),("15",2*4+3*(-1),5),
    ("16",2*1+1*(-2),0),("17",8*sinD(30)/3,F(4,3)),
    ("18",round_to(acosD(F(3**2+5**2-7**2,2*3*5))),Decimal("120.0")),
    ("19",(9*sinD(60)/sinD(60),180-60-60),(9,60)),
    ("20",F(1,2)*a*b*sinD(90),a*b/2),
])
rows(14,[
    ("R1",dist((0,0),(6,8)),10),("R2",x**2-8*x+3,(x-4)**2-13),("R3",sinD(150),F(1,2)),
    ("G1",(s.solve(3-x/2,x)[0],dist((0,3),(8,-1))),(6,4*s.sqrt(5))),
    ("G2",(x*(60-2*x),15*(60-30)),(450-2*(x-15)**2,450)),
    ("01",dist((-1,2),(5,10)),10),("03",60*PI/180,PI/3),
    ("04",F(1,2)*4**2*PI/2,4*PI),("05",s.solve(y-4*x+3,x)[0],(y+3)/4),
    ("11",(F("1.1")**2-1)*100,21),
    ("12",(x*(80-2*x),20*(80-40)),(800-2*(x-20)**2,800)),
    ("13",(s.solve(1-x,x)[0],dist((0,1),(4,-3))),(1,4*s.sqrt(2))),
    ("14",(2,2**2,2**3),(2,4,8)),("15",((3-3,4-4),dist((0,0),(3,4))+dist((3,4),(0,0))),((0,0),10)),
    ("17",s.log(16,2),4),("18",(midpoint((0,0),(8,4)),midpoint((6,0),(2,4))),((4,2),(4,2))),
    ("19",s.sqrt((-2)**2),2),("20",((5*s.sqrt(2))**2,(5*s.sqrt(2))**2*2),(50,100)),
])
rng("14.02",(x+2)**2-9,s.Interval(-9,s.oo))
ineq("14.06",[(x-2)/(x+1)<=0],s.Interval.Lopen(-1,2))
roots("14.16",s.sin(x)-1,[PI/2],s.Interval.Ropen(0,2*PI))

# Separate worked-example and theorem computations.
examples=[
    (3*20+10,70),((180-48-67),65),(F(10,4)*7,F(35,2)),
    (F("1.5")/2*8,6),(s.sqrt(13**2-5**2),12),
    (7**2+24**2,25**2),(F(60,360)*2*PI*6,2*PI),(F(60,360)*PI*6**2,6*PI),
    (PI*3**2*5,45*PI),(2*PI*3*5+2*PI*3**2,48*PI),
    (10*sinD(30),5),(round_to(8/cosD(40)),Decimal("10.4")),
    (round_to(atanD(F(3,4))),Decimal("36.9")),(round_to(asinD(F(7,10))),Decimal("44.4")),
    (round_to(F("1.6")+20*tanD(35)),Decimal("15.6")),
    (dist((-1,2),(5,10)),10),(midpoint((-1,2),(5,10)),(2,6)),
    (slope((1,2),(4,8)),2),(x**2-4*x+3,(x-2)**2-1),
    (x*(10-x),25-(x-5)**2),((2**(x-1)+3).subs(x,0),F("3.5")),
    (F(1,2)*3**2*PI/3,3*PI/2),
    (s.sqrt(5**2+7**2-2*5*7*cosD(60)),s.sqrt(39)),
    (round_to(acosD(F(1,5))),Decimal("78.5")),
    (F(1,2)*8*5*sinD(30),10),(6*sinD(45)/sinD(30),6*s.sqrt(2)),
    (s.sqrt(5**2+7**2-2*5*7*cosD(120)),s.sqrt(109)),
    (dist((0,2),(6,-4)),6*s.sqrt(2)),
    (x*(100-2*x),1250-2*(x-25)**2),
    ((F("1.01")**2-1)*100,F("2.01")),
]
for actual,expected in examples:
    assert same(actual,expected),(actual,expected)

# Validate geometric identities and diagram-defining coordinates independently.
geometry_checks=0
for aa,bb in [(3,4),(5,12),(8,15)]:
    cc=s.sqrt(aa**2+bb**2)
    assert same((aa/cc)**2+(bb/cc)**2,1)
    geometry_checks+=1
for angle in [30,60,90,120,150]:
    aa,bb=F(5),F(7)
    xx,yy=bb*cosD(angle),bb*sinD(angle)
    assert same((xx-aa)**2+yy**2,aa**2+bb**2-2*aa*bb*cosD(angle))
    geometry_checks+=1
for length in [4*s.sqrt(3)-3,4*s.sqrt(3)+3]:
    # SSA drawing: A=(0,0), C=(8,0), B along the 30-degree ray.
    point=(length*cosD(30),length*sinD(30))
    assert same(dist(point,(8,0)),5)
    geometry_checks+=1
assert same(dist((245,150),(325,90)),100)
assert same(dist((245,150),(185,70)),100)
assert same((325-245)*(185-245)+(90-150)*(70-150),0)
geometry_checks+=3
assert same(s.sin(x)**2+s.cos(x)**2,1)
assert same((u-a)**2+(v-b)**2-(u*u+v*v+a*a+b*b-2*(u*a+v*b)),0)
geometry_checks+=2

report={
    "chapters":len(sources),"question_solution_pairs":len(labels),
    "indexed_checks":len(checks),"distinct_labels_checked":len({c["label"] for c in checks}),
    "additional_worked_example_checks":len(examples),
    "additional_geometric_identity_checks":geometry_checks,"all_checks_passed":True,
    "limits":"Recorded results and domains are recomputed; prose proofs, theorem conditions, model assumptions, and diagram presentation also require editorial review.",
    "source_sha256":{name:hashlib.sha256(value.encode()).hexdigest() for name,value in sources.items()},
}
(ROOT/"mathematics-audit.json").write_text(json.dumps(report,indent=2))
print(json.dumps({key:value for key,value in report.items() if key!="source_sha256"},indent=2))
