# Balanced masks on every Hermite window

28 December 2026. AI-generated working proof. This strengthens the local estimate for the magnetic representation, leaving its long chords unresolved.

In [the magnetic test](magnetic.md) the potential of a balanced detector is nearly constant on the lowest Landau level in an $L^2$ multiplier norm. The **same convergence holds uniformly over all single levels**. This includes arbitrarily high levels chosen after the mask. We prove the estimate by a fourth moment with a sharp dependence on the window order, then localize at a radius depending on that order.

## Statement

Use normalized real Hermite functions $h_n$, phase point $z=(q,p)$, $d\nu=dq\,dp/(2\pi)$, $T_z f(x)=e^{ip(x-q/2)}f(x-q)$ and the isometries

$$
 S_n f(z)=\langle f,T_z h_n\rangle ,
 \qquad \langle f,v\rangle=\int f\,\overline v .
$$

We call the range of $S_n$ the level of order $n$. The ranges are mutually orthogonal by Plancherel in $p$ and integration in $q$. Let $0\le g(\theta,x)\le1$ be measurable, with integral $\eta\ell$ on every cell $[j\ell,(j+1)\ell)$ at almost every $\theta$ and $0<\ell\le1$. No reflection symmetry is needed. Use $d\theta_*=d\theta/(2\pi)$ over a full period, $x_\theta=q\cos\theta+p\sin\theta$, and

$$
 b_\beta(z)=\int\beta(\theta)(g(\theta,x_\theta)-\eta)\,d\theta_* .
$$

**Theorem.** Uniformly for every $n\ge0$,

$$
 \|b_\beta S_n f\|_{L^2(d\nu)}
       \le C\ell^{1/4}\|\beta\|_{L^2(d\theta_*)}\|f\|_2 .               \tag{1}
$$

In particular multiplication by $b_\beta$ on the direct sum of any $m$ distinct levels has norm at most $C\sqrt m\,\ell^{1/4}\|\beta\|_2$. The location and spacing of the orders are free. For fixed real $L$ the same bound with a constant depending on $L$ holds for $e^{La}-e^{L\eta}$ with $a=\eta+b_1$, omitting the factor $\|\beta\|_2$. This follows from the scalar mean value theorem.

There is also a measurement consequence. Write $V_\theta=e^{-i\theta(D^2+X^2-1)/2}$ for the oscillator rotation, and let $v$ be a unit vector in any $m$ Hermite orders. For unit $f$,

$$
 \left|\int g(\theta,x-y)|V_\theta f(x)|^2|V_\theta v(y)|^2
                         \,dx\,dy\,d\theta_*-\eta\right|
                  \le C\sqrt m\,\ell^{1/4}.                            \tag{2}
$$

Indeed for $S_v f(z)=\langle f,T_z v\rangle$ use the direct sum assertion. Rotation covariance $V_\theta T_z=T_{(x_\theta,-q\sin\theta+p\cos\theta)}V_\theta$ followed by Plancherel in the second rotated coordinate identifies the left side with $|\int b_1 |S_v f|^2d\nu|$. The input $f$ has no spectral restriction. The averaging against a separate window in (2) is important.

## Fourth moment at a single order

For $c_j=4^{-j}\binom{2j}j$ one has

$$
 \int |S_n f|^4\,d\nu\le \tfrac12 c_n\|f\|_2^4.                         \tag{3}
$$

The constant is attained for $f=h_0$. To check this, rotate the two copies of the input to center and difference coordinates,

$$
 f((X+Y)/\sqrt2)f((X-Y)/\sqrt2)=\sum_{j\ge0}F_{2j}(X)h_{2j}(Y).
$$

The corresponding product of two $h_n$ is

$$
 \sum_{j=0}^n(-1)^j\sqrt{c_j c_{n-j}}\ h_{2(n-j)}(X)h_{2j}(Y).
$$

This follows by applying the two normalized powers of the creation operators to the Gaussian product. The product of the two creation operators becomes half the difference of their squares, giving the coefficients by the binomial theorem. Equal displacements act by $T_{\sqrt2 z}$ on $X$ and leave $Y$ fixed. Consequently

$$
 \int|S_n f|^4\,d\nu
      =\tfrac12\sum_{j=0}^n c_j c_{n-j}\|F_{2j}\|_2^2.
$$

Here the factor $1/2$ is the phase plane Jacobian and all cross terms vanish by orthogonality of the window orders. Since $c_{j+1}/c_j=(2j+1)/(2j+2)$ is increasing, $c_j c_{n-j}\le c_n$. Parseval gives (3). Only $j=0$ contributes for the stated equality case.

## Localizing the moment

Put $R=\sqrt{n+1}$ and tile the phase plane by squares $Q$ of side $R$. We claim

$$
 \left(\int_Q|S_n f|^4d\nu\right)^{1/2}
   \lesssim R^{-1/2} m_Q,\qquad
 m_Q=\int e^{-\operatorname{dist}(z,Q)/R}|S_0f(z)|^2d\nu(z).
                                                                         \tag{4}
$$

Split $f=S_0^* S_0 f$ at distance $10R$ from $Q$ in this representation. For the near input, its squared norm is at most $e^{10}m_Q$, and $c_n\lesssim 1/R$ by the central binomial bound. Apply (3). For the other input use, for $w\in Q$,

$$
 |\langle T_z h_0,T_w h_n\rangle|^2
       =e^{-|z-w|^2/2}\frac{(|z-w|^2/2)^n}{n!}
       \lesssim e^{-|z-w|^2/4}\qquad (|z-w|\ge10R).
$$

The equality follows by the Hermite generating function. For the bound take $n=0$ directly, and for $n>0$ use $n!\ge(n/e)^n$ and $|z-w|^2/(2n)\ge50$. Cauchy–Schwarz with the weight defining $m_Q$ bounds the squared output of the far input by $C e^{-c R^2}m_Q$ pointwise on $Q$, proving (4). Also $\sum_Q m_Q\lesssim\|f\|_2^2$ by exponential summability on the scaled lattice.

By (4) of [the magnetic note](magnetic.md), applied on a disk containing $Q$ with radius $R$,

$$
 \int_Q|b_\beta|^2 d\nu\lesssim R\ell\|\beta\|_2^2.
$$

This uses the exact cell means and polar Plancherel. In brief, truncate $g-\eta$ to the full cells meeting the projection of the disk. Its primitive in position has $L^2$ norm at most $C\ell\sqrt R$ and the function itself has norm at most $C\sqrt R$ for each angle. The polar Jacobian puts $1/|\xi|$ on the squared one-dimensional transform, so Cauchy–Schwarz gives the asserted product. Since $|b_\beta|\le\|\beta\|_2$, the integral of $|b_\beta|^4$ on $Q$ is at most $C R\ell\|\beta\|_2^4$. Multiply its square root by (4) and sum in $Q$ to prove (1).

## Frequency coefficients of analytic factors

For fixed $z$ let $G_z$ be analytic in the disk variable $w=e^{-i\theta}$ with real part the Poisson extension of $g(\theta,x_\theta)$ and $G_z(0)=a(z)$. Denote by $d_j(z)$ the Taylor coefficients of $e^{L G_z(w)}-e^{L\eta}$. For every integer $N\ge1$,

$$
 \sum_{j=0}^{N}\|d_j S_n f\|_{L^2(d\nu)}^2
        \lesssim_L (1+N)\sqrt\ell\|f\|_2^2                            \tag{5}
$$

uniformly in $n$. Indeed the exponential is Lipschitz on the vertical strip $0\le\Re z\le1$. Apply angular Parseval at radius $\exp(-1/N)$, use this Lipschitz estimate, and apply Parseval again to $G_z-\eta$. Its coefficients are $b_1$ and twice $b_\beta$ for individual angular characters. Now (1) and a geometric sum prove (5). Complex conjugation gives the same norm assertion for the reflected coefficients.

The bound is informative below $N=o(\ell^{-1/2})$ and controls no common truncation of the entire tail. In particular (1) concerns multiplication by the potential. The magnetic line integral involves its derivative, and the full superposition of orders is unrestricted. These estimates do not give the exponential threshold in the magnetic test or observation from the unaveraged detector.

[Finite checks](../../../checks/plane-line/check_landau.py) test the coefficients, the sharp fourth constant and the displacement normalization. The estimates on infinite-dimensional spaces are analytic.
