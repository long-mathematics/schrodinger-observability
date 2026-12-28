# A different density range on every ray

28 December 2026. AI-generated working proof. This is a necessary condition for failure, with no claim of external review. The unrestricted thickness question remains open.

## Statement

Use $J=[-1/2,1/2]$, $D_x=-i\partial_x$, $u=e^{-itD_x^2}f$, $\|f\|_2=1$. We first assume compact Fourier support of arbitrary size. Fix a nonnegative smooth partition $\sum_{k\in\mathbb Z}\psi(\xi-k)=1$ with $\operatorname{supp}\psi\subset(-1,1)$. Use the packets and transported densities of [the single-level argument](onelevel.tex),

$$
u_k=\psi(D_x-k)u,\qquad w(y)=(1+y^2)^{-10},\qquad
p_k=w*|u_k(0)|^2,\qquad D_k(t,x)=p_k(x-2kt),\qquad
D=\sum_k D_k,\quad v_k=D_k/D.
$$

Subscripts $I$ on packet families denote sums over an interval of sites. All levels $\lambda$ below run through $2^{\mathbb Z}$. For a measurable event $E\subset J\times\mathbb R$ write $E_\lambda=E\cap\{\lambda\le D<2\lambda\}$. Use Borel representatives and write

$$
M_{k\lambda}(y)=\int_J 1_{E_\lambda}(t,y+2kt)\,dt.
$$

**Ray selection theorem.** For any sequence of inputs and events,

$$
\int_E |u|^2\longrightarrow0
\quad\Longrightarrow\quad
\sum_k\int_{\mathbb R}p_k(y)\sup_\lambda M_{k\lambda}(y)\,dy\longrightarrow0. \tag{1}
$$

In particular the range can be chosen after examining the whole history on that ray. The ranges need have no common scale. A fixed enlargement of the dyadic range costs a bounded number of adjacent ranges. Choosing one common range recovers the single-level conclusion since $D$ dominates the unit local average of $|u|^2$.

**Thick detectors.** If $E_t$ occupies at least a fixed positive fraction of every interval of fixed length $\ell$ for almost every $t$, one can drop $E$ from the *conclusion* of (1). Thus for each fixed $C\ge1$, invisibility forces

$$
\sum_k\int p_k(y)\int_{J^2}
 1_{\{C^{-1}\le D(t,y+2kt)/D(s,y+2ks)\le C\}}\,dt\,ds\,dy
 \longrightarrow0. \tag{2}
$$

Conversely (2) with $C=2$ implies the conclusion of (1) with the full slab. Indeed if the bin probabilities on one ray are $m_j$, then $\max m_j^2\le\sum m_j^2\le\max m_j$. A fixed number of neighboring bins costs a fixed multiple of $\max m_j$, and the ray measure $\sum_k p_k(y)\,dy$ has bounded mass. This criterion uses only that the best prediction works on a positive share of the packet mass to rule out invisibility. The argument does not show that such a share always exists.

## Proof

We will permit fractional choices $b_{k\lambda}(y)\ge0$, $\sum_\lambda b_{k\lambda}(y)\le1$. Take a fixed probability kernel $K$ of Fourier radius one comparable to $w$, with $|K^{(j)}|\lesssim_j K$. One choice is a normalized convolution of $w$ with the squared modulus of a nonzero Schwartz function of Fourier radius $1/2$. Put

$$
B_{k\lambda}(t,x)=(K*b_{k\lambda})(x-2kt),\quad
G_k^\lambda=B_{k\lambda}D_k,\quad G^\lambda=\sum_kG_k^\lambda.
$$

The superscript on $G$ is an index. It suffices to show

$$
\sum_\lambda\int_{E_\lambda}G^\lambda=o(1). \tag{3}
$$

To see this, tile the $y$ axis by unit cells $Q$ of centers $y_Q$. On each cell and each ray direction choose the level maximizing $\int_Q M_{k\lambda}$, using any level if all vanish. A maximum exists by summability. Give the chosen $b$ value one on that cell and the others zero. Then $B_{k\lambda}$ is bounded below along all the chosen rays there. Since $p_k$ is comparable to its center value on each cell, (3) gives

$$
 \sum_{k,Q}p_k(y_Q)\sup_\lambda\int_Q M_{k\lambda}=o(1).
$$

For $y\in Q$, $M_{k\lambda}(y)$ is at most the length $T_{kQ\lambda}$ of the times with $D(t,y_Q+2kt)$ in a fixed enlargement of the range. This uses spatial moderation of $D$, inherited from $w$. Thus $\sum_\lambda T_{kQ\lambda}\lesssim1$, and

$$
 \left(\int_Q\sup_\lambda M_{k\lambda}\right)^2
 \le\sum_\lambda\int_Q M_{k\lambda}^2
 \lesssim\sup_\lambda\int_Q M_{k\lambda}.
$$

Sum by Cauchy–Schwarz using $\sum_{k,Q}p_k(y_Q)\lesssim1$. This proves (1). For the thick version, take any $y$ and any range on the full slab. At every qualifying time, an $\eta$ fraction of $[y,y+\ell]$ lies over the detector in the same moving frame and an enlarged range. Integrate in time, bound the enlarged range by finitely many bins, take the supremum and integrate against $p_k(y)$. Moderation on shifts of length $\ell$ gives the conclusion by (1). Coverage at any smaller mesh suffices with $\eta/2$ by packing intervals.

### Propagation with weighted choices

Keep $C_0$ fixed and let $A$ be the set in $E$ where $|u|\le\epsilon_n\sqrt D$ and the spatial maximal function of $|u|$ through radius one is at most $C_0\sqrt D$. Choose $\epsilon_n\downarrow0$ sufficiently slowly. Then

$$
 \int_{E\setminus A}D=o(1)+O(C_0^{-2})
$$

by the measurement hypothesis and the maximal theorem. Put $A_\lambda=A\cap E_\lambda$ and $\gamma_{k\lambda}=G_k^\lambda/D$. Use a uniformly shifted nested integer dyadic grid with sizes through a power of two $P\ge4$ exceeding twice the diameter of the active indices. Join two occupied top intervals, if present, under a root of size $2P$. Let $J_d(k)$ be the sibling of the size $d$ interval containing $k$, with absent siblings empty. Expectation is over the single shift modulo $P$.

For every fixed integer $j$ we have

$$
 \sum_{\lambda,k}\int_{A_\lambda}\gamma_{k\lambda}
 \left(|u_{k+j}|^2+\mathbb E\sum_d|u_{J_d(k)}|^2\right)=o(1).
 \tag{4}
$$

Here and below $d$ runs through dyadic sizes where appropriate. We give the details of how the uniform estimates in [onelevel.tex](onelevel.tex) apply in this sum.

* In the holomorphic estimate there, use $\lambda^{-1/2}e^{-itk^2}u(t,y+2kt)$ with $S$ the closure of the times in $A_\lambda$ on this ray. The complex heat kernel and the maximal bound give uniform bounds in each fixed cone, while the trace on $S$ is $O(\epsilon_n)$. The estimates for the height-one value and vertical square integral are uniform $o(1)$, including for very short sections. Integrate the resulting inequalities on the original sections against $p_k(y)(K*b_{k\lambda})(y)$ and sum. These weights have total integral $O(1)$. Since $D\ge\lambda$ on the sections, we obtain (4) with the bracket replaced by
  $|H_k|^2+\sum_d|V_{kd}|^2$, where $H_k=e^{-(D_x-k)^2}u$ and $V_{kd}=(e^{-(D_x-k)^2/d^2}-e^{-4(D_x-k)^2/d^2})u$.
* The extra multiplier step there allows smooth cutoffs on any fixed compact set in $D_x-k$ for $H_k$ and in a fixed compact annulus in $(D_x-k)/d$ for the differences. Indeed undoing half the narrower Gaussian gives inputs $Z_{kd}$ independent of $\lambda$. Their full weighted budget is bounded since $\sum_\lambda\gamma_{k\lambda}\le v_k$ and $\sum_{k,d}\int_{J\times\mathbb R}v_k |Z_{kd}|^2\lesssim1$ by the unit-band symbol bounds in that proof. Each $\gamma_{k\lambda}$ has translation cost at most $C(1+|h|)^{60}$, from the three factors $B_{k\lambda},D_k,1/D$. In the normal family argument on cells of length $1/d$ use the normalization square $\int(1+s^2)^{-50}|Z_{kd}(t,x_Q+s/d)|^2ds$, with $d=1$ for the single heat. Its product with $\gamma_{k\lambda}(t,x_Q)/d$ has bounded sum after time integration. The exponent $50$ absorbs the translation cost. The remaining Gaussian gives normality on every complex compact set after rescaling and demodulation, with uniform polynomial bounds on the real axis. Vanishing on subsets of a cell passes through the extra multiplier by compactness, analytic uniqueness for subsets of length bounded below, and uniform bounds for shorter subsets. Hence the uniform epsilon estimate in the cited argument sums also in $\lambda$. Division by the heat gives the fixed-offset assertion.
* Smooth the sibling symbols in the scaled coordinate to accuracy $\alpha$ at the boundaries, cutting off within $\alpha$ of zero as in the shifted-tree paragraph there. For $d<100/\alpha$ use the fixed offsets directly. For larger sizes the sum in $d$ of the probabilities of an error on any band $l$ is $O(\alpha\log(2/\alpha))$, with bounded symbol derivatives on the band. The errors are independent of $\lambda$. Thus their full weighted squared integral after expectation is bounded by the same order by $\sum_\lambda\gamma_{k\lambda}\le v_k$ and the local Bessel estimate. Let $\alpha\downarrow0$.

These steps use the summable allocation at both the boundary and the full-slab estimates. Summing separate qualitative conclusions with no budget would not justify (4).

### A mixed form and the cost of unbalanced choices

Suppress the index $\lambda$ on $G,B$ for now. Let $0<q<1$, and take a smooth nonincreasing $F$ on $[0,\infty)$ equal to one through one and zero from two on. For each actual node put

$$
 h_I=F(G_I/(q\lambda)),\qquad
 Y_h(a,b)=\mathbb E\sum_I(h_I-h_{\mathrm{par}(I)})\,a_I\overline{b_I}.
$$

Take a missing parent value of zero and append to each singleton one extra copy of value one, included in the sum with the same packet. This gives a positive semidefinite form. Its diagonal entries are one and its off-diagonal entries equal the expected value of $h$ at the first common ancestor. At a nonroot edge on $A_\lambda$ its coefficient is bounded by $C G_{\rm sibling}/(qD)$ by the Lipschitz bound. At an extra copy use $C G_k/(qD)$. The root costs at most $|u|^2$. Consequently (4) gives

$$
 \sum_\lambda\int_{A_\lambda}Y_h(u,u)=o(1)
$$

for fixed $q$, where $u$ inside the form denotes the family $(u_k)_k$.

For a fixed real offset $a$ put

$$
 z_k(t,x)=B_k(t,x-a)e^{ika}u_k(t,x-a).
$$

For unit spatial cells $Q$ with center $x_Q$, at $t\in J$ we have

$$
 \int_Q|u_I|^2\lesssim D_I(t,x_Q),\qquad
 \int_Q|z_I|^2\lesssim_a\sum_{k\in I}B_k(t,x_Q)^2D_k(t,x_Q)
 \le G_I(t,x_Q)\,C_a . \tag{5}
$$

Indeed $|u_k|^2\lesssim D_k$, $|z_k|^2\lesssim_a B_k^2D_k$ by propagation in a unit band and moderation. Multiply by a translated bandlimited Schwartz majorant of the cell and use bounded Fourier overlap. The spatial Fourier radius of $z_k$ about $k$ is at most two. Constants here grow at most polynomially in $a$. The pointwise bounds also hold off $J$ with polynomial losses in $t$.

Along any path, the sum of $\sup_Q|h_I-h_{\mathrm{par}(I)}|$ is bounded uniformly. Indeed for $0\le x\le y$ the difference $F(x)-F(y)$ is bounded by a constant times

$$
 (1+x)^{-1}-(1+y)^{-1}=\frac{y-x}{(1+x)(1+y)}.
$$

At an ordinary edge $x,y,y-x$ at points in $Q$ are comparable with their values at the center since each is a sum of nonnegative moderate terms divided by $q\lambda$. Thus the right side telescopes at the center, with the two endpoint edges bounded separately. By (5) we have $\int_Q Y_h(z,z)\lesssim_a D(t,x_Q)$. At any fixed $t,Q$ only boundedly many $\lambda$ have $A_\lambda$ meeting the cell, by moderation of $D$. Since $\sum_Q D(t,x_Q)\lesssim1$, Cauchy–Schwarz gives

$$
 \sum_\lambda\int_{A_\lambda}|Y_h(z,u)|=o(1). \tag{6}
$$

The cutoff in $G_I$ need not bound $D_I$. To obtain such a bound, take $L\ge1$ and use

$$
 h'_I=h_I F(D_I/(Lq\lambda)),\qquad e_I=h_I-h'_I
$$

with the same endpoint conventions for $h'$, so both endpoint values of $e$ vanish. The path sum of the cell suprema of absolute increments of $e$ is bounded by an absolute constant, by the preceding argument on the two factors. Call an actual node active in $Q$ if $e_I$ is nonzero somewhere on it at this time. At the center every such node satisfies

$$
 G_I(t,x_Q)\lesssim L^{-1}D_I(t,x_Q).
$$

The maximal active nodes in each tree are disjoint. Every edge carrying an increment of $e$ somewhere on $Q$ has its child inside a maximal active node, since the child or its parent must be active. Thus the integral over $Q$ of the sum with absolute increments times $|z_I|^2$ is bounded by

$$
 C_a\sum_{R\ \mathrm{maximal\ active}}G_R(t,x_Q)\lesssim_a D(t,x_Q)/L.
$$

This uses (5) and the path sum, including the extra copies. The corresponding bound for $|u_I|^2$ is $C D(t,x_Q)$. Cauchy–Schwarz and summation as in (6) give

$$
 \sum_\lambda\int_{A_\lambda}|Y_h(z,u)-Y_{h'}(z,u)|\lesssim_a L^{-1/2}. \tag{7}
$$

Only one of the two factors needs the small mass bound. This is important for a node whose children have very different proportions of selected mass.

### Interference at separated frequencies

Return the index $\lambda$ to $B,z$ as needed. Define the finite-offset product

$$
 U_a^\lambda=\sum_{|k-l|\le32} z_k\overline{u_l}.
$$

We prove

$$
 \limsup_n\sum_\lambda\int_{A_\lambda}|Y_{h'}(z,u)-U_a^\lambda|
 \lesssim_a \sqrt{Lq}. \tag{8}
$$

For fixed integer offsets $i,j$, (4) gives

$$
 \sum_{\lambda,k}\int_{A_\lambda}|z_k u_{k+i}|\,v_{k+j}=o(1). \tag{9}
$$

Indeed the integrand is at most $C_a\sqrt{\gamma_{k\lambda}}\,|u_{k+i}|$ times $\sqrt{B_{k\lambda}D}\,v_{k+j}$. The second factor has bounded total squared integral by $v_{k+j}^2\le v_{k+j}$ and $\sum_\lambda B_{k\lambda}\le1$.

For $m\le |k-l|<2m$ with $m$ a power of two, the probability that the first common ancestor has size $s=dm$ is $O(1/d)$ by separation at size $s/2$. This includes the joined root. For $0<|k-l|\le32$, ancestors of size $s>S$ therefore cost $O_a(1/S)$ in absolute integral by the pointwise packet bounds and $\sum_\lambda B_{k\lambda}\le1$. For bounded $s$, use $1-h'_I\lesssim q^{-1}\sum_{j\in I}v_j$ on $A_\lambda$ and (9), then send $S\to\infty$.

For each larger gap and each $d$, take the expected coefficient with the indicator of first common size $s=dm$. Apply smooth dyadic frequency projections $\Pi_c$ to this coefficient in coordinates

$$
 (v,b)\longmapsto(t+v/s,x+2kv/s+b).
$$

Use a low cutoff equal to one through radius one and zero past two for $c=1$, and differences of successive dilates for dyadic $c>1$. Denote the result by $P_{kldc}^\lambda$. Its support in Fourier variables is within $|\zeta|\le2c$, $|\sigma+2k\zeta|\le2cs$, and

$$
 |P_{kldc}^\lambda|\lesssim_N d^{-1} c^{-N}
 \left(1+\frac{D_{[k,l]}}{Lq\lambda}\right)^{-N}, \tag{10}
$$

where $[k,l]$ is the closed interval between the sites. To verify this, all indices of the ancestor differ from $k$ by at most $s$. Derivatives in these coordinates of $G_I,D_I$ are bounded by constants times the respective sums and translations cost fixed polynomials, uniformly in the choices $b$. For $h'_I$ and its derivatives to be nonzero requires $D_I\le2Lq\lambda$, and $D_{[k,l]}\le D_I$. This gives the decay factor at displaced points with polynomial translation cost. Use the Schwartz kernel directly at $c=1$ and Taylor subtraction through degree $N-1$ for $c>1$. Average with the size probability to get (10).

Multiply by a fixed Schwartz cutoff $\chi$ in time of Fourier radius one with $|\chi|\ge1$ on $J$. For fixed $c,d$ and $c\le m/8$, the terms $\chi P_{kldc}^\lambda z_k\overline{u_l}$ have Fourier overlap $O(c^2d)$ over all these pairs at each $\lambda$. Indeed their support satisfies

$$
 |\zeta-(k-l)|\le3+2c,\quad |\zeta|\asymp m,\quad
 |\sigma+2k\zeta-\zeta^2|\lesssim cs.
$$

The two parabola frequencies before adding the cutoffs give a remainder of size $O(m)$ in the third constraint. Multiplication by $B_k(t,x-a)$ adds a shift $(\Delta\sigma,\Delta\zeta)=(-2k\theta,\theta)$ with $|\theta|\le1$, and spatial translation of $u_k$ does not change its support. This proves the constraints. At a fixed point there are boundedly many $m$, then $O(c)$ possible differences and $O(cd)$ possible $k$. These support statements also hold for bounded cutoffs via compactly supported Fourier distributions.

Write $V_\lambda$ for the sum at these fixed $c,d$. Plancherel, (10) and the packet bounds give

$$
\begin{aligned}
 \sum_\lambda \lambda^{-1}\|V_\lambda\|_2^2
 &\lesssim_{a,N} c^{2-2N}d^{-1}
 \iint_{\mathbb R^2}(1+|t|)^{-2}
 \sum_{\lambda,k}\frac{B_{k\lambda}^2D_k}{\lambda}
 \sum_l D_l\left(1+\frac{D_{[k,l]}}{Lq\lambda}\right)^{-2N}\,dx\,dt\\
 &\lesssim_{a,N} c^{2-2N}d^{-1} Lq .
\end{aligned} \tag{11}
$$

The $l$ sum is $O_N(Lq\lambda)$ by summing increments of $D_{[k,l]}$ on either side of $k$ against a decreasing function. Then $\sum_\lambda B_{k\lambda}^2\le1$ and $\int D(t,x)\,dx\lesssim1$ at all times. The Schwartz cutoff absorbs the polynomial losses off the slab. Cauchy–Schwarz uses $\sum_\lambda\lambda |A_\lambda|\lesssim1$. The norms sum over dyadic $c,d$ for $N>2$.

For $c>m/8$ the absolute integral summed on the observed sets at fixed $c,d$ costs $O_{a,N}(c^{1-N}/d)$. There are $O(c)$ possible offsets, and one uses (10) without its last factor, $|z_k u_l|\lesssim_a B_{k\lambda}\sqrt{D_kD_l}$ and the allocation budget. For each fixed $c,d$ the sizes and offsets are bounded and $c>1$. Subtract one from $h'_I$ inside the projection. Moderation in the indicated coordinates gives a bound on $A_\lambda$ by $C_{c,d,q}\sum_{j\in I}v_j$ before averaging over trees, so (9) makes this cost vanish. Dominated convergence proves (8). All sums can first be restricted to finitely many levels, with the bounds just given uniform in the restriction.

By (6)–(8), first let $q\downarrow0$ for fixed $L$ after the limit superior, and then let $L\to\infty$. We have proved, for every fixed real $a$,

$$
 \sum_\lambda\int_{A_\lambda}|U_a^\lambda|=o(1). \tag{12}
$$

### Recovering a positive density

At fixed $t$, $U_a^\lambda$ has spatial Fourier radius at most $35$ and $|U_a^\lambda|\le C(1+|a|)^C D$. For every fixed real $c$ we therefore have

$$
 \sum_\lambda\int_{A_\lambda}|U_a^\lambda(t,x+c)|\,dx\,dt=o(1). \tag{13}
$$

Indeed normalize on each unit cell by $D(t,x_Q)$. Moderation bounds the normalized functions by a fixed polynomial on the real axis about the center. Smooth frequency reproduction gives a normal family on complex compact sets after centering. For a subset of the unit cell, small integral of the absolute value implies small absolute integral on its translate, uniformly. This follows by the uniform bound if the subset length tends to zero. Otherwise a subsequential limit would vanish on a set of positive length, so would vanish identically. Equivalently the translated integral is bounded by $\delta$ plus $C_{a,c,\delta}$ times the unshifted one in normalized units. For the sections of $A_\lambda$, sum this estimate using the bounded number of ranges per cell at each time, apply (12), and let $\delta\downarrow0$.

Choose a Schwartz function $\Phi$ with $\int \Phi(a)e^{-i\xi a}\,da=\psi(\xi)$. For each fixed $b$ use (13) at $c=a+b$ and integrate in $a$. Polynomial growth of the bounds and disjointness of $A_\lambda$ give dominated convergence. The exact identity is

$$
 \int_{\mathbb R}\Phi(a) U_a^\lambda(t,x+a+b)\,da
   =\sum_k B_{k\lambda}(t,x+b)|u_k(t,x+b)|^2.
$$

Indeed the first factor contributes $B_{k\lambda}(t,x+b)e^{ika}u_k(t,x+b)$. Integrating the second with $e^{ika}$ gives the conjugate of $\psi(D_x-k)u$ since $\psi$ is real and the omitted bands are disjoint from its support. The spatial offset in $z_k$ prevents the weight from entering this projection.

By moderation we can replace $B_{k\lambda}(t,x+b)$ by $B_{k\lambda}(t,x)$ in the resulting vanishing assertion for each fixed $b$. Now integrate against $w(b)$ over a bounded interval and then let its radius increase. The sum of the integrals at each $b$ is uniformly bounded even after replacement by $\sum_k\|u_k(t)\|_2^2\lesssim1$, using $B\le1$ and the disjoint sections. Finally

$$
 D_k(t,x)\lesssim\int_{\mathbb R} w(b)|u_k(t,x+b)|^2\,db
$$

by the reverse unit-band evolution estimate in [boxes.md](boxes.md). This gives (3) on $A$. Restore the deleted part at cost $o(1)+O(C_0^{-2})$ since $G^\lambda\le D$, and let $C_0$ increase. This proves (3) and hence (1).

## Scope and checks

The conclusion extends to unrestricted $L^2$ inputs by approximating each by unit compact-spectrum data with error tending to zero. The sum of the $L^1$ errors of the $p_k$ tends to zero by Cauchy–Schwarz and bounded overlap, hence the same holds for $D$ on the slab. The region where the two total densities differ by more than half the original has original $D$-mass tending to zero. On the rest enlarge the selected ranges by a fixed factor. These comparisons are uniform in any measurable choice of a level per ray, which suffices by countability. The measurement changes by $o(1)$ as well.

The [finite checks](../../../checks/plane-line/check_selected_rays.py) concern the algebra of the mixed form, including its diagonal, the error from the second cutoff, the summation by increments, and the offset projection. They do not test holomorphic uniqueness or the uniform sequence limits.

The remaining question is whether a wave can evade a thick detector while almost every packet sees many widely separated density ranges over time. The theorem by itself does not bound the number of ranges a ray can encounter. An example violating only the recurrence in (2) would not disprove observation.
