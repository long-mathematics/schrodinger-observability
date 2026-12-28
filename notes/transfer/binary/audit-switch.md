# Audit of sharp arithmetic growth and alternating gaps

The sharp coefficient in [dense-test.md](dense-test.md) is correct. The tolerance-dependent theorem in [part2-switch.md](part2-switch.md) passes this audit with the corrected martingale phase in [part2-continuous.md](part2-continuous.md). In fact the bounded-depth hypothesis permits a fixed sufficiently large separation ratio, as shown independently below. This does not cover general proportional-gap trees.

## Arithmetic growth

For a positive difference $h$ the multiplicity at $l=m+b-a$ is

$$
(m-h-|l-m|)_+=mF(h/m,l/m).
$$

The amplitude of the corresponding positive time exponential is therefore $m^{-1}F(h/m,l/m)$, and its frequency is $2hl$. Negative frequencies give the same contribution, disjointly. This verifies the prefactor $2/m^2$. The same-$h$ diagonal costs $O(1)$. For $h>h'$, take $n=(h,h')$, $h=qn$, $h'=pn$ so that $(p,q)=1$ and $l=pj,l'=qj$ follow uniquely. The other ordering doubles this contribution again, resulting in the prefactor four.

The grid with spacing $q/m$ on the fixed rectangle has error $O(m/q)$ for the unnormalized sum, uniformly in $r=p/q$, since the two-factor integrand has uniformly bounded Lipschitz constant and boundary cells contribute the same order. The total normalized error is at most a constant times $m^{-2}\sum_{q\le m}q(m/q)=O(1)$. The function $I$ is Lipschitz by integration over a fixed rectangle. Inverting the coprimality constraint produces at most a fixed error per divisor by the one-dimensional Riemann sum estimate. The resulting errors sum absolutely against $1/q^2$, since $\sum_q\tau(q)/q^2=\zeta(2)^2$. The main term uses

$$
\sum_{q\le m}\frac{\varphi(q)}{q^2}
   =\sum_{l\le m}\frac{\mu_{\rm Mob}(l)}{l^2}
                  \sum_{j\le m/l}\frac1j
   =\frac6{\pi^2}\log m+O(1),
$$

where the harmonic error and $\sum_l l^{-2}\log l$ are bounded. Thus the coefficient is $24\int_0^1 I(r)dr/\pi^2$.

For the integral calculation $y_0=2/(1+r^2)\le1/r$. For $y\le y_0$ the upper integration limit in $x$ is $ry$. Between $y_0$ and $1/r$ it is $(2-y)/r$, and remains so when $A=2-ry$ takes effect. Indeed this last comparison is equivalent for $r<1$ to $(1+r)y\ge2$. Integration up to the three corresponding endpoints gives the first rational term stated in the note when one temporarily uses $A=ry$ everywhere. Replacing it on $y>1/r$ subtracts $(2r-1)^4/(12r^4)$ for $r>1/2$. I checked this by explicit polynomial integration and symbolic evaluation. For the final integral one can separate the two terms as

$$
\int_0^1\frac{r^2(7-r^2)}{12(1+r^2)}dr=\frac{23}{36}-\frac\pi6,
 \qquad
 \int_{1/2}^1\frac{(2r-1)^4}{12r^4}dr
 =\frac{67}{36}-\frac83\log2 .
$$

Their difference is $\frac83\log2-\frac{11}{9}-\frac\pi6$. The resulting coefficient is $0.249423939207966775\ldots$. At level $m=2^j$, parent masses sum to one and $pq=1/4$. Summing $j=0,\ldots,d-1$ gives $C_*(\log2)d^2/8+O(d)$. The opening statement in [dense-test.md](dense-test.md) about growth proportional to depth is better worded as a preliminary linear lower bound because the exact growth is quadratic in depth. The broad-envelope line construction in [audit-powers.md](audit-powers.md) transfers a lower bound of this order up to fixed constants by choosing the envelope scale after the tree and spacing. The coefficient in (A) is for the normalized periodic model.

## Switch theorem with the stated quantifiers

Write $b_I^\Sigma=b_L+b_R$, $g_I=\operatorname{dist}(L,R)$, and $R_I=g_I/b_I^\Sigma$. Fix the depth $d$ and width constant $K_0$. Negating the tolerance assertion gives some fixed $\epsilon>0$ and tests with $A,C\to\infty$, observed integral tending to zero and smoothed mass at least $\epsilon$, since $\int D=\|w\|_1$ on the unit slab. The contradiction formulation therefore has the right parameters.

For the unweighted estimates the two damping coefficients dominate $pq$ even for very small shares. After taking absolute errors in the prescribed separate frames, every unbalanced residual is bounded by $C|h|^{-1} pq(X^4+Y^4)$ because the weight derivative term involving $B_R$ vanishes at $a=0$. A large fixed $h_0$ absorbs these terms. This proves the unweighted telescope independently of the weighted estimate. For $a=1/8$, the errors containing $b_L/g_I,b_R/g_I$ cost at most $C A^{-1}\sum_I\int\mu D_Ipq(S_L+S_R)$. All other errors are absorbed as in the original estimate. The right side of the weighted telescope becomes $O(\delta^a+A^{-1})$, uniformly as the depth of the full tree grows.

For the temporal overlap split at $|h|=C_{K_0}R_I$, the low range satisfies $b_I^\Sigma(|h|+1)\lesssim_{K_0}g_I$. In the high range any primitive contributing satisfies $g_{A'}>\tfrac12 C_{K_0}R_I$. Nodes at depth $d$ or below have diameter at most $K_0R_I$, so with $C_{K_0}>2K_0$ all contributing primitives are strictly above depth $d$. There are boundedly many such nodes and refined pairs. At every common difference $|h|\lesssim b_I^\Sigma$ the center uncertainty contributes at most $O(K_0R_I b_I^\Sigma)=O_{K_0}(g_I)$, while the absolute slope is at least $2g_I$. This restores the unit-interval overlap bound. The argument with restricted tuples and nonnegative cube majorants from [audit-powers.md](audit-powers.md) applies with the same weight comparison and bounded multiplicity. Combining the unweighted and weighted estimates yields the claimed $O_{m,n,d,K_0}((\delta^a+A^{-1})^{1/2})$ in the mixed bound. The unweighted fourth moment is independent of $A$ once it is sufficiently large.

For the spatial shift one must use

$$
\omega_j=\exp(i d_j(x+H_{<j})+2\pi iU_j).
$$

In an earlier display the factor $e^{i d_j x}$ was missing. I caught this on the support check and verified the corrected version in [part2-continuous.md](part2-continuous.md). The factor is known at the initial time. With this choice the actual and adapted increments have the same carrier and are supported in the same translated sibling frequency bands at fixed angles. Without this factor the orthogonality assertion would fail.

Let $I_j$ be the successive ancestors up the path from a leaf $I_0$, with signed representative displacements $d_j$ and sibling shares $m_j$ relative to the root. Then $|d_j|\ge g_{I_j}$, $|d_j|\le b_{I_j}$, and $|d_j|/|d_{j+1}|\le R_{I_{j+1}}^{-1}$. Hence each omitted argument displacement is $O(1/|d_j|)$ and the phase error from later shifts is $O(R_{I_{j+1}}^{-1})$. Local Bessel and the differentiated reproduction kernel give the envelope norm and derivative bounds of the switch proof, retaining the factor $\sqrt{m_j}$ since the relevant density is the sibling's own sum. The squared local error after a fixed bandlimited Schwartz bump majorizing the doubled cell costs $CA^{-2}m_j$, including the initial leaf. Enlarged sibling supports are disjoint. Their squared errors therefore add, and the same sum controls the amplitude-vector error by direct summation. This $L^2$ estimate is uniform over all realizations of the shifts.

Use the circular martingale proof before discarding large approximation errors by a union bound. One does not condition the martingale on those errors being small. The initial amplitude is included in the path sum and contributes at most $r^2$ on no-exit paths. Thus the probability estimate (14) is unrestricted. The fourth moment and path estimate have the path supremum outside the cell integral, as required for (15). On a heavy cell a selected leaf has center share bounded below in terms of $\gamma$, so the weighted (15) bounds its integral on the observed parts of all such cells. The inverse packet estimate and far-tail deletion supply a fixed-neighborhood lower norm after normalization, contradicting analytic uniqueness on cells of positive observed fraction. This proves (12). The polynomial comparison takes the sequence limit at fixed degree, so the extra $A^{-1}$ vanishes in the required order. This proves the theorem as stated.

## The fixed-ratio proof in [part2-fixed.md](part2-fixed.md)

I also checked the stronger theorem with $A$ fixed before choosing the tolerances. It passes this audit. The extra ingredient is the transfer on the event with a locally heavy packet, proved independently of the hierarchical split by the holomorphic argument.

First, the discarded $D$-mass in the heavy-band lemma is bounded by $\epsilon_n^{-2}\int_E|u|^2+C C_0^{-2}$. The maximal term follows by integrating the squared maximal function in space and using unitarity. On a line $x=y+2kt$, $D_k=p_k(y)$ and $D\le p_k(y)/\gamma$ on the selected event. The phase after multiplying by $e^{-itk^2}$ is exactly $iy\xi-it(\xi-k)^2$. The sign of the lower half-plane continuation is therefore correct. At imaginary height $r$, temporal displacement $s-t$ contributes the heat multiplier with parameter $r+i(s-t)$. Its kernel has modulus bounded by $C_B r^{-1/2}e^{-c_B h^2/r}$ for $|s-t|\le Br$. For offsets within one use dyadic spatial annuli and the maximal bound. Beyond one the local polynomial norms are summable against the Gaussian uniformly for $0<r\le L$. Normalizing by $\sqrt{p_k(y)}$ then yields the claimed aperture bounds. Each instance has compact frequency support, so continuity suffices for the closure passage. There is no common bandwidth requirement.

In the maximum principle argument the region $0<r<L,\operatorname{dist}(s,S)<Br$ is bounded, possibly disconnected. On its sides the Poisson integral is bounded by the kernel tail beyond $Br$, and on its top by $1/(\pi L)$. The modulus on approach to $S$ is at most $e^M\sup_S|F|$, even at points where the boundary indicator has no density limit. Apply the maximum principle on each component. For fixed $\nu$, take the sequence limit before increasing $M$. At height one any single point of the low-Poisson subset forces $|S|\lesssim\nu$, since $S\subset J$ and $P_1$ is bounded below for differences of size at most one. Here the direct heat estimate has fixed aperture and height, independent of $\nu$. This gives (4) uniformly as claimed. Integration is over the original measurable sections, so no joint measurability of the auxiliary closures is necessary. Multiplying by $p_k(y)$ and summing costs just $\|w\|_1$.

On one spatial cell at one time each retained packet index has center share at least $c\gamma$, so at most $C/\gamma$ indices enter. The normalized demodulated heat outputs are entire with uniform complex compact bounds and real polynomial bounds by Gaussian convolution. The symbol $\psi(\xi)e^{\xi^2}$ is smooth compactly supported and recovers the single packet because all other demodulated bands are outside its support. Small observed normalized heat integral implies small observed recovered integral by analytic uniqueness and the uniform Schwartz tails of this fixed multiplier. The additive tolerance times the center density is summable over contributing cells and indices. In the second transfer, normalize instead by $\sqrt{D_k}$, and use the fixed unit bandwidth of the recovered packet. The bounded-shift convolutions obey the same implication with summable additive tolerance. The omitted kernel tails have total cost $O(L_1^{-19})$ by summed unitarity. Finally $D_k\lesssim w*|u_k(t)|^2$ follows from inverse propagation, and $H\le\max D_k/D$ gives the heavy-event conclusion. No restriction to one density level or incidence maximum is hidden in these integrations.

For the angular estimates the bounded-depth hypothesis gives $n_I=\#I\le2^dK_0R_I$ by counting integer sites at depth $d$. Since $H_I\ge1/n_I$, the remaining leakage factor satisfies

$$
W_I R_I^{-4}\le\delta^a n_I^a R_I^{-4}
                  \le C_{d,K_0}\delta^a n_I^{a-4}.
$$

The occupied-site counts increase strictly along each path. Distributing $D_I$ over its leaves and summing proves (6) in [part2-fixed.md](part2-fixed.md). This restores the original weighted and unweighted estimates with no $A^{-1}$ residual. In the mixed estimate the low/high split checked above applies at this fixed ratio. At high frequencies one may even drop the separate polynomial coefficients before temporal integration, after decomposing into boundedly many pairs and taking the squared triangle inequality. The coefficient of each pair product is independent of $h$ and has modulus at most one. Its two normalized fourth-power integrals have precisely the weight comparison checked in [audit-powers.md](audit-powers.md). Each refined primitive is charged at most a bounded number depending on $d$ of times. This gives (16), including the degree-zero case. No summation needs a small constant depending on the number of refinements. The absolute geometric lower bound on $A$ can be chosen before $d,K_0$, at the expense of estimates depending on those parameters.

For the diffuse event the outermost ancestor with $R_I\le T$ has at most $2^d K_0 T$ leaves by the count estimate, independent of its diameter. The core sum and the omitted path vector on bounded neighborhoods cost $O_{d,K_0,T}(\gamma_n^{1/4})$, since every center leaf share is $O(\sqrt{\gamma_n})$. An empty list of retained increments causes no problem. Otherwise every retained split has ratio greater than $T$, giving the uniform $O(T^{-1})$ field and amplitude-vector error by the disjoint-support argument already checked. The actual core is omitted, so no core derivative bound is needed. The base point is in the initial information and the carrier $e^{i d_j x}$ is present. After taking $n\to\infty$ at fixed $T$, Chebyshev discards only $O(1/T)$ probability at the chosen error threshold. The martingale terminal threshold is $\epsilon+T^{-1/2}$. Decrease $\epsilon$, then increase $T$ at fixed exit radius, then decrease the exit radius. This establishes the required (14) before using uniform integrability for (15). The previously checked arguments (17)–(19) then have their original hypotheses at fixed polynomial degree. Thus the final uniform implication holds with fixed $d,K_0,A$, without changing the ratio with the observation tolerance.

## Independent alternative for heavy leaves under the bounded-depth condition

The following route avoids time analyticity and gives the heavy-cell conclusion in this particular hierarchy. The preceding cone proof is more general. This alternative also identifies how to remove the dangerous $\log b$ in the original oscillatory logarithm error.

Use the path notation from the switch calculation and index ancestors from the leaf upward. For $j\ge d$, the depth-$d$ descendant $I_{j-d}$ satisfies

$$
R_{I_j}\ge K_0^{-1} b_{I_{j-d}}\ge K_0^{-1} A^{j-d},
$$

where the second inequality follows from $b_{I_j}\ge g_{I_j}\ge A b_{I_{j-1}}$, $b_{I_0}=1$. Thus

$$
\lim_{T\to\infty}\sup_{\rm paths}
       \sum_{j:R_{I_j}>T}R_{I_j}^{-1}(1+\log(1+j))=0 .
$$

Indeed there is a uniformly summable tail in $j$ and each remaining summand is at most $(1+\log(1+j))/T$.

As in the original logarithmic proof retain heavy cells after the spatial tail deletion and choose a heavy leaf. All its ancestors have a uniform lower norm on a fixed neighborhood after division by the square root of the root center density, by the bandlimited bump and spatial tail argument of [audit-continuous.md](audit-continuous.md). Use the same core selection by $T$ as in the diffuse step. Its cardinality is bounded for fixed $T$, but its diameter may be arbitrarily large. The following lemma handles that distinction.

### Finite cores at arbitrary carrier separations

Consider at most $N$ integer carriers and a sum

$$
U(x)=\sum_{i=1}^{N'} e^{i k_i x}g_i(x),\qquad N'\le N ,
$$

where all $g_i$ have Fourier radius one and a common polynomial bound for their local $L^2$ norms. Suppose $\|U\|_{L^2(J_0)}\ge c>0$ on a fixed bounded neighborhood $J_0$. Then uniformly in this family on a unit cell $Q$,

$$
|\{x\in Q:|U(x)|\le t\}|\to0\quad(t\downarrow0).
$$

Indeed along a contrary sequence pass to fixed cardinality. For each pair take a subsequence on which the integer difference is fixed or tends to infinity in modulus. Combine the fixed-difference classes into single carriers with analytic envelopes, precompact locally uniformly on complex disks by smooth reproduction and the polynomial bounds. Let the remaining carrier vector be $k_n\in\mathbb Z^l$. At least one limiting grouped envelope is nonzero by the lower norm. After diagonal extraction each integer combination $q\cdot k_n$ is eventually constant or escapes to infinity in absolute value. The bounded combinations form a saturated subgroup $\Lambda\le\mathbb Z^l$, since boundedness of a nonzero multiple implies boundedness. Take one fixed vector $k_*$ from late enough in the sequence to realize the eventual constants on a finite basis of $\Lambda$, and absorb its phases into the envelopes.

Under uniform $x$ on $Q$, the pair $(x,e^{i(k_n-k_*)x})$ converges in law to uniform $x$ and independent Haar measure on

$$
T'=\{z\in\mathbb T^l:z^q=1\text{ for all }q\in\Lambda\}.
$$

Test with a continuous function of $x$ times a torus character. For $q\in\Lambda$ the character eventually equals one, and otherwise its integral tends to zero by Riemann–Lebesgue. These tests determine the limit by uniform polynomial approximation. The subgroup is connected because the saturated lattice is a direct summand of $\mathbb Z^l$, equivalently by integer Smith normal form. The coordinates on $T'$ are distinct characters because the remaining pair differences escape. For almost every $x$, at least one limiting envelope is nonzero by analytic uniqueness. The limiting linear combination is a nonzero trigonometric polynomial on a connected torus and is nonzero almost everywhere by one-dimensional uniqueness and Fubini. If the torus is a point, at most one character remains. Portmanteau on fixed closed disks followed by shrinking the disk proves the assertion.

For the normalized heavy-cell core this yields

$$
\liminf_{\epsilon\downarrow0}\inf_{\rm cores}
 \frac{1}{|\log\epsilon|}\int_Q\log(|U(x)|^2+\epsilon^2)dx\ge0
 \qquad(T\text{ fixed}).
$$

Indeed on $\{|U|\le t\}$ use $2\log\epsilon$ as a lower bound, and elsewhere use $2\log t$, then let $t\downarrow0$. No uniform untruncated logarithmic moment is required.

### Removing the bandwidth logarithm

Use the variation estimate for $z$ in the proof of (13) of [part2-continuous.md](part2-continuous.md), with actual bandwidth bound $b=b_{I_j}^\Sigma$ at that increment. It requires the fixed-neighborhood lower norm of the preceding ancestor but no power relation between width and gap. Thus $\operatorname{Var}(z)\le C b$ and $b/|d_j|\le R_{I_j}^{-1}$. Write $M$ for the positive factor in the exact logarithmic identity in that proof. Replace $z$ inside the oscillatory logarithm by $\tilde z=(1-\epsilon/j^2)z$, with $j\ge1$ the original path index. Pointwise,

$$
\big|1+\tilde z e^{id_jx}\big|
 \le \big|1+z e^{id_jx}\big|\,(1+\sqrt M/j^2).
$$

Indeed $|z|\le1$ and the exact identity gives $|1+ze^{id_jx}|\ge\epsilon/\sqrt M$. Therefore a lower bound using $\tilde z$ costs at most $2\int_Q\log(1+\sqrt M/j^2)\lesssim j^{-2}$, since $M\le |v|^2+|a_j|^2+\epsilon^2$ has uniformly bounded integral by local Bessel. The integration by parts of (13) now uses a radius at most $1-\epsilon/j^2$, giving total error

$$
Cj^{-2}+C R_{I_j}^{-1}(1+|\log\epsilon|+\log(1+j)).
$$

In particular the error has no factor $\log b$, which could be unbounded at a fixed rank.

Sum these bounds on all increments above the chosen core. Divide by $|\log\epsilon|$ and take $\epsilon\downarrow0$ first at fixed $T$. The core contributes a nonnegative lower limit by the preceding lemma. The negative error left is at most $C\sup_{\rm paths}\sum_{j:R_{I_j}>T}R_{I_j}^{-1}$, which tends to zero. The positive part of the final logarithm has uniformly bounded integral, and on points where the normalized final modulus is at most $\epsilon$ the logarithm is at most $\log(2\epsilon^2)$. Their length thus tends to zero uniformly. Summing against center weights on the retained heavy cells and restoring the spatial tails proves the heavy-leaf assertion independently.

Both fixed-ratio arguments use the prescribed depth bound. The proof does not justify removing it from the mixed variance estimate.
