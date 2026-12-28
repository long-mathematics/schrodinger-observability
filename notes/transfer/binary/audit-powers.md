# Audit of the arithmetic obstruction and superlinear gap result

Both arguments pass this audit. The arithmetic test disproves the proposed extension of the mixed second moment (4), even at the root for a vanishing weight parameter, while its final stopped variance has the desired bound. The superlinear extension proves the same hierarchy theorem for each fixed exponent strictly larger than one. Neither statement decides observation for unrestricted spectra. This audit uses the base-case line, packet, and stopping calculations checked in [audit-continuous.md](audit-continuous.md), including the corrected phase $\omega_j=\exp(i d_j(x+H_{<j})+2\pi i U_j)$.

## Arithmetic progression on the two-torus

Use angles of period $2\pi$ and normalized measure. If the first child starts at $j_0$, then the coefficient of spatial harmonic $h>0$ in its normalized intensity is

$$
m^{-1}\sum_{a=0}^{m-h-1}
           e^{-is(2(j_0+a)h+h^2)}.
$$

The analogous coefficient in the second child has $j_0+m+b$ in place of $j_0+a$. Multiplying the first coefficient by the conjugate of the second and adding the negative harmonics gives precisely the expression for $Z$. Its displayed positive frequencies have indices $2h(m+b-a)\ge2h(h+1)>0$. Thus positive and negative parts do not overlap, and collisions between different positive $h$'s have the same sign. For $r=m-h$, the differences of two indices have multiplicities $r-|j|$ for $|j|<r$, giving sum of squares

$$
r^2+2\sum_{j=1}^{r-1}j^2=(2r^3+r)/3 .
$$

Summing the same-$h$ terms with factor $2/m^4$ yields

$$
(m-1)^2/(3m^2)+(m-1)/(3m^3).
$$

This is at least $1/12$ for $m\ge2$. The levels where $m\ge2$ number $d-1$, each with normalized parent mass one in total and $pq=1/4$. The root alone has this lower bound when $N\ge4$, and $H_{\rm root}=\delta=1/N$ yields the fixed weight $2^{-a}$. Hence even a root-only mixed bound decaying as a positive power of $\delta$ fails.

In the stopped computation the ordered nonzero differences $(i-j,i^2-j^2)$ are distinct since division of the second coordinate by the first gives $i+j$. For a general normalized coefficient vector the diagonal is one. Each ordered pair survives with multiplier $(1-r_I)^M$ attached to its first common ancestor. Orthogonality gives exactly $2\sum_I r_I^2pq(1-r_I)^{2M}$. Averaging the parent-minus-child share differences over a random leaf produces this same sum. The decreasing function of the parent share is the minimum on each path interval, giving the upper integral $1/(2M+1)$. No comparison of the mixed terms separately is needed.

## Realization by unit waves on the line

For fixed $N,K$ the individual spectra eventually have radii $1/(10B)$ about the distinct integer centers $Kj$. Thus the norm is exactly one, and each component is a valid site wave. The Galilean change of variables gives exactly the translated envelope in [dense-test.md](dense-test.md). At $x=BX_0$, the density has the expression

$$
BN D_{Kj}(t,BX_0)=\int w(h)
       |G(X_0-(h+2Kjt)/B)|^2\,dh .
$$

It tends to $\kappa |G(X_0)|^2$ uniformly on compact sets of $(X_0,t)$ by truncating the kernel tails. This calculation uses the transported initial density. The actual time-evolved envelope has the same local limit by Fourier inversion at rescaled time $t/B^2$.

More explicitly the replacement for $B c_L(t,BX_0,h)$, with error tending to zero in $L^2(dh)$ uniformly on compact sets, is

$$
\frac{|G(X_0)|^2}{N}\sum_{i,j\in L}
  e^{iK(i-j)BX_0-itK^2(i^2-j^2)}
       \widehat\chi(h-K(i-j)).
$$

Plancherel in the displacement variable proves the error estimate because there are finitely many terms, their envelopes are uniformly bounded by the integrable Fourier amplitude of $G$, and $\chi$ is Schwartz. Only equal spatial differences contribute in the product of two correlations. The zero difference lies below the high cutoff, all other packets above it. The oscillatory factors in the center cancel. Consequently the limiting numerator after multiplying by $B^2$ is

$$
(m/N)^2 |G(X_0)|^4\|\widehat\chi\|_2^2 Z(K^2t).
$$

The scaled denominator tends to $(m/N)^2\kappa^2 |G(X_0)|^4$. These limits verify the proposed constant with the unnormalized Fourier transform. On a chosen compact interval where $|G|$ is bounded below, division is uniform. There the proportions tend to one half, and $H_I\to1/(2m)$ for a parent of two size-$m$ children. The spatial Jacobian $B$ cancels the $B^{-1}$ in $D_I$. The weighted unit slab contributes at least a fixed positive factor because $\mu$ is bounded below there and complete temporal periods of length $2\pi/K^2$ cover a fixed fraction. Constants can be fixed before varying $N,K$. All approximations only need to hold after the finite tree and the spacing have been chosen.

For the stopped expression, at points with $G(X_0)\ne0$ the sampling shares converge to their uniform values. The difference of the two squared-density sums after multiplying by $B$ is approximated by $|G(X_0)|^2(Y_M-1)$ evaluated at $z=K(BX_0+v)$, $s=K^2t$. The displaced $\chi(v)^2$-integral of its squared modulus equals the full normalized spatial average times $\|\chi\|_2^2$ because the Fourier radius of $\chi^2$ is two. This removes the rapid spatial phase before the limit. Dividing by $BD\to\kappa |G|^2$ leaves the factor $|G|^2/\kappa$, which integrates to $1/\kappa$. Covering the temporal slab by whole periods costs a bounded factor for the nonnegative average.

For domination, the packet bounds and spatial moderation give

$$
\int\chi(v)^2|Y_M-X|^2dv\lesssim_N D(t,BX_0)^2.
$$

Indeed each candidate partition is disjoint and Cauchy–Schwarz costs at most the finite number of leaves. The rescaled integrand is thus bounded by a constant times $BD(t,BX_0)$, which also tends to zero at zeros of $G$. For large $|X_0|$ split the displayed density convolution at $|h|=B|X_0|/2$, taking $|X_0|$ larger than a fixed multiple of $1+KN$. The inner part has rapid decay from $G$. In the outer part use $\sup w\lesssim(B|X_0|)^{-20}$ and integrate the squared envelope in $h$, obtaining $B\|G\|_2^2$. This proves the claimed integrable majorant with exponent 20. Taking a diagonal sequence sufficiently large for all $M$ up to the current tree depth preserves the assertion for every fixed $M$, simultaneously with the mixed lower bounds.

## Changes for every fixed superlinear exponent

Fix $\lambda>1$, $\theta=1-1/\lambda$, $a=\min(1/8,\theta)$. The cone of admissible constants is allowed to depend on $\lambda$. The cube count and (8) only need large proportional separation. In the inherited dephasing calculation the scalar damping (10) holds throughout $0<a\le1/8$. Constants in absorbing the weight-derivative contribution can depend on $a$. The remaining leakage has size at most

$$
C_\lambda\delta^aD_Ig_I^{a-4\theta}
$$

apart from the integrable time factor, since $b_L/g_I,b_R/g_I\lesssim g_I^{-\theta}$ and $\#I\lesssim g_I$. The exponent is negative. Along every path gaps increase at least geometrically, so the summed charge is bounded by a constant times $\delta^a D$. The separate unweighted argument uses $a=0$.

For (13) sum $|d_j|^{-\theta}(1+\log(2+|d_j|)+|\log\epsilon|)$. Its tail above $K$ is at most $C_\lambda K^{-\theta}(1+\log(2+K)+|\log\epsilon|)$ for large $K$. At fixed $K$, divide by $|\log\epsilon|$ and send $\epsilon\to0$, then increase $K$. For (14) smooth reproduction has differentiated kernel bounded by $C_N b^2(1+b|x|)^{-N}$. Young's inequality on the near part and summation of the polynomially bounded local norms on the far part give $O(b)$ in local spatial $L^2$. Thus the omitted shifts cost $O(|d_j|^{-\theta})$ and the phase of later shifts $O(|d_j|^{1-\lambda})$, at most the same order. The same derivative bound for the core uses the first retained width. The scalar and amplitude-vector errors have $L^2$ norm $O_\lambda(K^{-\theta})$, uniformly for each angle choice. Chebyshev costs $O_\lambda(K^{-\theta})$ at threshold $K^{-\theta/2}$. Apply the martingale estimate on the original probability space and add this exceptional probability by a union bound. One must not condition the martingale on the good-error set. The terminal second moment remains bounded by the approximation and local Bessel bounds, so this gives (14) in the original order of limits.

## Mixed variance at superlinear separation

For $|h|\le g_I^\theta$ the original proof of (16) applies unchanged, including its degree-zero terms. The spectral uncertainty $(b_L+b_R)(|h|+1)$ is $O(g_I)$. Restricting the $h$-integration to a smaller range does not cause loss in the fourth powers, and the unchanged whole-side correlation at each retained $h$ preserves cancellation at degree zero.

Each primitive cross correlation at $A$ has support between $g_A/2$ and $2g_A$ in absolute frequency. In the high range its contribution thus requires $g_A>\tfrac12g_I^\theta$. At depth $s\ge1$ below $I$ any descendant width is at most $g_I^{\lambda^{-s}}$, by iterating $b_{\rm child}\le(g_{\rm parent}/A)^{1/\lambda}$. Choose $d$ with $\lambda^{-d}<\theta/2$, then $A$ large enough that $g_I^{\theta/2}<\tfrac12g_I^\theta$ for all splits. All contributing primitives are strictly above depth $d$. Refining their two children to that depth gives boundedly many pairs, depending on $\lambda$ alone. Any earlier leaf has width one.

For a fixed refined pair left and right the time frequency is centered at

$$
(v_{U'}+v_{V'}-v_U-v_V)h .
$$

The slope in modulus is at least $2g_I$ since the two primed sites are on the other side of the split. The radius is $O(g_I)$. The uncertainty one in spatial difference contributes $O(g_I)$, and uncertainty of the sums contributes at most $C_\lambda g_I^{\theta/2+1/\lambda}$, with exponent $1-\theta/2<1$. This proves bounded temporal overlap of the unit $h$-intervals for each refined pair product.

One may simplify the coefficient treatment here. For a fixed left primitive $A$ and right primitive $A'$ the extra scalar $(D_A/D_L)^m(D_{A'}/D_R)^n$ is constant in $h$, independent of the two refinements and bounded by one. Use the bounded pair count to take the squared triangle inequality before integrating in time, then drop this scalar outside each squared $h$-integral. The original temporal overlap estimate applies to each remaining product. This gives precisely the displayed bound with $B_{I,L},B_{I,R}$. The Fourier series procedure in the proof is also valid if retained.

Finally the coefficient of $\int |C_{U,V}|^4$ on the weighted left side is

$$
D_I W_I pq p^{2a}D_L^{-4}
   =qW_Ip^{2a}D_L^{-3}
   \le qW_A D_A^{-3}(D_A/D_L)^{3-2a}
   \le W_A D_A^{-3}.
$$

Use (8) at the primitive split with the full weight $\mu W_A D_A^{-3}$, retaining only tuples belonging to the two refined pieces. Its majorizing unnormalized mixed cube integrand is nonnegative, hence bounded by the one for the full children. This monotonicity applies to the majorant and does not require monotonicity of a signed correlation norm. A given primitive has at most $d$ possible ancestors here, each with boundedly many refined pairs. Thus the summed high source is $O_\lambda(\delta^a)$, and the same argument applies on the right and with $a=0$. The weighted-heavy and unweighted-light Cauchy–Schwarz proof yields $O_{m,n,\lambda}(\delta^{a/2})$ for (16), including (4) at degrees zero. All later uses of (16) are at fixed polynomial degree before taking the stopping limit.

The bounds permit arbitrarily many generations at fixed $\lambda>1$. The proof does not give uniformity as $\lambda\downarrow1$. At proportional separation the depth required to recover bounded temporal overlap can grow and the displacement errors have no summable power left.

## Additional audit of [bracket.md](bracket.md)

The terminal small-ball statement (1) in [bracket.md](bracket.md) passes this audit, including arbitrarily large steps relative to the remaining target and brackets specified only on the tested final event. It still requires the target $s$ to be initially measurable. Replacing that hypothesis by a general path-dependent target would not follow.

For the one-step bound the rescaling makes the variance $v\in[0,1-\lambda]$. With $\Delta=z'-z$ one has

$$
\mathbb E\Delta=cv,\qquad
  \mathbb E\Delta^2\le8czv+2B^2c^2v^2,
$$

because $\mathbb E|X|^4\le B^2 v^2$. The identity

$$
(t+z)\mathbb E\frac1{t+z'}
 =1-\frac{cv}{t+z}+\mathbb E\frac{\Delta^2}{(t+z)(t+z')}
$$

proves the claimed upper bound when $v\le1/2$. For $z\le1/64$, the coefficient $-c+16cz+4B^2c^2v$ is at most $-c/2$, absorbing the positive excess in $P$ because $a\le c/16$. For larger $z$, the reduction by $zv/[2(t+z)]$ in $P$ absorbs the factor $16czv/(t+z)$. At $v=0$ the step is zero almost surely.

For $v>1/2$ and $z\ge100B^2c$, the inequality $vz/2\ge2B\sqrt{czv}$ follows from $vz\ge50B^2c$. The pointwise denominator comparison is then valid. For smaller $z$, the bound $z'\le121B^2 c$ gives $t+121B^2c\le0.50121$. The final product is bounded by $e^{c/16}(1-c/2)\le1$. No estimate uses the ambient dimension or any independence of successive directions.

Scaling by $\sqrt s$ preserves the pointwise conditional inequalities. If the scaling affects unconditional integrability, one may first localize on the initial events $1/k\le s\le k$ and let $k\to\infty$. The conditional small-ball hypothesis excludes infinite positive $v_j$ since such a radius would give probability one for every positive $r$. Before the first exceptional step the remaining target stays at least $\lambda^m d_0$, so for each finite process the stopped potential is bounded. The potential's expectation is at most one. On the target event with no exceptional selection it is at least $(3\epsilon)^{-a}/(1+c\epsilon)$, giving the stated probability.

The event that the first exceptional step is $j$ is measurable at time $j-1$. Its size may exceed the remaining target by any factor. On the tested event, however, the final residual is at least $\epsilon$, and the sum of future predictable variances is at most $d-v_j-\epsilon<\lambda d$. Stop the future process just before its cumulative variance would exceed $\lambda d$. This is a predictable truncation, and it leaves every tested path unchanged. Conditional orthogonality given information through step $j$ bounds the second moment of the truncated displacement by $\lambda d$, so its large-displacement probability is at most $\sqrt\lambda$. This bound is used on the entire first-selection event, without conditioning on the future target condition. Off this exceptional displacement the target event implies

$$
|M_j|\le (\sqrt\epsilon+\lambda^{1/4})\sqrt d.
$$

The required center $-M_{j-1}$ is predictable, and the radius relative to $\sqrt{v_j}$ is at most $(\sqrt\epsilon+\lambda^{1/4})/\sqrt{1-\lambda}$. Both bounds multiply the probability of the first-selection event, so summing over disjoint selections costs no factor in the length. For $\epsilon\le\sqrt\lambda$, the modulus term is bounded by $\omega(2\lambda^{1/4}/\sqrt{1-\lambda})$, requiring no continuity except the assumed limit at zero. Taking $\epsilon\downarrow0$ at fixed $\lambda$ and only then $\lambda\downarrow0$ is justified.

For the phase examples a fresh variable must have the prescribed conditional law given the past. Under that reading orthogonality gives exactly the claimed conditional variances. The normalized finite coefficient set and, for the Schwartz-density case, the separated frequencies form compact parameter sets, after fixing the number of terms along a subsequence. Relevant centers stay bounded by the pointwise amplitude bound. The probability tails in the second example are uniformly negligible because the input law is fixed. Uniform convergence on compact arguments would turn a persistent atom into equality with a constant on a positive-measure set, contradicting uniqueness of exponential polynomials. Even if vector-valued outputs are intended, one may project the center onto the real span of the finitely many real and imaginary coefficient vectors and use isometries into one fixed finite-dimensional Euclidean space.
