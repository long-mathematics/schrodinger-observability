# Spatial transfer for the continuous binary hierarchy

This continues [part2.md](part2.md) with the same notation and all the estimates proved there. Take $A$ large enough that all gaps exceed $10(h_0+10)$. Then every cross term in the correlation expansion lies in $|h|\ge h_0$, and all leaf terms lie below this range.

**Claim.** For this class of free waves, on $J=[-1/2,1/2]$ and for arbitrary measurable events, with $D=D_{\rm root}$,

$$
\int_E |u|^2\to0\quad\Longrightarrow\quad\int_E D\to0.    \tag{11}
$$

Consequently (V) holds in this class. No assumption about the number of generations, packet phases, locations of the envelopes or equality of the two children is imposed. The condition $g\ge A(b_L+b_R)^2$ at every split is retained. This section does not handle unrestricted spectra.

## 1. Heavy leaves

We first prove

$$
\int_{E\cap\{H_{\rm root}\ge\gamma\}}D\to0                \tag{12}
$$

for every fixed $\gamma>0$. At each time tile the spatial line by unit cells with center $x_0$. All $D_k$ and their sums are uniformly comparable throughout a cell. In a cell meeting this set choose a leaf $k$ with $D_k(x_0)\ge c_\gamma D(x_0)$, possible since the sum of the squared shares never exceeds the largest share.

We can suppose that this leaf has a definite fraction of $D(x_0)$ in local squared norm within a fixed large distance of the cell. Indeed $D_k\lesssim w*|u_k(t)|^2$ by applying the inverse unit-band time multiplier in the moving frame and weighted Cauchy–Schwarz, using $w*w\lesssim w$. The sum of the contributions from distances beyond $R$, over all centers and leaves, is $O(R^{-19})$. Discard cells where these tails exceed $c'_\gamma D(x_0)$, then take $R$ arbitrarily large at the end. The same local lower bound, with a possibly larger radius and smaller constant, holds for the sum over *every ancestor of* $k$. To see this, multiply by a common translated Schwartz bump, of Fourier radius one and modulus at least one on the first fixed neighborhood. The leaf terms are orthogonal after multiplication. Truncate the weighted integral to a larger fixed neighborhood by the polynomial local Bessel bounds, uniformly in the ancestor.

In this cell translate the center to zero, divide by $\sqrt{D(x_0)}$, and demodulate by $k$. Ascend the path of $k$, writing the successive sums as

$$
V_j=V_{j-1}+e^{id_j x} a_j .
$$

Here $d_j$ is a signed displacement from $k$ to a representative site of the new sibling and $a_j$ is demodulated at that site. Each of $V_{j-1},a_j$ has spatial bandwidth at most $b=C\sqrt{|d_j|}$, and the $|d_j|$ grow at least geometrically. All these functions have polynomial local $L^2$ bounds with common constants. Each $V_{j-1}$ has norm bounded below on a common fixed neighborhood.

We use an averaged logarithm estimate. For $v=V_{j-1}$, $a=a_j$, $d=d_j$ and $0<\epsilon<1/2$, on the unit cell $Q$,

$$
\int_Q\log(|v+e^{idx}a|^2+\epsilon^2)\,dx
 \ge \int_Q\log(|v|^2+\epsilon^2)\,dx
 -C\frac{b}{|d|}\big(1+\log(2+b)+|\log\epsilon|\big).            \tag{13}
$$

Constants may depend on the fixed lower bound and neighborhoods, hence on the heavy-cell parameters.

Here are details. The unit vector

$$
n(x)=(\Re v,\Im v,\Re a,\Im a,\epsilon)/
                   \sqrt{|v|^2+|a|^2+\epsilon^2}
$$

has total variation at most $Cb$ on $Q$. To verify this, intersect the real vector before normalization with a random hyperplane through the origin having independent standard Gaussian normal coordinates. Its scalar product extends holomorphically to a fixed disk containing both $Q$ and the larger neighborhood, by Schwarz reflection of the conjugated coordinates. On any fixed larger disk the analytic functions are bounded by $C e^{Cb}$ by smooth bandlimited reproduction and the polynomial local bounds. On the real unit interval their supremum is bounded by a fixed power of $2+b$ by the same reproduction. More explicitly use a smooth symbol supported in $[-2b,2b]$, one on $[-b,b]$, and integrate by parts a fixed number of times in its inverse transform to obtain the spatial decay, allowing a polynomial factor times $e^{2b|\Im z|}$. At a real point in the fixed neighborhood with $|v|\ge c$, the random scalar has variance at least $c^2$. Jensen's formula on a disk about this point whose half-radius disk contains $Q$ bounds the expected number of real zeros on $Q$ by $Cb$. Indeed the random logarithm of the normal's length has integrable positive part, and the scalar logarithm at the center has uniformly integrable negative part. For any partition of $Q$, the expected number of sign changes across adjacent endpoints equals the sum of the intervening spherical angles divided by $\pi$, by Gaussian rotational symmetry. Every sign change costs a zero. Taking the supremum over partitions proves the asserted variation estimate.

Put $T=|v|^2+|a|^2+\epsilon^2$,

$$
M=\tfrac12(T+\sqrt{T^2-4|av|^2}),\qquad z=a\bar v/M.
$$

Then $M\ge |v|^2+\epsilon^2$, since $T^2-4|av|^2\ge(|v|^2+\epsilon^2-|a|^2)^2$, and

$$
|v+e^{idx}a|^2+\epsilon^2=M|1+z e^{idx}|^2.
$$

The ratio $z$ is a Lipschitz function of $n$ with absolute constant. The square root divided by $T$ is the Euclidean norm of the normalized difference of squared amplitudes, the coordinates $\sqrt2\epsilon(\Re v,\Im v,\Re a,\Im a)/T$, and $\epsilon^2/T$. Also $r=\sup_Q |z|<1$ and $1-r\ge c\epsilon(2+b)^{-C}$, since $M(1-|z|)^2\ge\epsilon^2$. Expand the logarithm of the second factor in powers of $z e^{idx}$ and integrate by parts in every oscillatory integral. The absolute error is at most

$$
\frac{C}{|d|}\sum_{m\ge1}
      \frac{r^m+m r^{m-1}\operatorname{Var}(z)}{m^2},
$$

which proves (13).

Apply (13) only to the increments $|d_j|>K$. The initial sum below that cutoff has bounded bandwidth for fixed $K$, and a uniform lower norm on the fixed neighborhood. Its logarithmic integral on $Q$ is bounded below independently of $\epsilon$. One direct proof uses the disk about a point where this sum has modulus bounded below. Divide by the Blaschke factors of its zeros in a concentric disk containing $Q$ strictly inside it, choosing its radius between two and three times that needed to cover $Q$, and avoiding boundary zeros. Jensen on a still larger disk bounds their number. The logarithm of the normalized zero-free quotient is harmonic, bounded above, and bounded below at the center, hence bounded below on $Q$ by Harnack. Each removed factor has logarithmic integral bounded below uniformly by integrability of the logarithmic singularity on an interval.

The positive part of the final logarithm has uniformly bounded integral by the local Bessel bound. Divide by $|\log\epsilon|$, send $\epsilon\downarrow0$ and then $K\to\infty$, using $\sum_{|d_j|>K} b/|d_j|\lesssim K^{-1/2}$. Thus the length on which the normalized final sum has modulus at most $\epsilon$ tends to zero uniformly on the retained cells. Summing with weights $D(x_0)$, using the hypothesis on $E$, and restoring the discarded tails proves (12).

## 2. Propagation along a leaf path

By (12), for the remaining proof restrict $E$ to $H_{\rm root}\le\gamma_n$ with $\gamma_n\to0$ sufficiently slowly. This loses $o(1)$ of its original $D$-mass. At a fixed time and cell normalize again by $\sqrt{D(x_0)}$. For every path $k$ write

$$
B_k(y)=\left(|u_k(y)|^2+\sum_{J\text{ sibling on path }k}|u_J(y)|^2\right)/D(x_0).
$$

For a point $y$ in the cell and any fixed $K$, the sum of contributions involving only the core below displacement $K$ is $O_K(\sqrt{\gamma_n})$, by the local packet bound, since each of the boundedly many leaves near $k$ has share at most $C\sqrt{\gamma_n}$. We claim uniformly in cells meeting the restricted event and paths that

$$
\lim_{\epsilon\downarrow0}\limsup_n
 |\{y\in Q: |u(y)|\le\epsilon\sqrt{D(x_0)},\ B_k(y)\ge\sigma\}|=0
                       \quad (\sigma>0).                           \tag{14}
$$

Use the decomposition of Section 1 on this path, retaining increments only above $K$, and calling the core $V_0$. For independent uniform $U_j\in[0,1]$ translate a base point $x$ by

$$
H=\sum_j 2\pi U_j/d_j,\qquad H_{<j}=\sum_{i<j}2\pi U_i/d_i .
$$

These shifts have absolute value at most $C/K$. At the shifted point the normalized demodulated sum differs uniformly on a fixed doubled cell from

$$
M_m=V_0(x)+\sum_{j=1}^{m}\omega_j a_j(x+H_{<j}),\qquad
 \omega_j=\exp(i d_j(x+H_{<j})+2\pi i U_j)
$$

by $O(K^{-1/4})$. Indeed the usual localized Bernstein estimates from the polynomial local bounds give $|a_j|\lesssim b^{1/2}$, $|a_j'|\lesssim b^{3/2}$ there, and the same derivative bound for the core with the first retained bandwidth. The discarded shift in the argument of $a_j$ costs $O(|d_j|^{-1/4})$, and the phase from later shifts costs at most $C b^{1/2}|d_j|/|d_{j+1}|\lesssim |d_j|^{-3/4}$ by (1). These errors sum. Likewise the Euclidean norm of the vector of sibling amplitudes in the retained increments differs from $(\sum_j |a_j(x+H_{<j})|^2)^{1/2}$ by $O(K^{-1/4})$. If there are no retained increments, (14) follows from the core bound.

Take $x$ uniform on the doubled cell, included in the initial information. The successive $M_j$ form a complex martingale with uniform conditional angles and predictable step lengths. Its terminal second moment is bounded by the approximation just proved and the local Bessel bound. For $r\in(0,1)$, let $\tau$ be the first time, including the initial one, with $|M_j|\ge r$. The process $\max(\log|M_j|,\log\alpha)$ is a submartingale for $0<\alpha<r$ by the circle mean inequality. On $\tau\le m$ its terminal expectation restricted to this event is at least $(\log r)\Pr(\tau\le m)$, by conditioning at the first exit. The positive part is bounded in expectation by the terminal second moment. Hence

$$
\Pr(\tau\le m,\ |M_m|\le\alpha)
       \le (C+|\log r|)/|\log\alpha|.
$$

On no exit every step has size at most $2r$. Restrict initially to $|M_0|<r$, stopping at the first exit or just before a step larger than $2r$, whichever happens first. Predictability makes this a legitimate stopped martingale of modulus at most $3r$. Orthogonality gives expected sum of squared retained steps at most $9r^2$, so on no exit the probability that the squared steps sum to at least $\sigma/2$ is at most $18r^2/\sigma$. For each choice of translations the doubled cell covers the original cell after shifting. These bounds prove (14) by using $\alpha=\epsilon+C K^{-1/4}$, passing to large $n$, then sending $\epsilon\downarrow0$, $K\to\infty$, and $r\downarrow0$.

The needed integrability is also uniform. For the original path, with the core reduced to its leaf, the exact identity

$$
|u|^2-D(x_0) B_k
    = 2\Re\sum_j u_{\text{previous node}}\overline{u_{\text{new sibling}}}
$$

has disjoint cross term bands even after multiplication by $\chi(\cdot-x_0)^2$. Thus the squared norm of this product is bounded by a constant times the sum of the squared norms of $\chi^2 u_{\text{previous node}}\overline{u_{\text{new sibling}}}$. The fourth moment recursion in [part2.md](part2.md), now applied just up this path with the successive squared norms as positive increments, bounds that sum by a constant times $\int\chi^4|u|^4$. Here the recursion uses $\chi^2$ in place of $\chi$, which merely doubles the fixed Fourier radius. Consequently

$$
\sup_k\int_Q B_k^2\,dy\lesssim D(x_0)^{-2}\int\chi(y-x_0)^4|u(y)|^4\,dy .
$$

The bound summed over centers with weights $D(x_0)$, integrated in time, is finite uniformly by (5), spatial moderation and Schwartz decay. In particular it is valid after taking a supremum over the choice of the path in each cell.

We will use the following consequence with a continuously varying base point $x$. Set $v_k(t,x)=D_k(t,x)/D(t,x)$. Then

$$
\int_J\int_{\mathbb R}\int_{E_t\cap[x-1,x+1]}
       \sum_k v_k(t,x)
       \left(|u_k(t,y)|^2+\sum_{J'\text{ sibling on path }k}|u_{J'}(t,y)|^2\right)
                         \,dy\,dx\,dt=o(1).                       \tag{15}
$$

Indeed the weights $v_k(t,x)$ are comparable to those at the cell center of $y$. For the latter weights use (14) and the hypothesis on $E$ to make the weighted measure of $\{B_k\ge\sigma\}$ on $E$ small, then use the preceding squared estimate and Cauchy–Schwarz. Finally send $\sigma\downarrow0$.

## 3. Mixed variance for polynomial subtrees

Let $e_A=c_{LR}+c_{RL}$ be the cross correlation at any splitting node $A$, with the children in this notation taken at that node. For a node $J'$ and integer $m\ge0$ define

$$
T_{J',m}(h)=\sum_{A\subseteq J'\ \mathrm{split}} (D_A/D_{J'})^m e_A(h).
$$

The case $m=0$ is just the high part of $c_{J'}$. Define auxiliary nonnegative quantities

$$
S_{J',0}=S_{J'},\qquad
 S_{J',m}=\sum_{A\subseteq J'\ \mathrm{split}}
     (D_A/D_{J'})^{4m+1}D_A^{-4}\int|e_A|^4\,dh\qquad(m\ge1).
$$

At each $h$, the contributing splitting nodes are pairwise incomparable, so their $D_A/D_{J'}$ sum to at most one. For $m\ge1$, Jensen gives

$$
D_{J'}^{-4}\int|T_{J',m}|^4\,dh\le S_{J',m}.
$$

The same estimate holds if individual summands are multiplied by arbitrary factors of modulus at most one, only for $m\ge1$.

Estimate (2) also holds with $S_{L,m},S_{R,m}$ in place of $S_L,S_R$. Indeed for $m\ge1$ reverse the sum for a fixed $A$ in the left child of successive ancestors $I$. The coefficient of $D_A^{-3}\int|e_A|^4\,dh$ from each such term is

$$
q p^{2a} W_I (D_A/D_L)^{4m}
     \le q W_A (D_A/D_L)^{4m-2a},
$$

since $H_I\ge(D_A/D_I)^2 H_A$. Sum these using $1-p^{4m-2a}\ge q$, and include the analogous right-child terms at the other ancestors. This gives at most $W_A$ by telescoping. The assertion follows from (8) and its summed bound.

For fixed nonnegative integers $m,n$ put

$$
Z_{I,m,n}=(D_LD_R)^{-1}\int T_{L,m}\overline{T_{R,n}}\,dh .
$$

Then

$$
\sum_I\int\!\!\int \mu D_I W_I pq |Z_{I,m,n}|^2\,dx\,dt
       \lesssim_{m,n}\delta^{a/2}.                               \tag{16}
$$

We justify the time averaging when these coefficients vary. As in the proof of (4), work in the frame of a left site and on an interval of length $1/g$ with midpoint $t_0$. For each coefficient $(D_A/D_L)^m$ with $m\ge1$, multiply by a fixed smooth bump in $s=g(t-t_0)$, one on the interval and supported inside $(-2,2)$, and expand in period four in $s$. Its Fourier coefficients are bounded by

$$
C_m(1+|j|)^{-3}(D_A(t_0)/D_L(t_0))^m .
$$

This follows by the relative derivative bounds and moderation in the frame. For $m=0$ keep the single constant coefficient, thereby leaving the whole unweighted sum intact. Do the same for the right side.

For each pair of Fourier indices the phase from their series is common to the whole integral in $h$, and its modulus is one. Use the squared triangle inequality with summable weights $(1+|j|)^{-3}(1+|j'|)^{-3}$, factoring those weights out of the individual coefficients. For the resulting coefficients frozen in time, the support argument of (4) applies unchanged, because all summands on one side are correlations within the same child. Multiplying by the same bandlimited time bump as there, and using bounded temporal overlap of the unit $h$ intervals, gives the integral over the time line of the pointwise squared products integrated in $h$, with the squared bump. Apply Cauchy–Schwarz in $h$. Each frozen left fourth power integral divided by $D_L(t)^4$ is bounded by

$$
C_m(1+|g(t-t_0)|)^{C_m}S_{L,m}(t)
$$

by the preceding Jensen estimate and moderation, or by the definition for $m=0$. The same holds on the right. Unfreeze the overall weight as in (4), absorbing the polynomial factors by the Schwartz cutoff and summing translates. The resulting bound is a constant times

$$
\sum_I\int\!\!\int \mu D_I W_I pq\sqrt{S_{L,m} S_{R,n}}\,dx\,dt .
$$

Use the just proved extension of (2) exactly as in (3). This establishes (16) both with $a=1/8$ and with $a=0$.

## 4. An averaged stopping rule

Fix an integer $M\ge1$. At each base point $(t,x)$ choose $M$ independent leaves with probabilities $v_k(t,x)$. Start at the root and split any visited node containing a chosen leaf, down to singletons. For a spatial argument $y$ let $Y_M(t,x;y)$ be the expectation of the sum of the squared moduli of the terminal fields. Every terminal is either a selected leaf or a sibling on a selected path. Thus (15) implies

$$
\int_J\int_{\mathbb R}\int_{E_t\cap[x-1,x+1]}Y_M(t,x;y)\,dy\,dx\,dt=o(1)
                                                                     \tag{17}
$$

for fixed $M$. On expanding the squares one obtains with $X=\sum_k|u_k|^2$,

$$
Y_M(t,x;y)-X(t,y)=
 \sum_{I\ \mathrm{split}} (1-r_I)^M
    (u_L\overline{u_R}+u_R\overline{u_L})(t,y),\qquad
 r_I=D_I(t,x)/D(t,x).
$$

Indeed the two leaves of a pair stay together exactly when their first common ancestor is not hit. The weights in this expression are frozen at $x$, independent of $y$.

Let $\Omega_n=\{(t,x):t\in J,\ H_{\rm root}(t,x)\le C\gamma_n\}$, with $C$ sufficiently large. It contains the full unit spatial neighborhood of the restricted event. We claim

$$
\limsup_n \int_{\Omega_n}\frac{1}{D(t,x)}
       \int \chi(y-x)^2|Y_M(t,x;y)-X(t,y)|^2\,dy\,dx\,dt
       \lesssim M^{-1}.                                            \tag{18}
$$

By Plancherel in $y$, up to the factor $1/(2\pi)$ the inner norm is
$\int|\sum_I (1-r_I)^M e_I(h)|^2\,dh$.
The diagonal terms, after division by $D$, are bounded in total by

$$
C\sum_I D_I r_I pq (1-r_I)^{2M}(1+|Z_I|).
$$

This uses $\int|e_I|^2\,dh\lesssim D_LD_R G_I$ from the fourth moment calculation in [part2.md](part2.md). For the constant term use the path bound

$$
\sum_I D_I r_I pq (1-r_I)^{2M}\le C D/M .
$$

Indeed distribute the summand between the leaves of the two children proportionally to their individual masses, using the factor $q$ on the left and $p$ on the right, and divide by two. On a path each term is then the difference between the node's share and its child's share times the decreasing function $(1-r_I)^{2M}$. Sum by comparison with its integral on $[0,1]$. For the $|Z_I|$-term use Cauchy–Schwarz with (4) at $a=0$ and

$$
\sum_I D_I r_I^2 pq(1-r_I)^{4M}\lesssim D/M^2 ,
$$

which follows from the previous path bound and $\sup_{r\in[0,1]}r(1-r)^{2M}\lesssim1/M$.

Nested distinct splitting nodes have disjoint cross frequency supports. Each incomparable pair has a unique common ancestor $I$ at which they are on opposite sides. Group their contributions by that ancestor. On the left side the sum of the relevant correlations equals

$$
\sum_{m=0}^M (-1)^m \binom{M}{m} r_L^m T_{L,m},
$$

and similarly on the right. Thus for fixed $M$ it suffices to show, for each $m,l\le M$,

$$
\int_{\Omega_n}\sum_I D_I r_I pq\,|Z_{I,m,l}|\to0.       \tag{19}
$$

First restrict to $r_I\le\beta$. Cauchy–Schwarz and (16) at $a=0$ bound this part by $O_{m,l}(\sqrt\beta)$, since $\sum_I D_I r_I^2 pq\,1_{r_I\le\beta}\le\beta D/2$. On the complement $H_I\le C\gamma_n/\beta^2$ throughout $\Omega_n$, so take $\delta=C\gamma_n/\beta^2$ in (16). Its weight there is bounded below by a fixed constant. Cauchy–Schwarz again gives a quantity tending to zero at fixed $\beta$. Let $\beta\downarrow0$. This proves (19) and (18).

Finally Cauchy–Schwarz in (18), using $\int_J\int D\lesssim1$ and $\chi\ge1$ for the shifts of length at most one, and then (17) give

$$
\limsup_n\int_E X\lesssim M^{-1/2}.
$$

Take $M\to\infty$. To pass from $X$ to $D$, recall $D\lesssim w*X$. On a unit cell centered at $x_0$ the functions $X(x_0+\cdot)/D(x_0)$ form a normal family of entire functions, by the polynomial local bounds and their common bandwidth two. If the normalized integral on the event tends to zero and its fraction stays bounded below, these functions tend to zero uniformly on each fixed compact interval by analytic uniqueness. For rigor discard cells where the event fraction is less than $\eta$, losing $O(\eta)$ in integrated $D$-mass, and cells with normalized event integral larger than a threshold tending to zero sufficiently slowly, losing $o(1)$. Also discard cells whose contribution to $w*X(x_0)$ from distances above $R$ exceeds a small fixed fraction of $D(x_0)$, losing $O(R^{-19})$ by unitarity. No remaining cells can persist by the compactness assertion. Let $\eta\downarrow0$, $R\to\infty$. Restoring the points discarded in (12) proves (11).

## What the proof uses

The sparse geometry enters in the single-direction cube count and mixed moment bound of [part2.md](part2.md), the almost independent spatial rotations along an individual leaf path, and the disjoint cross frequencies on that path. The moment comparison in (18) itself uses every terminal frequency relation via the polynomial expansion. In particular it does not assume dissociation of the leaf carriers, which fails even for simple binary product spectra.
