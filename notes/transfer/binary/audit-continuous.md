# Independent audit of the continuous binary hierarchy

I checked [part2.md](part2.md) and [part2-continuous.md](part2-continuous.md) together, including the uses of uniformity in rank. The claimed implication (11) passes this audit under the stated fixed large quadratic separation at every split. I found no unsupported estimate. This verdict concerns the restricted hierarchy and does not settle the original planar problem.

I used exponent $ix\xi-it\xi^2$ and the unnormalized correlation transform, giving a spatial Plancherel factor $2\pi$. Identically zero leaves can be removed and unary nodes collapsed, which cannot decrease gaps or increase child diameters. All remaining $D_k$ are strictly positive. Fix the spatial bump, then a sufficiently large time decay exponent $N$, then sufficiently large $h_0,A$. They do not depend on the masses or the number of leaves. Later polynomial degrees may be arbitrary fixed integers without changing these choices.

## Packet estimates and inverse densities

Unit-band reproduction in the moving frame gives any fixed kernel decay with polynomial loss in $1+|t|$. Weighted Cauchy–Schwarz yields the stated leaf bound. Spatial Plancherel after multiplication by a bandlimited Schwartz majorant gives the local Bessel bounds. The reverse bound $D_k\lesssim w*|u_k(t)|^2$ on the slab follows by the same calculation for the inverse time propagator and $w*w\lesssim w$.

On the line $x=x_0+2vt$, time displacement $s/g$ moves the density for site $k\in I$ by $2(v-k)s/g=O(|s|)$. All positive sums, inverse powers, shares and $W_I$ have uniform polynomial moderation in $1+|s|$, independently of $\delta$. In the left frame $|\partial_v\log D_I|\lesssim b_L+gq$. The right contribution from differentiating the numerator of $H_I$ after division by $\delta+H_I$ costs $O(gB_R)$, with factor $a$ when differentiating the weight. This proves (6), including the deletion of that term for $a=0$.

For each line in a fixed finite instance, each positive density has lower bound $c(x_0)(1+|t|)^{-20}$ by retaining a bounded interval of nonzero initial mass. At worst three net inverse density powers occur in the dephasing weight. Thus large fixed $N$ permits pairing against the compact spectral measures. The instance-dependent lower bound is needed only for existence. Quantitative estimates use relative moderation and $\int D_{\rm root}(t,x)dx=\|w\|_1$.

## Cube count and cross fourth powers

A cube edge crossing children is longer than either thickened child diameter. Every parallel edge therefore crosses with the same orientation, excluding a second crossing direction. The factor six counts three directions and two orientations. Integration in the base and crossing step followed by Cauchy–Schwarz bounds the mixed cube by the geometric mean of the pure ones. The scalar coefficient inequality reduces to $2+pq\ge9pq$, since $pq\le1/4$. The normalized leaf cube is fixed. This proves (7).

For a pair $k\in L,l\in R$ with frequencies $\eta,\xi$, the spatial test gives $|\xi-\eta-h|\le1$ and $|l-k-h|\le3$. The exact temporal frequency in the frame is

$$
-2(\eta-v)(\xi-\eta)-(\xi-\eta)^2.
$$

Approximating it by $-2h(k-v)-h^2$ costs $O(g)$, including the short time bump. The fourth power on the full time line therefore retains only $|k_1+k_2-k_3-k_4|\le C_1$, because $|h|\asymp g$ and the signed copies of $h^2$ cancel. Extending to that line uses a positive majorization before dropping nonresonant terms. Schwartz decay and moderation yield $g^{-1}$ times the product of the eight midpoint square roots, with bounded $h$-integration length per tuple. Place $k_1,k_2$ opposite each other on one face and each $l_i$ above its partner. All vertical steps differ from $l_1-k_1$ by at most six. The prescribed positive-volume parameter box lies in the mixed cube integral for sufficiently large $C_0$. Each tuple indexes a distinct expanded summand, so spatial overlap of such boxes causes no overcount. This gives (8). Its sum follows from the telescope of $D_IH_I^{1-a}$, using $p-p^{2-2a}\gtrsim pq$ for either stated $a$.

## Dephasing and positive telescopes

At fixed $h$ a child correlation has line-frequency uncertainty $O(b_J(|h|+1)+g)$ about its frame center. For unbalanced products the separation from zero is $cg|h|$ once $h_0,A$ are large. Low-pass convolution of the weight below that gap pairs to zero. The fundamental theorem of calculus and moderation give (9). The proof uses the cubed child's frame separately for each cubic term before passing to absolute errors. Only then is the split into $p\ge q$ and its converse made. A pointwise minimum of two signed integral estimates would not be valid.

For (10), $W_L/W_I\ge p^{2a}(1-B_R)^{-a}$ follows by multiplying through by $\delta+p^2H_L$. The scalar lower bound uses

$$
1-z^{3-2a}-2z^{1-2a}(1-z)^2\ge
 (1-z)(1+z-2\sqrt z(1-z)),
$$

whose final factor is uniformly positive. On $p\ge q$, the damping dominates $(q+aB_R)X^4+q^{1+2a}Y^4$. The two-by-two and cubic-right terms carry $q^2,q^3$, adequate by Young. For the cubic-left residual the term $q(q+aB_R)X^3Y$ leaves a coefficient $O(q^4(q+aB_R))$ on $Y^4$, also adequate. The part with $b_L/g$ pays a small multiple of $qX^4$ plus $Cq(b_L/g)^4|h|^{-4}(1+|t|)^C$. After integration the latter costs at most $C\delta^aD_Ig^{a-2}$ times an integrable time factor. Indeed $\#I\lesssim g$, the gap is quadratic and the sum of $g^{a-2}$ on each leaf path is bounded. Symmetry gives the other ordering. The child-minus-parent potential telescope equals the zero leaf sum minus the nonnegative root term, the needed sign for (2). Pairing the weighted heavy-child and unweighted light-child bounds yields (3).

For (4), common frequencies satisfy $|h|\lesssim\min(b_L,b_R)$. Thus the time spectrum of $c_L\overline{c_R}$ has radius $Cg$ around $2(v_R-v)h$ since $b_L^2+b_R^2\lesssim g$. Unit $h$-intervals have bounded temporal overlap after the time bump. Plancherel, Cauchy–Schwarz within each unit interval and unfreezing the weight give (4). This step does not count all possible $h$.

The recurrence for $F_I$ has coefficient four because each cross correlation has squared integral $2\pi\int\chi^2|u_Lu_R|^2$, also the value of $\int c_L\overline{c_R}$. Subtracting squared child masses gives $\sum_I D_I^2pq\le D^2/2$, hence $\sum_I D_I^3pq\le D^3/2$. Together with (4) at $a=0$, these prove (5) by Cauchy–Schwarz and spatial moderation.

## Heavy cells and the logarithmic estimate

A cell meeting the heavy event in positive measure has a center share bounded below in terms of $\gamma$. A maximizer at the center is a measurable choice. The inverse packet estimate with far-tail cost $O(R^{-19})$ over all centers and leaves yields the lower norm in the first fixed neighborhood. Multiplication by a common bandlimited bump there makes the leaves orthogonal. Truncating that bump on the larger neighborhood costs a uniformly small amount by the normalized local Bessel bound, simultaneously for every ancestor. Hence no path-dependent lower norm is assumed.

The old sum and incoming sibling after their respective demodulations have bandwidth $b\lesssim\sqrt{|d|}$, and successive displacements satisfy $|d_{j+1}|\gtrsim |d_j|^2$. The analytic extension of each real coordinate in the random hyperplane argument uses $\overline{v(\bar z)}$ for the conjugated term. Smooth reproduction bounds the scalar on a fixed disk by $C e^{Cb}$ times the Gaussian length. At a point of large old sum its variance is bounded below, so the logarithm has uniformly integrable negative part. Jensen bounds the expected number of real zeros on the cell by $Cb$. For each fixed partition the expected sign changes equal its sum of spherical angles divided by $\pi$. Taking the supremum of these deterministic sums proves the variation bound.

The ratio $z=a\bar v/M$ is Lipschitz in the normalized real vector because the normalized square root is a Euclidean norm of quadratic coordinates and the normalized denominator is at least $1/2$. Also $M(1-|z|)^2=(|v|-|a|)^2+\epsilon^2$, with $M$ at most polynomial in $2+b$ on the cell. The integrated logarithm error is bounded by

$$
C|d|^{-1}\left(1+\operatorname{Var}(z)\sum_{m\ge1}r^{m-1}/m\right),
 \qquad r=\sup|z|<1.
$$

This gives (13). The core below $K$ has fixed bandwidth for fixed $K$, with the inherited lower norm. Jensen, Blaschke removal and Harnack yield the lower logarithmic integral with a constant allowed to depend on $K$. Divide by $|\log\epsilon|$ first. The coefficient of the remaining loss is $O(K^{-1/2})$. Increasing $K$, then restoring the discarded tails, proves (12).

## Adaptive shifts and uniform integrability

For fixed $K$, in cells meeting the diffuse event every leaf has center share $O(\sqrt{\gamma_n})$. The core has $O_K(1)$ possible sites and contributes $O_K(\sqrt{\gamma_n})$ to the path square sum. Local Bernstein on the doubled cell, with the polynomial tail control, gives amplitude and derivative bounds $O(b^{1/2})$, $O(b^{3/2})$. Thus the omitted shifts of an amplitude cost $O(|d_j|^{-1/4})$ and the phase of later shifts costs $O(|d_j|^{-3/4})$. The core derivative uses the first retained bandwidth. The summed error is $O(K^{-1/4})$, uniformly in rank, also for the amplitude vector by the triangle inequality.

For fixed cell, time and path the step length is measurable in the initial base point and earlier shifts. Its angle is conditionally uniform regardless of the sign of $d_j$. The terminal second moment is bounded by the approximation and the Bessel bound on an enlarged cell. Optional sampling of the truncated subharmonic logarithm at first exit gives the asserted logarithmic bound. Stopping just before a step longer than $2r$ is predictable. On paths starting below $r$ the stopped modulus is at most $3r$, so orthogonality controls the sum of squared retained steps. A no-exit path never has a step longer than $2r$. The doubled interval of initial points covers the cell after every realized translation, costing only a fixed length ratio when obtaining (14). The approximation error is held fixed at fixed $K$, then sent to zero before decreasing $r$.

Probability estimate (14) alone would be insufficient. Here the needed uniform integrability follows from disjointness of cross bands along a path after multiplication by $\chi^2$. The fourth moment identity with the bump $\chi^2$ gives pointwise in time at the fixed center

$$
4\sum_j\int\chi^4 |u_{\rm prev}|^2|u_{\rm sib}|^2
 \le \int\chi^4 |u|^4 .
$$

The squared norm of $\chi^2(|u|^2-D(x_0)B_k)$ is twice the sum on the left before its factor four, by disjointness of the two orientations at all ancestors. Thus $\int_Q B_k^2\lesssim D(x_0)^{-2}\int\chi^4|u|^4$. The **supremum over paths is outside the cell integral**. This order suffices because the weights are first frozen at the center. Multiplying by $D(x_0)$, summing, and using moderation and (5) yields the uniform bound. Weighted Cauchy–Schwarz now turns the weighted small-set estimate into (15). The continuous base point within distance one of a tested argument has shares comparable to the corresponding cell-center shares.

## Mixed polynomial terms

At each $h$ the contributing split nodes in a subtree are incomparable. Their shares sum to at most one. Dividing $T_{J,m}$ by $D_J$ gives a weighted sum of $(D_A/D_J)^m e_A/D_A$ with weights $D_A/D_J$. Jensen gives the exponent $4m+1$ for $m\ge1$, even with auxiliary factors of modulus at most one. Degree zero keeps the exact inherited correlation intact and uses the original (2).

When reversing the ancestor sum, the multiplier on $D_A^{-3}\int|e_A|^4$ from an ancestor with $A\subseteq L$ is

$$
qp^{2a}W_I(D_A/D_L)^{4m}
 \le qW_A(D_A/D_L)^{4m-2a}.
$$

Indeed $H_I\ge(D_A/D_I)^2H_A$. The upper bound telescopes along the ancestor path by $q\le1-p^{4m-2a}$. The source already paid in (8) suffices.

For (16) the localized powers of the shares have three derivatives in $s=g(t-t_0)$ bounded by a constant times their central values. The period-four Fourier expansions after a smooth cutoff have summable absolute coefficient bounds, uniform over subtrees. For each pair of indices the common phase can be taken outside the integral in $h$ and disappears in the squared modulus. The frozen sums obey the overlap argument of (4). Terms of degree zero retain their complete original sum. Other frozen coefficients are dominated by instantaneous ones times a polynomial in $1+|s|$ with degree depending on the fixed powers. Jensen and the Schwartz time bump absorb these powers before summing the centers. In particular $N$ need not grow with the stopping degree. Both weighted and unweighted versions of (16) follow.

## Stopping, adaptive density cutoff and limits

Each stopped terminal is a selected leaf or a sibling on a selected path. Its squared cost is therefore covered by the sum over selected paths, counting repetitions. This gives (17) at fixed $M$. Two leaves remain together precisely if no choice hits their first common ancestor, with probability $(1-r_I)^M$. These coefficients are frozen at $x$ while Plancherel is used in $y$.

For the diagonal of (18), on a leaf path the share difference $r_I-r_{\rm child}$ equals the parent share times the opposite child proportion. Since $(1-r)^{2M}$ decreases, the sum of the differences times the value at the parent is bounded by $\int_0^1(1-r)^{2M}dr$. Averaging over leaves and dividing by two accounts for both children. This proves the $O(D/M)$ charge. The analogous squared weight costs $O(D/M^2)$ by the supremum of $r(1-r)^{2M}$. With (4) at $a=0$, Cauchy–Schwarz gives the claimed diagonal bound.

Nested cross terms have disjoint frequency supports. Incomparable terms are assigned once to the ancestor where their paths separate. The polynomial expansion uses $r_A=r_LD_A/D_L$ on the left, and likewise on the right. After division by $D$ each resulting integral has coefficient bounded by $D_I r_I pq$ times a binomial constant at fixed $M$. On $r_I\le\beta$, (16) at $a=0$ and $\sum D_I r_I^2pq\,1_{r_I\le\beta}\le\beta D/2$ give $O_{m,n}(\sqrt\beta)$. Elsewhere root diffuseness implies $H_I\le C\gamma_n/\beta^2$, so the chosen $\delta$ tends to zero with weight bounded below. Weighted (16) gives vanishing. Take the sequence limit, then $\beta\downarrow0$, at fixed $M$. No uniform bounds on the polynomial coefficients as $M\to\infty$ are used.

The unit neighborhood of the restricted event lies in $\Omega_n$ by moderation of squared shares. Cauchy–Schwarz in (18) against $D$, the lower bound on $\chi$ on the tested displacements and (17) give $\limsup\int_E X\lesssim M^{-1/2}$. Now let $M\to\infty$. The final transfer from $X$ to $D$ uses common bandwidth two, polynomial local bounds, the inverse packet estimate and the summed far-tail estimate. The three deletions cost respectively $O(\eta)$, $o(1)$ at a slowly shrinking threshold, and $O(R^{-19})$. A sequence of remaining normalized cells would have to vanish on every fixed compact interval by analytic uniqueness, contradicting the truncated inverse bound. The heavy-leaf deleted mass was already $o(1)$.

## Editorial details and boundary

On rechecking the adaptive approximation in the switch extension, I found a missing factor $e^{id_j x}$ overlooked in my first review. The corrected display in [part2-continuous.md](part2-continuous.md) now uses $\omega_j=\exp(i d_j(x+H_{<j})+2\pi i U_j)$. This factor is essential for approximating the carrier at $x+H$ and for preserving the sibling frequency support. It does not affect conditional uniformity since $x$ is known initially. I checked the corrected formula. The display closing delimiter and placement of the path supremum outside $\int_Q$ have also been fixed.

For general spectra this audit does not justify the crossing-cube bound, disjoint nested cross correlations, summable adaptive spatial shift errors or the $O(g)$ temporal overlap window. All four depend on the stated hierarchy.
