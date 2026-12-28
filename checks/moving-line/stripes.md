# How often can a wave concentrate in moving stripes?

28 December 2026. AI-generated working proof. The results below are uniform in the spectrum of the wave. They concern a special concentration mechanism and leave the general thickness problem open.

Use $e(s)=\exp(2\pi i s)$ and the line flow with Fourier multiplier $e(-t\xi^2)$ and spatial characters $e(x\xi)$. Thus ordinary Schrödinger time is $t/(2\pi)$. For a unit input $f$, write $u(t)=U(t)f$ and

$$
 d_f(t,r)=1-\left|\int_{\mathbb R}|u(t,x)|^2 e(rx)\,dx\right| .
$$

This deficit measures concentration modulo the period $1/r$. It is the minimum over $\alpha\in\mathbb T$ of the integral of $1-\cos(2\pi(rx-\alpha))$ against the spatial probability. The minimizer can be selected measurably by taking the argument of the Fourier integral with an arbitrary angle at zero.

## A sharp time bound

For every interval $J$ of length $T$, every $R>0$ and $h>0$,

$$
 \left|\{t\in J:\min_{R\le r\le 2R}d_f(t,r)\le h\}\right|
 \le h(16T+R^{-2}). \tag{1}
$$

The frequency can be chosen after seeing the entire wave, with no restriction on the speed of the choice. The dependence on $h$ cannot be improved in order, even with $T=1$ and $R$ arbitrarily large.

For a measurable frequency $r(t)>0$, put $w(t)=r(t)^{-2}$. If $w$ has bounded variation $V$ on $J$, then

$$
 \left|\{t\in J:d_f(t,r(t))\le h\}\right|
 \le h(16T+4V+2\sup_J w). \tag{2}
$$

This allows unbounded frequency ratios. In particular for a monotone frequency bounded below by $R$ the right side is at most $h(16T+6R^{-2})$.

### Two shifts of one state

The unitary $W(t,r)=U(-t)e(rX)U(t)$ acts by

$$
 W(t,r) f(x)=e(rx+tr^2) f(x+2rt).
$$

In particular $W(t,r)W(s,v)=e(2rv(t-s))W(s,v)W(t,r)$. For two unitaries $A,B$ with $AB=\omega BA$, write $a=\langle Af,f\rangle$, $b=\langle Bf,f\rangle$ with inner product linear in the first slot. Subtracting the projections on $f$ gives

$$
 |\langle ABf,f\rangle-ab|\le\sqrt{(1-|a|^2)(1-|b|^2)} .
$$

Indeed apply Cauchy–Schwarz to the components of $Bf,A^*f$ perpendicular to $f$. Apply the same estimate in the other order. The useful bound is

$$
 |1-\omega|\,|ab|\le2\sqrt{(1-|a|^2)(1-|b|^2)} . \tag{3}
$$

If both deficits are at most $h\le1/4$, the inequality $|1-e(x)|\ge4\operatorname{dist}(x,\mathbb Z)$ gives

$$
 \operatorname{dist}(2rv(t-s),\mathbb Z)\le h/(1-h)^2. \tag{4}
$$

This estimates a product of two errors in the vectors. Estimating their sum instead would lose a square root.

For $r,v\in[R,2R]$ and $|t-s|\le1/(16R^2)$ the argument in (4) has modulus at most $1/2$. Thus the eligible times within each interval of that length have diameter at most $h/R^2$. The set is measurable by continuity in the two parameters, and covering $J$ by at most $16R^2T+1$ intervals gives (1). Larger $h$ are automatic.

For (2) first use a positive step function $w$ on finitely many intervals. Start a block with the current value $w_i$ and continue until the value leaves $[w_i/2,2w_i]$. Each completed block followed by a new one spends variation at least $w_i/2$. Hence $\sum_i w_i\le2V+\sup_J w$. On block $i$ apply (1) with $R_i=(2w_i)^{-1/2}$. This gives (2). A function of bounded variation is continuous except at countably many points. Sample positive values on finer uniform partitions, keeping the same bounds on variation and supremum. Use convergence at continuity points, (2) at $h+\epsilon$ for the step functions and Fatou, then decrease $\epsilon$ to zero.

### Matching order on genuine line waves

Let $R\ge64$ be an integer, $0<h\le1/4$, $N=\lceil10 R/\sqrt h\rceil$, and take $a_k$ proportional to $(1-|k|/N)_+$ with $\sum_k a_k^2=1$. Choose any unit $G$ with Fourier support in $[-1/8,1/8]$, $B\ge100R/\sqrt h$, and use the unit input

$$
 f(x)=B^{-1/2}G(x/B)\sum_k a_k e(kx).
$$

The spectral bumps are disjoint. At every positive integer $q$ the modulus in the deficit is exactly

$$
 \left|\int |\widehat G(\zeta)|^2 e(-2qt\zeta/B)\,d\zeta\right|
 \left|\sum_k a_k a_{k+q} e(-2qtk)\right|. \tag{5}
$$

This is Fourier translation and Plancherel, dropping a constant phase and conjugating if needed. For $0\le t\le1$ and $R\le q<2R$ the first factor is at least $1-h/20$ by the cosine bound. For the second, the unnormalized tent has squared sum $(2N^2+1)/(3N)$ and squared first difference sum $2/N$. By the triangle inequality for translated first differences,

$$
 \sum_k a_k a_{k+q}\ge1-3q^2/(2N^2)\ge1-0.06h.
$$

When $|t-a/(2q)|\le h/(1000R^2)$ for an integer $a$, every nonzero term has phase angle modulo $2\pi$ of absolute value at most $88\pi\sqrt h/1000$, since $N\le11 R/\sqrt h$. The cosine bound and (5) give $d_f(t,q)\le h$ throughout.

Use $1\le a<R$, $R\le q<2R$, $\gcd(a,q)=1$. These centers in $[0,1]$ are separated by at least $1/(8R^2)$, and the intervals lie inside $[0,1]$. There are at least $R^2/8$ such pairs. Indeed the discarded count is at most

$$
 \sum_{d=2}^{R-1}(R/d)(R/d+1)\le 3R^2/4+R\log R,
$$

by comparison with integrals from two and one respectively. Subtract from $(R-1)R$. The disjoint intervals have total length at least $h/4000$. The construction works for every choice of $h$ as above, with the same numerical constants for all the indicated $R$.

## Application to sparse complements of periodic detectors

Suppose that at each $t$ in a measurable set $S\subset J$ of length $pT>0$ the unobserved part is contained, up to null sets, in

$$
 \{x:\operatorname{dist}(r(t)x-\alpha(t),\mathbb Z)\le b\} .
$$

Let $m(t)=\int_{E_t}|u(t)|^2$. Then $d_f(t,r(t))\le2\pi^2 b^2+2m(t)$. If $C$ is the coefficient of $h$ in (1) or (2), as applicable, (1) or (2) and integration of the distribution function give

$$
 \int_S m(t)\,dt
 \ \ge\ \frac{(pT-2\pi^2 b^2 C)_+^2}{4C}. \tag{6}
$$

Indeed integrate $\left|\{t\in S:m(t)>a\}\right|\ge pT-C(2\pi^2 b^2+2a)$ while the right side is positive. In (1) the frequency need not be measurable since the minimum is used. In particular if the energy crowds into a shrinking fraction of one period for almost every time on a unit slab, with frequencies bounded below by one and vanishing observed integral, then the time spent in **each** frequency octave tends uniformly to zero and the variation of the squared wavelength must diverge.

A version permits **any fixed number $K$ of stripes per period**, with arbitrary centers. More precisely, suppose the unobserved part is contained in the union of $K$ such sets for the same $r(t)$, all with half-width $b$ in phase. Assume $r(t)\in[R,2R]$ or that (2) applies. For each integer $Q\ge2$ put $M=Q^{K-1}$. There exists an integer $1\le l\le M$ making each $l(\alpha_i-\alpha_1)$ within $1/Q$ of an integer. This follows by partitioning the $(K-1)$-torus into $Q^{K-1}$ equal boxes and using the points indexed from zero to $M$. Use $l=1$ for $K=1$. Thus at some frequency $lr(t)$ the deficit is at most $2m(t)+2\pi^2(1/Q+Mb)^2$.

In (6) replace $b$ by $1/Q+Mb$ and $C$ by

$$
 C' = (2+\lceil\log_2 M\rceil)
 \begin{cases}
  16T+R^{-2}, & \text{in the setting of (1)},\\
  16T+4V+2\sup_J w, & \text{in the setting of (2)}.
 \end{cases}
$$

For the first case cover $[R,2MR]$ by those dyadic ranges starting at $R$. In the second case use the same step-function blocks as in (2), covering $[R_i,2MR_i]$ in each. The proof by approximation works for the minimum over the finitely many $l$ as well. Thus for fixed $K,p,T$ and bounded frequency cost, choosing $Q$ sufficiently large and then $b$ sufficiently small gives a uniform positive lower bound. This bound permits arbitrary placement, including overlapping stripes.

These restrictions apply globally to the spatial slice. A different period on each spatial cell, or an unrestricted measurable complement with no control of its number of components, is beyond the argument. The matching order concerns (1), without any claim of sharpness for (6).

[Finite checks](stripes.py) test the Weyl phases, the covariance inequality, the step-function budget and the rational intervals in the example. The uniform bounds follow from the proof.
