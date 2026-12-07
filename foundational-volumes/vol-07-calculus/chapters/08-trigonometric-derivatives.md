# 8. Trigonometric Derivatives and Inverse Trigonometric Functions

**Starting point:** Radian measure and the unit circle from Volume 3, plus the chain rule from Chapter 6.

**Destination:** Differentiate sine, cosine, tangent, and inverse trigonometric functions, with radians and domains handled correctly.

## Readiness check

- **8.R1:** Evaluate \(\sin0\) and \(\cos0\).
- **8.R2:** Convert \(60^\circ\) to radians.
- **8.R3:** State the identity \(\sin^2\theta+\cos^2\theta\).

## 8.1 Radians are required for calculus

An angle of \(\theta\) radians subtends an arc of length \(\theta\) on the unit circle. A full turn is \(2\pi\) radians, so \(180^\circ=\pi\) radians and \(1^\circ=\pi/180\) radians.

Radian measure makes arc length and angle numerically comparable. That is why the derivative formulas are clean only in radians. If \(x\) is measured in degrees, then

\[
\frac{d}{dx}\sin x=\frac{\pi}{180}\cos x,
\]

because a one-degree step is only \(\pi/180\) radians. Mixing degree and radian formulas is a genuine error, not a cosmetic one.

:::figure unit-circle
On the unit circle, the point at angle \(\theta\) has coordinates \((\cos\theta,\sin\theta)\). The vertical coordinate is the sine and the horizontal coordinate is the cosine. Arc length is \(\theta\) in radians.
:::

## 8.2 The derivatives of sine and cosine

In radians,

\[
\frac{d}{d\theta}\sin\theta=\cos\theta,
\qquad
\frac{d}{d\theta}\cos\theta=-\sin\theta.
\]

The first formula follows from the addition identity and two standard limits:

\[
\lim_{h\to0}\frac{\sin h}{h}=1,
\qquad
\lim_{h\to0}\frac{\cos h-1}{h}=0.
\]

Then

\[
\frac{\sin(\theta+h)-\sin\theta}{h}
=\sin\theta\frac{\cos h-1}{h}
+\cos\theta\frac{\sin h}{h}
\to\cos\theta.
\]

The second formula follows similarly, or by differentiating \(\cos\theta=\sin(\pi/2-\theta)\) with the chain rule.

:::figure sine-cosine-slopes
The slope of the sine curve at each point equals the cosine value there. Where sine is increasing, cosine is positive; where sine peaks, cosine is zero.
:::

## 8.3 Tangent, secant, and the other functions

Since \(\tan\theta=\sin\theta/\cos\theta\), the quotient rule gives

\[
\frac{d}{d\theta}\tan\theta
=\frac{\cos^2\theta+\sin^2\theta}{\cos^2\theta}
=\sec^2\theta,
\]

where \(\cos\theta\ne0\). In the same way,

\[
\frac{d}{d\theta}\sec\theta=\sec\theta\tan\theta,
\]

and

\[
\frac{d}{d\theta}\cot\theta=-\csc^2\theta,
\qquad
\frac{d}{d\theta}\csc\theta=-\csc\theta\cot\theta.
\]

These formulas inherit domain restrictions wherever the original function or its denominator vanishes.

## 8.4 The chain rule for trigonometric functions

For a differentiable inner function \(u(\theta)\),

\[
\frac{d}{d\theta}\sin u=\cos u\cdot u',
\qquad
\frac{d}{d\theta}\cos u=-\sin u\cdot u'.
\]

For example,

\[
\frac{d}{dx}\sin(3x)=3\cos(3x),
\]

and

\[
\frac{d}{dx}\cos(x^2)=-2x\sin(x^2).
\]

The outer derivative is evaluated at the inner expression; the inner derivative multiplies the result.

## 8.5 Inverse trigonometric functions

The arcsine function \(\arcsin x\) is defined on \([-1,1]\) with range \([-\pi/2,\pi/2]\). It is the inverse of sine on that restricted range. For \(-1<x<1\),

\[
\frac{d}{dx}\arcsin x=\frac{1}{\sqrt{1-x^2}}.
\]

The arctangent function \(\arctan x\) is defined for all real \(x\), with range \((-\pi/2,\pi/2)\), and

\[
\frac{d}{dx}\arctan x=\frac{1}{1+x^2}.
\]

These formulas can be derived by implicit differentiation: if \(y=\arcsin x\), then \(\sin y=x\). Differentiating gives \(\cos y\,y'=1\), so \(y'=1/\cos y=1/\sqrt{1-x^2}\) on the chosen range. Chapter 9 develops this method systematically.

At the endpoints \(x=\pm1\), the arcsine derivative formula has a zero denominator and the one-sided slopes are infinite. The derivative does not exist as a finite two-sided derivative there.

## 8.6 Small-angle approximations

For small \(\theta\) in radians,

\[
\sin\theta\approx\theta,
\qquad
\cos\theta\approx1-\frac{\theta^2}{2}.
\]

The first approximation follows from the tangent at \(0\): \(\sin0=0\) and \(\sin'0=1\). The error is not zero. For example, \(\sin(0.05)\approx0.05\), while the true value is about \(0.049979\). The error is roughly \(2.1\times10^{-5}\), consistent with the cubic term \(\theta^3/6\).

Such approximations are local. Replacing \(\sin\theta\) by \(\theta\) over a wide interval can produce large relative errors.

## 8.7 Periodic models

Trigonometric functions model oscillations, waves, and circular motion. If

\[
x(t)=A\sin(\omega t+\phi),
\]

then

\[
x'(t)=A\omega\cos(\omega t+\phi),
\qquad
x''(t)=-A\omega^2\sin(\omega t+\phi)=-\omega^2x.
\]

The acceleration is proportional to the displacement and opposite in sign: this is simple harmonic motion. The constants \(A,\omega,\phi\) have physical meanings (amplitude, angular frequency, phase), and their units must be consistent.

### Guided practice

- **8.G1:** Differentiate \(\sin(3x)\).
- **8.G2:** Differentiate \(\tan x\).

## Chapter summary

In radians, \((\sin\theta)'=\cos\theta\) and \((\cos\theta)'=-\sin\theta\). Tangent and secant follow from quotients. The chain rule supplies inner factors. Inverse sine and tangent have derivatives \(1/\sqrt{1-x^2}\) and \(1/(1+x^2)\) on their domains. Degree measure introduces a factor \(\pi/180\). Small-angle approximations are local and carry nonzero error.

## Independent exercises

### A. Fluency

- **8.01:** Differentiate \(\sin x\).
- **8.02:** Differentiate \(\cos x\).
- **8.03:** Differentiate \(\sin(2x)\).
- **8.04:** Differentiate \(\cos(x^2)\).
- **8.05:** Differentiate \(\tan(3x)\).
- **8.06:** Differentiate \(x\sin x\).

### B. Understanding

- **8.07:** Differentiate \(\sin x\cos x\) and simplify.
- **8.08:** Differentiate \(\sec x\).
- **8.09:** Differentiate \(\arctan x\).

### C. Error analysis

- **8.10:** A learner says \(\dfrac{d}{dx}\sin x=\cos x\) even when \(x\) is in degrees. Correct the statement and explain the factor.
- **8.11:** A learner differentiates \(\sin^2x\) as \(\cos^2x\). Correct it.

### D. Applications

- **8.12:** A particle oscillates as \(x(t)=3\sin(2t)\). Find its velocity at \(t=0\).
- **8.13:** A pendulum has angle \(\theta(t)=0.1\sin(\sqrt{g/L}\,t)\). Find the amplitude of its angular velocity.
- **8.14:** A Ferris wheel height is \(h(t)=10+8\sin(\pi t/10)\) metres. Find the rate of change of height at \(t=0\).

### E. Transfer and review

- **8.15:** Find the tangent line to \(y=\sin x\) at \(x=0\).
- **8.16:** Derive \(\dfrac{d}{dx}\tan x=\sec^2x\) from the quotient rule.
- **8.17:** Differentiate \(\arcsin(x/2)\) and state its domain.
- **8.18:** Differentiate \(\sin(\sqrt{x})\) for \(x>0\).
- **8.19:** Use \(\sin\theta\approx\theta\) to estimate \(\sin(0.05)\), and bound the error using \(|\theta|^3/6\).

### F. Optional challenge

- **8.20:** Derive \(\dfrac{d}{d\theta}\sin\theta=\cos\theta\) from the addition formula and the standard limits.

<!-- SOLUTIONS -->

**8.R1** \(\sin0=0\), \(\cos0=1\).

**8.R2** \(60^\circ=60\pi/180=\boxed{\pi/3}\) radians.

**8.R3** \(\sin^2\theta+\cos^2\theta=1\) for every \(\theta\).

**8.G1** \(\boxed{3\cos(3x)}\).

**8.G2** \(\boxed{\sec^2x}\), where \(\cos x\ne0\).

**8.01** \(\boxed{\cos x}\).

**8.02** \(\boxed{-\sin x}\).

**8.03** \(\boxed{2\cos(2x)}\).

**8.04** \(-\sin(x^2)\cdot2x=\boxed{-2x\sin(x^2)}\).

**8.05** \(\sec^2(3x)\cdot3=\boxed{3\sec^2(3x)}\), where \(\cos(3x)\ne0\).

**8.06** Product rule: \(\boxed{\sin x+x\cos x}\).

**8.07** Product rule: \(\cos x\cos x+\sin x(-\sin x)=\cos^2x-\sin^2x=\boxed{\cos(2x)}\).

**8.08** \(\sec x=(\cos x)^{-1}\), so the derivative is \(-(\cos x)^{-2}(-\sin x)=\boxed{\sec x\tan x}\).

**8.09** \(\boxed{\dfrac{1}{1+x^2}}\) for all real \(x\).

**8.10** If \(x\) is in degrees, the derivative is \(\boxed{\frac{\pi}{180}\cos x}\). A degree is \(\pi/180\) radians, so the chain rule introduces that factor. The formula \(\cos x\) applies only in radians.

**8.11** Use the chain rule with outer square: \(2\sin x\cdot\cos x=\boxed{\sin(2x)}\). The learner differentiated the outer square but omitted the inner derivative.

**8.12** \(v=x'(t)=6\cos(2t)\), so \(v(0)=\boxed{6}\) units per time.

**8.13** \(\theta'(t)=0.1\sqrt{g/L}\cos(\sqrt{g/L}\,t)\). The amplitude is \(\boxed{0.1\sqrt{g/L}}\) radians per time.

**8.14** \(h'(t)=8(\pi/10)\cos(\pi t/10)\), so \(h'(0)=\boxed{4\pi/5\approx2.51}\) metres per unit time.

**8.15** \(f(0)=0\), \(f'(0)=1\). Tangent: \(\boxed{y=x}\).

**8.16** \(\tan x=\sin x/\cos x\). Then

\[
(\tan x)'=\frac{\cos x\cos x-\sin x(-\sin x)}{\cos^2x}
=\frac{\cos^2x+\sin^2x}{\cos^2x}
=\boxed{\sec^2x}.
\]

**8.17** Let \(u=x/2\). Then \(y'=\dfrac{1/2}{\sqrt{1-(x/2)^2}}=\boxed{\dfrac{1}{\sqrt{4-x^2}}}\). The domain is \(-2<x<2\); at the endpoints the denominator vanishes.

**8.18** \(\cos(\sqrt x)\cdot\dfrac{1}{2\sqrt x}=\boxed{\dfrac{\cos\sqrt x}{2\sqrt x}}\), \(x>0\).

**8.19** \(\sin(0.05)\approx\boxed{0.05}\). Since \(|\sin\theta-\theta|\le|\theta|^3/6\), the error is at most \((0.05)^3/6\approx2.08\times10^{-5}\). The actual error is about \(2.08\times10^{-5}\), so the estimate is within the bound.

**8.20** Using \(\sin(\theta+h)=\sin\theta\cos h+\cos\theta\sin h\),

\[
\frac{\sin(\theta+h)-\sin\theta}{h}
=\sin\theta\frac{\cos h-1}{h}
+\cos\theta\frac{\sin h}{h}.
\]

As \(h\to0\), the first quotient tends to \(0\) and the second to \(1\). Therefore the limit is \(\cos\theta\). The standard limits are geometric facts about the unit circle in radians; they are not consequences of the derivative formula being proved.
