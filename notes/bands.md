# From short ray intervals to frequency bands

26 December 2026 · AI-generated research note · [Audit and priority check](../audits/bands.md)

Suppose we can track the local overlap on intervals of length $1/M$. An escaping wave must then split into escaping waves on frequency bands of width about $M$. **There is no condition on the energy share of an individual packet.** The conclusion uses a new thick mask. The bandwidth can grow, so this is a reduction.

On planar spectral shells of radius $R$ and vanishing squared-energy width, prediction at resolution $O(\sqrt R)$ reduces a static counterexample to a moving one on the line. We have no proof that this resolution always suffices. For a bounded prediction grid the [corollary](#when-the-prediction-grid-stays-bounded) proves observation directly. The [cycling combs](comb.md) are an application on the line where even the [adaptive criterion](adaptive.md) fails.

This note uses the cone lemma, spatial transfer, shifted tree and variance estimates in [changing scales](../papers/stairs.tex), and the sector coordinates and curvature calculation in [ray intersections](../papers/intersections.tex). We give the modifications below.

## Band reduction

Use either of the following settings along a sequence of unit inputs.

* **Line.** On $0\le t\le1$ take $u=e^{it\partial_x^2}f$ with compact spectral support of arbitrary size. Use $u_k=\psi(-i\partial_x-k)u$, $D_k=p_k(x-2kt)$ and the kernel of [changing scales](../papers/stairs.tex), with ray coordinates $(t,z)=(t,x-2kt)$. The mask has fixed thickness parameters in almost every spatial slice.
* **Plane.** Take $u$ supported in Fourier space in the sector of [ray intersections](../papers/intersections.tex), with $R\to\infty$, positive horizontal frequency, $|\xi_y|\le R/4$ and $\big||\xi|^2-R^2\big|\le W$ for fixed $W\ge1$. Partition in $\xi_y$ and use that paper's $D_k=w_k*|u_k|^2$, with longitudinal length $R$, transverse width one and direction $e_k=(h(k),k)/R$, $h(k)=\sqrt{R^2-k^2}$. Use ray coordinates $(t,z)=(x/R,y+xh'(k))$ on the whole plane. The mask has fixed square thickness parameters.

In both cases put $D=\sum D_k$, $v_k=D_k/D$ and $d\mu=D_k$ times physical integration measure and counting measure on $k$. Thus $\int D\asymp1$. Along each ray on time intervals of length at most one, $D_k$ is constant on the line and comparable to its initial value on the interval in the plane.

Let $M$ be a dyadic integer tending to infinity and in the plane suppose $M\le R$. Partition the ray coordinates by intervals of length $1/M$ in $t$ and unit intervals in $z$, aligned at zero. Assume positive labels $a_k$ constant on these rectangles such that

$$
 \lim_{C\to\infty}\limsup \mu\{D/a_k\notin[1/C,C]\}=0 .
$$

Coarser dyadic partitions may differ on every ray cell. Refining to a common grid preserves their labels. For a common time grid, labels varying in $z$ can be replaced by cell labels by the conditional median argument in [changing scales](../papers/stairs.tex) and comparability of $D_k$ on each rectangle.

**Theorem.** If $\int_A |u|^2=o(1)$, there exist masks $B$ of fixed positive thickness in the same setting such that, with integer shifts uniform modulo $M$,

$$
 \int_B X_M(u)=o(1),\qquad
 X_M(u)=\mathbb E\sum_{I:\,|I|=M}|u_I|^2,\qquad u_I=\sum_{k\in I}u_k .
$$

Here $I$ runs over the shifted partition of the indices. For each shift $\sum_I\|u_I\|_2^2\ge1/2$ by the nonnegative partition with at most two overlapping symbols (at each time on the line). Thus a normalized escaping member can be selected. Its Fourier support has diameter $O_W(M)$ in the plane and length at most $M+2$ on the line.

## The planar implication

Suppose the actual squared-energy widths tend to zero and tight labels exist with $M=O(\sqrt R)$. A normalized escaping band lies in a disk of radius $O(\sqrt R)$. For fixed $j$ cover that disk by $O(j^2)$ disks of radius $\sqrt R/j$. One has a fixed positive share for fixed $j$. Cut out a slightly larger disk by a smooth multiplier and normalize. This preserves invisibility by the affine propagation lemma of [ray intersections](../papers/intersections.tex) applied to the two coordinates shifted and scaled to be nonnegative on the band, using a product cutoff. The shifts in the scaled symbols range over compact sets for fixed $j$. Pass diagonally to radius $o(\sqrt R)$ and rotate to a retained direction. In coordinates $(a,z)$ demodulate by $e^{iRa}$. The resulting unit $f$ satisfies

$$
 \|\partial_a f\|_2=o(1),\qquad
 \|(2R D_a+D_z^2)f\|_2=o(1),\qquad D_j=-i\partial_j .
$$

Indeed the longitudinal frequency error is $O((o(R)+W)/R)=o(1)$, and the omitted longitudinal square is $o(1)$. The transfer in [overlapping strips](../papers/strips.tex) now applies. Average the rotated mask in $a$ over one fixed thickness length, then threshold at half its guaranteed mean on squares. Translation costs $o(1)$ by the derivative estimate. The resulting slices in $z$ are uniformly thick. The wave $\sqrt{2R}f(2Rt,z)$ has unit space-time norm and Schrödinger residual $\varepsilon=o(1)$. Replacing its translates over intervals of length $S$ by exact evolutions costs at most $S^2\varepsilon^2/3$ in mean squared norm integrated over starting times, by Duhamel and Cauchy–Schwarz. Take $S\to\infty$ slowly, and select a starting time by weighting with the squared initial norm. This gives vanishing observed fractions at arbitrarily long durations. The [staircase limit](../papers/moving-line.tex) applies at each duration after fixing the spatial scale.

Thus if long-time staircase observation holds, any escaping planar sector sequence of vanishing width must fail this prediction test even at the square-root scale. The finite smooth chart reduction in [ray intersections](../papers/intersections.tex) allows selection of such a sector from an escaping shell. A positive staircase result would still leave the case of failed prediction.

## Proof of the theorem

### Retaining a mask

Use the retained mask $A'$ from [changing scales](../papers/stairs.tex). Require $|u|\le\epsilon\sqrt D$ there, with $\epsilon\downarrow0$ slowly, and the local spatial maximal bound for $|u|$ with a large fixed constant. On the plane use the following version. Set

$$
 u^{(j)}=\left((-\Delta-R^2)/W\right)^j u,\qquad j\ge0 .
$$

On any unit square $Q$ we have $\int_Q|u^{(j)}|^2\le C_1^{2j+2}\inf_Q D$. To see this, reproduce each $u_k$ by a smooth cutoff in its frequency rectangle of dimensions $O_W(1/R)$ along $e_k$ and $O_W(1)$ across. In scaled coordinates the polynomial $(|\xi|^2-R^2)/W$ and its fixed-order derivatives are bounded throughout the enlarged rectangle. Derivatives through any required fixed order of its $j$th power times the cutoff cost at most $C_1^{j+1}$ after increasing $C_1$. Integration by parts gives a kernel bounded by $C_1^{j+1}w_k$. Use Cauchy–Schwarz and the local Bessel estimate in the transverse frequency. Require the spatial maximal function of $|u^{(j)}|$ for radii at most one to be bounded by $C_0(2C_1)^{j+1}\sqrt D$ for all $j$. The local maximal inequality and a geometric sum bound the area removed on every thickness square by a small fixed fraction for sufficiently large $C_0$.

In either setting, failure of the small-value test on $A$ has vanishing $D$-mass by choice of $\epsilon$. Fill lattice thickness cells in which too little of $A'$ remains. By spatial moderation these cells have total $D$-mass $o(1)$. The filled mask $B$ has fixed thickness, allowing a doubling of the side length for arbitrary translations. For every shift the sum of leaf energies integrated on the filled cells is $o(1)$ by local Bessel and disjointness. We need only estimate $A'$.

### The heat outputs

The cone lemma in [changing scales](../papers/stairs.tex) is uniform in the single height $0<a\le4$. Indeed the part where the Poisson density is at least $2\delta$ costs at most $e^{-2L\delta}(C_{B_0,H_0}+1)^2$ in its notation, with aperture $B_0$ and height $H_0$ fixed after choosing $\delta$. The other part costs $O(\delta(1+a))$ using only the fixed smaller cone bound. Choose $\delta$, then $L$, then the boundary threshold. The area assertion remains simultaneous over all smaller dyadic heights.

On the line use the Galilean cone of that proof. In the plane the nonnegative affine symbol is

$$
 L_k=2R^2+W-2Re_k\cdot\xi
     =|\xi-Re_k|^2+R^2+W-|\xi|^2 .
$$

At a base point use the holomorphic orbit with multiplier $e^{-i(s-ir)L_k}$. Real motion is by $2sRe_k$ up to phase, hence the ray time increment is $2s(e_k)_x$, uniformly comparable to $s$ in magnitude. The multiplier factors as complex heat centered at $Re_k$ times

$$
 e^{-(r+is)W}\sum_{j\ge0}\frac{((r+is)W)^j}{j!}
 \left(\frac{|\xi|^2-R^2}{W}\right)^j .
$$

For $|s|\le B_0r$ and bounded $r$ the Gaussian kernel on the plane has modulus at most $C_{B_0}r^{-1}\exp(-c_{B_0}|x|^2/r)$ at displacement $x$. Convolve using the maximal bounds at the base point in $A'$ for distances through one, and the local square estimate with spatial moderation beyond one. Summing the exponential series gives $O_{B_0,H_0,W}(\sqrt D)$ in the cone. At $s=0$ replacing the orbit by ordinary centered heat costs $O_W(r\sqrt D)$ there for $r\le4$. This is a pointwise estimate on $A'$.

On each ray block use the times in $A'$ with $\lambda\le D<2\lambda$ and $D/a_k\in[1/C,C]$. Apply the cone lemma after rescaling that block to unit length and dividing by $\sqrt\lambda$. The desired heights through $4/M^2$ fit for large $M$ in both parametrizations. Only $O_C(1)$ dyadic levels occur per block. Weighting back by $v_k$ costs a constant times the integral of $D_k$ on the block, since it varies by bounded factors there. In the plane include the common Jacobian $R$ in ray coordinates. Summing and using vertical Cauchy–Schwarz gives vanishing weighted observation of the single centered heat at height $M^{-2}$ and the list of differences at $d^{-2},4d^{-2}$ for dyadic $d\ge M$. The plane replacement errors cost $O_W(M^{-4})$ in squared norm since $\sum v_k=1$.

To remove the ratio test, the squared single heat output plus the sum of squared differences integrates on any unit spatial cell to at most $C\inf D$ for each $k$. This holds also after undoing heat of half the smaller height in each output. Indeed on the input band $l$ the enlarged difference symbol and fixed-order derivatives in packet coordinates are bounded by

$$
 C_N\min(1,((1+|k-l|)/d)^2)(1+|k-l|/d)^{-N}.
$$

On the plane use the band rectangle and the bounded graph slope, and on the line use the unit interval. Reproduction, local Bessel and dyadic square summation give the bound. The single heat uses just the decaying factor. On the line take unit cells in $z$ at fixed time. In the plane subdivide each label rectangle into parallelograms with unit $z$ side and horizontal extent between one and two, possible since $R/M\ge1$. These have bounded diameter and area comparable to one. On each cell the label is fixed and $D,D_k$ vary by bounded factors. The bad cells thus cost at most a constant times the bad $\mu$-mass with threshold $C$ divided by a fixed constant. Let $C$ increase.

The spatial transfer rule of [changing scales](../papers/stairs.tex) now applies, with weights $v_k$. On the plane rescale squares of side $1/d$, use a Gaussian in two variables and use uniqueness on a real positive-area set by applying one-variable uniqueness twice with Fubini. The normalization weight of decay order 60 still sums against moderation of order 40 in two dimensions. Include a smooth horizontal frequency cutoff equal to one on the required sector portion, since $|\xi_x-h(k)|\lesssim_W 1+|\xi_y-k|$. Thus observation on $A'$ tends to zero in the summed weighted squared norm for both of the following lists.

* At scale $M$ take any uniformly smooth compactly supported multipliers in $(\xi_y-k)/M$ (on the line replace $\xi_y$ by $\xi$). Divide the desired symbol by the single heat on the compact rescaled support.
* At dyadic scales $d\ge M$ take the corresponding list supported away from zero in the scaled transverse variable. Divide by the difference of the heat symbols there.

### Truncating the tree

Use the shifted tree of [changing scales](../papers/stairs.tex), ending at leaves of size $M$. Use a top size larger than twice the active diameter and $2M$, joining the at most two occupied top intervals if needed. Write $I_M(k)$ for the leaf containing $k$ and $J_d(k)$ for the sibling of its ancestor of size $d$ (including the leaf). We have

$$
 \mathbb E\sum_k\int_{A'}v_k
 \left(|u_{I_M(k)}|^2+\sum_{d\ge M}|u_{J_d(k)}|^2\right)=o(1).
$$

For the own leaf smooth its index interval at radius $\alpha M$ using the first list. At band $l$ the difference from the actual partition multiplier vanishes unless a boundary is within $2\alpha M+3$ of $l$, with probability $O(\alpha+1/M)$. The same argument works for the finitely many sibling sizes $M\le d<100M/\alpha$ at fixed $\alpha$, smoothing at $\alpha d$ and using the first list with support depending on $\alpha$. For larger siblings use the second list with the additional cutoff near zero at radius $\alpha d$. As in the sibling estimate of that paper, only scales comparable to $|l-k|+2$ up to a factor $O(1/\alpha)$ need the $O(\alpha)$ bound. At larger scales the original separation probability is $O((|l-k|+2)/d)$ and the approximation vanishes. At smaller scales both symbols vanish. The derivatives on each input band are uniformly bounded once $\alpha M\ge100$. Local Bessel and spatial moderation bound total squared error by $O(\alpha\log(2/\alpha))\int\sum_{k,l}v_kD_l$ in the upper limit. Let $\alpha$ decrease to zero.

For fixed $0<q<1$ and dyadic $\lambda$ put $h_I=F(D_I/(q\lambda))$, with $F$ the smooth decreasing cutoff of the earlier argument, one through one and zero from two onwards. Use zero for the parent of the root. For a list $b$ let $b_I=\sum_{k\in I}b_k$ and set

$$
 Y_\lambda(b)=\mathbb E\left[
 \sum_I(h_I-h_{\rm parent})|b_I|^2+
 \sum_{I\ {\rm leaf}}(1-h_I)|b_I|^2\right].
$$

On $G_\lambda=\{\lambda\le D<2\lambda\}$ each nonroot increment is bounded by $Cq^{-1}$ times the sibling fraction $D_{I'}/D$ and the extra leaf coefficient by $Cq^{-1}D_I/D$. The root is controlled by the original observation. The preceding estimates give $\sum_\lambda\int_{A'\cap G_\lambda}Y_\lambda(u)=o(1)$. Both positive forms $Y_\lambda,X_M$ have the weighted Bessel bound of that paper uniformly in $q$. For $Y_\lambda$ compare to $1/(1+s)$ in place of $F(s)$ and telescope, including the final correction at each leaf. For $X_M$ use disjointness.

### Comparing the two forms

Use the selectors of [changing scales](../papers/stairs.tex) with only the label test $a_k\in[\lambda/C,C\lambda]$, extending by zero outside $[0,1]$ on the line. Convolve in $(t,z)$ with nonnegative Schwartz probability kernels of Fourier radii $KM,1$ respectively. Write $b_{k\lambda}$ for the result. We have $0\le b_{k\lambda}\le1$ and $\sum_\lambda b_{k\lambda}\lesssim_C 1$, with arbitrarily fast tails in $|t|$ beyond two on the line. For $\nu_\lambda=(D/\lambda)/(1+D/\lambda)^2$,

$$
 \sum_{k,\lambda}\int \nu_\lambda D_k |1-b_{k\lambda}|^2\le e+o(1)
$$

with $e$ arbitrarily small. Restrict $D/\lambda$ and the spatial displacement to fixed compact ranges inside their domains at small cost. A time shift that stays in the same block keeps the label at the shifted spatial coordinate, so evaluate tightness at the original time there, using spatial moderation. A crossing costs $O(1/K)$ in total by the bounded variation factor of $D_k$ on each block and the kernel's first moment. Choose $C,K$ large. By the two weighted bounds and Cauchy–Schwarz the replacement $u_k\mapsto b_{k\lambda}u_k$ in both forms on $G_\lambda$ costs $O(\sqrt e)+o(1)$ in summed absolute integral. In the plane the added frequencies satisfy $|\omega_y|\le1$ and $|\omega_x-h'(k)\omega_y|\le KM/R$, so local Bessel still applies.

Within-leaf pairs cancel in $Y_\lambda-X_M$. Across leaves the coefficient is the expected cutoff at the least common ancestor, with its size $s\ge2M$. Pairs at distance at most ten cost $O(1/M)$ by separation probability. For dyadic $m\le|k-l|<2m$, $|k-l|>10$, put $d=s/m$. Use the dyadic coefficient projections of the respective earlier papers with resolution $b$. Their bound, including the probability of this ancestor size, is

$$
 C_N d^{-1} b^{-N}(1+D_{[k,l]}/(q\lambda))^{-N}.
$$

The terms $b>m/8$ have summed absolute cost at most $C_N b^{1-N}/d$ for each $b,d$ by the at most $O(b)$ offsets and disjointness of the levels. For fixed $b,d$ they disappear since $s<8bd$ and $s\ge2M$. Use dominated convergence.

For $b\le m/8$ the Fourier overlap is $O_{K,W}(b^2d)$. On the line the output $(\zeta,\sigma)$ satisfies

$$
 |\zeta-(k-l)|\le4+2b,\qquad
 |\sigma+2k\zeta-\zeta^2|\lesssim_K bs+M .
$$

On the plane $|\zeta_y-(k-l)|\le4+2b$ and

$$
 \zeta_x=h(k)-h(k-\zeta_y)+O_{K,W}((bs+M)/R).
$$

Indeed the extra selector shifts cost $O(KM/R)$ in their own frame and changing frames adds $O(m/R)$ by the curvature bound. The remaining Taylor errors are those of [ray intersections](../papers/intersections.tex). In either case the transverse output has size comparable to $m$, fixing the gap scale up to bounded overlap. The derivative in $k$ has magnitude comparable to $m$ on the line and $m/R$ on the plane. Hence there are $O_{K,W}(bd+M/m)$ choices for $k$ and $O(b)$ for $l$. **Since $M/m\le d$, the cost of time resolution is already included in the ancestor size.**

For fixed $b,d$ let $V_\lambda$ sum these products over gaps. Plancherel gives

$$
 \sum_\lambda\lambda^{-1}\|V_\lambda\|_2^2
 \lesssim_{C,K,W,N} b^{2-2N}d^{-1}q .
$$

Indeed, after the displayed factors in $b,d$, bound one selector by one and sum $D_l(1+D_{[k,l]}/(q\lambda))^{-2N}$ to either side of $k$ over all gaps together. The increments of $D_{[k,l]}$ bound this sum by $O(q\lambda)$. Sum the other squared selector over $\lambda$ and integrate $\sum D_k$. On the full time axis for the line its rapid tail absorbs the polynomial evolution loss. Sum the norms in $b,d$ and use $\sum\lambda|G_\lambda|\le\int D$.

The limiting upper absolute error is therefore at most $O(\sqrt e)+O_{C,K,W}(\sqrt q)$. First choose the replacement accuracy, then take the sequence limit superior and let $q$ decrease. Positivity and smallness of $Y_\lambda$ give the claim on $A'$, and filling gives the theorem.

## When the prediction grid stays bounded

**Corollary.** In the planar sector setting with fixed $W$, tight labels on a bounded dyadic grid give a positive lower limit of observation. No moving-line assumption is needed here.

Here are details since the limit of the growing-band theorem alone would be insufficient. Refine to one fixed grid $M_0$ and assume invisibility. First, for every fixed offset $j$,

$$
 \sum_k\int v_k |u_{k+j}|^2=o(1).
 \tag{1}
$$

Take a fixed sufficiently small $r>0$ in the cone argument. Keep the exact output $e^{-rL_k}u$ (multipliers are written symbolically). On $A'$ the squared modulus is $O_W(D)$, so the failure of the ratio test costs arbitrarily little after summing with $v_k$. The single-height argument gives vanishing weighted observation of this list. After undoing half of the centered Gaussian the list has squared norm $O_r(1)$ even without weights, by Plancherel and the summable bound $e^{-r|\xi-Re_k|^2/2}$ on the enlarged symbol on the shell. Spatial transfer at fixed scale therefore gives vanishing weighted observation of $e^{-rL_k}u_{k+j}$ using a smooth cutoff in both coordinates equal to the required partition symbol on the shell. Here $L_k=O_{W,j}(1)$ on this input. By Plancherel the total squared error in replacing these outputs by $u_{k+j}$ is $O_{W,j}(r^2)$, even without weights. Let $r$ decrease after the sequence limit. Filling costs $o(1)$ by local Bessel. Apply weighted spatial sampling as in [ray intersections](../papers/intersections.tex) to get (1). This avoids moving $v_k$ a distance $R$ along a ray.

For the simultaneous annuli the centered heat differences at large scales still have vanishing observed norm in the iterated limit as the lower scale $D_0$ goes to infinity. Indeed use the area estimate for $d\ge D_0$ with $D_0^2\ge 8M_0$, and the summed squared residual cost $O_W(D_0^{-4})$. The bad-ratio and enlarged input bounds are uniform. The spatial transfer implication is uniform in lists and therefore holds in this iterated limit too, by a diagonal subsequence if necessary. For fixed smoothing fraction $\alpha$, take $D_0\ge100/\alpha$. The sibling approximation for sizes at least $D_0$ costs at most $O(\alpha\log(2/\alpha))$ in addition to the transferred norm. For all smaller sizes use (1) for finitely many offsets at each fixed $D_0$. Let $D_0$ increase and then $\alpha$ decrease. This proves sibling vanishing down to singletons. The leaf corrections use (1) at $j=0$.

Now take the tree down to singletons and compare $Y_\lambda$ with

$$
 U=\sum_{|k-l|\le10}u_k\overline{u_l}
$$

as in [changing scales](../papers/stairs.tex). The preceding selector proof works with $M_0$ fixed and no size cutoff. Replacement for $U$ uses the bounded number of neighbors. In the separated estimate $M_0/m\le M_0 d$, an allowed constant. Two bounded-size errors require explanation.

* For gaps at most ten the probability of ancestor size exceeding $S$ is $O(1/S)$, giving that order of absolute error by Cauchy–Schwarz. For smaller ancestors, replacing the coefficient by one costs at most $C_q\sum_{j\in I}v_j$ on $G_\lambda$. Multiply by $|u_k u_l|$ and sum using (1) and the bounded offsets at fixed $S$.
* For the terms $b>m/8$ the previous summable majorant still holds. At fixed $b,d$ all sizes are bounded and $b>1$, so subtract one inside the coefficient projection. The scaled kernel estimate in [ray intersections](../papers/intersections.tex) bounds the result on $G_\lambda$ by $C_{q,b,d}\sum_{j\in I}v_j$. Again use (1), then dominated convergence.

Thus $\int_{A'}|U|=o(1)$. Since $|U|\lesssim_W D$, restore the filled cells. The sector slope bound puts the spectrum of $U$ in a fixed ball. Spatial $L^1$ sampling gives $\int|U|=o(1)$, contradicting $\int U=1$ by disjointness of omitted frequencies. This proves the corollary. The line version for bounded grids already follows from [changing scales](../papers/stairs.tex).
