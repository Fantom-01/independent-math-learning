# Quick Reference

## Language and notation

| Term or symbol | Meaning |
|---|---|
| \(\angle ABC\) | Angle with vertex B |
| \(AB\) | Segment or its length, as context specifies |
| \(\parallel,\ \perp\) | Parallel; perpendicular |
| Congruent | Same shape and size under rigid movement |
| Similar | Same shape, with corresponding lengths in a common ratio |
| Hypotenuse | Side opposite a right triangle's right angle |
| Radius, diameter | Centre-to-circle distance r; full width \(2r\) through the centre |
| Tangent | Line meeting a circle at one point; perpendicular to the radius there |
| Cyclic quadrilateral | Quadrilateral whose vertices lie on one circle |
| Radian | Angle whose subtended arc equals the radius |
| \(\pi\) | Exact circumference-to-diameter ratio, approximately 3.14159 |
| \((x,y)\) | Ordered coordinates or vector components, according to context |
| \(\lVert\mathbf v\rVert\) | Vector magnitude |
| \(\mathbf u\cdot\mathbf v\) | Dot product |
| Gradient | Change in y divided by change in x, when the latter is nonzero |
| Domain | Permitted inputs of a function |
| Codomain | Specified target set containing a function's outputs |
| Range | Outputs actually attained |
| \(f\circ g\) | Composition: apply g, then f |
| \(f^{-1}\) | Inverse function, when defined; not a reciprocal |
| One-to-one | Different inputs always have different outputs |
| Asymptote | Line approached in the stated unbounded or near-input behaviour |
| Hole | Removed finite point in a graph due to an original domain exclusion |
| Multiplicity | Number of copies of a root's factor in a polynomial |
| Period | Input increment repeating a function |
| Amplitude | Distance from the midline to a sinusoid's extreme |
| \(\mathbb R\) | Real numbers |
| \([a,b],\ (a,b)\) | Interval including both endpoints; interval excluding both |
| \([a,b),\ (a,b]\) | Include only the left; include only the right endpoint |

Parentheses also denote ordered pairs; context distinguishes a point from an interval. Variables are real unless restricted. Ordinary shape lengths are positive. No printed diagram should be measured for an exact answer unless the question asks for measurement.

## Angles, triangles, and scale

| Fact | Conditions or reminder |
|---|---|
| Angles around a point sum to \(360^\circ\) | A full turn without overlap |
| Angles on a straight line sum to \(180^\circ\) | Adjacent pair forming a straight angle |
| Vertically opposite angles equal | Two intersecting lines |
| Corresponding / alternate interior angles equal | Parallel lines and a transversal |
| Co-interior angles sum to \(180^\circ\) | Parallel lines and a transversal |
| Triangle angles sum to \(180^\circ\) | Nondegenerate flat-plane triangle |
| Polygon interior sum \((n-2)180^\circ\) | Convex n-sided polygon, \(n\ge3\) |
| Regular polygon exterior angle \(360^\circ/n\) | Same turn at every vertex |
| Length, area, volume factors \(k,k^2,k^3\) | Similar figures or solids; \(k>0\) |
| \(a^2+b^2=c^2\) | Right triangle; c is hypotenuse |

Triangle congruence: SSS, SAS with included angle, ASA/AAS, or RHS. AAA gives similarity, not size. SSA needs ambiguity checks.

## Measurement formulas

| Quantity | Formula |
|---|---|
| Circle circumference and disc area | \(2\pi r,\ \pi r^2\) |
| Arc and sector, degree angle \(\theta\) | \(s=(\theta/360)2\pi r,\ K=(\theta/360)\pi r^2\) |
| Arc and sector, radian angle \(\theta\) | \(s=r\theta,\ K=r^2\theta/2\) |
| Cylinder volume | \(\pi r^2h\) |
| Cylinder curved area | \(2\pi rh\) |
| Closed cylinder total area | \(2\pi rh+2\pi r^2\) |
| Right cone volume | \(\pi r^2h/3\) |
| Right cone curved area | \(\pi rl\), with \(l=\sqrt{r^2+h^2}\) |
| Sphere volume and surface area | \(4\pi r^3/3,\ 4\pi r^2\) |

Ordinary sector formulas use an angle between zero and a full turn; add radial edges for a sector perimeter. Include a cone's base only when required. Length units, square units, and cubic units are not interchangeable.

## Coordinates and lines

| Quantity | Formula or rule |
|---|---|
| Displacement A to B | \((x_2-x_1,y_2-y_1)\) |
| Distance | \(\sqrt{(x_2-x_1)^2+(y_2-y_1)^2}\) |
| Midpoint | \(((x_1+x_2)/2,(y_1+y_2)/2)\) |
| Magnitude of \((a,b)\) | \(\sqrt{a^2+b^2}\) |
| Gradient | \((y_2-y_1)/(x_2-x_1)\), \(x_2\ne x_1\) |
| Nonvertical line | \(y=mx+c\) |
| Point-gradient form | \(y-y_1=m(x-x_1)\) |
| Vertical line | \(x=k\), undefined gradient |
| Perpendicular finite gradients | \(m_1m_2=-1\); handle horizontal/vertical separately |
| Dot product in two dimensions | \(u_1v_1+u_2v_2\) |
| Angle between nonzero vectors | \(\cos\theta=(\mathbf u\cdot\mathbf v)/(\lVert\mathbf u\rVert\lVert\mathbf v\rVert)\) |

Use compatible units for Euclidean distance. A zero vector has no direction.

## Functions and transformations

For a point \((u,v)\) on \(y=f(x)\), the graph \(y=af(b(x-h))+k\), with \(a,b\ne0\), has corresponding point:

\[
(h+u/b,\ k+av).
\]

Domain rules: denominator nonzero, real square-root argument nonnegative, log argument positive. A composition must have every intermediate stage defined. An inverse function requires one-to-one behaviour on the chosen domain.

Quadratic \(a(x-h)^2+k\): vertex \((h,k)\); minimum k if \(a>0\), maximum k if \(a<0\). Retain physical domain restrictions.

Reciprocal \(a/(x-h)+k\), \(a\ne0\): domain \(x\ne h\), range \(y\ne k\), vertical asymptote \(x=h\), horizontal asymptote \(y=k\).

Exponential \(b^x\), \(b>0,b\ne1\): domain all real, range positive, horizontal asymptote zero. Logarithm \(\log_bx\): domain positive, range all real, vertical asymptote zero.

## Trigonometry

| Relationship | Conditions or reminder |
|---|---|
| \(\sin\theta=o/c,\ \cos\theta=a/c,\ \tan\theta=o/a\) | Right triangle; c hypotenuse, o opposite, a adjacent to the acute angle |
| \(180^\circ=\pi\) radians | Convert before mixing angle units |
| Unit-circle point | \((\cos\theta,\sin\theta)\) |
| \(\sin^2\theta+\cos^2\theta=1\) | Every real angle |
| \(\tan\theta=\sin\theta/\cos\theta\) | Cosine nonzero |
| Sine/cosine periods | \(2\pi\) radians or \(360^\circ\) |
| Tangent period | \(\pi\) radians or \(180^\circ\) |
| \(A\sin(B(x-h))+D\) | Amplitude \(\lvert A\rvert\), period \(2\pi/\lvert B\rvert\) in radians; \(A,B\ne0\) |
| Sine rule | \(a/\sin A=b/\sin B=c/\sin C\) |
| Cosine rule | \(c^2=a^2+b^2-2ab\cos C\) |
| Triangle area | \(K=ab\sin C/2\), C included between a,b |

For general triangles, lowercase sides are opposite their matching uppercase angles. Check supplementary inverse-sine candidates. For periodic equations, find every solution in the requested interval, not just a principal calculator value.
