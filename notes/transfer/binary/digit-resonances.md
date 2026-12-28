# Resonant sums indexed by multidimensional progressions

Research note. This tests coherent interference with many exact additive relations after the single-ray example. The result rules out a family of counterexamples to the spatial translation estimate. It leaves arbitrary dense spectra, including unrestricted coefficients on one long progression, open.

## A class of waves

Fix an integer $B\ge2$ and $b<\infty$. The rank $r=r_n$ is unrestricted. For $k\in\mathcal K=\{0,\ldots,B-1\}^r$, set

$$
\xi_k=R\cdot k,\qquad H\ge1,\qquad |\xi_k|\le H.
$$

A common frequency offset can first be removed by a Galilean transformation. Require that for each fixed $p\ge1$, the infimum of

$$
\max\left(\left|\sum c_k\xi_k\right|,\ H^{-1}\left|\sum c_k\xi_k^2\right|\right)
 \tag{1}
$$

tend to infinity over integer $c$ such that

$$
\sum c_k=0,\qquad \sum |c_k|\le2p,\qquad
 \left(\sum c_k k,\ \sum c_k kk^T\right)\ne (0,0).
$$

The empty infimum is infinite. For example take $R_j=M L^{3^j}$, $1\le j\le r$, $L\to\infty$, $M=L^{2\cdot3^r}$, $H=B\sum_j R_j$. For fixed $p$, a nonzero linear digit coefficient dominates the lower powers by the geometric series bound. For a quadratic discrepancy use the distinct exponents $3^i+3^j$ for $i\le j$ and $M^2/H\to\infty$. All coefficients of these powers are bounded solely in terms of $p,B$.

Consider any unit input on the line with spectrum contained in the union of $\xi_k+[-b,b]$, allowing arbitrary shapes, phases and omissions. Write $u=e^{it\partial_x^2}f$, $\rho=|u|^2$, $W(t,x)=\tfrac12\int_{-1}^1\rho(t,x+h)\,dh$. Then, on the unit time slab,

$$
\int_{E_n}\rho\to0
      \quad\Longrightarrow\quad \int_{E_n}W\to0 \tag{2}
$$

for arbitrary measurable events. In particular a thick moving detector cannot give invisibility for these sequences. For a fixed spatial length larger than one, use the same proof with that fixed shift radius.

Condition (1) permits many exact resonances in space-time. For instance, on a three-dimensional binary subcube, its four even vertices have the same sums of all monomials of degrees at most two as its four odd vertices. Such a relation violates the criterion that every bounded balanced combination have large space-time mismatch. There are also spatial parallelograms throughout these arrays.

## Quadratic phases on the digit cube

Independently sample $z_i$ and $Q_{ij}$, $1\le i\le j\le r$, uniformly on the circle of length $2\pi$, and use

$$
\Omega_k=\exp\left(i\sum z_i k_i+i\sum_{i\le j}Q_{ij}k_i k_j\right),
       \qquad P(a)=\sum_k a_k\Omega_k .
$$

For all coefficient vectors of squared norm one,

$$
\lim_{\epsilon\downarrow0}\sup_{r,a}
                   \Pr\{|P(a)|\le\epsilon\}=0. \tag{3}
$$

In fact if $\|a\|_\infty\to0$, the squared modulus converges in law to an exponential of mean one. We prove a mixed moment statement which also handles nonvanishing coefficients.

Fix $p$. Each term of $\mathbb E|P(a)|^{2p}$ surviving integration corresponds to two $p$-by-$r$ matrices $K,L$ with digit entries whose columns, augmented with a column of ones, have the same Gram matrix. The rows give the indices on the two sides. Hence $L=O K$ for some real orthogonal $p$-by-$p$ matrix $O$ fixing the vector of ones. This follows by extending the isometry between the column spans. Only finitely many $O$ need be used for given $p,B$, since the column pairs range over a fixed finite set, so one extension can be chosen per consistent subset of those pairs. In particular

$$
\mathbb E|P(a)|^{2p}\le C_{p,B}\|a\|_2^{2p} \tag{4}
$$

by Cauchy–Schwarz for each injective matching $K\mapsto OK$.

Delete all coordinate matches of $O$, namely columns with just one nonzero entry and the corresponding rows. The entry is one since $O$ fixes ones. The remaining square orthogonal matrix $A$, if nonempty, has size $m$ with every row and column having at least two nonzero entries.

**Digit inequality.** For this $A$ there is a $q>2$ such that, for all probability laws $\pi_i,\nu_i$ on the digit alphabet,

$$
\sum_{x,y\in\{0,\ldots,B-1\}^m:\ y=Ax}
        \prod_{i=1}^m(\pi_i(x_i)\nu_i(y_i))^{1/q}\le1. \tag{5}
$$

At $q=2$, equality in Cauchy–Schwarz forces $A$ to carry the first product support onto the second. The convex hulls of these supports are axis-parallel boxes, possibly of lower dimension. Any nonconstant coordinate of the first box gives an edge in that direction, which is sent to an edge of the second box. This would force a column of $A$ to be supported in one coordinate. Thus equality requires a pair of matching point masses.

Near such a deterministic pair $(x^*,y^*)$, set

$$
\delta=\sum_i(1-\pi_i(x_i^*)+1-\nu_i(y_i^*)).
$$

The leading term is at most $e^{-\delta/q}$. Any other matching pair differs in at least three of the combined coordinates, since a single-coordinate change on one side forces at least two changes on the other. Its term is at most $\delta^{3/q}$. For $2\le q\le5/2$, the sum of the other terms is $o(\delta)$ uniformly. This proves the estimate near all equality cases. Compactness on the remainder gives (5) with some $q>2$.

The same inequality holds for probability laws on whole digit strings, with $y=Ax$ now imposed column by column. Factor the laws into the first digits and the conditional distributions of the suffixes. For each matching first column apply the induction hypothesis to the conditional laws, then (5). Arbitrary conditional laws can be used on zero-probability prefixes.

Split normalized coefficients into two disjoint sets $a=h+d$ and put $\sigma^2=\sum |d_k|^2$, $\alpha=\max |d_k|$. Uniformly as $\alpha\to0$,

$$
\mathbb E|P(a)|^{2p}
 =\sum_{j=0}^p {p\choose j}^2 j!\,\sigma^{2j}
               \mathbb E|P(h)|^{2(p-j)}+o_{p,B}(1). \tag{6}
$$

The same holds if the combined coefficient norm is at most one. Indeed in the expansion consider first the terms for which the rows from $d$ do not match as multisets. They require at least one row from $d$ on the noncoordinate block of every possible $O$. Bound their absolute sum on this block using (5) for full strings with each probability law $|a_k|^2$, or a probability majorant if its mass is less than one. For each row factor use

$$
|a_k|= (|a_k|^2)^{1/q}|a_k|^{1-2/q}.
$$

One factor in the second power gains $\alpha^{1-2/q}$, all others are at most one, and coordinate matches sum to at most one. Sum over the finite list of $O$. In the remaining terms, match the $j$ diffuse rows on both sides and remove them, leaving the Gram conditions on the $h$ rows. Distinct diffuse rows admit exactly $j!$ permutations. Repeated rows cost $O_p(\alpha^2)$ by the union bound on equal pairs in a product of $j$ copies of $|d_k|^2$. Use (4) for the remaining moment. This proves (6). The main term equals the moment of $|P(h)+\sigma G|$, where $G$ is an independent circular complex Gaussian with $\mathbb E|G|^2=1$.

## Removing both diffuse and concentrated coefficients

For a sequence of normalized coefficient vectors, sort by decreasing modulus, padding by zeros. Pass to a subsequence on which every sorted modulus converges, say to $a_1^*,a_2^*,\ldots$. Choose $J_n\to\infty$ slowly enough that the total squared mass through $J_n$ tends to $\gamma=\sum_j(a_j^*)^2$. Then the tail past $J_n$ has largest entry tending to zero and total squared mass tending to $1-\gamma$.

If $\gamma<1$, retain only the first $J$ entries for fixed $J$ and the tail past $J_n$. By (6), all squared-modulus moments match asymptotically those of the first $J$ phase sum plus the independent Gaussian of limiting variance $1-\gamma$. After passage to a further subsequence the first $J$ phase sum converges in law, being bounded by $\sqrt{J}$. The Gaussian sum in the limit has a finite exponential moment of its squared modulus at a small positive parameter. Thus its squared-modulus law is determinate, and convergence follows by the method of moments with (4) to ensure uniform integrability. The limiting probability of a disk of radius $s$ is at most $s^2/(1-\gamma)$, independently of $J$. The discarded middle has squared norm tending to $\gamma-\sum_{j\le J}(a_j^*)^2$. Orthogonality of the linear phases and Chebyshev's inequality allow it to be restored, first sending $J\to\infty$ at fixed disk enlargement, then sending the enlargement to zero.

For $\gamma=1$, the largest coefficient has modulus bounded below by some $c>0$. For each fixed $J$, select at most $J-1$ digit coordinates distinguishing the largest index from the other first $J$ indices. In the selected linear phase variables, $P(a)$ is a trigonometric polynomial with at most $B^{J-1}$ frequencies in a fixed box. The coefficient of the largest index's selected monomial is its original coefficient times a unit phase plus a term whose mean square, in the other variables, is at most the squared tail past $J$. This uses linear-phase orthogonality on the remaining coordinates. With probability at least one minus four times this tail divided by $c^2$, the selected coefficient has modulus at least $c/2$. Condition on the other variables. In fixed dimension and degree, polynomials with such a coefficient have small-ball probabilities tending uniformly to zero. Divide by the Euclidean norm of all coefficients and use compactness of the unit sphere and the fact that any nonzero trigonometric polynomial has zero set of measure zero, by induction and Fubini. Finally let $J\to\infty$. This proves (3). For $\|a\|_\infty\to0$, (6) directly gives moments $p!$ of the limiting squared modulus, as asserted.

## Transfer to the exact waves

Matching all fixed moments of a varying phase sum need not imply convergence in law. We will use determinacy only after retaining finitely many large coefficients and a diffuse tail.

For $p=1$, (1) implies separation of the carriers tending to infinity since $H^{-1}|\xi_k^2-\xi_l^2|\le2|\xi_k-\xi_l|$. Write

$$
u(t,x)=\sum_k e^{i\xi_k x-it\xi_k^2}g_k(t,x),\qquad
   X=\sum_k|g_k|^2,\qquad D=w*_x X,\qquad w(x)=(1+x^2)^{-10}.
$$

At each time $\int X=1$. Multiplication by a translated Schwartz function of compact Fourier support and modulus at least one on $[-1,1]$, followed by Plancherel, gives $W\lesssim D$.

Use independent $Z_0,Z_1$ having the same nonnegative Schwartz probability density with Fourier support in $[-1,1]$, positive near zero. Choose $s_n\downarrow0$ so slowly that $s_n$ times each fixed infimum (1) diverges. Write

$$
(t',x')=(t+s_n Z_0/H,x+s_n Z_1).
$$

For every fixed $p$ and every subset $S$ of the labels we have eventually the exact identity

$$
\mathbb E_Z\left|\sum_{k\in S} e^{i\xi_k x'-it'\xi_k^2}g_k(t',x')\right|^{2p}
 =\mathbb E_{Z,z,Q}\left|
       \sum_{k\in S}\Omega_k e^{i\xi_k x-it\xi_k^2}g_k(t',x')\right|^{2p}.
 \tag{7}
$$

Indeed the Fourier variables of each envelope in $(Ht,x)$ are
$(-(2\xi_k\eta+\eta^2)/H,\eta)$, $|\eta|\le b$, lying in a bounded set independent of $n,k$. Products have Fourier support in a fixed larger set for fixed $p$, with finite Fourier measures by compact support and Cauchy–Schwarz. On the left a term with nonzero digit discrepancy is killed by one of the two kernels. If the discrepancy vanishes, both carrier sums vanish exactly, and this is precisely the term retained by averaging $\Omega_k$ on the right.

For offsets $(a/H,h)$, reproduction with a smooth cutoff to the base frequency band and the multiplier $e^{-ia(2\xi_k\eta+\eta^2)/H}$ gives

$$
\sum_k\left(|g_k|^2+|\partial_x g_k|^2+|H^{-1}\partial_t g_k|^2\right)(t+a/H,x+h)
        \le C_b(1+|a|)^{40}(1+|h|)^{20}D(t,x).
 \tag{8}
$$

Indeed the three kernels are bounded by $C_b(1+|a|)^{20}\langle y\rangle^{-20}$ by twenty integrations by parts. Weighted Cauchy–Schwarz and the polynomial moderation of $w$ give (8). Applying the bound before spatial translation, then convolving with $w$ and using $w*w\lesssim w$, proves that $D$ at bounded offsets is comparable in both directions.

Fix $\delta>0$. At any sequence of base points with $X\ge\delta D$, normalize all coefficients by $\sqrt{X(t,x)}$. The normalized envelopes change by $o(1)$ in the vector $\ell^2$ norm in every fixed $L^{2p}(d\Pr_Z)$ by (8), the mean value theorem and the Schwartz tails. Thus (7) and (4) show asymptotic equality of all fixed squared-modulus moments between the true normalized sum at the shifted point and $P(a)$, where

$$
a_k=1_S(k)e^{i\xi_k x-it\xi_k^2}g_k(t,x)/\sqrt{X(t,x)} .
$$

This holds uniformly in the subset, so that sorting at each base point is allowed before applying the identity.

Apply the preceding sorted-coefficient argument to the full vector at the base points. If $\gamma<1$, use the same first $J$ entries and diffuse tail. Equations (6) and (7) give the same determinate limit for the true shifted sum in squared modulus, and the discarded middle has the same asymptotic second moment by (7). If $\gamma=1$, retain the first $J$ entries alone. Their model sum is bounded by $\sqrt J$. After passage to a subsequence its squared-modulus distribution converges, so (7) and moment determinacy give the same limit for the shifted true sum. For large fixed $J$ the model coefficient norm is at least $1/2$, so (3) bounds the limiting probability of a disk of radius $s$ uniformly in $J$, using a disk of radius $2s$ before taking limits. Restore the tail by its second moment, then send $J\to\infty$ before $s\downarrow0$. The sequential argument proves

$$
\lim_{\epsilon\downarrow0}\limsup_n
   \sup_{X(t,x)\ge\delta D(t,x)}
    \Pr_Z\{|u(t',x')|\le\epsilon\sqrt{D(t,x)}\}=0. \tag{9}
$$

Uniformly on bounded time intervals, the integrated $D$-mass of $\{X<\delta D\}$ tends to zero as $\delta\downarrow0$. Here is a spatial proof at each time. On a unit cell centered at $y$, divide $X(y+\cdot)$ by $D(y)$. Its weighted $L^1(w)$ norm is one, and its Fourier radius is at most $2b$. Smooth reproduction makes these normalized functions a normal family of entire functions. On cells where the indicated set has length at least $\beta>0$, moderation and analytic uniqueness force the normalized functions to tend uniformly to zero on every fixed compact as $\delta\downarrow0$. In the definition of $D(y)$ truncate at distance $R$, with tail cost $O(R^{-19})$ after summing all lattice centers since $\int X=1$. On the indicated cells the truncated cost is $o(1)D(y)$ at fixed $R,\beta$. On other cells the selected mass costs $O(\beta)$ after summation, since the center densities have bounded sum. This proves the claim.

Finally integrate (9) in the base points with weight $D$ on the slab enlarged by one at each end. Restrict to $|Z_i|\le1$, an event of fixed positive probability. Changing variables to $(t',x')$, comparison of the densities at bounded offsets and the small cost of $X<\delta D$ show

$$
\lim_{\epsilon\downarrow0}\limsup_n
        \int_{\{|u|^2\le\epsilon D\}} D=0
$$

on the original slab. First use (9) for fixed $\delta$, then send $\delta\downarrow0$. Since $W\lesssim D$, splitting an arbitrary event at this threshold proves (2).

## What happens to a product construction

The construction designed to give large derivative energy on one ray has lacunary groups, so short spatial shifts can remove their correlations. A natural replacement is a product over spatial digits with actual frequencies $\sum R_i k_i$, including all the mixed terms in the Schrödinger phase. These terms make the time average resemble a random quadratic polynomial in the digits, even when all input phases are chosen coherently. For fixed bounded digit sets the result above excludes such an example whenever (1) holds. This is a spatial-mass result for actual free waves. It gives no general bound on the proposed weighted cone integral.

The fixed bound $B$ is essential to this proof. For a growing alphabet, the finite list of orthogonal matchings and the exponent in (5) need not be uniform. A second limitation is the separation requirement (1), which ensures that arbitrary envelopes cannot follow the rapid variation of a nonresonant term. In particular this leaves open constructions in which one digit scale is the square root of another or mixed products of distinct spacings coincide.

## Two extensions of the Gram argument

First, the labels need not give exact linear carriers. Give the digit strings arbitrary distinct real carriers $\xi_k$, with $|\xi_k|\le H$, and require (1) only as stated, so a nonzero digit discrepancy implies large space-time mismatch. No condition is needed on the actual mismatches of Gram-matched terms. In (7) keep the carrier phases at $(t',x')$ on the right. This identity holds because a term killed on the left by either cutoff is also killed on the right, and integration over the auxiliary torus affects only the terms forced to vanish by (1). Freeze just the envelopes by (8), keeping the shifted carrier factors in the model coefficients. Sorting by modulus is unchanged. In the case $\gamma<1$, apply (6) conditionally on $Z$. The error is uniform in the carrier phases. After integration in $Z$ the first $J$ terms still have modulus at most $\sqrt J$, so their laws have convergent subsequences, and the diffuse Gaussian remains independent. For $\gamma=1$, (3) holds conditionally on $Z$ and the first $J$ terms again have a bounded modulus. Determinacy after truncation and the second-moment estimates are unchanged.

Second, the half-width of the bands may be $bW_n$, $W_n\ge1$, if $H\ge W_n$ and the infima (1) divided by $W_n$ tend to infinity. One then gets separation on the same event,

$$
\int_{E_n}|u|^2\to0\quad\Longrightarrow\quad
                    \int_{E_n}\sum_k|u_k|^2\to0 ,
$$

where $u_k$ are the actual carrier bands. Dilation by $W_n$ divides the carriers and $H$ by $W_n$ and changes unit time to $W_n^2$, with measurements divided by $W_n^2$ after evolving the rescaled unit input. The proof gives uniformly on every unit interval a vanishing bound on the integrated $D$-mass where $\rho\le\epsilon D$, first taking the sequence limit then $\epsilon\downarrow0$. The constants do not depend on the starting time. Cover the rescaled slab by $\lceil W_n^2\rceil$ unit intervals, then divide by $W_n^2$. Since $X\lesssim_b D$ by (8), the implication follows. This is a separation statement, with no claim of unit-shift transfer for arbitrary growing widths.
