# Adaptive stopping times and gaps on the moving line

26 December 2026 · AI-generated research note · [Band reduction](bands.md) · [Audit](../audits/bands.md)

Use the notation and estimates of [Observation at changing scales of packet overlap](../papers/stairs.tex). In particular $p_k(y)=D_k(t,y+2kt)$ is constant on a ray, $D=\sum D_k$, $d\mu=D_k\,dt\,dx$ with counting measure in $k$, and $v_k=D_k/D$. The data have compact Fourier support with no common bound. Use finitely many resolutions per input.

## Proposition

As a companion, the [squared-log estimate](squared-log.md) reaches $p=2$ when all blocks use type F. The [cycling combs](comb.md) defeat even the mixed criterion.

On each unit cell of $y=x-2kt$ for each $k$, choose a partition of $[0,1]$ into dyadic intervals $J$ of **arbitrary unequal lengths**. Write $H_k(t,y)=1/|J|$ there, and choose a positive label $a_{k,J}(y)$ constant in the spatial cell. Suppose $D(t,x)/a_{k,J}(x-2kt)$ and its reciprocal are tight in $\mu$. Mark each such space-time block in ray coordinates as type F or S. Assume, with $H=H_k(t,x-2kt)$,

1. For some $p>2$, $\mathbf{1}_F H\log^p(2H)v_k\to0$ in $\mu$-measure.
2. For some fixed integer $N\ge 1$,

$$
 E_N=\int_0^1\int_{\mathbb R}\sum_k\mathbf{1}_S
 \sum_{|k-l|>10}\sqrt{D_kD_l}\min\{1,(H/|k-l|)^N\}\,dx\,dt\to0.
$$

Then the observation fraction has strictly positive lower limit for fixed slice thickness and duration, uniformly over moving masks. Either type may be absent. The type S condition tests local simultaneous presence in position and frequency. It imposes no separate bound on $H v_k$.

## Proof

Suppose along a subsequence that observation tends to zero. By the single-packet conclusion in the cited paper $v_k\to0$ in $\mu$-measure. The retained mask $A'$, sibling estimate, positive tree form, and variance argument below refer to that paper.

**Siblings.** Apply the cone lemma separately to each interval of its actual length, after dilation to one. On a ray only $O_C(1)$ dyadic levels occur on each interval after discarding failure of label comparability by factor $C$. Costs proportional to $p_k(y)|J|$ sum to a bounded total. On good blocks this gives the annulus estimate for $d\ge H$ as before. In spatial transfer the cells of size $1/d$ in $y$ refine unit cells. Thus for each $t$ the admissible output cells may be restricted to $H\le d$. The full enlarged input budget remains bounded. Label and cutoff errors on bad cells are controlled by spatial moderation and the unit-cell square sum in the paper. For siblings of size $d\ge BH$ use precisely the random-shift approximation there with $B=100/\alpha$. The unrestricted error is $O(\alpha\log(2/\alpha))$.

For $d<BH$ on type F, discard cells failing $H\log^p(2H)v_k\le\epsilon$ by moderation and the disjoint sibling budget, and use $v_k\lesssim_{B,p}\epsilon/(d\log^p(2d))$ on the rest. At a given $d$ each $l$ occurs for at most $d$ indices $k$, so spatial Plancherel and dyadic summation cost $O_{B,p}(\epsilon)$. On type S, the unit-cell Bessel estimate and moderation bound the cost by a constant times

$$
 \int\sum_k\mathbf{1}_S \sum_{0<|k-l|\le 2BH}D_kD_l/D .
$$

Each partner occurs only once. For $|k-l|\le10$ this tends to zero by Cauchy–Schwarz and $\int\sum D_kv_k=o(1)$. The rest is at most $(2B)^N E_N$. This proves sibling vanishing and hence the original smallness of the positive tree form $Y_\lambda$ on $A'\cap G_\lambda$, summed in $\lambda$, at fixed $q$.

**Selectors.** In ray coordinates use a smooth taper on each interval $J$ supported in its interior, between zero and one and equal to one except on two strips of length $\delta|J|$. Its derivatives of order $r$ are bounded by $C_{r,\delta} H^r$. Extend by zero to all times off the interval. For dyadic $\lambda$, multiply each taper by the indicator of

$$
 C^{-1}\lambda\le a_{k,J}(y)\le C\lambda,
 \qquad
 p_k(y)L(H)\le\epsilon\lambda\quad\text{if F},
 \qquad L(H)=H\log^p(2H).
$$

Sum separately over F and S, then convolve only in $y$ with the paper's nonnegative Schwartz probability kernel of Fourier radius one. Call the outputs $b^F_{k\lambda},b^S_{k\lambda}$, their sum $b_{k\lambda}$ and let $z_k^\lambda=b_{k\lambda}u_k$. All these selectors are bounded by one, with $\sum_\lambda b_{k\lambda}\le C'(C)\mathbf 1_{[0,1]}$. As in the paper,

$$
 \sum_{k,\lambda}\iint_{[0,1]\times\mathbb R}\nu_\lambda D_k |1-b_{k\lambda}|^2\le e+o(1),
 \qquad \nu_\lambda=(D/\lambda)/(1+D/\lambda)^2,
$$

where $e$ can be made arbitrarily small by choosing $\delta$ small and $C$ large before fixing $\epsilon>0$. Indeed the lost taper strips cost $O(\delta)$ on each shifted ray against $p_k$, constant in time. Restrict spatial shifts to a fixed compact set using Schwartz tails and use moderation, tightness and the F hypothesis on the shifted ray. The tree budget and bounded-neighbor argument now replace $u$ by $z^\lambda$ in the variance comparison with cost $O(\sqrt e)+o(1)$ uniformly in $q$. The near terms and the coefficient projections at frequency $b>m/8$ are unchanged since only unit spatial bandwidth of the selectors and their pointwise bound enter those arguments.

**Low pass depending on the gap.** At dyadic gap $m\le|k-l|<2m$, $|k-l|>10$, write $S_m$ for temporal convolution in each factor's own ray coordinate with $m\phi(mt)$, where $\phi$ is Schwartz with Fourier transform one near zero and supported in $[-2,2]$. The selectors and all such low passes on either type are bounded by a constant times $P_{k\lambda}\lesssim 1$. On $|t|\le2$ take $P=|b_{k\lambda}|+\mathcal M_t b_{k\lambda}$, with $\mathcal M_t$ the centered maximal operator in ray coordinates. On $|t|>2$ use $C_A(1+|t|)^{-A-3}\int_0^1 b_{k\lambda}(s,y)\,ds$ by Schwartz decay. Thus by the temporal maximal inequality on each ray, for any fixed $A\ge0$,

$$
 \sum_{k,\lambda}\int_{\mathbb R^2}(1+|t|)^A D_k P_{k\lambda}^2\lesssim_{A,C}1.
$$

In all separated products with $b\le m/8$, first replace the S selector in each factor by $S_m b^S$. The integrated absolute cost on the levels $G_\lambda$ tends to zero. To see this, fix $k,l$ and a single S taper $g_J$ at a given shifted ray. Write $W(t,y)=\sqrt{p_k(y)p_l(y+2(k-l)t)}$. For any real $s$, $W(t+s,y)\lesssim (1+m|s|)^{10}W(t,y)$. Hence

$$
 \int_{\mathbb R} W(t,y)|(1-S_m)g_J(t)|\,dt
 \lesssim_{N,\delta}\min\{1,(H/m)^N\}\int_J W(t,y)\,dt.
$$

The first bound uses direct convolution. The second subtracts the Taylor polynomial of degree $N-1$ inside the convolution and uses the integral remainder, translating the weight to the argument of $g_J^{(N)}$. Spatial shifts have polynomial cost in the weight, absorbed by the Schwartz kernel. The estimate sums separately over intervals, with bounded multiplicity in $\lambda$ for each label. The opposite selector is bounded. The paper's projected coefficient bound $O_R(d^{-1}b^{-R})$ sums in the dyadic ancestor ratio $d$ and projection size $b$. The total cost is $O_{C,N,\delta}(E_N)$.

The product with both selectors replaced by $S_m b$ has frequency overlap $O(b^2 d)$, since it adds temporal radius $O(m)$ after shear and spatial radius at most one. By the original interval-increment argument its squared norm summed over levels with weights $1/\lambda$ is $O_{C,R}(b^{2-2R}d^{-1}q)$. Indeed bound the opposite selector by a constant, sum $D_l(1+D_{[k,l]}/(q\lambda))^{-2R}$ to either side of $k$, then use the preceding maximal bound for the retained selector summed over $\lambda$. The polynomial weight absorbs the unit-band evolution estimate for all real times.

**High frequencies from F.** It remains to include $b^F-S_m b^F$. Telescope the product with factors $S_m b^S+S_h b^F$ for dyadic $h\ge m$. At each $h>m$ one factor uses $c_{k\lambda h}=(S_h-S_{h/2})b^F_{k\lambda}$, the opposite factor uses the corresponding sum at $h$ or $h/2$. Treat the two orders separately. Uniformly in $k,\lambda,t,y$,

$$
 \sum_{h\ge2} L(h)|c_{k\lambda h}(t,y)|^2p_k(y)
 \lesssim_{p,\delta}\epsilon\lambda.
$$

Indeed before spatial smoothing, at each $y$ only intervals with $L(H)\le\epsilon\lambda/p_k(y)$ occur. If there are none the claim is trivial. Otherwise take the largest allowed dyadic $H_*$, so the whole sum of disjoint tapers has derivatives of order $r$ bounded by $C_{r,\delta}H_*^r$. Vanishing moments give $|c_h|\lesssim_{r,\delta}\min(1,(H_*/h)^r)$ there. Sum the geometric series for large $r$, and use Jensen and moderation for the spatial convolution.

Let $V_{m,h,\lambda}$ be the sum of the resulting products over $k,l$ at fixed $b,d,m,h,\lambda$ in one order. Their Fourier overlap is $O(b^2d h/m)$. Consequently

$$
 \sum_{h>m}\log^p(2h)\sum_\lambda\lambda^{-1}\|V_{m,h,\lambda}\|_2^2
 \lesssim_{C,p,\delta,R} b^{2-2R}d^{-1}\epsilon.
$$

Indeed after the support count and coefficient bound drop the interval-mass factor. Sum the $L(h)|c_{k\lambda h}|^2D_k$ first, retaining $P_{l\lambda}^2D_l$ from the other factor. For each $l$ there are $O(m)$ choices of $k$, canceling the remaining $1/m$. Apply the maximal bound. Cauchy–Schwarz for the sum in $h$ costs $O_p(\log^{1-p}(2m))$ in the squared estimate. The outputs at different dyadic $m$ overlap boundedly in spatial frequency, and this last cost sums exactly for $p>2$. For finite dyadic truncations the same estimates hold, and the smooth low passes converge to the selectors, so passage to the limit follows by Fatou.

As in the paper sum the norms over $b,d$, apply Cauchy–Schwarz using $\sum_\lambda\lambda |G_\lambda|\lesssim1$, and send the sequence index to infinity followed by $q\downarrow0$. The variance error is bounded in the iterated limit by $O(\sqrt e)+O_{C,p,\delta}(\sqrt\epsilon)$, arbitrarily small by first choosing $\delta,C$ and then $\epsilon$. Thus the fixed-bandwidth sum $U(u)$ is invisible on the retained mask. Filling the exceptional cells and spatial $L^1$ sampling give the same contradiction $\int U(u)\,dx=1$ as in the paper.

## Limit of the conclusion

This argument does not show that such partitions and markings exist on every sequence. In particular, at a block requiring temporal resolution $H$, coherent products of many locally present frequencies with gaps below $H$ can defeat the type S estimate. The F estimate uses a separate diffuseness hypothesis there. A positive staircase answer also requires a further implication to settle the two-dimensional static question.
