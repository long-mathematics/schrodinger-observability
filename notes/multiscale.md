# A rapidly cycling packet array

26 December 2026 · AI-generated research note · [Band reduction](bands.md) · [Audit](../audits/bands.md)

Use $D_k,D,\mu$ as in [Observation at changing scales of packet overlap](../papers/stairs.tex), on $[0,1]$. Put $v_k=D_k/D$. For each ray $(k,y)$ allow any partition of time into intervals $J$ with one positive label $a_{k,J}(y)$ per interval. Write $H=|J|^{-1}$ on that interval. Assume the assignments are measurable. Countably many intervals covering almost all times suffice.

**Claim.** There are unit Schwartz data with compact Fourier support growing along the sequence, uniformly in arbitrary constituent phases, with the following properties.

1. For each fixed $C\ge1$ even the supremum over those assignments of

   $$
   \mu\{H v_k\le 1,\quad C^{-1}\le D/a_{k,J}(x-2kt)\le C\}
   $$

   tends to zero. Also $v_k\to0$ in $\mu$-measure.
2. There are $M$ equal time blocks with a common label per block predicting $D$ within tight multiplicative factors in $\mu$-measure. For every fixed $b>0$,

   $$
   \sum_{10<|k-l|\le bM}\int_0^1\int_{\mathbb R}\sqrt{D_kD_l}\,dx\,dt=o(1).
   $$

3. The observed fraction has positive lower limit uniformly over phases and moving masks at any fixed thickness, by the gap criterion below.

This disproves the assertion that every diffuse array admits labels meeting the old resolution budget. It gives no escaping wave. The two changes to the earlier tree are cycling through the density levels many times and reducing only the last generation's branching. This separates the time needed to track overlap from the number of packets overlapping at once.

## Time schedule

Let $m\to\infty$ be integral, $P=2^{8^m}$, $n=2^{32^m}$, $M=mP$. Divide $[0,1]$ into $P$ cycles, each with $m$ successive equal intervals of types $h=1,\ldots,m$. On each interval of type $h$ take the midpoints of $N_h=2^h n/P$ equal subintervals. List all $L=n\sum_{h=1}^m2^h$ midpoints in any order as $t_i$. Their separation is at least $1/(mL)$. Exclude times within $1/(mM)$ of any interval endpoint and within $1/(mMN_h)$ of any midpoint of its type. Total excluded length is $O(1/m)$. At remaining times of type $h$,

$$
 F(t)=1+\sum_{i=1}^L |t-t_i|^{-1}\asymp m2^h n\log n=:F_h .
$$

Indeed within this interval the sum is between constant multiples of $MN_h\log N_h$, up to an upper error $O(mMN_h)$ from the nearest point. Here $\log N_h\asymp\log n$. Other intervals cost at most $O(MN_m(m+\log M))$ by the endpoint exclusion for the adjacent intervals and the harmonic series further away. This is $o(mn\log n)$ since $2^m(m+\log M)=o(\log n)$. A single deleted summand still leaves the two-sided estimate.

## Branching with a sparse last generation

Let $B=nL^4$, $S=B^L$ and $N=S/n$. In a tree of depth $L$ take $B$ children at each split except the last, where there are $B/n$. Put an independent uniform variable on $[0,1]$ on each edge. Using the variables on the path to leaf $p$, let

$$
 (X_p,V_p)=\sum_{i=1}^L B^{L-i+1}U_i(-t_i,1),\quad P_p(t)=X_p+tV_p,\qquad
 W(t,x)=N^{-1}\sum_p(1+(x-P_p(t))^2)^{-10}.
$$

On the retained times, for $R\ge1$,

$$
 \mathbb E\int W^2\,dx\lesssim F(t)/S,\qquad
 \mathbb E\left|\bigcup_p[P_p(t)-R,P_p(t)+R]\right|\lesssim R S/F(t).
$$

For the first bound, per leaf and split level $i$ there are at most $B^r/n$ partners for $r=L-i+1$. Integrating a single independent edge gives $O(B^{-r}/|t-t_i|)$ for each integrated product of two translates of the weight. Normalization gives the asserted result as the diagonal costs $O(1/N)$ and $n\le F(t)$.

For the second, rescale by $S$. Start with $[-R,R]$ and form the random unions backwards by taking translates $(t-t_i)U+B^{-1}E_{i+1}$ with independent copies and shifts for the prescribed children. For $i<L$ the union of possible locations of a child lies in an interval of length $A_i=|t-t_i|+2(R+2)/B$ since subsequent rescaled sets lie in $[-R-2,R+2]$. With $s_i=\mathbb E|E_i|$, independence and Jensen's inequality applied to single-child coverage probabilities give

$$
 s_i\le A_i[1-(1-s_{i+1}/(BA_i))^B],\qquad
 1/s_i\ge1/s_{i+1}+1/(4A_i).
$$

The second inequality follows from $1-(1-u/B)^B\le u/(1+u/4)$ on $[0,B]$, by comparison with $B=2$ for $u\le2$ and with one above two. On retained times $A_i\lesssim R|t-t_i|$. Summing just for $i<L$ proves the bound, irrespective of the thinned last generation.

We can additionally arrange that deleting $o(N)$ leaves gives separation exceeding $M^2$ in max norm in the $(X,V)$ plane. Per leaf the expected number of distinct partners within $2M^2$ is

$$
 O\left(M^2/n + (M^4mL/n)\sum_{r=2}^L B^{1-r}\right)=o(1).
$$

For $r=1$ integrate one velocity. For $r\ge2$ integrate the two successive variables on the second branch with determinant $B^{2r-1}|t_i-t_{i+1}|\ge B^{2r-1}/(mL)$, and count partners as above. Delete all members of close pairs. Markov's inequality gives the required retention with probability tending to one.

## Wave realization and tightness

Round to $(j,2a)$ with $j,a$ integer. Use any unit Schwartz $g$ with smooth Fourier transform supported in $(-1/4,1/4)$. Normalize

$$
 N^{-1/2}\sum_{(j,a)} z_{ja}e^{iax}g(x-j), \qquad |z_{ja}|=1 .
$$

The squared norm is $1+o(1)$ uniformly. Distinct carriers are orthogonal, and within each carrier the off-diagonal Gram row sum is $o(1)$ by separation and rapid decay. With $w(x)=(1+x^2)^{-10}$ the partition and convolution give

$$
 D_k(t,x)\lesssim N^{-1}\sum_{(j,a):\,|a-k|\le1} w(x-j-2kt),
 \qquad D_k\lesssim N^{-1},\qquad D\lesssim W.
$$

Indeed each of the finitely many demodulated shapes is Schwartz. Cauchy–Schwarz with summable integer translate weights bounds the squared sum by a constant times the sum of rapidly decaying envelopes. Convolution, bounded rounding errors, and $t\in[0,1]$ give the estimates. The integral of $D$ in space is constant in time and comparable to one by Plancherel.

There is a single choice of the tree, uniform in the phases, for which on retained times

$$
 \int_{\{SD/F(t)\notin[1/r,r]\}}D\,dx\,dt\lesssim r^{-1/2}\qquad(r\ge1).
$$

To see this, the upper tail at a fixed time costs at most $CS\int W^2/(rF(t))$. The lower tail costs at most the length of the union for radius $r^{1/8}$ times $F(t)/(rS)$, plus $O(r^{-19/8})$ from the integrated tail of $W$. These phase-free bounds have combined expectation $O(r^{-7/8})$. Integrate over retained times, sum for dyadic $r$ with weights $r^{1/2}$ and use Markov's inequality together with the separation event. Monotonicity fills in the remaining radii. Thus $F_h/S$ gives the required block labels.

On discarding $o(1)$ mass we have

$$
  F(t)/(mS)\le D\le mF(t)/S,\qquad D_k\ge 1/(mN).
$$

For the last inequality restrict for each $k$ to the union of the radius $\sqrt m$ intervals around the centers in its displayed majorant. Their total length summed in $k$ is $O(N\sqrt m)$, and the integrated majorant outside is $O(m^{-19/2})$. It follows that $v_k\lesssim mn/F(t)=o(1)$ and

$$
 1/v_k\le m^2F(t)/n\lesssim m^3 2^m\log n=o(\sqrt P).
$$

Any admissible interval with $H v_k\le1$ here must have length at least $1/\sqrt P$. On one such interval, at fixed ray, a given label is compatible with at most $O_C(1+\log m)$ types, by the doubling of $F_h$. Their combined duration in the interval is at most $O_C((1+\log m)/m)$ times its length plus $2/P$ for partial cycles. At most $\sqrt P$ such intervals occur on a ray. Integrating in time first with the constant weight $p_k(y)$ proves claim 1. This argument also works for any fixed bound on $Hv_k$.

For $10<|k-l|\le bM$ the constituent centers for $k$ and $l$ are separated in space at time $t$ by at least $M^2/2$ for large $m$, since the carrier velocity difference is $O_b(M)$ and the leaves are separated in phase space. The integral of two translated square roots of $w$ is $O((1+|\mathrm{separation}|)^{-10})$, by splitting at half the separation. For each center and each $l$ the opposite centers have bounded multiplicity on every unit interval. Summing over them costs $O(M^{-18})$. Summing over $O_b(M)$ values of $l$ and the $O(N)$ first centers, including the prefactor $N^{-1}$, gives claim 2.

## Gap criterion for equal blocks

Here are the modifications to the proof in [changing scales](../papers/stairs.tex) that yield claim 3. Assume tight labels on $M$ equal blocks and the sum in claim 2 for all fixed $b>0$. Suppose toward contradiction that some subsequence is invisible. Use the single-packet result and the simultaneous annuli for $d\ge M$ unchanged. Neither proof uses the growing-resolution budget. For the small siblings $d\le bM$ apply weighted Bessel and disjointness of siblings at fixed $k$ to bound their cost by

$$
 C\iint\sum_{0<|k-l|\le 2bM}v_k D_l .
$$

Through gap ten this is $o(1)$ by Cauchy–Schwarz and the single-packet result. For the other gaps use $v_kD_l\le\sqrt{D_kD_l}$. The random shift smoothing of larger siblings and the positive stopping argument then give the original smallness of $Y_\lambda$ on the retained detector.

In the variance estimate omit the selector size test and retain the label test alone. The bounds $0\le b_{k\lambda}\le1$, summability over $\lambda$ and selector loss are unchanged. Discard all dyadic gap groups $m'<M$ for $|k-l|>10$ **before** frequency projection of the tree coefficients. Their summed $L^1$ cost on $G_\lambda$ is $o(1)$ by claim 2 with $b=2$, since coefficients and selectors are bounded by one, $|u_k|\lesssim\sqrt{D_k}$ and the $G_\lambda$ are disjoint. For every remaining gap the factor $1+M/m'$ is at most two. The original interval mass increment argument now gives the full separated cost $O_{C,K}(\sqrt q)$ with no size test. The high coefficient frequencies use the same summable majorant as before, and near terms use the single-packet result. Send the selector loss to zero after the sequence limit and $q\downarrow0$, and finish by the original spatial sampling contradiction for $U$. All estimates are uniform in the phases.

## Doublets that also defeat the gap test

One can make the preceding obstruction simultaneous with failure of the gap condition. Decorate every leaf with two slowly separating carriers. Let $R=m^2$, round $(RX_p,RV_p)$ to $(j,2a)$ with integer $j,a$, and put $g_R(x)=R^{-1/2}g(x/R)$, choosing $g(0)\ne0$. Normalize

$$
 (2N)^{-1/2}\sum_{(j,a)}\sum_{b\in\{a,a+m\}} z_{jab} e^{ibx}g_R(x-j), \qquad |z_{jab}|=1.
$$

At any frequency the centers of distinct contributing leaves are now separated by at least $RM^2/2$ for large $m$. The Gram row argument still applies. Uniformly in $0\le t\le1$ we have

$$
 D_k(t,x)\lesssim (NR)^{-1}\sum_{(j,a),\,b\in\{a,a+m\}:\, |b-k|\le1}
 w((x-j-2kt)/R),\qquad D(t,x)\lesssim R^{-1}W(t,x/R).
$$

Indeed the rescaled demodulated shapes have uniformly smooth compactly supported Fourier transforms $\psi(b-k+\xi/R)\widehat g(\xi)$. In the variable $s=x/R$ the final convolution uses $Rw(Rs)$, whose convolution with a rapidly decreasing majorant is bounded by $Cw(s)$, by splitting at $|s|/2$ for $|s|>1$. The velocity displacement of either member relative to the original leaf costs $O(m/R)$ in the rescaled coordinate.

All tail arguments apply to $R D(t,Rs)$ and $R D_k(t,Rs)$ in place of the original densities. Thus the block labels become $F_h/(RS)$, claim 1 holds, and the ray counting argument gives the stronger conclusion

$$
 \mu\{H\le\sqrt P,\quad C^{-1}\le D/a_{k,J}(x-2kt)\le C\}=o(1)
$$

for each fixed $C$. In particular **every** tight assignment has $\mu\{H\le\sqrt P\}\to0$.

For each leaf, on $|x-j-2at|\le cR$ with small fixed $c>0$,

$$
 D_a(t,x),D_{a+m}(t,x)\asymp (NR)^{-1}.
$$

For the lower bounds, $\psi(0)=1$ and the centered rescaled shape tends uniformly to $g$ by Fourier inversion. The displacement $2mt/R$ is $o(1)$. Other shapes at that same output band contribute $o(1)$ in this normalization by separation and rapid decay. Integrating the positive convolution over offsets of modulus at most one proves both estimates. These regions, counted with index $a$, are disjoint for distinct leaves with the same $a$. They carry at least constant $\mu$-mass. For every tight assignment almost all this mass has $H>\sqrt P$, which exceeds $m$. Therefore

$$
 \liminf\sum_k\iint_{\{H_k(t,x-2kt)>m\}}\sqrt{D_kD_{k+m}}\,dx\,dt>0.
$$

Here $H_k(t,y)$ is the reciprocal of the assigned interval length. Thus even a ray-dependent gap test with any fixed lower gap cutoff and upper cutoff $H_k$ fails. The obstruction persists if resolution is tested on either or both members, since their densities are comparable on the indicated regions. In particular no equal-block or fixed-resolution-per-ray tight assignment satisfies the gap test.

### Observation for all phases despite both obstructions

Use the equal-block labels just exhibited. The exceptional set of signed offsets is

$$
 \mathcal E_m=\{e\in\mathbb Z:\min(|e|,|e-m|,|e+m|)\le10\}.
$$

The proof of claim 2 in the rescaled coordinate gives

$$
 \sum_{|k-l|\le bM,\,k-l\notin\mathcal E_m}\iint\sqrt{D_kD_l}=o(1)
$$

for each fixed $b$. Indeed all such pairs of constituent centers come from distinct leaves. For small siblings, each offset $e\in\mathcal E_m$ contributes at most $\iint\sum_k D_k^2/D=o(1)$ by Cauchy–Schwarz and the single-packet result under invisibility. There are at most 63 offsets. Hence the smallness of $Y_\lambda$ follows as before.

Replace $U$ in the variance comparison by

$$
 U_*(u)=\sum_{k-l\in\mathcal E_m}u_k\overline{u_l}.
$$

The selector loss estimate for this expression uses the uniformly bounded number of offsets, by Cauchy–Schwarz with $\nu_\lambda$ and its summability. For the replacement of the tree coefficients on these offsets, a shifted dyadic ancestor of size greater than $A m$ has probability $O(1/A)$ for $A>4$, uniformly in $m$. The corresponding summed $L^1$ error costs $O(1/A)$, again by the bounded number of offsets. For smaller ancestors $I$, including the leaf if necessary,

$$
 \sup_{|I|\le A m}D_I(t,x)\lesssim_A (NR)^{-1}.
$$

Indeed the velocity differences between contributing leaves are $O_A(m)$, so distinct leaves have centers separated by at least $RM^2/2$ on that time slice, and each contributes to at most six bands. On the retained density range $D\ge F(t)/(mRS)$ the ratio $D_I/D\lesssim_A mn/F(t)$ tends to zero. Thus on $G_\lambda$ the coefficient is one for sufficiently large $m$ at fixed $q,A$ there. The discarded range costs $o(1)$ since the sum of the absolute products for these offsets is at most $C D$. Send $A$ to infinity. For all other offsets the preceding gap proof applies without change. In particular $|U_*(u)|\lesssim D$ and its integral on the filled detector tends to zero under invisibility.

Finally, at each time $U_*$ is a sum of three functions with Fourier supports within distance 12 of $0,m,-m$. The integral over space equals one, as all omitted pairs have disjoint input supports. Here is a direct uniform sampling argument. Write

$$
 U_*(x)=\sum_{\sigma=-1}^{1} e^{i\sigma m x}h_\sigma(x)
$$

with each $h_\sigma$ bandlimited to $[-12,12]$. Then $\sum_\sigma\|h_\sigma\|_1\lesssim1$ by the bounded offset count and Plancherel. If sampling failed along invisible waves, partition each time slice into length-$\ell$ intervals and translate to $[0,\ell]$, absorbing the carrier phases. For an interval with left endpoint $a$ use the normalization

$$
 B=\sum_{\sigma}\int(1+|s|)^{-4}|h_\sigma(a+s)|\,ds .
$$

Summing $B$ in intervals and integrating in time costs $O_\ell(1)$. The unobserved plus observed local $L^1$ norm divided by $B$ is bounded. Since its integrated unnormalized sum is at least one and the observed sum tends to zero, there are intervals and times with normalized full integral bounded below and normalized observed integral tending to zero. This follows by discarding intervals with full integral less than $\epsilon B$ and then those with observed integral greater than $\sqrt{\int_{\rm detector}|U_*|}\,B$.

The normalized translated envelopes are a normal family of entire functions by convolution with the inverse transform of a smooth cutoff equal to one on $[-12,12]$, using the weighted $L^1$ normalization. Take locally uniform limits $H_\sigma$. At least one is nonzero by the lower bound. On $[0,\ell]\times[0,2\pi]$ the function $G(s,\theta)=\sum_\sigma e^{i\sigma\theta}H_\sigma(s)$ has zero set of measure zero, since almost every $s$ gives a nonzero Laurent polynomial. For any continuous function on this compact cylinder, its integral along $\theta=ms$ tends to the integral of its angular average, by subdividing into periods and uniform continuity. Applying this to a continuous majorant of $\mathbf1_{\{|G|\le\delta\}}$ supported on $|G|\le2\delta$ shows that for sufficiently small fixed $\delta$ and all large $m$ the set on which the normalized sum has modulus below $\delta/2$ has length less than $\eta'\ell/2$. Here $\eta'>0$ is the filled detector's coverage. This contradicts the vanishing normalized observed integral. Thus the doublets are observed uniformly for every choice of phases.
