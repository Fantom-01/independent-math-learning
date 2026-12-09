# 5. Gradient, Directional Derivatives, and the Chain Rule

**Starting point:** Partial derivatives and tangent planes from Chapter 4.

**Destination:** Use the gradient as steepest-ascent direction and normal to level sets, compute directional derivatives in any direction, and apply the multivariable chain rule to composite functions.

## Readiness check

- **5.R1:** For \(f(x,y)=x^2+y^2\), compute \(f_x\) and \(f_y\) at \((1,2)\).
- **5.R2:** Find the point of the circle \(x^2+y^2=25\) with \(x=3,\ y>0\).
- **5.R3:** Differentiate \(z(t)=t^5\) and \(z(t)=e^{t^2}\).

## 5.1 The gradient

The **gradient** is \(\nabla f=(f_x,f_y)\) in two variables, \((f_x,f_y,f_z)\) in three. Its defining property: for a unit vector \(\mathbf{u}\),

\[
D_{\mathbf{u}}f(\mathbf{a})=\nabla f(\mathbf{a})\cdot\mathbf{u}
\]

is the *directional derivative* — the rate of change of \(f\) along the line through \(\mathbf{a}\) in direction \(\mathbf{u}\) (*proved* here for differentiable \(f\): parametrise \(\mathbf{r}(t)=\mathbf{a}+t\mathbf{u}\), then \(d/dt\,f(\mathbf{r}(t))\) at \(t=0\) is \(\nabla f\cdot\mathbf{u}\) by the chain rule of §5.3; the computation is shown, so this is proved modulo that rule). If \(\mathbf{u}\) is not a unit vector, \(D_{\mathbf{u}}f/\|\mathbf{u}\|\) is the rate per unit distance; forgetting the normalisation is the standard scaling error.

Consequences (each a one-line consequence of the dot-product formula):
- \(|\nabla f|\) is the maximum rate of increase per unit distance, attained in direction \(\nabla f\) itself (if \(\nabla f\ne\mathbf{0}\)).
- The level curve/surface through \(\mathbf{a}\) has normal \(\nabla f(\mathbf{a})\) where \(\nabla f\ne\mathbf{0}\): moving tangentially changes \(f\) to first order by \(0\).
- Where \(\nabla f=\mathbf{0}\) every directional derivative is \(0\) (to first order): a candidate extremum — Chapter 6.

### Worked example: steepest ascent on a hill

For \(h(x,y)=10-x^2-2y^2\) at \((1,1)\): \(\nabla h=(-2x,-4y)=(-2,-4)\), \(|\nabla h|=\sqrt{20}=2\sqrt5\approx4.47\). Steepest ascent direction is \((-2,-4)/|\cdot|\); the rate eastward (\(+x\)) is \(-2\), northward \(-4\), and northeast unit \((1/\sqrt2,1/\sqrt2)\) gives \((-2-4)/\sqrt2=-3\sqrt2\approx-4.24\) (descent, since we climb away from the north-east downhill side). Level curve \(h=7\) through \((1,1)\) has tangent direction perpendicular to \((-2,-4)\), e.g. \((2,-1)/\sqrt5\).

:::figure gradient-field
Gradient vectors of \(h(x,y)=10-x^2-2y^2\) at grid points, shortening toward the summit \((0,0)\) and lengthening outward. Each arrow is perpendicular to the level ellipse through its tail and points uphill; in the \(y\)-direction arrows are twice as long per unit distance because \(h_y=-4y\) against \(h_x=-2x\) — the ellipse's eccentricity made visible.
:::

:::figure level-normal
Level curve \(xy=6\) at \((2,3)\): \(\nabla(xy)=(y,x)=(3,2)\) is normal to the curve (arrow), and the tangent direction \((2,-3)/\sqrt{13}\) is perpendicular to it. Moving tangentially changes \(xy\) to first order by \(0\); moving along \(\nabla\) changes it fastest per unit distance (rate \(|\nabla(2,3)|=\sqrt{13}\)).
:::

## 5.2 The chain rule in several variables

Let \(z=f(x,y)\), \(x=x(t),y=y(t)\). Then

\[
\frac{dz}{dt}=f_x\frac{dx}{dt}+f_y\frac{dy}{dt}.
\]

More generally (the form used in optimisation and ODEs): if \(\mathbf{w}=\mathbf{f}(\mathbf{u})\), \(\mathbf{u}=\mathbf{g}(t)\), then \(d\mathbf{w}/dt = D\mathbf{f}\cdot\mathbf{g}'\) — Jacobian times vector. Tree diagrams help bookkeeping but the formula is the content. Hypotheses: the inner functions differentiable, \(f\) differentiable at the relevant points (*proof status: proved here by reduction to §5.1's directional derivative along the curve; the error-term argument is the multivariable analogue of Volume 7 Chapter 6*).

### Worked example: a path through a surface

Let \(f(x,y)=x^2y\), path \(x=t^2,\ y=t\). Then \(z(t)=t^4\cdot t=t^5\), \(dz/dt=5t^4\). Chain rule: \(f_x=2xy=2t^3\), \(dx/dt=2t\); \(f_y=x^2=t^4\), \(dy/dt=1\); sum \(=2t^3\cdot2t+t^4=5t^4\). Agreement verified.

## 5.3 Implicit differentiation and level-set normals

If \(F(x,y)=c\) defines \(y\) implicitly as \(y=g(x)\) near a point where \(F_y\ne0\), differentiating \(F(x,g(x))=c\) gives \(F_x+F_y\,g'(x)=0\), so \(g'=-F_x/F_y\). The hypothesis \(F_y\ne0\) is exactly "the level set is locally a graph over \(x\)": where \(F_y=0\) the tangent is vertical and \(g'\) blows up — not a failure of the curve, only of representing it as \(y(x)\). (*Proof status: the differentiability of the implicit function itself is stated without proof here — inverse/implicit function theorem; see references. Given it, the derivative formula is proved by the chain rule above.*)

Common mistakes: (i) unnormalised direction vectors in \(D_{\mathbf{u}}\); (ii) chain rule with a missing term when both \(x,y\) depend on \(t\); (iii) dividing by \(F_y=0\) in implicit differentiation.

### Guided practice

- **5.G1:** Directional derivative of \(f(x,y)=x^2+xy\) at \((1,1)\) in direction \((1,1)\) (normalise!) and in direction \((3,4)\).
- **5.G2:** If \(z=x^2y\), \(x=\cos t\), \(y=\sin t\), compute \(dz/dt\) at \(t=0\) by the chain rule.

## Chapter summary

The gradient packages all directional rates: \(D_{\mathbf{u}}f=\nabla f\cdot\mathbf{u}\) for unit \(\mathbf{u}\); \(\nabla f\) is steepest ascent and level-set normal where nonzero. The chain rule sums over intermediate variables; implicit differentiation is its corollary under the \(F_y\ne0\) (hypothesis stated) licence. Normalising directions and including every term are the two discipline points.

## Independent exercises

### A. Fluency

- **5.01:** Compute \(\nabla f\) for \(f=x^2y^2\) at \((1,2)\).
- **5.02:** Directional derivative of \(f(x,y)=x-y^2\) at \((0,1)\) toward \((1,0)\).
- **5.03:** State the direction of fastest increase of \(f=e^{-(x^2+y^2)}\) at \((1,0)\) and its rate magnitude.
- **5.04:** Chain rule: \(z=xy\), \(x=t^2\), \(y=e^t\); compute \(dz/dt\).
- **5.05:** Implicit: \(x^2+y^2=25\); find \(dy/dx\) at \((3,4)\) by \(-F_x/F_y\).
- **5.06:** Gradient of \(F(x,y,z)=x^2+y^2+z^2\) at \((1,2,2)\) and its meaning for the sphere \(F=9\).

### B. Understanding

- **5.07:** Why can the level set \(F=c\) fail to be a graph \(y=g(x)\) exactly where \(F_y=0\)?
- **5.08:** Explain why \(D_{\mathbf{u}}f=\nabla f\cdot\mathbf{u}\) requires \(\|\mathbf{u}\|=1\) when \(D\) means rate per unit distance.
- **5.09:** A student differentiates \(z=f(x(t),y(t))\) as only \(f_x\,dx/dt\). What is missing in general?

### C. Checks and counterexamples

- **5.10:** Claim: "If \(\nabla f(a,b)=\mathbf{0}\) then \(f\) has a local extremum at \((a,b)\)." True or false?
- **5.11:** Claim: "Steepest ascent direction is always the gradient direction." True or false, and what hypothesis repairs it?

### D. Applications

- **5.12:** Trail height \(h=100-0.01x^2-0.04y^2\). At \((10,5)\), gradient and steepest-descent direction (unit).
- **5.13:** Temperature \(T(x,y)=30-x^2+y\). Flux-like rate eastward at \((2,1)\) vs northward.
- **5.14:** Circle \(x^2+y^2=25\): tangent slope at \((0,5)\) by implicit differentiation, and at \((5,0)\) explain what happens to \(-F_x/F_y\) and to the representation \(y=g(x)\).

### E. Transfer and review

- **5.15:** For \(f(x,y)=x^2+y^2\), show \(D_{\mathbf{u}}f\) at \((a,b)\) toward the origin is \(-2\sqrt{a^2+b^2}\) (unit direction \(-(a,b)/r\)).
- **5.16:** Two-step chain: \(w=u^2+v\), \(u=st\), \(v=s+t\); compute \(\partial w/\partial s\) at \((s,t)=(1,2)\).
- **5.17:** Level curve \(xy=6\) at \((2,3)\): normal vector and tangent direction.
- **5.18:** Path-independence sanity: \(f(x,y)=e^{xy}\) along \(x=t,y=t\) gives \(dz/dt\) both directly and by chain rule at \(t=1\).
- **5.19:** If \(\nabla f=(3,4)\) at a point, fastest rate per unit distance and direction (unit).

### F. Optional challenge

- **5.20:** Show the directional derivative \(D_{\mathbf{u}}f\) as a function of unit \(\mathbf{u}=(\cos\theta,\sin\theta)\) is \(|\nabla f|\cos(\theta-\phi)\), where \(\phi\) is the gradient's angle; locate maxima/minima in \(\theta\).

<!-- SOLUTIONS -->

**5.R1** \(f_x=2x,\ f_y=2y\); at \((1,2)\): \(\boxed{(2,4)}\).

**5.R2** \(y=\sqrt{25-9}=\boxed{4}\), point \((3,4)\).

**5.R3** \(\boxed{5t^4}\) and \(\boxed{2te^{t^2}}\) by the one-variable chain rule.

**5.G1** \(\nabla f=(2x+y,x)=(3,2)\) at \((1,1)\). Direction \((1,1)\): unit \((1/\sqrt2,1/\sqrt2)\); rate \(=(3+2)/\sqrt2=\boxed{5/\sqrt2\approx3.54}\). Direction \((3,4)\): unit \((3/5,4/5)\); rate \(=(9+8)/5=\boxed{17/5=3.4}\).

**5.G2** \(dz/dt=f_x(-\sin t)+f_y\cos t\); at \(0\): \(f_x=2xy=0\), \(f_y=x^2=1\): \(\boxed{1}\). (Direct: \(z=\cos^2t\sin t\), derivative at \(0\) is \(1\).)

**5.01** \(\nabla f=(2xy^2,2x^2y)\); at \((1,2)\): \(\boxed{(8,4)}\).

**5.02** \(\nabla f=(1,-2y)=(1,-2)\); toward \((1,0)\): \(\boxed{1}\).

**5.03** \(\nabla f=-2(x,y)e^{-(x^2+y^2)}\); at \((1,0)\): \((-2/e,0)\). Fastest increase toward \(\boxed{(-1,0)}\), magnitude \(\boxed{2/e\approx0.74}\) per unit distance.

**5.04** \(z=t^2e^t\); \(dz/dt=e^t(2t+t^2)\). Chain: \(f_x\,2t+f_y\,e^t=2te^t+t^2e^t\). Matches.

**5.05** \(dy/dx=-x/y\); at \((3,4)\): \(\boxed{-3/4}\).

**5.06** \(\nabla F=(2,4,4)\), twice the position vector; normal to sphere \(F=9\) at \((1,2,2)\) (point lies on it: \(1+4+4=9\)).

**5.07** Where \(F_y=0\) the tangent to the level set is vertical (normal horizontal), so locally the set is a graph \(x=g(y)\), not \(y=g(x)\); the formula \(g'=-F_x/F_y\) blows up correspondingly.

**5.08** \(\mathbf{a}+t\mathbf{u}\) moves distance \(|t|\,\|\mathbf{u}\|\) when the parameter changes by \(t\); differentiating in \(t\) gives change per unit \(t\), not per unit distance, unless \(\|\mathbf{u}\|=1\).

**5.09** The \(f_y\,dy/dt\) term: \(f\) generally depends on both intermediates, each a function of \(t\).

**5.10** False: \(f=x^2-y^2\) at \((0,0)\) has \(\nabla f=\mathbf{0}\) but is a saddle (values both signs nearby). Chapter 6's second-derivative test is needed.

**5.11** True only where \(\nabla f\ne\mathbf{0}\): there steepest ascent is in direction \(\nabla f\). At \(\nabla f=\mathbf{0}\) all first-order rates vanish; second-order behaviour decides. Corrected: rate per unit distance is maximised at \(\mathbf{u}=\nabla f/\|\nabla f\|\) (when nonzero).

**5.12** \(\nabla h=(-0.02x,-0.08y)=(-0.2,-0.4)\) at \((10,5)\). Steepest descent direction \(=-\nabla h/|\nabla h|=(0.2,0.4)/\sqrt{0.2}= \boxed{(1/\sqrt5,2/\sqrt5)\approx(0.45,0.89)}\), descent rate \(\sqrt{0.2}\approx0.45\) m per m.

**5.13** \(T_x=-2x=-4\) at \((2,1)\); \(T_y=1\). Eastward cooling \(4\) units/m; northward warming \(1\) unit/m.

**5.14** At \((0,5)\): \(dy/dx=-x/y=0/5=0\) (horizontal tangent). At \((5,0)\): \(dy/dx=-5/0\) is undefined/infinite — \(F_y=2y=0\) there, the tangent is vertical, and locally the circle is a graph \(x=g(y)\), not \(y=g(x)\). Moral: check which partial vanishes.

**5.15** \(\nabla f=(2a,2b)\); unit toward origin \(\mathbf{u}=-(a,b)/r\); \(D= (2a,2b)\cdot(-(a,b)/r)=-2(a^2+b^2)/r=-2r\).

**5.16** \(w=(st)^2+(s+t)\); \(\partial w/\partial s=2(st)(t)+1\); at \((1,2)\): \(2\cdot2\cdot2+1=\boxed{9}\).

**5.17** \(F=xy\); \(\nabla F=(y,x)=(3,2)\) at \((2,3)\): normal. Tangent direction perpendicular: \((2,-3)/\sqrt{13}\) (or opposite).

**5.18** Direct: \(z=e^{t^2}\), \(dz/dt=2te^{t^2}=2e\) at \(1\). Chain: \(f_x=ye^{xy}=e\), \(f_y=xe^{xy}=e\), \(dx/dt=dy/dt=1\): sum \(2e\). Matches.

**5.19** Max rate \(=|\nabla f|=\boxed{5}\) per unit distance, direction \(\boxed{(3/5,4/5)}\).

**5.20** \(D=\nabla f\cdot(\cos\theta,\sin\theta)=|\nabla f|\cos(\theta-\phi)\) writing \(\nabla f=|\nabla f|(\cos\phi,\sin\phi)\). Max at \(\theta=\phi\) (value \(|\nabla f|\)), min at \(\theta=\phi+\pi\) (value \(-|\nabla f|\), i.e. steepest descent), zero at \(\phi\pm\pi/2\) (level direction).
