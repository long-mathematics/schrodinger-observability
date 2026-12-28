# A monotone Gaussian packet integral and two positive tests for translation

28 December 2026. AI-generated working proof. The first theorem is an inequality at a single time. The second theorem gives a criterion for the unresolved estimate (V). No external audit or claim of priority is implied.

Narrow a Gaussian window in position and follow the distribution of its Fourier energy, normalized by the local mass. A power of this normalized density increases **after integration against the packet energy**. Its derivative controls two spatial derivatives with a positive quadratic form. This gives a sharp bound summed over all spatial scales. Blurring just the numerator in position gives a different use of the identity. It turns (V) into the vanishing of two nonnegative integrals. One tests the spatial derivative of the original smoothed wave density and one tests the variance of packet frequencies.

## Conventions and a sharp bound

Write $G_r(x)=(2\pi r^2)^{-1/2}\exp(-x^2/(2r^2))$, $g_r=\sqrt{G_r}$, $d\kappa(k)=dk/(2\pi)$, $d\sigma=dx\,d\kappa(k)$ and $c=2\sqrt{2\pi}$. For a nonzero $f\in L^2(\mathbb R)$ put

$$
 \rho=|f|^2,\qquad
 H_r(x,k)=\left|\int f(y)g_r(y-x)e^{-iky}\,dy\right|^2,\qquad
 M_r(x)=G_r*\rho(x)=\int H_r(x,k)\,d\kappa(k).
$$

In particular $\int H_r\,d\sigma=\|f\|_2^2$. We call $H_r$ the packet density. The quantity $H_r/(crM_r)$ can exceed one. It is the conditional frequency density divided by the peak for a plane wave, using the same window and measure.

**Theorem 1.** For $1<p\le 3+2\sqrt 2$ the function

$$
 F_p(r)=\int H_r\left(\frac{H_r}{crM_r}\right)^{p-1}\,d\sigma
$$

is nonincreasing in $r$. Its limits at zero and infinity are respectively $\|f\|_2^2/\sqrt p$ and zero. For $A=r\partial_x\log H_r$ and $L=r\partial_x\log M_r$,

$$
 (p-1)\int_0^\infty\!\!\int
 H_r\left(\frac{H_r}{crM_r}\right)^{p-1}
 Q_p(A,L)\,d\sigma\,\frac{dr}{r}
 \le \frac{\|f\|_2^2}{\sqrt p},\qquad
 Q_p(A,L)=2pA^2-(3p-1)AL+pL^2 .                           \tag{1}
$$

Use value zero for the integrand at $H_r=0$. Equality holds for every nonzero polynomial times a Gaussian $e^{-a x^2}$ with $\Re a>0$. The bound for $F_p$ is sharp even at a prescribed $r$ by spatial dilation. The stated range of $p$ comes from positivity of the quadratic form. We do not claim that range is optimal.

For example $Q_2=4(A-5L/8)^2+7L^2/16$. Thus, setting

$$
 S_r(x)=\int\frac{H_r(x,k)^2}{crM_r(x)^2}\,d\kappa(k),
$$

we get $\int_0^\infty\int M_r S_r L^2\,dx\,dr/r\le 16\|f\|_2^2/(7\sqrt2)$. The factor $S_r$ need not be bounded below. A large number of well separated frequency packets with comparable weights can make it small.

## The differential identity

First take polynomial times Gaussian data as in the theorem. In addition to $Z=H_r$, allow $Z=G_1*_x H_r$. Keep $M=M_r$ unchanged in both cases. Fix $\lambda>0$, set $s=-\log r$, and write

$$
 v=\frac Z{\lambda crM},\quad A=r\partial_x\log Z,\quad
 B=\frac1{2r}\partial_k\log Z,\quad
 \mathcal R=1+\left(r^2\partial_x^2+\frac1{4r^2}\partial_k^2\right)\log Z.
$$

Use the curvature $\mathcal R$ only off the zeros. It vanishes there for $Z=H_r$ and is nonnegative for the blur. In fact, after removing the factor $e^{-x^2/(2r^2)}$, $H_r$ is the squared modulus of an entire function in $x/(2r)-irk$ with a constant normalization. The log of that squared modulus is harmonic away from zeros. For a spatial average, differentiate the logarithm of the average. The gradient-square correction to the averaged log Laplacian is a nonnegative sum of variances. Equivalently each translated window gives a squared holomorphic modulus after the same factor is removed, since the extra real linear exponential can be absorbed into the holomorphic function. For the blur the integral in the translation variable is a squared Hilbert norm and its log is subharmonic by Cauchy–Schwarz.

For smooth $\Phi$ on $(0,\infty)$ put $w(v)=v\Phi'(v)>0$, $p(v)=1+vw'(v)/w(v)$. In the applications below $\Phi(v)=v^{p-1}$ with $Z=H_r$ and $p>1$, or $\Phi(v)=\sqrt v/(1+\sqrt v)$ with either $Z$. We claim

$$
 \frac{d}{ds}\int Z\Phi(v)\,d\sigma
  =\int Z w(v)\,[Q_{p(v)}(A,L)+\mathcal R]\,d\sigma .                 \tag{2}
$$

The scale derivatives are

$$
 \partial_s Z=-r^2 Z_{xx}+\frac1{4r^2}Z_{kk},\qquad
 \partial_s M=-r^2 M_{xx}.
$$

Indeed in the squared window integral with variables $y,y'$ the Gaussian factor is $G_r(x-(y+y')/2)e^{-(y-y')^2/(8r^2)}$. The two derivatives on the right treat its two factors separately. Spatial convolution with $G_1$ commutes with this equation.

The explicit $r$ in $v$ contributes $\int Zw$. For the other terms the two partial derivatives of $Z\Phi(v)$ in $Z,M$ are $\Phi+w,-Zw/M$. Integration by parts gives

$$
 \frac{d}{ds}\int Z\Phi(v)\,d\sigma
 =\int Zw\,[1+p(v)((A-L)^2-B^2)]\,d\sigma .
$$

A second integration by parts, this time in the formula for $\mathcal R$, gives

$$
 \int Zw(1-\mathcal R)\,d\sigma
   =\int Zw\,[p(v)(A^2+B^2)-(p(v)-1)AL]\,d\sigma .
$$

Adding the terms proves (2). For constant $p$ the matrix of $Q_p$ has determinant $(-p^2+6p-1)/4$ and first diagonal entry $2p$. For the bounded choice of $\Phi$,

$$
 w(v)=\frac{\sqrt v}{2(1+\sqrt v)^2},\qquad
 p(v)=1+\frac{1-\sqrt v}{2(1+\sqrt v)}\in[1/2,3/2],
$$

so $Q_{p(v)}$ is uniformly comparable to $A^2+L^2$.

Here are details justifying the differentiations. For polynomial times Gaussian input, $H_r$ is a strictly decaying Gaussian in $(x,k)$ times the modulus squared of a polynomial of the complex coordinate above. The polynomial has fixed degree with nonvanishing leading coefficient locally in $r$. Both $M$ and the blurred $Z$ are positive Gaussians times positive polynomials with polynomially bounded log derivatives on compact $r$ intervals. This follows also by evaluating the average of a squared polynomial against a Gaussian of fixed positive variance at each $r$. The leading homogeneous part in $(x,k)$ for the blur is positive away from the origin, since the conditional mean in the integration variable has a nonzero coefficient of $x$. For the power integrals, $H_r/M$ grows at most polynomially by completing the square in $k$. The bounded choice has bounded $w$ and $vw'$. At a pure zero of order $m$ of the holomorphic factor, $H_r=O(d^{2m})$ and the log gradient is $O(d^{-1})$ at distance $d$. Boundary terms from circles about the zeros vanish and the weighted squares are locally integrable. Differentiating the unsplit functional under the integral needs only first derivatives in $Z,M$, with the $M$ derivative multiplied by $M_s$. These bounds justify that step, including at colliding zeros.

## Endpoints and passage to general data

Use $G_0$ for the unit atom. Let $Z=G_b*_x H_r$ and $W=G_b*\rho$, $b=0$ or $1$. With $q=rk$, as $r\downarrow0$,

$$
 r^{-1} Z(x,q/r)\ \longrightarrow\ c W(x)e^{-2q^2}
            \quad\text{in }L^1(dx\,d\kappa(q)).
$$

For $b=0$, the scaled window amplitude, after removal of a constant phase at each $(x,q)$, is the Fourier transform in $h$ of $f(x+rh)g_1(h)$. Translation continuity and dominated convergence give $L^2(dx\,dh)$ convergence to $f(x)g_1(h)$ before transformation. Take modulus squares, then convolve for the other choice. Also $M_r\to\rho$ in $L^1$. Therefore for bounded $\Phi$ as in (2),

$$
 \lim_{r\downarrow0}\int Z\Phi(v)\,d\sigma
   =\int W(x)\,\Psi\!\left(\frac{W(x)}{\lambda\rho(x)}\right)\,dx,\qquad
 \Psi(z)=\int c e^{-2q^2}\Phi(ze^{-2q^2})\,d\kappa(q).               \tag{3}
$$

Use $\Psi(+\infty)=1$ and ignore $W=0$. The passage follows along an almost everywhere convergent subsequence of each subsequence using the $L^1$ convergence of the integrating densities.

For the power with $b=0,\lambda=1$ the same passage holds. Indeed for any $a>1$ Cauchy–Schwarz against $G_{ar}$ gives $H_r\le C_a r M_{ar}$. Hence for every $d>0$, choosing $a$ sufficiently close to one,

$$
 \int H_r\left(\frac{H_r}{crM_r}\right)^d d\sigma
 \le C_{a,d}\int M_r\left(\frac{M_{ar}}{M_r}\right)^d dx
 \lesssim_d\|f\|_2^2 .                                                \tag{4}
$$

For $d\ge1$ use Jensen in the probability with density $G_r(x-y)\rho(y)/M_r(x)$ in $y$, followed by $\int G_r(G_{ar}/G_r)^d<\infty$ when $d(1-a^{-2})<1$. For $d<1$ use Hölder. Applying (4) with a larger exponent controls the tails of any fixed power. This proves the zero endpoint of Theorem 1 since $\int c e^{-2p q^2}\,d\kappa(q)=1/\sqrt p$. It also proves continuity of the power functional under nonzero $L^2$ approximation at each fixed $r$, by $L^1$ convergence of the integrating densities and truncation of the power.

At infinity take first $f$ in $L^1\cap L^2$. On $|x|\le Rr$ we have $M_r(x)\gtrsim_{R,f}1/r$ for large $r$ while $Z\lesssim \|f\|_1^2/r$. Outside this interval the $Z$ mass has upper limit tending to zero as $R\to\infty$, by its spatial marginal. This proves the zero limit for the bounded function, and (4) gives it for the pure power. For arbitrary nonzero $f\in L^2$ the same lower bound on $M_r$ holds and $\sup_{x,k}H_r=o(1)$ by $L^2$ approximation, using the unit norm of the window. Thus both zero limits persist.

Equation (2) with $\Phi(v)=v^{p-1}$ now proves Theorem 1 for the indicated polynomials. They are dense by the Hermite basis. Use continuity at each $r$ for monotonicity in general and Fatou for (1), since the window and its spatial derivative converge pointwise under $L^2$ approximation. The formula $F_p^{f_a}(r)=F_p^f(ar)$ for $f_a(x)=\sqrt a f(ax)$ proves the sharpness assertion.

## An exact translation test

Return to the free wave $u=e^{it\partial_x^2}f$ on $J=[-1/2,1/2]$. At each time use $u(t)$ in place of $f$ in all the definitions, take $b=1$ and $\Phi(v)=\sqrt v/(1+\sqrt v)$. In particular $W=G_1*\rho$, $Z=G_1*_x H_r$, $v=Z/(\lambda crM_r)$. Use unit finite Hermite inputs with no common degree bound. These remain polynomials times complex Gaussians at each time by Fourier transformation.

For $0<r<1/2$, set $a_r=\sqrt{1-r^2}/(2r)$. At fixed $(t,x,k)$ take the probability on $(y,l)$ proportional to

$$
 G_r(x-y)\,G_{a_r}(k-l)\,H_1(t,y,l)\,dy\,dl .
$$

Write $V_r(t,x,k)$ for the variance of $l$ in this probability. In each integral below the time measure is $dt$ on $J$.

**Theorem 2.** The global transfer property [(V)](README.md) holds if and only if

$$
 \boxed{\displaystyle
 \lim_{\lambda\to\infty}\ \sup_f
 \int_J\int_0^{1/2}\!\!\int
 Z\,w(v)\left(\big|r\partial_x\log M_r\big|^2+r^2 V_r\right)
             d\sigma\,\frac{dr}{r}\,dt=0 .}                             \tag{5}
$$

The supremum is over the inputs just specified. Each full integral is uniformly bounded for all $\lambda>0$. In (5) it suffices to take any fixed positive upper cutoff less than $1/2$. The required estimate is uniform smallness, including arbitrarily small $r$.

First, (V) is equivalent to the uniform implication $\int_E\rho\to0\Rightarrow\int_E W\to0$ with this Gaussian. See [the translation argument](translation.md) for propagation to convolution powers and truncation of Gaussian tails. In more detail, the implication gives a uniform estimate with additive tolerance for unit data, which applies also to every translated event. Averaging translates iterates the implication for a compact uniform kernel, and each convolution power has positive lower density on compact subsets of the interior of its support. This gives the Gaussian implication by truncation. The converse uses the positive minimum of the Gaussian on $[-1,1]$. The two measurements change by at most twice the norm error for unit inputs, so testing finite Hermite sums suffices.

The implication is equivalent to $\sup_f\int_{\{W>\lambda\rho\}}W\to0$. Indeed the original mass on this set is at most $1/\lambda$ and the complement costs at most $\lambda\int_E\rho$ on any event. Since $\Psi$ is increasing, bounded, continuous at zero with value zero and positive at one, this is equivalent to uniform vanishing of the time integral of (3). Equations (2) and (3), the zero limit at infinity and nonnegativity show that the latter integral equals

$$
 \int_J\int_0^\infty\!\!\int
    Zw(v)\,[Q_{p(v)}(A,L)+\mathcal R]\,d\sigma\,\frac{dr}{r}\,dt .    \tag{6}
$$

In particular (6) is at most one. For every fixed $h>0$, the part $r\ge h$ equals the time integral of $\int Z\Phi(v)\,d\sigma$ at $h$ and tends to zero uniformly. To see this, use $Z\lesssim h M_{\sqrt{1+4h^2}}$ there by the pointwise estimate leading to (4) with $a=2$. The marginal is $M_{\sqrt{1+h^2}}$, bounded by a fixed multiple of $M_{\sqrt{1+4h^2}}$. Apply $\Phi(v)\le v^\delta$ with $0<\delta\le1/2$ so small that
$(1+\delta)(1-h^2/(1+4h^2))<1$. The Gaussian comparison of (4) bounds the result by $C_h\lambda^{-\delta}$.

It remains to identify the small scales. Two exact formulas are

$$
 \begin{aligned}
 Z &= G_r*_x G_{a_r}*_k H_1 ,\\
 \mathcal R &= r^2\partial_x^2\log Z-\frac{r^2}{1-r^2}
                 +\frac{4r^2}{(1-r^2)^2} V_r .                       \tag{7}
 \end{aligned}
$$

Here convolution in $k$ uses Lebesgue measure. For the first formula use the squared window integrand above. The midpoint Gaussian has variance $1+r^2$ on both sides, and in the difference variable $d=y-y'$ the factors agree by $1/8+a_r^2/2=1/(8r^2)$. For the second, differentiate the first twice in $k$ to get $\partial_k^2\log Z=-a_r^{-2}+a_r^{-4} V_r$.

The original definition $Z=G_1*_x H_r$ gives

$$
 \int Z \left(|\partial_x\log Z|^2+|\partial_x^2\log Z|\right)d\sigma
 \le 2\|G_1'\!/\sqrt{G_1}\|_2^2+\|G_1''\|_1 .
$$

Use Cauchy–Schwarz in the convolution for the first derivative and the log derivative formula for the second. Hence all $A^2$ contributions are bounded by $C h^2$ on $0<r<h<1/2$, even after dropping the weight $w$. The error terms of (7) have the same integrated absolute bound. The positive form in (6) is comparable to $A^2+L^2$ plus the curvature. Thus on $0<r<h$ each of (5) and (6) is bounded by a constant times the other plus $C h^2$. This proves uniform boundedness in (5). On $h\le r<1/2$ the vanishing of (6) already controls the $L^2$ term. For the variance term one also needs the weighted errors of (7) to vanish there. Here are the details.

The same Gaussian differentiation in position yields $\partial_x^2\log Z\ge-1$ directly from $Z=G_1*_x H_r$. Thus $r^2 V_r\lesssim\mathcal R+r^2$. Since $w\le\Phi$, (2) bounds $\int Zw$ for $r\ge h$ by the functional at $h$, already known to vanish uniformly. This proves vanishing of the variance term on that interval. First take the large-$\lambda$ upper limit at fixed $h$, then decrease $h$ to zero. This proves (5) in both directions.

## What the two tests distinguish

The weight $w(v)$ is largest when the energy of a unit spatial window in a frequency range of width about $1/r$, measured by $Z/r$, is comparable to $\lambda M_r$. The first test counts changes in the spatial density there. The second counts separation of contributing frequencies, even when the spatial density has a small derivative. Formula (1) uses the same unblurred field in numerator and denominator. It does not justify discarding the spatial blur in (5).

For each individual finite Hermite wave the limit in (5) follows from (3) since its real spatial zeros have measure zero. A sequence failing (V) would retain a positive amount of one of the two costs at arbitrarily small scales with $\lambda\to\infty$. An event failing (V) would still need to supply thick masks for a counterexample to observation. We have neither a uniform decay proof nor such a construction.

[Reproducible checks](../../../checks/plane-line/check_squeeze.py) test the quadratic form, the Gaussian window identities, the variance formula and the scale derivative against numerical quadrature. They do not decide the uniform limit.
