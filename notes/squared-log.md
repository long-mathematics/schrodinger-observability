# Adaptive time partitions at the squared logarithm

26 December 2026 · AI-generated research note · [Band reduction](bands.md) · [Audit](../audits/bands.md)

Use the notation of [the packet overlap paper](../papers/stairs.tex). For each $k$ and integer cell in $y=x-2kt$, choose a finite dyadic partition of $[0,1]$ without any common bound on its size. Write $j$ on an interval of length $2^{-j}$, and $L_j=2^j(1+j)^2$. Assume the tight label condition with labels constant on each cell and interval, and $L_j D_k/D\to 0$ in $\mu$-measure. Then no subsequence is invisible. The resolution may change along a ray. The proof reaches the squared logarithm by removing pairs of very different packet sizes before grouping products by frequency gap.

## Propagation and replacement

The cone and sibling estimates in Section 6 work block by block. Block lengths sum to one on each ray. At a given time and dyadic $d$, either the entire unit cell is eligible for spatial transfer ($d\ge 2^j$), or none of it is. Small siblings with $d\le B2^j$ on good cells cost $O_B(\epsilon/(1+\log_2 d)^2)$ in squared norm by the unweighted estimate. Thus the positive tree form is still small on the retained mask. Its weighted Bessel estimate is unchanged.

At level $\lambda$, for each ray coordinate $y$ choose the largest $r\ge0$ with $L_r p_k(y)\le\epsilon\lambda$. Omit the point when there is no such $r$ and ignore zero packets. At that coordinate take the indicator in time of

$$
 t\in[0,1],\qquad a_{k,J}(y)\in[\lambda/C,C\lambda],\qquad j(t,y,k)\le r.
$$

Convolve in time with the nonnegative Schwartz probability kernel of bandwidth $K2^r$ from Section 5. Then convolve each class $r$ separately in $y$ with the same nonnegative Schwartz probability kernel of bandwidth one, obtaining $b_{k\lambda r}$ in physical coordinates. Write $b_{k\lambda}=\sum_r b_{k\lambda r}$. We have $0\le b_{k\lambda}\le1$ since at each shifted coordinate there is only one possible $r$. For any fixed $P$,

$$
 \sum_{k,\lambda,r}\iint_{\mathbb R^2}
 (1+|t|)^P D_k b_{k\lambda r}\,dx\,dt\lesssim_{C,K,P}1.
 \tag{1}
$$

In ray coordinates move the spatial convolution onto $p_k$ using moderation. Time convolution preserves the moment up to a uniform constant because its scale is bounded and the inputs have $0\le t\le1$. At each input point at most $O(1+\log C)$ levels are possible. No pointwise sum over levels is needed.

For the replacement loss of Section 5 first restrict $D/\lambda$ to a compact range and the spatial shift to a bounded interval. Work with the shifted ray at the original time. Both tests then hold except on arbitrarily little integrated mass by tightness for large $C$ and diffuseness for fixed $\epsilon$. Where they hold, the kernel's mean time displacement is $O((K2^r)^{-1})$, so on a block $J$ the crossing loss integrated over $J$ is $O(|J|/K)$ for each eligible $\lambda$. There are $O(1+\log C)$ such levels on the whole block. Sum against $p_k$, choosing $K$ after $C$. This gives arbitrarily small replacement loss independently of fixed $\epsilon$ in the limit superior. Spatial bandwidth increases by at most one, so the positive form estimate and near-pair argument still apply.

## Removing widely different resolutions

Let $Q$ be a unit spatial cell with center $x_Q$ at time $t\in[0,1]$. Set $P_l=D_l(t,x_Q)$ and

$$
 \gamma_i(P)=\min\{P L_i/(\epsilon\lambda),\epsilon\lambda/(P L_i)\}.
$$

At each shifted input contributing to class $i$ the packet density lies between $\epsilon\lambda/L_{i+1}$ and $\epsilon\lambda/L_i$, with $L_{i+1}/L_i\le8$. By moderation and the Schwartz spatial tail, for any $B>0$ and any index set $I$,

$$
 \int_Q\Big|\sum_{l\in I} b_{l\lambda i}u_l\Big|^2
 \lesssim_B \sum_{l\in I}P_l\gamma_i(P_l)^B.
 \tag{2}
$$

Indeed the ratio and reciprocal comparing $P_l$ with the shifted density are bounded by a fixed polynomial in $1+|x-x_Q|+|\text{shift}|$. Thus $b_{l\lambda i}$ is bounded by $C_B\gamma_i(P_l)^B$ times a polynomial in $1+|x-x_Q|$. Multiply the sum by a bandlimited Schwartz bump bounded below on $Q$, then use bounded frequency overlap, the packet estimate, and rapid decay. Each summand on the right of (2) with $B\ge1$ is $O(\epsilon\lambda/L_i)$.

Before Fourier projecting the tree coefficients, expand each pair using its two classes. If its least common ancestor has size $s=2^N$ and $r\ge i$ are its two classes, discard the pair when

$$
 r-i>N+4\log_2(1+N)+A
 \tag{3}
$$

with $A>0$ fixed and large. For each shift and node the full cross contribution with these classes factors into one sum on each child times a coefficient bounded by one. By (2) and Cauchy–Schwarz on $Q$, its absolute integral costs at most a constant times

$$
 \sqrt{s\epsilon\lambda/L_r}\,
  \Big(\sum_{l\in I_{\rm low}} P_l\gamma_i(P_l)^4\Big)^{1/2}
 \le \sqrt{s L_i/L_r}\sum_{l\in I_{\rm low}} P_l\gamma_i(P_l)^{3/2}.
 \tag{4}
$$

Here $I_{\rm low}$ is the child carrying class $i$. The inequality uses $\epsilon\lambda/(P_l L_i)\le\gamma_i(P_l)^{-1}$. Subtract omitted pairs of distance at most ten separately. The same estimate holds by bounding the individual terms and counting at most 21 neighbors of each $l$.

For fixed $i,N$ the sum of the square-root factors over discarded $r$ is $O(2^{-A/2}(1+N)^{-2})$. The sum over $i$ of $\gamma_i(P)^{3/2}$ is bounded uniformly since $L_i$ grows at least geometrically. Nodes of the same size are disjoint. At each time only a bounded number of $G_\lambda$ meet $Q$ by moderation of $D$. Summing over all levels, cells, times and sizes, followed by shift averaging, bounds the discarded $L^1$ error on the levels by $O(2^{-A/2})$ uniformly in $q$.

## Gap estimate for the retained pairs

The coefficient projections of Section 5 apply for each size $s$ without change, since (3) depends only on the class indices and $s$. The large projection terms $b>m/8$ at gap $m$ still vanish by the same argument, since the sum of the nonnegative selector products is at most one. Here $b$ by itself denotes the dyadic projection scale.

Write $m=2^n$, $d=s/m=2^a$. Only $n\ge3$ occurs. For pairs with $r,i\le n$, (3) never discards anything and both partial selectors may be summed before applying Plancherel. The overlap is $O_K(b^2 d)$ and the interval-mass increment argument of Section 5 gives the squared bound $O_{C,K,B}(b^{2-2B}q/d)$ summed over gaps and levels with weights $\lambda^{-1}$, using (1).

For the remaining pairs put the larger class $r>n$ on the first index $k$, and include the other ordering separately with ties allocated once. For fixed $n,r,b,d$ sum the allowed opposite selectors on $l$ before multiplying. Let $V_{n,r}$ denote this sum of projected products with its level index implicit, and let $\|V\|_*^2=\sum_\lambda\lambda^{-1}\|V_\lambda\|_{L^2(\mathbb R^2)}^2$. Define

$$
 W_i=\sum_{l,\lambda}\iint (1+|t|)^P D_l b_{l\lambda i}\,dx\,dt.
$$

Choose $P$ larger than the polynomial exponent needed for the packet bounds at all times. By (1), $\sum_i W_i\lesssim_{C,K}1$. Then

$$
 \|V_{n,r}\|_*^2
 \lesssim_{K,B}\frac{b^{2-2B}}{d}\frac{\epsilon}{(1+r)^2}
 \sum_{\substack{0\le i\le r\\ r-i\le n+a+4\log_2(1+n+a)+A}} W_i .
 \tag{5}
$$

Indeed the overlap is $O_K(b^2d\,2^{r-n})$ by the sheared support computation in Section 5. Drop the interval-mass gain in the coefficient bound. The first squared selector times $D_k$ is $O(\epsilon\lambda/L_r)$ by spatial moderation. There are $O(2^n)$ choices of $k$ for each $l$. Bound the opposite squared partial selector by its unsquared sum. These give (5).

To sum over $r$ use the stronger pointwise fact

$$
 \sum_{r\ge0} L_r b_{k\lambda r}^2 D_k\lesssim\epsilon\lambda.
 \tag{6}
$$

Use $b_{k\lambda r}^2\le b_{k\lambda r}$ and carry $D_k$ inside the spatial convolution by moderation. At most one class occurs at each shifted coordinate. Thus, for any positive weights $w_{nr}$, multiplying (5) by $(1+r)^2 w_{nr}$ and summing **inside its proof**, before the sum over $k$, gives

$$
 \sum_{r>n}(1+r)^2w_{nr}\|V_{n,r}\|_*^2
 \lesssim_{K,B}\frac{b^{2-2B}}d\epsilon
 \sum_i W_i\sup_{r\text{ allowed for }i,n} w_{nr},
 \tag{7}
$$

with empty supremum zero.

Take $w_{nr}=\min\{(r-n)/n,n/(r-n)\}^{1/2}$. Cauchy–Schwarz in $r$ costs

$$
 \sum_{r>n}\frac{1}{(1+r)^2 w_{nr}}\lesssim n^{-1}
$$

by splitting at $2n$. For each $i$ one has

$$
 \sum_{n\ge3}\frac1n \sup_{r\text{ allowed for }i,n} w_{nr}
 \lesssim 1+\sqrt{a+A+1}.
$$

For $n<i/2$ use $r-n\ge i/2$ and sum $O(\sqrt{n/i}/n)$. For $i/2\le n\le2i$ use one. For $n>2i$ use $r-n\le i+a+A+4\log_2(1+n+a)$ and sum by comparison with $n^{-3/2}(\sqrt i+\sqrt{a+A+1}+\sqrt{\log(1+n)})$.

Output gap scales have bounded overlap. The total squared bound for fixed $b,d$ is consequently

$$
 O_{C,K,B}\!\left(\frac{b^{2-2B}}{d}
  [q+\epsilon(1+\sqrt{a+A+1})]\right).
$$

Sum the square roots over $b,d$ using $B>2$, then use the level Cauchy–Schwarz of Section 5. All infinite selector expansions may first be truncated and then passed to the limit by the displayed estimates and dominated convergence on the original time slab. Choose $A$ for the discarded error, $C,K$ for the replacement error, and then $\epsilon$ small. Take the sequence limit superior and finally $q\downarrow0$. The sampling contradiction of Section 5 proves the claim.
