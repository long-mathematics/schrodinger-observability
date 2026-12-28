# A magnetic line integral test at a shrinking mesh

28 December 2026. AI-generated research note. The norm bound at the end is open. This is a reduction for the original some-time question. It also gives an exact identity for an arbitrary measurable angular weight. No external review is claimed.

The [full-period reduction](oscillator.md) and [tangent test](../progressions/tangent-synthesis.md) motivate replacing the free time slab by a circle. In this formulation the interior evaluation has no phase and the only scale in the exponential is its own parameter. The squared norm can be written entirely in terms of the angular average of the weight, via a connection on the phase plane. The use of holomorphic factors in ray transforms has a broader precedent in work of [Paternain, Salo and Uhlmann](https://arxiv.org/abs/1108.1118). All calculations needed for the test are given below.

## A balanced weight

Use the period measure $d\theta_*=d\theta/(2\pi)$, and set

$$
 V_\theta=e^{-i\theta(D^2+X^2-1)/2},\qquad
 u_\theta=V_\theta f,\qquad h_0(x)=\pi^{-1/4}e^{-x^2/2},\qquad h=h_0(0).
$$

Here $X$ is position and $D=-i\partial_x$. A negative answer to the some-time question in the plane gives unit inputs and angular detectors $E$ with mesh $\ell\downarrow0$, coverage at least a fixed $\eta>0$ on each cell $[j\ell,(j+1)\ell)$ for almost every angle, and

$$
 \int 1_E |u_\theta|^2\,dx\,d\theta_*=o(1).
$$

See [the plane–line equivalence](../../../papers/plane-line.tex) and [the lens change of variables](oscillator.md). We can use finite Hermite sums since approximation in $L^2$ preserves this limit. We may repeat the first half of the masks with spatial reflection since $V_{\theta+\pi}f(x)=V_\theta f(-x)$. Choose $0\le g\le 1_E$ satisfying $g(\theta+\pi,x)=g(\theta,-x)$ and

$$
 \int_{j\ell}^{(j+1)\ell}g(\theta,x)\,dx=\eta\ell. \tag{1}
$$

For instance multiply the indicator on each cell by the ratio of required to actual coverage. Choosing the leftmost portion of the required length on the first half-period also gives binary weights. Measurability follows from integrating the sections up to each rational endpoint and taking a quantile. Null boundary points are immaterial.

## The angular identity

Let $z=(q,p)$, $d\nu(z)=dq\,dp/(2\pi)$, $J(q,p)=(-p,q)$, $n_\theta=(\cos\theta,\sin\theta)$ and $m_\theta=Jn_\theta$. Write $x_\theta=z\cdot n_\theta$, $y_\theta=z\cdot m_\theta$ and $z_\theta(x,y)=xn_\theta+ym_\theta$. With inner product linear in the first entry define

$$
 T_z f(s)=e^{ip(s-q/2)}f(s-q),\qquad S f(z)=\langle f,T_z h_0\rangle,\qquad
 a(z)=\int g(\theta,x_\theta)\,d\theta_* .
$$

The transform $S$ is an isometry into $L^2(d\nu)$ by Plancherel in $p$. For each $z$ on the angular circle let $G_z=g(\theta,x_\theta)+i B_z(\theta)$ be the boundary value of the holomorphic function in $w=e^{-i\theta}$ with real part the Poisson extension and $G_z(0)=a(z)$ at the disk center. Thus $B$ has mean zero and multiplier $-i\operatorname{sgn} j$ on $e^{-ij\theta}$. These definitions make sense for every measurable $0\le g\le1$, using $L^2$ limits in angle and local $L^2$ in $(\theta,z)$.

For real $L$ define the line integral

$$
 \mathcal T_{g,L}b(\theta,x)
  = h^{-1}\int_{\mathbb R} e^{ixy/2-iL B_{z_\theta(x,y)}(\theta)}
                  b(z_\theta(x,y))\,\frac{dy}{2\pi}. \tag{2}
$$

In all applications here $b=S f$ for a finite Hermite sum and has Schwartz decay. The output is in $L^2(dx\,d\theta_*)$ for each such input, without claiming a uniform bound. At $L=0$ this gives $V_\theta f$ by Fourier inversion and rotation covariance.

For finite Hermite sums $f,v$ the exact formula is

$$
 \left\langle e^{Lg} V_\theta f,\mathcal T_{g,L}S v\right\rangle_{x,\theta}
    =\int e^{La(z)} S f(z)\overline{S v(z)}\,d\nu(z). \tag{3}
$$

In fact $F_z(\theta)=e^{-ix_\theta y_\theta/2} u_\theta(x_\theta)$ is the boundary trace of a function analytic in $w$ with center value $h S f(z)$. To check this, $V_\theta T_z=T_{(x_\theta,y_\theta)}V_\theta$ by the oscillator equation. Thus $F_z=(V_\theta T_{-z}f)(0)$ has only powers $w^j$ with $j\ge0$ by the Hermite expansion, with constant term as claimed. The angular trace is smooth for these data. Multiply by $e^{L G_z}$, a bounded analytic factor. Angular averaging gives the center value $h e^{L a(z)} S f(z)$. This also follows using radial limits in $L^2$, since the exponential is Lipschitz on a fixed vertical strip for real $L$. Multiply by $\overline{S v(z)}/h$, integrate over $z$ and use the rotation to $(x,y)$. Schwartz decay of $S v$ and boundedness of $u_\theta$ justify the interchange.

## Local size of the potential

For (1), every $R\ge\ell$, disk $B_R(z_0)$ and $\beta\in L^2(d\theta_*)$,

$$
 \int_{B_R(z_0)}
 \left|\int \beta(\theta)[g(\theta,x_\theta)-\eta]\,d\theta_*\right|^2 d\nu(z)
 \lesssim R\ell\|\beta\|_2^2. \tag{4}
$$

For each angle restrict $g-\eta$ to the full cells meeting the projection of the disk. The restricted function $b_\theta$ has spatial $L^2$ norm at most $C\sqrt R$. Its primitive from $-\infty$ has compact support in the same interval and norm at most $C\ell\sqrt R$ by the exact cell means. Consequently

$$
 \int_{\mathbb R}|\widehat b_\theta(r)|^2\,\frac{dr}{|r|}
 \le \|\widehat b_\theta\|_2\|\widehat b_\theta/r\|_2
 \lesssim R\ell.
$$

Fourier inversion in $x$ on these restricted functions and polar coordinates $\xi=r n_\theta$ in the phase plane give an upper bound for the full-plane squared norm of their backprojection by a constant times

$$
 \int|\beta(\theta)|^2 \int |\widehat b_\theta(r)|^2\,\frac{dr}{|r|}\,d\theta_*.
$$

Indeed the Jacobian is $|r|$ and the multiplicity two. The computation is valid against Schwartz tests by Fubini and then in $L^2$ by the displayed bound. On the disk the backprojection is unchanged, proving (4).

When $\ell\le1$, (4) gives

$$
 \|(a-\eta)S f\|_{L^2(d\nu)}\lesssim\sqrt\ell\|f\|_2. \tag{5}
$$

Indeed $S=S S^*S$ and $|\langle T_w h_0,T_z h_0\rangle|=e^{-|z-w|^2/4}$. Cauchy–Schwarz therefore bounds $|S f|^2$ by a fixed multiple of a Gaussian average of $|S f|^2$. Apply (4) on unit disks and sum the Gaussian tails. The same argument works for the angular coefficient in (4), uniformly in the Fourier order when $\beta$ is a character.

## What failure would force

For an invisible sequence as above and each fixed $L\ge0$, (3)–(5) and Cauchy–Schwarz yield

$$
 \liminf \|\mathcal T_{g,L}S f\|_{L^2(dx\,d\theta_*)}\ge e^{L\eta}. \tag{6}
$$

Indeed the right side of (3) at $v=f$ tends to $e^{L\eta}$ and $\|e^{Lg}V_\theta f\|_2^2\le 1+(e^{2L}-1)\int_E|u_\theta|^2$. All fixed parameters $L$ are tested on the **same** sequence. In fact the output norm on $E^c$ has the same lower limit bound if the full norms stay bounded, since the contribution of $E$ to (3) then vanishes.

There is an exact operator constraint as well. Write $\mathcal V f(\theta,x)=V_\theta f(x)$. For fixed $L$ and balanced weights,

$$
 \|\mathcal V^* e^{Lg}\mathcal T_{g,L}S f - e^{L\eta}f\|_2
      \lesssim_L\sqrt\ell\|f\|_2.
$$

This follows by testing (3) against arbitrary finite Hermite sums and using (5). The weight $e^{Lg}$ in this identity matters.

## A kernel involving only the potential

Take first smooth $g$ with the reflection symmetry. The period-$\pi$ Hilbert formula in our convention reads

$$
 B_z(\theta)=\frac1\pi\,\operatorname{pv}
 \int_{\theta-\pi/2}^{\theta+\pi/2}
      \cot(\varphi-\theta)\,g(\varphi,z\cdot n_\varphi)\,d\varphi.
$$

The derivative in direction $m_\theta$ supplies $\sin(\varphi-\theta)$, so

$$
 \partial_y B_{z_\theta(x,y)}(\theta)=\partial_{n_\theta} a(z_\theta(x,y)).
$$

Thus the derivative of the phase in (2) along the line is the $m_\theta$ component of

$$
 \mathcal A(z)=\tfrac12 Jz-LJ\nabla a(z),
 \qquad \operatorname{curl}\mathcal A=1-L\Delta a .
$$

For a chord from $z$ to $w$, define $\Gamma(z,w)=\int_{[z,w]}J\nabla a\cdot d\zeta$ using the oriented segment. This equals $B_w(\theta)-B_z(\theta)$ for $w-z$ parallel to $m_\theta$. Either of the two angle choices gives the same value by reflection. For bounded measurable symmetric $g$ use this difference as the definition for almost every pair. The derivative identity holds distributionally by smooth approximation, locally in $(\theta,z)$. The difference on chords is also the limit in measure on bounded sets of pairs for smooth symmetric approximations converging in local $L^2$ with a uniform bound. In fact angular Hilbert transformation converges in local $L^2$ on each phase disk, and the chord parameterization below permits passing to pairs.

Expanding (2) gives

$$
 \|\mathcal T_{g,L} b\|_2^2
 =\frac1{\sqrt\pi}\iint
 \frac{b(z)\overline{b(w)}}{|z-w|}
 \exp\!\left(-\tfrac i2 (Jz)\cdot w+i L\Gamma(z,w)\right)
                 d\nu(z)\,d\nu(w). \tag{7}
$$

To check the constant, at fixed $\theta$ write $z=xn_\theta+ym_\theta$ and $w=z+r m_\theta$. Then $dx\,dy=dz$ and $d\theta\,dr$ covers the $w$ plane twice with density $1/|z-w|$. The factor from $h^{-2}$ is $\sqrt\pi$. The difference of the unperturbed phases is $-xr/2=-(Jz)\cdot w/2$. The singularity is locally integrable and the formula is absolutely convergent for Schwartz $b$.

The part of (7) with $|z-w|\le R$ has absolute value at most $R\|b\|_2^2/\sqrt\pi$ by the Schur bound. In particular for $b=S f$ in (6), the part at distances greater than $\tfrac12\sqrt\pi e^{2L\eta}$ has limit inferior at least $\tfrac12 e^{2L\eta}$, at every fixed $L$. Symmetry makes both parts real. This conclusion concerns signed integrals. It shows where cancellation would have to fail despite the small local oscillation in (4).

## Sufficient estimate and limitations

For each fixed $\eta>0$ take the supremum of the norm in (6) over unit finite Hermite sums and symmetric weights satisfying (1) with mesh at most $\delta$. Denote the decreasing limit as $\delta\downarrow0$ by $C_\eta(L)$, allowing infinity. **One** value of $L>0$ with $C_\eta(L)<e^{L\eta}$ rules out invisible sequences of that coverage. Proving this for every $\eta>0$ would settle the some-time problem. It suffices to take the supremum over binary weights, or to construct one admissible weight for each mask with such a uniform strict bound.

At $L=0$ the norm is one. A bound of the same order for each fixed positive $L$ with an error tending to zero with the mesh would be too strong in general. To see the issue, differentiate (3) at zero on finite Hermite sums. This is justified by the angular $L^2$ bound on $B_z$ and rapid decay of $S f$. It gives

$$
 \frac12\left.\frac{d}{dL}\right|_{0}\|\mathcal T_{g,L}S f\|_2^2
  =\int a |S f|^2\,d\nu-\int g|u_\theta|^2\,dx\,d\theta_* .
$$

In fact (3) itself implies
$\|\mathcal T_{g,L}S f\|_2^2\ge(\int e^{La}|S f|^2d\nu)^2/\int e^{2Lg}|u_\theta|^2$
for unit input. For an example with a fixed deficit in the measured energy, take a broad superposition with two overlapping envelopes on a whole arc.

On $|\theta|\le\pi/4$ use the lens formula with $t=\tan(\theta)/2$. Take the free input proportional to

$$
  A^{-1/2}h_0(x/A)\big(e^{iNx}+e^{-iNx}\big),\qquad A=N^3.
$$

In free coordinates $X=x/\cos\theta$ its density differs by $o(1)$ in spatial $L^1$, uniformly on this arc, from $A^{-1}|h_0(X/A)|^2(1+\cos(2NX))$, with the usual change of density $dx/\cos\theta=dX$. This follows by Galilean translation by at most $N$ relative to width $A$ and the envelope time $t/A^2$. In every cell of length $\ell=N^{-1/2}$ take the lowest $\eta$ fraction of the cosine. Each cell contains many periods, so the mean of the selected intensity divided by its slow factor is $\eta-\sin(\pi\eta)/\pi+o(1)$ uniformly. Freezing the slow factor costs $O(\ell/A)$ in summed integral by its derivative norm. On the rest of a half-period use a fraction $\eta$ of lowest actual density per cell, and reflect. The full angular measurement is at most $\eta-\sin(\pi\eta)/(2\pi)+o(1)$. Approximation by finite Hermite sums preserves this upper bound. For $0<\eta<1$ the displayed norm lower bound for binary $g$ now exceeds one by a fixed amount for all sufficiently small fixed $L>0$.

The estimate (4) by itself cannot justify dropping the perturbation in (7). The phase involves a derivative integrated over a segment, with no derivative bound uniform in the mesh. The example also shows why replacing the exact exponential threshold by asymptotic isometry would change the question.

## Reproducible calibrations

The [check script](../../../checks/plane-line/check_magnetic.py) tests the line derivative on the algebraic modes $e^{in\theta}x^d$ with $n+d$ even using integer arithmetic. It also checks the angular mean on Hermite inputs by two periodic quadratures. For the phase calculation alone, the unbounded polynomial $g=x^2$ gives $B_z(\theta)=x_\theta y_\theta$ and $a=|z|^2/2$. On $b=S h_0=e^{-|z|^2/4}$ both (2) and (7) then give the squared norm

$$
 \sqrt{\frac{2}{1+(1-2L)^2}}.
$$

In (2) integrate the Gaussian in $y$ first. In (7) set $w=z+v$ and integrate the midpoint to get $\exp[-(1+(1-2L)^2)|v|^2/8]$ before the radial integral $d|v|/\sqrt\pi$. The script evaluates both integrals by Gauss–Hermite quadrature. None of these finite checks establishes a uniform bound for the balanced weights.
