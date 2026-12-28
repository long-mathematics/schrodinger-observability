# Moving Fourier measures and observation for arbitrary line data

28 December 2026. AI-generated working proof awaiting independent review. This uses [the coefficient count](coefficients.md). No spacing or bandwidth condition is imposed on the wave. The Fourier bound below is **global in space** at each time. It need not hold for a general thick detector.

## Results

Let $J$ be a unit interval, $\rho_n(t,x)=|e^{it\Delta}f_n(x)|^2$ on the line with $\|f_n\|_2=1$. Write $G_h$ for the centered spatial Gaussian of standard deviation $h>0$. All space-time integrals without a domain are over $J\times\mathbb R$.

Consider real functions

$$
 g_n(t,x)=\int e^{ix\xi}\,d\nu_{n,t}(\xi),\qquad
 \sup_{n,t}\|\nu_{n,t}\|_{\rm TV}\le B .                               \tag{1}
$$

The complex measures may vary measurably and arbitrarily with time. Take Borel measure kernels, allowing completion in time, and symmetrize by conjugate reflection so that symmetric restrictions give real functions. There is no bound on the number or size of the frequencies. For each fixed $H>0$,

$$
 \boxed{\displaystyle
 \iint \rho_n(g_n)_+\longrightarrow0
 \quad\Longleftrightarrow\quad
 \iint (G_H*_x\rho_n)(g_n)_+\longrightarrow0 .}                        \tag{2}
$$

Here $z_+=\max(z,0)$. The same is true for any real sequence uniformly approximable in sup norm by sequences as in (1). The bound $B$ may then depend on the approximation tolerance. The conclusion includes any fixed positive observation duration by rescaling.

In particular assume $g\le1_E$ and on some measurable set of times of measure at least $p>0$ every lattice interval of a fixed length $L>0$ has average of $g$ at least $\eta>0$. With (1) there is a uniform positive observation lower bound depending only on $p,L,\eta,B$. Indeed

$$
                G_H*_x g\ \ge\ \eta-C B L/H
$$

at those times. Replace the Gaussian by its average on each cell, with total $L^1$ error bounded by $L\|G_H'\|_1$. Choose $H$ large and use (2) on a hypothetical escaping sequence. Negative values of the minorant are allowed.

For example, at every time form any bounded number of tests of whether $\lambda_i(t)x+\theta_i(t)$ belongs modulo $2\pi$ to a specified arc. Use any Boolean rule on the tests. Suppose the accepted pattern covers at least $\eta$ of every cell on the stated times, and $|\lambda_i(t)|L\ge c>0$. There is uniform observation with constants also depending on the number of tests and $c$. Shrink the accepted regions by tapering each arc and its complement to zero within angular distance $\epsilon$ of their endpoints. One can use the distance to the complement of each region, divided by $\epsilon$ and capped at one. Sum products of the tapered functions over accepted truth assignments. This minorant loses at most $C\epsilon(1+1/c)$ of each cell per test by counting periods. For fixed $\epsilon$ each taper has uniformly summable Fourier coefficients by the $H^1$ bound and Cauchy–Schwarz, so their finite products and sum satisfy (1). Frequencies, arcs and the acceptance rule may all change measurably at every instant. This also covers periodic detectors consisting of a bounded number of arcs **of arbitrary widths** per period bounded above, under the coverage assumption.

Only $E$ needs to be measurable in the sampling assertion. For almost every $t$ one can select a measure whenever one exists. To see this, the Hermitian ball of measures of norm at most $B$ is compact metrizable for the weak star topology from $C_0(\mathbb R)$. Cell integrations and integration against fixed nonnegative $L^1$ tests are continuous by the Riemann–Lebesgue lemma. A countable dense list of such tests checks $g\le 1_E$ a.e. in $x$. For each fixed compact subset of the ball, existence within it is measurable in $t$. For the first $m$ inequalities minimize the maximum positive violation on that compact set using a countable dense subset, then use compactness as $m$ increases. Take successive finite closed covers with diameters tending to zero and at each step intersect the previous compact set with the first member leaving a feasible choice. These nested sets give a measurable limit measure on feasible times. Use zero on the others, restricting to the given active set. Weak star measurability gives measurable evaluations on Borel sets by bounded approximation and the monotone class theorem.

The [earlier minorant result](wiener.md) allows a different measure in every spatial cell but requires special input spectra. The [finite generator result](lift.md) permits spatially varying smooth envelopes and uses a common frequency list. The new argument has neither restriction on the input nor a fixed list through time, but does require uniform control of the representation on the whole spatial slice.

## One spatial scale

The following consequence of the moving-window Jensen argument is useful even away from (1). Suppose $|v_n|\le C$ and its spatial Lipschitz constant is at most $C R_n$ at every time, with $R_n\ge1$ independent of $t$. Then for each fixed $h>0$,

$$
 \iint\rho_n(v_n)_+\to0 \quad\Longrightarrow\quad
              \iint(G_{h/R_n}*_x\rho_n)(v_n)_+\to0 .                  \tag{3}
$$

We include the localization details since a detector may have no thickness in this step. Tile the time interval by slabs of length $R_n^{-2}$, extending the last one and setting $v_n=0$ on the extension. Use unitary parabolic scaling about each midpoint, so the slab becomes $[-1/2,1/2]$, spatial distances are multiplied by $R_n$ and the Lipschitz bound is $C$. It suffices to prove the following bound on a unit slab for every positive tolerance.

$$
            \iint(G_h*_x\rho)v_+\le\epsilon+C_\epsilon\iint\rho v_+ .   \tag{4}
$$

Indeed the cost on rescaling back is at most $(1+R_n^{-2})\epsilon$ in total, plus the multiple of the original measurement.

Use the Fourier convention $\widehat f(k)=\int f(x)e^{-ikx}dx$, $d\kappa(k)=dk/(2\pi)$. Fix $\lambda>0$, and take smooth nonnegative $b$ of $L^2$ norm one supported within distance $\lambda/(2(C+1))$ of zero. At every $z$ with $v(t,z)>\lambda$, the window lies where $v(t,\cdot)>\lambda/2$. For the unit input at the midpoint write

$$
 F(t,k,y)=\int \widehat f(k+\ell)\widehat b(-\ell)
                   e^{i\ell y-it\ell^2}d\kappa(\ell),\qquad
 h_0(k,y)=F(-i\tau,k,y) .
$$

For each $k,y$ this is bounded and analytic in the lower time half-plane, continuous up to the real axis by Cauchy–Schwarz. For real $t$ and $z=y+2tk$ we have

$$
 \begin{aligned}
 \int |F(t,k,z-2tk)|^2d\kappa(k)&=\int\rho(t,x)|b(x-z)|^2dx,\\
 \int |h_0(k,z-2tk)|^2d\kappa(k)&=\int\rho(t,x)|b_t(x-z)|^2dx,\qquad
                       b_t=e^{(\tau-it)\Delta}b .
 \end{aligned}                                                        \tag{5}
$$

These follow by Plancherel in $k$ applied to the modulated window about $z$. In the second formula the factor $e^{it\ell^2}$ of the window cancels the evolution phase in $F$. See the two derivations in [the moving-window proof](../../../papers/moving-windows.tex), Theorem 3.2.

Let $P_\tau(t)=\tau/(\pi(\tau^2+t^2))$. Jensen's formula at $-i\tau$ gives, on $h_0\ne0$,

$$
 \int P_\tau(t)\log^-|F/h_0|^2dt\le\int P_\tau(t)\log^+|F/h_0|^2dt .
$$

One can pull back by the disk map centered at $-i\tau$ and use reverse Fatou on the bounded-above logarithm. On integrating with weight $|h_0|^2d\kappa(k)dy$, the right side is at most one by (5) and unitarity. For any $M>0$, split according as $|F/h_0|^2$ is below $e^{-M}$ or above. With $A_t=\{z:v(t,z)>\lambda\}$ on the slab and empty outside, (5) gives

$$
 \int P_\tau(t)\int_{A_t}\int\rho(t,x)|b_t(x-z)|^2dx\,dz\,dt
           \le M^{-1}+ \frac{2e^M}{\pi\tau\lambda}\iint\rho v_+ .
$$

For any fixed $D$ take $\tau$ so large that $|b_t(w)|$ has a positive lower bound for $|w|\le D, |t|\le1/2$. Indeed $\sqrt{4\pi\tau}\,b_t(w)\to\int b>0$ uniformly there by the complex heat kernel. Thus $G_h(x-z)$ on $|x-z|\le D$ is bounded by a fixed multiple of $P_\tau(t)|b_t(x-z)|^2$ on the slab. The contribution outside this distance is at most $C\int_{|w|>D}G_h(w)dw$. Choose $\lambda$ small, $D$ large, then $\tau$ and finally $M$ large. Using $v_+\le\lambda+C1_{A_t}$ on the slab proves (4).

## Frequency measures with little mass on each octave

Work with (1) and call a sequence of measures $\sigma_{n,t}$ diffuse here if its total variation is bounded uniformly in $n,t$ and

$$
 b_n=\sup_{j\ge0}\int_J|\sigma_{n,t}|(I_j)dt\to0,\qquad
 I_j=\{\xi:2^j\le|\xi|<2^{j+1}\}.
$$

Let $R_n\ge1$ be dyadic, let $a_n$ be real with a representation as in (1) supported on $|\xi|<R_n$, and let $d_n$ have such a representation by diffuse measures supported on $|\xi|\ge R_n$. For every fixed continuous $\Phi$ on the bounded range of $a_n$,

$$
                         \iint\rho_n\Phi(a_n)d_n\to0 .                 \tag{6}
$$

It suffices to take a polynomial of fixed degree $k$, by uniform approximation. Its representing measure has bounded variation depending on the polynomial and the original bound, and support within $k R_n$ by convolution. Terms of $d_n$ at $|\xi|\le(2k+2)R_n$ cost $O_k(b_n)$ times that variation bound. Every remaining frequency, after addition of a polynomial frequency, stays in the original octave or one of its two neighbors. For $\alpha>0$ let $m_{n,j}$ be the time measure in [the coefficient count](coefficients.md) for $I_j$ in our present units, using closed endpoints. Outside these exceptional times the wave coefficient costs at most $\alpha$. On the exceptional times use the bound one. The result is at most a fixed constant times

$$
        b_n+\alpha+\sum_{j\ge0}\min(b_n,m_{n,j}) .
$$

Here one may increase the constant by the uniform variation bound and the neighbor multiplicity. By (2) of that count, take $n\to\infty$ at fixed $\alpha$, then $\alpha\downarrow0$. This proves (6), also after any measurable multipliers of modulus at most one on the diffuse measures.

## Removing the high frequencies

First prove the signed implication

$$
 \iint\rho_n(g_n)_+\to0 \quad\Longrightarrow\quad
               \iint\rho_n(G_H*_x g_n)_+\to0 .                       \tag{7}
$$

Take any subsequence. Order the octaves $I_j$ by decreasing
$\int_J|\nu_{n,t}|(I_j)dt$, writing their masses as $b_{n,s}$ in rank order $s\ge1$. Break ties by the index and use zero padding for finite lists. Along a further subsequence each rank converges to $b_s$, with $\sum b_s\le B$. Choose $M_n\to\infty$ sufficiently slowly that $\sum_{s\le M_n}|b_{n,s}-b_s|\to0$. Ranks beyond $M_n$ are diffuse since each has mass at most $B/(M_n+1)$.

Fix $K$. Remove ranks $K<s\le M_n$ and subtract also the scalar $e_n(t)$ equal to the total variation removed at time $t$. The result $g_n^*$ satisfies

$$
             g_n^*\le g_n,\qquad
 \int_J\|g_n-g_n^*\|_\infty dt\le2\sum_{s>K}b_s+o(1).                  \tag{8}
$$

This choice ensures the hypothesis of (7) holds **with zero limiting error** for $g_n^*$ for every fixed $K$. It has bounded variation in the representation (at most $2B$), a part in $|\xi|<1$, at most $K$ named octaves, and a diffuse remainder.

On another subsequence group the named octaves by comparable radii. With finitely many ranks we can take each difference of dyadic indices constant or tending to plus or minus infinity. Include all bounded named octaves in a fixed base $|\xi|<R_0$, $R_0\ge1$ dyadic. For each unbounded group use the upper edge $R_i$ of its highest octave, in increasing order, suppressing $n$ in the notation. Thus $R_{i-1}/R_i\to0$, and the named frequencies in group $i$ have $|\xi|\ge c_i R_i$ for a fixed $c_i>0$. Write $a_i$ for the restriction of $g_n^*$ to $|\xi|<R_i$, interpreted via its measure.

At the largest index $l$ (possibly zero), $g_n^*-a_l$ is diffuse and supported above the cutoff. Apply (6) with $\Phi(z)=z_+$. Then

$$
 \iint\rho_n(a_l)_+^2=\iint\rho_n(a_l)_+g_n^*+o(1)
                 \le 2B\iint\rho_n(g_n^*)_++o(1)\to0.
$$

This gives $\iint\rho_n(a_l)_+\to0$ by Cauchy–Schwarz. Suppose we have reached index $i>0$ with the same property. The Lipschitz bound for $a_i$ is $2B R_i$. By (3) and positivity of the kernel, for every fixed $h>0$,

$$
                       \iint\rho_n(G_{h/R_i}*_x a_i)_+\to0 .
$$

Test the smoothed function against $(a_{i-1})_+$ with weight $\rho_n$. Its frequencies below $R_{i-1}$ change by $o(1)$ in sup norm since $hR_{i-1}/R_i\to0$. Its named frequencies of group $i$ contribute at most $4B^2\exp(-c_i^2h^2/2)$ in the pairing. Its remaining frequencies above the lower cutoff contribute $o(1)$ by (6). Consequently

$$
        \limsup_n\iint\rho_n(a_{i-1})_+^2\le4B^2\exp(-c_i^2h^2/2).
$$

Let $h\to\infty$ and repeat. This is a finite induction at fixed $K$. At the base, (3) gives $\iint\rho_n(G_H*_x a_0)_+\to0$ since $R_0$ is fixed. After convolution by $G_H$ the remainder $g_n^*-a_0$ tends to zero in $L^1_tL^\infty_x$. Indeed the named groups escape to infinity and the diffuse part costs at most $b_n\sum_{j\ge0}\exp(-H^2 4^j/2)$ with $b_n\to0$. This proves the conclusion of (7) for $g_n^*$. By (8) the limsup for $g_n$ is at most $2\sum_{s>K}b_s$. The further extractions for fixed $K$ may be made starting with any subsequence attaining that limsup after the rank limits were fixed. Let $K\to\infty$ to prove (7).

For the forward direction of (2), take a real polynomial $Q$ with $z_+-\epsilon\le Q(z)\le z_+$ on $[-B,B]$. Its composition with $g_n$ has a representation (1) with a bound depending on $Q$. Apply (7) to it. Since $G_H*_x(g_n)_+\le\epsilon+(G_H*_x Q(g_n))_+$, this gives the conclusion by taking $\epsilon\downarrow0$. More generally approximate the desired positive part uniformly from below by a real sequence as in (1). This is possible also for the uniform closure in the statement, by first approximating and then applying a polynomial and subtracting a tolerance.

## From blurred observation back to the wave

We give a separate argument. For each fixed $\alpha,\epsilon>0$ there is $L_0<\infty$ such that outside a time set of measure $\epsilon$ the entire set

$$
 \{\xi:|\int\rho_n(t,x)e^{ix\xi}dx|\ge\alpha\}
$$

is covered by at most $L_0$ intervals of radius one, uniformly in $n$. Indeed by (2) of [the coefficient count](coefficients.md) and Markov, outside that exceptional set at most $k=k(\alpha,\epsilon)$ dyadic octaves above one have a coefficient of modulus at least $\alpha^2/2$. Take a finite one-separated subset of the displayed set. Join two frequencies when their difference has coefficient of modulus at least $\alpha^2/2$. An independent set has size at most $2/\alpha^2$, by taking the norm squared of the sum of the characters phased to have positive means in $L^2(\rho_n(t,x)dx)$. Its lower bound for $N$ terms is $N^2\alpha^2$, and its upper bound is $N+N(N-1)\alpha^2/2$.

A clique has bounded size too. If its diameter is $D\ge1$, partition its interval into eight equal pieces. Each piece has diameter at most $D/8$, so among its pair distances at least the octave containing $D$ is no longer available. Iteration bounds clique size by $8^k$. The finite Ramsey theorem now bounds the original cardinality. A maximal separated subset gives the cover. This argument only needs the elementary Ramsey recursion $R(a,b)\le R(a-1,b)+R(a,b-1)$, obtained by splitting at a vertex into neighbors and nonneighbors.

Suppose $\iint\rho_n(g_n)_+$ stays above a positive constant. For a fixed $\lambda>0$ on a set of times of measure at least $\lambda$, we have

$$
             L_t(0)\ge\lambda,\qquad L_t(z)=\int\rho_n(t,x)(g_n(t,x+z))_+dx .
$$

Approximate the positive part uniformly within $\lambda/16$ by functions with representation (1) and variation bound $B'$ independent of $n$. As a function of $z$, the resulting approximation of $L_t$ has measure equal to the approximating measure multiplied by the wave coefficient. Choose $\alpha$ so small that $\alpha B'<\lambda/16$, and use the cover with $\epsilon=\lambda/2$. Discard the measure off those intervals at a further cost below $\lambda/16$. At the remaining times under consideration, the new approximation changes by at most $2B'c$ from its value at zero whenever

$$
       |z|\le c,\qquad |e^{iz\xi_j}-1|\le c \quad(1\le j\le L_0)
$$

where $\xi_j$ are the interval centers. Fix $c>0$ small enough. Then $L_t(z)\ge\lambda/2$ on that set. Its length is bounded below uniformly. To see this, take two independent uniform points of $[0,c]$ and partition each phase circle into $M$ equal arcs of length at most $c$. The two vectors of arc labels agree with probability at least $M^{-L_0}$ by Cauchy–Schwarz. Their difference then satisfies the conditions and its density is at most $1/c$. Therefore $\int G_H(z)L_t(z)dz$ is bounded below on a time set of measure at least $\lambda/2$. This proves the converse, including uniform approximation as claimed.

As a consequence a vanishing measurement in (2) remains vanishing if $g_n(t,x)$ is replaced by $g_n(t,x+s_n(t))$ for arbitrary uniformly bounded measurable shifts. Indeed the blurred measurement has this property by comparing Gaussian kernels on bounded distances and discarding their uniform tails. Translation preserves the representation bound, so the converse applies.

[Detector guide](README.md) · [Finite checks](../../../checks/moving-line/check_coefficients.py)
