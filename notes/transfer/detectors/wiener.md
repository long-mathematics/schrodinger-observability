# A Fourier minorant criterion without a bound on the number of periods

Use the line waves and the separated arithmetic trees of [combs.md](combs.md), equation (1). The labels may be consecutive and repetitions of differences are unrestricted. We retain the hypothesis $G\ge AM b^2$ on each true split. Individual envelopes have Fourier radius one. Use $J=[-1/2,1/2]$, a unit lattice of cells $Q_a=a+[-1/2,1/2)$, and unit data.

## Statement

Fix $B<\infty$, $\eta>0$. Call a cell at a given time admissible for a measurable detector $E$ if on that cell there is a real function

$$
g(y)=\int_{\mathbb R}e^{i\lambda y}\,d\nu(\lambda),\qquad
       \|\nu\|_{\rm TV}\le B,\qquad
       g(y)\le 1_E(t,a+y)\ \text{a.e.},\qquad
       \int_{-1/2}^{1/2}g(y)\,dy\ge\eta.                       \tag{1}
$$

The measure may be complex. Its variation, not its support size or diameter, is bounded. Negative values of the minorant are permitted. The measure can be chosen separately at every time and cell. Only the mask needs to be measurable.

On any sequence for which $\int_E|u|^2\to0$, the **outer measure** of the admissible cells under the probability $D(t,x)\,dx\,dt/\int w$ tends to zero, where $D,w$ are defined in section 3 of [combs.md](combs.md). The cells here are pairs $(t,x)$ with $x\in Q_a$. Thus if every cell at almost every time is admissible, the measured energy has a uniform positive lower bound depending only on $B,\eta$ and the fixed tree constants.

For example, a sum of arbitrarily many cosines with unrelated real frequencies, plus a positive constant, is allowed subject to (1). Taking its positive set gives a detector whenever the sum is bounded above by one and has the stated positive mean. This criterion does not impose a fixed number of generating frequencies as in (2) of [combs.md](combs.md). The positive mean and the uniform variation bound are essential hypotheses of this argument.

## A local consequence of the finite-parameter proof

For weights satisfying (2) of [combs.md](combs.md) with fixed parameters on every cell, put

$$
L(t,x)=\int_{-1/2}^{1/2}g(t,a,y)|u(t,a+y)|^2\,dy,\qquad x\in Q_a.
$$

Then, uniformly also over measurable weights in that class,

$$
\lim_{\delta\downarrow0}\sup_{u,g}
             {\mathbb P}\{L/D\le\delta\}=0.                       \tag{2}
$$

Here and below $\mathbb P$ is the probability in the statement. We supply the change to the proof of (3) of that note. Suppose the bad event has probability at least $\beta>0$ along a sequence. Instead of using a lower bound on $Z$ on a positive fraction of the slab, use

$$
Z_R=D^{-1}\sum_k\int_{-R}^R|u_k(t,x+y)|^2\,dy
$$

for sufficiently large fixed $R$. In fact $D\le C w*\sum_k|u_k(t)|^2$ by the reverse smooth evolution on each unit frequency band in its moving frame. This follows from a uniformly Schwartz inverse kernel on the bounded time slab, Cauchy–Schwarz and polynomial moderation. The part of the convolution from $|y|>R$ has integrated mass $O(R^{-19})$, by unitarity. Hence for some $c>0$, $\mathbb P\{Z_R<c\}<\beta/4$. The upper bound on $Z_R$ depends only on $R$.

Choose the thresholds in section 4 of that note with the sum of the exceptional probabilities less than $\beta/4$, and choose the points in the bad event. This gives (16) there. The marked splits and the reduction to (19) are identical. In section 5 require the selected normalized central band to have a nonzero local integral on $[-R,R]$ instead of $[-1,1]$. That still gives $v_0\ne0$, while the distribution vanishes on the same open interval from (19). The uniqueness argument is unchanged. This proves (2).

## Two simultaneous bounds

At a base point $(t,x)$ set

$$
d\mu(y)=D(t,x)^{-1}|u(t,a+y)|^2\,dy,\qquad a\text{ the center of the cell of }x.
$$

Its mass on the unit cell is bounded by (9) of [combs.md](combs.md). With the positive bandlimited $\chi$ of [ap-select.md](../progressions/ap-select.md), put $d\mu_\chi(y)=\chi(a+y-x)d\mu(y)$ on the whole real line. Uniformly over the trials,

$$
\mathbb E\|\widehat{\mu_\chi}\|_{L^4(\mathbb R)}^4\le C .     \tag{3}
$$

Indeed low offsets are bounded by (9). At high offsets the root correlation has fourth power divided by $D^3$ bounded by the sum over splitting nodes of $m_I^{-3}|e_I|^4$. To see this, at each split the inherited and the new supports are disjoint, and for the inherited sum use Jensen with weights $m_i/m_I$. Leaves have no high offsets. Integrate using the unweighted source bound in [ap-source.md](../progressions/ap-source.md). The shift from $x$ to $a$ changes only the phase of the transform. This proves (3).

Fix a real $C^\infty$ function $0\le\phi\le1$ supported in the open unit cell with $B\int_{-1/2}^{1/2}(1-\phi)<\eta/8$. Fix a nonnegative smooth function $0\le\Psi\le1$ that vanishes through $\eta/4$ and is one from $\eta/2$ on. For each integer $m\ge1$ consider tests

$$
p(y)=\phi(y)\Psi(P(y)),\quad
  P(y)=\Re\sum_{j=1}^m b_j e^{2\pi i k_j y},\quad
  k_j\in\mathbb Z,\quad \sum_j |b_j|\le B',
       \qquad \int_{-1/2}^{1/2}p\ge \eta/(4B') ,                  \tag{4}
$$

where $B'\ge \max(1,B)$ will be fixed below. These tests obey the finite-parameter hypothesis uniformly at fixed $m$. The function of $m$ angles obtained by inserting the angles for $2\pi k_jy$ has uniformly bounded derivatives of each order. Repeated integration by parts on the $m$-torus gives uniform absolute coefficient sums and vanishing tails for the required series.

We may enforce (2) even with the infimum of $\int p\,d\mu$ over the family (4). For each integer tuple use a countable dense set in the compact set of admissible coefficient vectors, ignoring empty sets. The infimum is unchanged by continuity. For the countable list choose the first test within a fixed small tolerance of the infimum of the **unnormalized** measured integral on each cell. To keep the error proportional to the denominator at every $x$ in the cell take tolerance $\delta D(t,a)$. Spatial moderation gives $D(t,a)\asymp D(t,x)$ there. This is a measurable selection, so (2) applies. If the family is empty no lower bound is required.

Suppose now the conclusion fails with outer probability at least $\beta>0$. The normalized integral of $1_E(t,a+y)$ against $\mu$ on the cell tends to zero in probability by integration in the base point. By (3) we can also demand $\|\widehat{\mu_\chi}\|_4\le C_\beta$ except on an event of probability less than $\beta/4$. For each $m$ impose a lower bound $c_m>0$ for all (4), at cost in probability less than $2^{-m}\beta/4$, using (2). This permits a sequence of admissible base points on which all the bounds hold and the normalized observed integral goes to zero. Indeed a set with outer probability at least $\beta$ cannot be covered by the union of the measurable exceptions just specified. We work at these points only.

## The limit of the largest harmonics

For the selected minorant $g_n$ let $h_n=\phi g_n$, extended periodically from the unit cell. Its Fourier coefficients satisfy

$$
\sum_{k\in\mathbb Z}|\widehat h_n(k)|
   \le B\sup_{\lambda\in\mathbb R}
                   \sum_{k\in\mathbb Z}|\widehat\phi(2\pi k-\lambda)|\le B'
$$

for a fixed $B'$ as promised, by Schwartz decay. Here the hat of $\phi$ uses angular frequencies on the real line. List the coefficients $b_{j,n}$ by decreasing modulus, with their integer frequencies $k_{j,n}$, padding finite lists by zeros. Pass to a subsequence on which $b_{j,n}\to b_j$ for every $j$. Then

$$
\sum_j|b_j|\le B',\qquad
 \left(\sum_{j>M}|b_{j,n}|^{4/3}\right)^{3/4}
                        \le B'(1+M)^{-1/4}.                       \tag{5}
$$

The second bound follows by using $\max_{j>M}|b_{j,n}|\le B'/(1+M)$ on one third of the power. Write $P_{m,n}$ for the real part of the first $m$ terms. It is bounded by $B'$. Since $h_n$ is real, the error in cell $L^2$ is at most $B'/\sqrt{1+m}$ by Parseval. Also
$\int\phi h_n=\int\phi^2g_n\ge\eta-2B\int(1-\phi)>3\eta/4$.
By the strict margin, fix $m$ so large that for all $n$,

$$
\int\phi P_{m,n}\ge 3\eta/4,\qquad \sum_{j>m}|b_j|<\eta/16 .
$$

Thus $p_n=\phi\Psi(P_{m,n})$ is an admissible test in (4), by integrating $\phi P_{m,n}\le(\eta/2)\phi+B' p_n$. In particular $\int p_n\,d\mu_n\ge c_m>0$.

Fix any $M\ge m$. On the support where $p_n>0$ we have $P_{M,n}\ge\eta/8$ for all sufficiently large $n$, because the sum of the moduli of the finitely many intervening coefficients converges to at most $\eta/16$. On the other hand

$$
\left|\int p_n(h_n-P_{M,n})\,d\mu_n\right|
                \le C_{m,\beta,B',\phi,\Psi}(1+M)^{-1/4}.           \tag{6}
$$

Here is the point that permits frequencies of arbitrary magnitude. Put $q_n(y)=p_n(y)/\chi(a_n+y-x_n)$ with its compactly supported extension by zero. Its Fourier transform has uniformly bounded $L^1$ norm at fixed $m$, since the smooth cutoff divided by the translated positive $\chi$ is uniformly smooth and the torus Fourier series above is absolutely summable. More precisely, for a fixed smooth compactly supported cutoff $\zeta=1$ on the unit cell,

$$
\left\|\sum_k d_k\widehat\zeta(\cdot-2\pi k)\right\|_{4/3}
                       \le C_\zeta\|d\|_{\ell^{4/3}} .
$$

Apply discrete Young on translates of a fundamental interval followed by integration there. The periodized absolute Schwartz tails have bounded sum. Convolving this result with $\widehat q_n$ bounds the $L^{4/3}$ norm of the Fourier transform of $q_n(h_n-P_{M,n})$ by (5) times a constant depending on the fixed $m$. Taking real parts costs at most a reflection and an average. Fourier duality with (3) at the selected points proves (6).

Inside the unit cell $h_n\le1_E(t_n,a_n+\cdot)$, even when $g_n$ is negative. Therefore

$$
\frac{\eta}{8} c_m
 \le \limsup_n\int p_n P_{M,n}\,d\mu_n
 \le C_{m,\beta,B',\phi,\Psi}(1+M)^{-1/4}.
$$

Let $M\to\infty$, keeping $m$ **fixed**. This is impossible. In particular no quantitative estimate of the dependence of the finite-parameter theorem on $m$ is needed.

The uniform bound on the variation of the representing measure in (1) is a restriction. The proof does not construct such minorants for arbitrary measurable detectors. For instance the positive set of a continuous minorant contains an interval, whereas a closed set of positive measure with empty interior need not contain any interval even up to a null set.

[Detector guide](README.md)
