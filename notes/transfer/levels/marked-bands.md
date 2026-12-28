# Testing all moving bands on one detector

28 December 2026. AI-generated working proof. This is a necessary condition for invisibility. It has had no external review and does not resolve the thickness problem.

A high frequency band can cross a spatial cell quickly. We look at the observed part of a smooth frequency projection in a tube of length one over the bandwidth, following that band. We can test **the largest normalized response over all bands and all density ranges at each packet location**, before integrating in packet mass. No prior prediction or choice of a common bandwidth is required. The test uses one retained part of the original detector for every projection. Its limitation is the single density range inside each tube.

## Statement

Use the unit slab $J$, waves $u$, unit packets $u_k$, and densities $D_k,D$ of [selected-rays.md](selected-rays.md). Explicitly,

$$
 J=[-1/2,1/2],\quad u=e^{-itD_x^2}f,\quad D_x=-i\partial_x,\quad
 u_k=\psi(D_x-k)u,\quad p_k=w*|u_k(0)|^2,\quad
 D_k(t,x)=p_k(x-2kt),\quad D=\sum_k D_k .
$$

Here $\psi$ is the nonnegative smooth partition function supported in $(-1,1)$, $w(x)=(1+x^2)^{-10}$, and $w_r(x)=r^{-1}w(x/r)$. Sums of packets and densities over an interval of sites are denoted $u_I,D_I$. Use compact-spectrum unit data without a uniform spectral diameter. This suffices for studying failure of observation by unitary approximation.

A test $C$ has a dyadic size $R=R_C\ge16$, center $c=c_C\in\mathbb R$, and smooth symbol $\phi_C$ supported in $[-1/16,1/16]$. Use a countable family with uniform bounds on all symbol derivatives. Write

$$
 \begin{aligned}
 L_C&=\{j\in\mathbb Z:|j-c|\le 2R\},&
 P_C&=\phi_C((D_x-c)/R),\\
 T_C(s,y)&=\{(t,x): t\in J,\ |t-s|\le 1/R,\ |x-y-2c(t-s)|\le 1\},&
 F_C&=w_{1/R}*_x |P_Cu|^2.
 \end{aligned}
$$

For a measurable mask $A$ let $A_\lambda=A\cap\{\lambda\le D<2\lambda\}$ over dyadic $\lambda>0$. Define

$$
 H_{C\lambda}(s,y)=
 \frac{R_C}{D_{L_C}(s,y)}
 \int_{T_C(s,y)\cap A_\lambda} F_C(t,x)\,dt\,dx ,
$$

with value zero when the denominator vanishes.

**Theorem.** Suppose $\int_E |u|^2\to0$. For each $\delta>0$ one can take $A\subset E$ with $\int_{E\setminus A}D\le\delta+o(1)$ so that

$$
 \boxed{\displaystyle
 \int_{J\times\mathbb R}\sum_k D_k(s,y)
      \sup_{C:\,k\in L_C}\ \sup_\lambda H_{C\lambda}(s,y)\,ds\,dy\ \longrightarrow 0 .} \tag{1}
$$

An empty supremum is zero. One can include $|P_Cu|^2$ in $F_C$. If at almost every time $E$ covers a fixed positive fraction of each lattice spatial cell of a fixed length, one can instead take **one mask $A$ still covering a fixed positive fraction of each such cell**, allowing additions on cells of vanishing integrated $D$ mass. The construction of $A$ is independent of the tests, and the estimates apply also to families changing with the trial with fixed derivative bounds.

The enlargement $L_C$ in the denominator matters. It charges for the sites near the edges as well as those in the projected band. For example (1) implies that a packet sampled in $D_k(s,y)\,ds\,dy$ cannot usually find even one band and one range whose measured energy in that tube is a positive fraction of $D_{L_C}(s,y)/R_C$.

## The common mask and bounded sizes

Use the same retention as in the [ray estimate](selected-rays.md). Keep the points with

$$
 |u|\le\epsilon_n\sqrt D,\qquad M_{\rm loc}|u|\le C_0\sqrt D
$$

where $\epsilon_n\downarrow0$ sufficiently slowly and the spatial maximal function uses radii at most one. The cost in $D$ is $o(1)+O(C_0^{-2})$. For the coverage variant, on each spatial cell of fixed length the maximal function alone removes an arbitrarily small fraction of the cell if $C_0$ is sufficiently large. This follows by the local maximal theorem on the enlarged cell, the local Bessel bound for $u$ and moderation of $D$. Cells with insufficient coverage after both deletions have total integrated $D$ mass $o(1)$ by the first deletion and moderation. Fill them, with the cost in (1) checked below. Until that check $A$ denotes only the retained part.

It suffices to prove the result when the minimum size tends to infinity. Indeed on every fixed bounded size range, $F_C\lesssim D_{L_C}$ on $J$ with a constant depending on the size bound. This follows by the local estimates of [onelevel.tex](onelevel.tex) for the finitely many packet offsets and convolution with $w_{1/R}$, using $w*w\lesssim w$. In $T_C(s,y)$ each $D_j$ for $j\in L_C$ is comparable with $D_j(s,y)$. For $k\in L_C$ the quantity $H_{C\lambda}$ is therefore bounded by a size-dependent constant times

$$
 \int_{|a|\le 6}\int_J 1_{A_\lambda}(t,y-2ks+a+2kt)\,dt\,da .
$$

Take the supremum inside the $a$ integral and use the ray estimate for $E$ with spatial moderation of $p_k$. This proves the bounded case. A diagonal choice of a slowly increasing size cutoff gives the sufficiency assertion.

## From a supremum to positive weights

Prove the large-size estimate uniformly for finite lists of tests and levels. On any such list assign nonnegative measurable fractions $b_{kC\lambda}(s,y)$, zero unless $k\in L_C$ and $s\in J$, with $\sum_{C,\lambda}b_{kC\lambda}\le1$. A pointwise maximizer is allowed. Put

$$
 b_{C\lambda}=\frac{\sum_{k\in L_C}D_k b_{kC\lambda}}{D_{L_C}},\qquad
 b^*_j=\sum_{C:\,j\in L_C,\lambda}b_{C\lambda},
$$

with zero for a zero denominator. For each $p>1$,

$$
 \sum_j D_j (b^*_j)^p\lesssim_p D \tag{2}
$$

pointwise. To see this, pair $b^*$ with a nonnegative sequence $a$ in measure $D_j$. The pairing is bounded by $\sum_k D_k \mathcal M_D a(k)$, where $\mathcal M_D$ takes the largest $D$-average on any interval of sites containing $k$. This maximal operator on a line has the usual $L^{p'}$ bound for **any** finite positive weights. Indeed a finite family of intervals has a subcover of its union with multiplicity at most two, by taking an irredundant subcover and ordering the left endpoints. This gives weak type one, and integration of the distribution estimate on $a1_{\{a>h/2\}}$ at height $h/2$ gives strong type $p'>1$. Hölder and duality give (2).

Choose a positive probability kernel $K$ of Fourier radius one comparable to $\langle x\rangle^{-20}$, with $|K^{(r)}|\lesssim_r K$, as in the ray estimate. Here $\langle x\rangle=(1+x^2)^{1/2}$. Set

$$
 B_{C\lambda}(t,x)=\int R\langle R(t-s)\rangle^{-80}
 K(x-y-2c(t-s)) b_{C\lambda}(s,y)\,ds\,dy,\qquad
 \beta_{jR\lambda}=\sum_{C:\,R_C=R,\ j\in L_C} B_{C\lambda},
 \qquad \beta^*_j=\sum_{R,\lambda}\beta_{jR\lambda}.
$$

By Fubini the desired pairing in (1) is bounded by a constant times
$\sum_{C,\lambda}\int_{A_\lambda}B_{C\lambda}F_C$. The kernel dominates $R$ up to a constant throughout the test tube.

The following bound replaces a pointwise bound on the number of overlapping marks. For $p=2,4$ we have

$$
 \int_{\mathbb R^2}\sum_j D_j(\beta^*_j)^p\lesssim_p1. \tag{3}
$$

In frame $x=z+2jt$ each term has kernel bounded by $C R\langle R(t-s)\rangle^{-60} K(z-z')$, where $y=z'+2js$, since $|j-c|\le2R$. At fixed $z'$ the sum of temporal convolutions of nonnegative functions at arbitrary scales is bounded in $L^p_t$ by $C_p$ times the $L^p_t$ norm of their sum. Pair with a test in $L^{p'}$ and majorize all the transposed convolutions by the single ordinary time maximal function of its modulus. Spatial convolution with $K$ is bounded on $L^p(p_j(z)\,dz)$ by Minkowski and the integrability of $K(a)\langle a\rangle^{20/p}$. The density $p_j$ does not depend on time in these coordinates, so (2) summed on the original slab proves (3). In particular $\int_{J\times\mathbb R}\sum_j D_j\beta^*_j\lesssim1$.

Each $B_{C\lambda}$ for $j\in L_C$ and each $\beta_{jR\lambda}$ is spatially moderate with exponent 20. In coordinates $(v,b)\mapsto (t+v/R,x+2jv/R+b)$, derivatives of any fixed order are bounded by constants times the function and translations cost a fixed polynomial. The same holds on a smaller time scale $1/s$ in the frame of any site at distance at most $O(s)$ from $j$ if $s\ge R$. These facts follow directly from the kernels. In $x$ each mark has Fourier radius one.

## Propagation from all marks at once

Use a uniformly shifted nested dyadic tree of integer sites through a power of two larger than twice the active diameter and twice every test size, joining two occupied top nodes if necessary. Equivalently one may keep all the intervening zero sites and ignore nodes with zero packet sum and zero density. Write $I_d(j)$ for the size-$d$ node of $j$, $J_d(j)$ for its sibling and $v_j=D_j/D$. Empty sums are zero. We claim

$$
 \sum_{j,R,\lambda}\int_{A_\lambda}\beta_{jR\lambda} v_j\,
 \mathbb E\left(
 |u_{I_R(j)}|^2+|u_{I_{R/2}(j)}|^2+
 \sum_{d\ge R/2}|u_{J_d(j)}|^2
 \right)=o(1). \tag{4}
$$

The indices $d$ are dyadic and expectation uses the one grid shift. Here are details of uniformity across $R$.

* In each $j$ frame partition $J$ into intervals of length $R^{-2}$. At fixed $z=x-2jt$, the weight $p_j(z)\beta_{jR\lambda}(t,z+2jt)$ is comparable to its value at the interval center. Apply the holomorphic estimate of [onelevel.tex](onelevel.tex) on each rescaled interval to $\lambda^{-1/2}e^{-itj^2}u(t,z+2jt)$ on the closure of the section of $A_\lambda$. Translation and dilation of the time coordinate preserve the estimate. The heat cones have spatial scale at most $O(1/R)$ for any fixed scaled height, and the maximal restriction and the local bounds on farther tails give the same uniform cone bounds. On the trace the normalized modulus is at most $\sqrt2\epsilon_n$. Integrate the estimate on the actual sections, with the weights just given. The sum of the center weights times the interval lengths, integrated in $z$, is $O(1)$ by (3). Thus the errors are $o(1)$ in total since $v_j\le p_j(z)/\lambda$ on the section. This controls the squared single heat output at height $R^{-2}$ and the sum of squared differences at heights $d^{-2},4d^{-2}$ for $d\ge R$, by vertical Cauchy–Schwarz.
* As in the ray estimate, these bounds pass to smooth symbols on a fixed compact set in $(\xi-j)/R$ and smooth annular symbols in $(\xi-j)/d$ for $d\ge R$. To spell out the normalization, undo half the narrower Gaussian in each heat output. At each input unit band $l$ the resulting squared symbol bounds with sufficiently many derivatives sum to $O(1)$ for a fixed $j,R$, by the estimate in the local proof with $d\ge R$ and the single heat at $R$. On each unit spatial cell the summed squared $L^2$ norm is therefore $O(D)$ at the center. Multiplication by $\beta_{jR\lambda} v_j$, summation and (3) give a bounded budget. In cells of length $1/d$ (or $1/R$ for the single heat), the normalizations of the demodulated inputs $Z$ have squares $\int\langle r\rangle^{-100}|Z(t,x_Q+r/d)|^2dr$ with cell center $x_Q$. Their weighted sum times cell length is still bounded by the translation exponent 60 of $\beta_{jR\lambda}v_j$. After the remaining Gaussian the normalized outputs form a normal family on complex compact sets with fixed polynomial bounds on the real axis. A vanishing absolute square integral on any subset of the rescaled unit cell then implies the same for the further smooth multiplier, by analytic uniqueness when the subsets have lengths bounded below, and uniform boundedness otherwise. The uniform estimate with an arbitrary additive tolerance times the normalization square therefore sums. Divide by the heat or heat difference on the specified compact sets.
* Smooth index boundaries at radius $\alpha d$ for fixed small $\alpha>0$. For the own intervals and the finitely many sibling scales $R/2\le d<100R/\alpha$ use the first symbol statement. For larger scales use the annular statement after cutting out a neighborhood of radius $\alpha d$ about $j$. For a fixed $l$ the sum of error probabilities over all these scales is $O(\alpha\log(2/\alpha))$ for sufficiently large minimum $R$. Indeed the boundary residues are uniform, a separation close to $j$ costs $O(\alpha)$, and beyond $4(|l-j|+2)/\alpha$ the separation probabilities have geometric tail $O((|l-j|+2)/d)$. Below $|l-j|/4$ the sibling gives no contribution. The unit-band error derivatives are uniformly bounded since $\alpha R\to\infty$. Apply local Bessel, then (3) just as in the preceding step and finally let $\alpha$ decrease. This proves (4).

The weights in (4) dominate all choices of marks made **after** the grid is known. No estimate conditional on a favorable shift has been used.

## A form with contributions starting at different nodes

Call $C$ admitted if the integer sites within $R/16+1$ of $c$ all lie in one size-$R$ node $I$. This has probability at least $1/2$ by uniform shift. The node lies in $L_C$ and $P_Cu=P_Cu_I$ there, meaning equality of the full projected fields. One can extend the finite grid to all the test sites for this convention, with empty top intervals ignored. For fixed $\lambda$ attach $B_{C\lambda}$ to this node if admitted, and nothing otherwise. Write $B_I$ for the sum attached directly to $I$. For each node $A_0$ define

$$
 \theta_{j,A_0}=\sum_{I\subseteq A_0:\,j\in I} B_I,\qquad
 G_{A_0}=\sum_{I\subseteq A_0}B_I D_I=
          \sum_{j\in A_0}D_j\theta_{j,A_0},\qquad
 z_{A_0}=\sum_{I\subseteq A_0}B_I u_I .
$$

All inclusions here allow equality. In particular $\theta_{j,A_0}\le \sum_R\beta_{jR\lambda}\le\beta_j^*$, uniformly over shifts. We use $A_0$ for a node, distinct from the mask $A$.

Fix $0<q<1$, $L\ge1$ and the smooth decreasing cutoff $F$ of the ray estimate equal to one through one and zero from two on. Set

$$
 h_I=F(G_I/(q\lambda)),\quad h'_I=h_I F(D_I/(Lq\lambda)),\quad
 Y_h=\mathbb E\sum_{A_0}(h_{A_0}-h_{\mathrm{par}(A_0)})z_{A_0}\overline{u_{A_0}} .
$$

Use missing parent value zero and define $Y_{h'}$ with the same $z$. Both systems of increments are nonnegative. No leaf correction is included in this definition.

We have

$$
 \sum_\lambda\int_{A_\lambda}|Y_h|=o(1),\qquad
 \sum_\lambda\int_{A_\lambda}|Y_h-Y_{h'}|\lesssim L^{-1/4}. \tag{5}
$$

For the first assertion use Cauchy–Schwarz on the increments. In the $|u_{A_0}|^2$ sum the root costs at most $|u|^2$. For a child $A_0$ of $P$ with sibling $S$ its coefficient on $A_\lambda$ is at most

$$
 \frac{C}{qD}(G_S+B_P D_P).
$$

Every mark contributing through $G_S$ is charged to the sibling term in (4) for each of its sites. A mark on $P$ is charged to the own child and the sibling at size $|P|/2$. For each fixed site and mark size the first charges use at most one sibling of each size. The second charges use only the indicated two terms. Hence the first square sum is $o(1)$.

For the other sum, at every $t\in J$ and unit cell $Q$ of center $x_Q$,

$$
 \int_Q|z_{A_0}|^2\lesssim
        \sum_{j\in A_0}D_j(t,x_Q)\theta_{j,A_0}(t,x_Q)^2,\qquad
 \int_Q|u_{A_0}|^2\lesssim D_{A_0}(t,x_Q). \tag{6}
$$

Indeed the individual factors $\theta_{j,A_0}u_j$ have spatial Fourier radius at most two about $j$ and the claimed pointwise bounds with polynomial displacement losses. Multiply by a translated bandlimited Schwartz majorant of the cell and use bounded Fourier overlap. Along every path the sum of the cell suprema of increments of $h$ or $h'$ is $O(1)$. As in the ray proof, bound $F(a)-F(b)$ for $0\le a\le b$ by a constant times $(1+a)^{-1}-(1+b)^{-1}$. Its numerator $b-a$ as well as $a,b$ are moderate on the cell, since in the $G$ case the increment is a sum of nonnegative marked densities. Telescope at the center, treating the root separately and using the two factors for $h'$. At each cell only $O(1)$ levels meet it in $A_\lambda$ by moderation of $D$. Apply (6), sum along paths and use (3) to bound the $z$ square sum by $O(1)$. This proves the first part of (5).

For the second part call a node active when $h_I-h'_I$ is nonzero anywhere on the cell at this time. At its center $G_I\lesssim D_I/L$. Maximal active nodes are disjoint and every edge supporting a nonzero difference of increments has child inside one such node. Use absolute differences of increments, which still have bounded path sums of cell suprema. The $u$ square sum costs $O(1)$. For the $z$ square sum in a maximal active node $I$, bound every descendant $\theta_{j,A_0}$ by $\theta_{j,I}$ and use at the center

$$
 \sum_{j\in I} D_j\theta_{j,I}^2
 \le L^{1/2} G_I + L^{-1}\sum_{j\in I}D_j(\beta_j^*)^4.
$$

This splits at $\theta_{j,I}=L^{1/2}$. By (3) the summed cost is $O(L^{-1/2})$ and Cauchy–Schwarz proves (5).

## Recovering the marked squares

The exact expansion of $Y_{h'}$ is the grid expectation of

$$
 \sum_I B_I h'_I |u_I|^2+
 \sum_I B_I u_I\sum_{l\notin I} h'_{I\vee l}\overline{u_l}. \tag{7}
$$

Here $I\vee l$ is the first common ancestor of $I$ and $l$. Indeed a mark begins contributing at $I$ and only the increments from $I$ upward enter the sum. The terms containing $l$ telescope from $I\vee l$ upward.

For each fixed $q,L$, replacing $h'_I$ by one in the first sum costs $o(1)$ in summed integral on $A_\lambda$. On cells where $G_I\le T D_I$ at the center the factor $1-h'_I$ is at most $C(T+1)D_I/(qD)$ on $A_\lambda$. Thus (4) for own nodes gives $o(1)$ at each fixed $T$. On the other cells (6) and spatial moderation cost at most a constant times

$$
 \sum_{I:\,G_I>T D_I}B_I D_I
 \le T^{-1}\sum_I B_I G_I\le T^{-1}\sum_j D_j(\beta_j^*)^2
$$

per cell center and level. Use (3) and let $T$ increase.

It remains to bound the second sum of (7) **after** taking grid expectation. For $k\ne l$ the coefficient of $u_k\overline{u_l}$ is

$$
 \mathbb E\left[h'_{V}
        \sum_{I\subsetneq V:\,k\in I} B_I\right],\qquad V=k\vee l. \tag{8}
$$

In particular it vanishes unless $V$ is larger than the minimum mark size. For $|k-l|\le32$ the probability of this size condition is $O(1/\min R)$ by uniform shift. Use the bound $\beta_k^*$ on the inner sum, $|u_k u_l|\lesssim\sqrt{D_kD_l}$, Cauchy–Schwarz, (3) and disjointness of $A_\lambda$ to see that these terms cost $o(1)$.

For larger gaps let $m\le|k-l|<2m$ be the dyadic gap scale, and restrict (8) to $|V|=s=dm$ before taking expectation. The probability of this size is $O(1/d)$. Project the coefficient smoothly in the coordinates

$$
 (v,b)\mapsto(t+v/s,x+2kv/s+b)
$$

to dyadic frequency scales $a\ge1$, using the low projection through radius one for $a=1$ and differences of successive dilates for the others, with support through radius $2a$. Write $Q_{klda}^\lambda$ for each projected coefficient and $\beta_{k\lambda}=\sum_R\beta_{kR\lambda}$. With $[k,l]$ the closed interval of sites between the endpoints, we have

$$
 |Q_{klda}^\lambda|\lesssim_N
 d^{-1}a^{-N}\beta_{k\lambda}
 \left(1+\frac{D_{[k,l]}}{Lq\lambda}\right)^{-N}. \tag{9}
$$

In fact all the marks in $G_V$ and in (8) have sizes at most $s$ and their defining frames have velocities within $O(s)$ of $2k$. The derivative and translation estimates established above apply in these coordinates to the actual sums of marks, before using the shift-independent majorant. Every nonzero differentiated cutoff product requires $D_V\le2Lq\lambda$, while its derivatives are bounded since derivatives of $G_V,D_V$ cost at most the corresponding sums. Displacement costs fixed polynomial factors in this bound using $D_{[k,l]}\le D_V$. The same argument as for (10) of [selected-rays.md](selected-rays.md), integrating the Schwartz kernel and subtracting a Taylor polynomial for high projections, gives (9). The factor $1/d$ is retained because the final majorant is independent of the shift. One need not translate the majorant at the scale $1/s$ for marks of size greater than $s$.

Take a bandlimited Schwartz time cutoff $\chi$ of Fourier radius one with $|\chi|\ge1$ on $J$. For fixed $a,d$ and $a\le m/8$, sum the products $\chi Q_{klda}^\lambda u_k\overline{u_l}$ over the allowed pairs to get $V_\lambda$. Their Fourier supports obey

$$
 |\zeta-(k-l)|\le 2+2a,\qquad |\zeta|\asymp m,\qquad
 |\sigma+2k\zeta-\zeta^2|\lesssim as .
$$

Indeed before adding the cutoffs the two free frequencies give the last remainder of size $O(m)$. The projected coefficient adds $|\Delta\zeta|\le2a$, $|\Delta\sigma+2k\Delta\zeta|\le2as$. Thus at fixed output there are boundedly many $m$, $O(a)$ differences and $O(ad)$ choices for $k$. By Plancherel, (9), and the polynomial off-slab bounds on unit packets,

$$
 \begin{aligned}
 \sum_\lambda \lambda^{-1}\|V_\lambda\|_2^2
 &\lesssim_N \frac{a^{2-2N}}d
 \int_{\mathbb R^2}(1+|t|)^{-2}
 \sum_{k,\lambda}\frac{D_k\beta_{k\lambda}^2}{\lambda}
 \sum_l D_l\left(1+\frac{D_{[k,l]}}{Lq\lambda}\right)^{-2N}\,dx\,dt\\
 &\lesssim_N \frac{a^{2-2N}}d Lq .
 \end{aligned} \tag{10}
$$

The $l$ sum is bounded by $C_N Lq\lambda$ by integrating a decreasing function against the increments of $D_{[k,l]}$ on both sides of $k$. Then use $\sum_\lambda\beta_{k\lambda}^2\le(\beta_k^*)^2$ and (3). Cauchy–Schwarz uses $\sum_\lambda\lambda |A_\lambda|\lesssim1$. The resulting bounds sum over $a,d$ for $N>2$.

For $a>m/8$ use (9) without its last factor. There are $O(a)$ offsets and the summed absolute integral at fixed $a,d$ is $O_N(a^{1-N}/d)$ by Cauchy–Schwarz with (3). At fixed $a,d$ the ancestor size is bounded, so eventually these terms are zero. Dominated convergence finishes the estimate. This proves that the second sum in (7), after expectation, costs at most $O(\sqrt{Lq})$ in the upper limit.

Combining with (5), let $q\downarrow0$ at fixed $L$ after the sequence limit superior and then $L\to\infty$. The result is

$$
 \sum_\lambda\int_{A_\lambda}\mathbb E\sum_I B_I |u_I|^2=o(1). \tag{11}
$$

## Returning to the tests

For each admitted $C$ with containing node $I$ of size $R$, transfer smallness of $u_I$ on the section of $A_\lambda$ to $P_Cu_I=P_Cu$. The weight is $B_{C\lambda}$. On cells of length $1/R$ demodulate by $c$, rescale to unit length and normalize by the square root of

$$
 N_Q=\int\langle r\rangle^{-100}|u_I(t,x_Q+r/R)|^2dr .
$$

The normalized spectra lie in a fixed compact set. The total budget of $B_{C\lambda}(t,x_Q)N_Q/R$, summed on the cells, integrated on the slab and summed on admitted tests and levels, is $O(1)$ uniformly in the grid. To check this, use spatial moderation and summable tails to reduce to $\sum_{C,\lambda}\int B_{C\lambda}|u_I|^2$ over admitted tests. By (6) on unit cells this is bounded by $C\int_J\int\sum_j D_j\beta_j^*$. Normal-family transfer as in (4) now applies to $P_C$ with any fixed bounded translation in scaled units. Uniform seminorms give the required Schwartz tails. For larger translations $b/R$, the full integrated budget after applying $P_C$ and translating is uniformly bounded for each $b$ by $C\langle b\rangle^{20}$ using moderation. To integrate against $w(b)$ we need a sharper estimate. It is supplied below.

One may use a faster decaying kernel in $F_C$ throughout the preceding argument with no changes. To handle the stated $w$ exactly, first use the bounded translations and (11). For the tail $|b|>T$ split the physical displacement $h=b/R$ at $|h|=1$. Below one, the integrated budget is bounded uniformly by the same unit-cell estimate since moderation has bounded cost, and the weight tail is $o_T(1)$. Above one the convolution kernel in $h$ is bounded by $C R^{-19} w(h)$. On the line $w*w\lesssim w$, and $B_{C\lambda}$ is already convolved with $K\asymp w$ in space, so $w*_x B_{C\lambda}\lesssim B_{C\lambda}$. The remaining cost is $O((\min R)^{-19})$ by the same unit-cell budget for $P_Cu_I$. This gives vanishing for $F_C$ and also for the unaveraged output. Remove the admission indicator by its probability lower bound, since after projection the tested fields and the original $B_{C\lambda}$ are independent of the grid. This proves (1) on the retained set by finite maximization and monotone convergence with uniform bounds.

Finally consider the filled cells in the coverage variant. In a unit cell (or a fixed-length cell) the integral of $F_C$ or $|P_Cu|^2$ is bounded by a constant times $D_{L_C}$ at the center. This follows by the unit-band symbol estimates and $w*w\lesssim w$, splitting at physical displacement one as above. After the positive-weight reduction the cost there is bounded by the integral of a constant times $\sum_j D_j\beta_j^*$. By (3) and Cauchy–Schwarz it tends to zero with the square root of the integrated $D$ mass of the filled cells. This also works for bounded sizes. The theorem follows.

## What this does and does not test

The test permits the band, its width and the density range to depend on the sampling point and on the whole wave. The supremum in (1) is taken before integration. The proof pays for many scales by adding a mark to the cumulative mass only when its node is reached. Charging every mark at all finer scales would invalidate the derivative bound in (9).

A single band of width $R$ can have small measured energy over a time interval of length $1/R$. In its moving frame a packet of spatial width $R^{-1/2}$ can stay narrow throughout that interval. Even in a trial with fine original coverage the retained mask need only have coverage at a fixed length. Consequently (1) supplies no general contradiction so far. It remains to show that such small responses cannot occur simultaneously for almost all packet locations, or to construct one wave and one moving detector realizing failure of observation.

[Finite checks](../../../checks/plane-line/check_marked_bands.py) verify the node expansion, the coefficients, the two types of sibling charges, the postselection identity and the random shift counts. They do not establish the analytic estimates or any sequence limit.
