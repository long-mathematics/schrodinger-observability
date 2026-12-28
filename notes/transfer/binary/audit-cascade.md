# Independent audit of the torus cascade and the circular martingale

I checked [cascade.md](cascade.md) and the circular martingale lemma in [siblings.md](siblings.md). The conclusion passes this audit under the simultaneous hypotheses $K\to\infty$ and $r=o(\log K)$. The rank restriction matters in the stated rotation error proof. There is a separate deduction of the physical conclusion from the continuous hierarchy that removes it, given at the end of this note. Neither argument treats dense general spectra.

At an empty node all terms carrying its mass are omitted. Equivalently one can put the normalized polynomial equal to one, its variance and budget zero, and use any proportions summing to one when both child masses are zero. When $r=1$ the minimum over ratios is interpreted as infinity.

## Circular martingale on arbitrary events

The martingale in [siblings.md](siblings.md) is conditionally square integrable for almost every base point by Fubini. Apply Doob and the logarithmic argument conditionally before integrating over the possibly infinite base measure. For the first visit to modulus at least $R$, paths overshooting $2R$ are irrelevant to the event in (4). On a visit in $[R,2R]$ the truncated logarithm starts nonnegative. The continuation stops at the end, on exit above $2R$, or just before a step longer than $4R$. The last rule is predictable, so optional sampling is legitimate. The stopped modulus is at most $6R$, and a path staying within $2R$ cannot have such a large step by the reverse triangle inequality. The circle mean inequality and the upper value $\log 6$ give precisely (4). The measure at each positive level is finite by Doob. Summing the bounds weighted by $4R^2$ uses only $\sum_{R\le u}R^2\lesssim u^2$. This proves transfer to the squared maximum on the same event, even when the event depends on the whole trajectory.

For the square function, zeroing the process when the initial value exceeds $2R$ is an initial-information decision. Stopping from the start with these cutoffs yields $N_*\le\min(M_*,6R)$ and $S_N=S$ on $M_*\le2R$. Expanding the squared modulus gives

$$
\mathbb E S_N^4\le 2\mathbb E N_*^4
      +8(\mathbb E N_*^4)^{1/2}(\mathbb E S_N^4)^{1/2}.
$$

The cross summands are orthogonal since their multipliers are predictable. The fourth moments are finite because of bounded jumps, finitely many steps and square integrability. Absorption and $\sum_R R^{-2}\min(u,6R)^4\lesssim u^2$ give the bound on $\mathbb E(S^4/M_*^2)$, with zero assigned on zero paths. Cauchy–Schwarz then gives (3). No fourth moment of the unstopped terminal value is assumed.

The spatial construction in [siblings.md](siblings.md) also checks. On each band the phase omitted from the martingale increment is bounded by $2\pi\delta+2\pi(1+\delta)\sum_{l>j}|d_j/d_l|=O(\delta)$, with the zero band handled by its width. Disjoint spectral supports turn this into one total squared error $O(\delta^2)$. Pulling the event back under the full random shift is allowed by (3).

## Rotation rule and its error

At a node splitting bit $j$, write an individual frequency as $c+dR_j+l+\eta$, $|\eta|\le b$, where $c$ is the common prefix and $l$ uses only lower digits. The exact translation $(s/R_j,2cs/R_j)$ has phase

$$
\exp\big(is[c^2-(dR_j+l+\eta)^2]/R_j\big).
$$

The retained common factor and the bit-only phase disappear in the integrands used. The term $l^2/R_j$ is $O(1/K)$ since $|l|\le 2R_{j-1}$ when $j>1$. Terms involving $\eta$ are $O_b(1)$ inside the coefficient of $s$. Plancherel therefore gives the $O_b(|s|)$ joint envelope error times the node norm on every time slice. There is no factor depending on $c$.

For any nonzero integer combination of the lower rotations with coefficients of magnitude at most 16, the largest participating $R_i$ dominates all smaller terms since $R_{i+1}/R_i\ge K^2$. Its angular frequency in $s$ has modulus at least $K$ for large $K$. Thus the specified density of Fourier radius $\sqrt K$ integrates every required nonconstant character to zero. The fourth powers and the squared and fourth-power covariance tests have bounded coordinate degrees. The mass weights, the whole-child fourth moments in the smooth cutoffs, and the child Fourier magnitude sums are invariant under these relative rotations. The claim is used separately at each node. No simultaneous independent rotations on different nodes are needed.

For the summation over density cutoffs, rescale a node vector to the norm annulus $[1/2,2]$ and divide $\lambda$ by the squared scaling factor. With $N=2^r$, one has $H_v\ge1/N$, so the inverse power and its first derivatives there have polynomial bounds in $N$. A derivative of $F(D_w/\lambda)$ is supported where $\lambda\asymp D_w$. In the unnormalized coefficient the accompanying $|a_i a_j|\le D_w$ pays that denominator. A normalized child test can introduce the inverse norm of that child in its derivative. In the actual comparisons this factor is absorbed by at least one share of that child. This applies also when differentiating the smooth cutoff on the child's fourth moment. Terms independent of that child have no such derivative. All weighted expressions in the comparisons extend continuously through a zero child. The kink in the geometric minimum defining the weight requires only the piecewise derivative bounds, giving Lipschitz continuity. The sum of the geometric bounds on every rescaled dyadic lattice is uniform in its offset.

Thus the rotation comparison error after summing the cutoffs is $O_b(N^C K^{-1/2})$ times the squared node norm at fixed auxiliary thresholds. The two time endpoints cost at most the same type of bound with another factor $1/R_j$, by the measure of the symmetric difference of the translated time intervals and spatial unitarity. At each depth the squared node norms sum to one. Since $r2^{Cr}/\sqrt K\to0$, the comparisons still have total error $o(1)$. In particular they do not presume that an arbitrary time-dependent choice of a dyadic cutoff is preserved by the shifts.

## Fourth powers and the integrated budget

At fixed splitting bit the low harmonics of $Z_v^\lambda$ are the weighted child sums. Each nonzero lower harmonic acquires a uniform relative phase, so the mixed fourth power has coefficient four. Young's inequality yields (5). At a high harmonic the fourth-power expansion of the rotated coefficient enforces a parallelogram among the four lower digit indices. Summing over the harmonic difference gives $\sum_{d,e}B_a(d,e)B_{b'}(d,e)$ as an upper bound for one orientation. The other orientation contributes the same. The bound $U(a)\le\sum|a|^4$ is valid by induction. An affine cube in binary digits can change its splitting digit in only one direction, giving six crossing choices. Opposite faces obey Cauchy–Schwarz, and $(1+p)(1+q)\ge9pq$ follows from $pq\le1/4$. This proves (6).

For (7), the geometric weight ratio is bounded below by $p^a$ on the left child, and the inverse concentration ratio contributes at least $p^{2a}$. Thus the child potential coefficient is at least $p^{1+3a}$. The estimate $p^{5/2}+2\sqrt p\,q^2\le1-cq$ gives the required gap $c p^{3/2}q$. In the unweighted case $p-p^{3/2}\ge pq/2$. The inherited terms telescope with the favorable root sign. For the high source, $2pq\sqrt{H_LH_R}\le H_v$ and the sum of geometric cutoff weights leave $O(D_vpqH_v^{1-a})$. Subadditivity of the power $1-a$ gives

$$
pH_L^{1-a}+qH_R^{1-a}
 \ge \max(p,q)^{2a-1}H_v^{1-a}.
$$

The excess factor over one dominates $pq$, so summing costs only the total leaf mass.

The unweighted covariance square after rotation is the sum of the products of squared coefficients at matching nonzero harmonics. Hence (7) controls the integrated root budget. The inequality $4C-2\le2C^2$ and the nonnegative child budgets give $A_v\le M_v$. Every threshold square sum is a convex mixture of normalized descendant densities from disjoint nodes. Their combined budgets do not exceed the parent's, giving (8). In (9), Hausdorff–Young and $1/(4/3)=1/4+1/2$ put the fourth powers on the heavy child and the squared norm on the light child. The smooth majorant is invariant under rotation of either whole child. On its support the heavy share is at least $1/3$, sufficient for (7). This justifies (10) with all cutoffs summed before making a density-dependent selection.

## Adaptive selection and uniform integrability

Above the frontier at $2\lambda$, one has $r_v>2d$, $H_v\le\tau/(2d)^2$, and the heavy child has root share at least $d$. Hence the lower bound on $w_v^\lambda$ and the upper bound on $M_{\rm heavy}$ are correct. Nonleaf frontier shares are at most $4d$. Their disjoint budgets sum to at most $B_{\rm root}$, giving the frontier variance cost $4d(3+K_0)$. Leaves have zero variance.

For the light-child squared norm at most $T$, the selected term is dominated by the nonnegative sum already controlled in (10). The weighted fourth-power integral costs $O_{T,d}(\tau^a)$. The total comparison measure is at most $1/2$ by telescoping squared shares. On the complementary set $M_{s(v)}>T$, so the covariance is at most $C_{K_0,d}M_{s(v)}/\sqrt T$. In the sum of $r_v^2pq M_{s(v)}$ the constant three costs at most $3/2$. Each individual budget term in a light-side subtree is multiplied, relative to its root normalization, by the share of the opposite heavy sibling. These siblings are disjoint along that budget term's ancestor path, giving total factor at most one. This is the needed uniform integrability estimate. Taking $\tau\downarrow0$ before $T\to\infty$ proves (11).

At a fixed physical point the paths can depend on the coefficients and threshold. They are chosen before the Haar angles. After demodulation by the chosen path digits, the terminal subsum depends only on lower angles. In a sibling first differing at bit $j$, the angle factor $e^{\pm iz_j}$ is independent of the lower-angle coefficient. This is exactly the conditional circle hypothesis, including paths ending at internal nodes. The martingale estimate is valid on the same arbitrary event for every path, whether or not that event depends on other angles. A heavy-path pass leaves every still active group with at most half its incoming mass. Each pass has total additive tolerance bounded by $\eta D$. With $d$ fixed there are at most $1+\lceil\log_2(1/d)\rceil$ passes. Finite induction uses a separate small tolerance at each pass if necessary. No uniformity in unbounded pass count is invoked. A leaf of mass at least $\tau D$ is handled by one path to that leaf. The remaining order of limits in (3) is valid with $K_0,d,\tau$ fixed while the small-value threshold decreases, followed by $\tau\downarrow0$, $d\downarrow0$, then $K_0\to\infty$.

## Physical shift and smoothed density

The triangular construction gives actual independent Haar angles. Later increments omitted from the $j$-th digit phase cost at most $2\pi\sum_{i>j}R_j/R_i$. The common shift has modulus $O(1/K)$, and disjoint-band Plancherel gives the stated total error. The envelope shift contributes $O_b(1/K)$ to the integrated change in $D$ by Cauchy–Schwarz after demodulating. The pulled-back event may correlate with the random phases. On its part where $|P|>\epsilon\sqrt D$ the density is bounded by $\epsilon^{-2}|P|^2$, and the other part is bounded by the entire small-value probability from (3). No conditional independence of the event is required.

The analytic compactness step for $D$ uses its fixed bandwidth and the weighted normalization by $D'$. The neighborhoods in physical space may be truncated at fixed radius $R$ before using compactness, with a summed tail of order $R^{-19}$ by unitarity. The small observed fractions and large normalized observations are separately discarded. This avoids assuming the weighted norm of a limiting function is one. The local bound on the translated field follows by multiplying by a fixed bandlimited majorant and orthogonality. Fixed duration scaling multiplies all frequencies by a fixed positive constant, preserving both large-separation asymptotics and $r=o(\log K)$.

## Independent implication from the continuous hierarchy

For the physical estimate (2) alone, [part2-continuous.md](part2-continuous.md) in fact allows deletion of $r=o(\log K)$. Remove the common modulation. Set $c=1/(4(1+b))$ for $b\ge0$, multiply frequencies by $c$ by parabolic dilation and round each scaled center to its nearest integer. Each scaled band is now inside a unit half-width band around that integer. The scaled time interval has length $c^{-2}\ge1$. At a split of bit $j\ge2$, the child diameters are at most $2cR_{j-1}+1$, and the gap is at least $cR_j-2cR_{j-1}-1$. At bit one the gap is at least $cR_1-1$. The ratio of the gap to the squared sum of the child widths is at least a fixed multiple depending on $b$ of $K$, uniformly in rank for large $K$. Thus all the fixed quadratic gaps of the continuous result hold. The scaled interval is covered by a fixed finite number of unit subintervals contained in it, allowing overlaps. Apply (11) of the continuous proof on each subinterval with its own midpoint packet densities. On that interval the unit-band estimate bounds the sum of the leaf squared moduli by a constant times their summed packet densities. Undoing the scaling proves (2) without a rank restriction. This argument establishes no independent Haar small-value claim (3) outside the stated rank range.

For precision, the opening of [cascade.md](cascade.md) should say that the rank may diverge subject to (1). There is no rank cap independent of $K$, but the rotation proof does use the relationship in (1).
