# Independently chosen Fourier patterns in spatial cells

28 December 2026. AI-generated working proof, awaiting independent review. We localize [the moving Fourier measure argument](moving-measures.md) in both velocity and position. This permits different patterns in every spatial cell for arbitrary input spectra. There is still a restriction on the frequency ranges used throughout the trial.

## Observation statement

Use the unit time interval $J$, $u=e^{it\Delta}f$ on the line with unit data, and $\rho=|u|^2$. Fix $B,L,\eta,p>0$, $C\ge1$, $P\ge1$ and a nonnegative integer $m$. Choose **any** $H_1,\ldots,H_m\ge2$, and put

$$
 \mathcal R=[-C,C]\ \cup\
       \bigcup_{j=1}^m \{\xi:H_j^{1/P}\le|\xi|\le H_j\}.               \tag{1}
$$

Suppose on a set of times of measure at least $p$ every lattice cell $Q$ of length $L$ admits a real minorant

$$
  b_{t,Q}(x)=\int_{\mathcal R}e^{ix\xi}d\nu_{t,Q}(\xi),\quad
 \|\nu_{t,Q}\|_{\rm TV}\le B,\quad
 b_{t,Q}\le 1_E(t,\cdot)\ \text{a.e. on } Q,\quad
 \int_Q b_{t,Q}\ge\eta L .
                                                                         \tag{2}
$$

Then $\iint_E\rho\ge c(B,L,\eta,p,C,P,m)>0$. The $H_j$ are common to all cells and times of a trial, but the lower bound is independent of them. They can differ by arbitrarily large factors. Locations of the actual frequencies inside (1), their number, coefficients, phases and all their changes in time and from cell to cell are unrestricted.

For example take a periodic pattern of at most $k$ arcs in each cell, with phase and frequency chosen separately each time and cell. Assume coverage at least $\eta$ per cell and the absolute angular frequencies in $[c_0,C]$ or (1)'s higher ranges, with $c_0>0$. Smoothly taper the arcs from within as in [moving-measures.md](moving-measures.md), then truncate the angle Fourier series at a fixed large harmonic and subtract a small constant dominating the uniform error. This gives (2) with at least half the original lower mean, after changing the constants in (1). Indeed the $H^1$ bound of the tapers controls the sum of the tails by Cauchy–Schwarz. Harmonics through a fixed order $M$ only enlarge the upper endpoints by $M$. Replacing $P$ by $P(1+\log_2 M)$ suffices for those enlarged ranges. In particular all cells can choose any frequencies between $N$ and $N^{100}$ with $N\ge2$. A common period or spatial coherence between cells is unnecessary.

## A comparison for two shrinking averaging radii

Write $G_s$ for the centered spatial Gaussian of standard deviation $s$. Call $v_n(t,x)$ locally representable if, for one smooth compactly supported nonnegative partition of unity $\sum_{a\in\mathbb Z}\chi(x-a)=1$, each $\chi(\cdot-a)v_n(t,\cdot)$ has a Fourier measure as in (2) with common variation bound, **without any support restriction**. In this definition take measurable kernels and real functions. We also admit uniform limits, with bounds allowed to depend on the accuracy. These sequences are uniformly bounded.

Multiplication by any translated smooth compactly supported function now gives a global representation with a uniform variation bound before taking uniform limits. Indeed only boundedly many terms meet its support, and multiplication convolves the measures with a translate-dependent Fourier density of fixed $L^1$ norm. In particular the definition is independent of the partition, and the same reasoning gives measurable representations under measurable choices of the translation. Spatial convolution with any probability kernels independent of $x$ preserves the property. To check this, for each displacement translate the partition together with the function, apply the preceding product argument, then integrate the resulting measures. Taking positive parts also preserves the property by uniform polynomial approximation on a bounded interval and the local product argument.

For sequences $v_n\ge0$ in this class and $s_n\downarrow0$ define

$$
             M_n(s)=\iint (G_s*_x\rho_n)v_n .
$$

If $s_n^A\le t_n\le s_n^{1/A}$ for a fixed $A\ge1$, then

$$
                M_n(s_n)\to0\quad\Longleftrightarrow\quad M_n(t_n)\to0.
                                                                         \tag{3}
$$

The same holds with $s_n\to0$ without monotonicity. This is a comparison of vanishing measurements. Its constants need not be uniform in $A$.

We compare $1/H$ with **every** radius in $[1/H,1/\sqrt H]$ as $H\to\infty$. Finitely many such steps give (3) in both directions.

### Localizing the wave

Use $\widehat f(\xi)=\int e^{-ix\xi}f(x)dx$ and $D=-i\partial_x$. Choose a real smooth nonzero $\psi$ supported in $[-1,1]$ with $\int|\psi|^2=1$ and decompose into the data

$$
           f_c=\psi((D-c)/H)f,\qquad d\mu(c)=dc/H .
$$

Then $\int\|f_c\|^2d\mu=1$ and for $u_c=e^{it\Delta} f_c$,

$$
             \int |u_c|^2d\mu=K_{1/H}*_x \rho,\qquad
 K(x)=2\pi|\check\psi(x)|^2,\quad K_s(x)=s^{-1}K(x/s).                 \tag{4}
$$

Here $\check\psi$ is the inverse Fourier transform with factor $1/(2\pi)$. Apply Plancherel in $c$, or expand the multipliers and integrate their product. $K$ is a probability density positive a.e. since $\check\psi$ is nonzero entire. The vanishing condition at radius $1/H$ is unchanged if $G_{1/H}$ is replaced by $K_{1/H}$. Indeed the function of displacement $z$ given by $\iint\rho(t,x)v(t,x+z/H)$ is bounded and nonnegative. The fixed measures $K(z)dz$ and $G_1(z)dz$ are mutually absolutely continuous.

Fix $r$ with $1/H\le r\le1/\sqrt H$. Use time slabs of length $r^2$, extending the last slab and setting the weight to zero beyond $J$. On each slab centered at $t_0$ undo the Galilean motion of $u_c$ by writing $y=x-2c(t-t_0)$ and removing the carrier. This gives a free wave $U(t-t_0,y)$ of bandwidth $H$, with $\|U(0)\|=\|f_c\|$. The weight in the same frame is denoted by $v^c$. For $a\in\mathbb Z$ set $Q_a=[a,a+1)$ and choose smooth $0\le\zeta_a\le1$ equal to one on $Q_a$, supported in $[a-1,a+2]$, by translation. Use $v^c_a=\zeta_a v^c$.

For this $a$ let $U_a$ have initial datum at the slab midpoint

$$
          \psi_0(D/H)\big(1_{[a-20,a+21]}U(0)\big)
$$

where $\psi_0$ is smooth, equal to one through radius one, supported within radius two. Thus $\sum_a\|U_a(0)\|^2\lesssim\|f_c\|^2$. For every $N$ and uniformly on the slab,

$$
 \sum_a\int_{a-3}^{a+4}|U-U_a|^2\,dy\le C_N H^{-N}\|f_c\|^2 .          \tag{5}
$$

Indeed outside distance $10$, the kernel of $e^{is\Delta}\psi_0(D/H)$ is bounded by $C_j H^{1-j}|y|^{-j}$ for $|s|\le1/(2H)$. Integrate by parts in the phase $H(y\xi-sH\xi^2)$ on the fixed support. Majorize every error by the same tail convolution of $|U(0)|$, then use bounded overlap and Young's inequality. By Cauchy–Schwarz the corresponding sum of $L^1$ errors for squared moduli is rapidly decreasing as well.

### Comparing the measurements

Scale each slab to duration one and space by $1/r$. The weight $v^c_a$ then has a global Fourier representation of uniformly bounded variation, or uniform approximations of this type. Translations and dilations do not affect the bound. The two directions in [the global comparison](moving-measures.md) at standard deviation one apply to each $U_a$. More explicitly, writing $X,Y$ for the two measurements on the original slab in either order, we have

$$
                X\le\epsilon r^2\|U_a(0)\|^2+C_\epsilon Y .           \tag{6}
$$

This uniform additive form follows by normalization and contradiction from the sequential assertion. In the uniform closure case every sequence of selected boxes has approximations with the same bounds at each accuracy.

Sum over $a$, the slabs and $d\mu(c)$. The total additive cost is $O(\epsilon)$. By (5) both measurements can be replaced by those for $U$ at cost $o(1)$ before multiplying by any fixed constant. For the convolution, first cut off spatial displacements exceeding one. Their integrated cost is bounded by a constant times $\int_{|y|>1}G_r(y)dy$ by the input norm sums for the replacements and bounded overlap for the true wave. For the rest (5) applies. Since $1\le\sum_a\zeta_a\lesssim1$, return to physical coordinates and use (4). This proves equivalence of vanishing for $K_{1/H}*\rho$ and $G_r*K_{1/H}*\rho$ tested against $v$.

The latter kernel can be replaced by $G_r$. In coordinates normalized by $r$ the two densities are $G_1*K_b$ and $G_1$ with $0<b=1/(Hr)\le1$. The first densities are uniformly tight, bounded above, and bounded below on any fixed compact set by a positive constant independent of $b$, by integrating the Gaussian against a fixed positive fraction of $K_b$ near zero. The Gaussian itself has these properties. Test against the uniformly bounded nonnegative displacement functions, first on the compact interval and then on its complement. This finishes the proof of (3).

## Removing finitely many frequency ranges

Here is a signed form of the application. Let $g_n$ be a sum over fixed lattice cells of length $L$ of terms $\phi(x-a)b_{n,t,Q}(x)$, where $a$ is the cell center, $\phi$ is a fixed smooth nonnegative cutoff compactly supported inside the model cell, and the real factors have the frequency and norm bounds of (1)–(2). The values $H_j$ may vary with $n$. Then for any fixed $h>0$,

$$
 \iint\rho_n(g_n)_+\to0
   \quad\Longrightarrow\quad
             \iint\rho_n(G_h*_x g_n)_+\to0.                           \tag{7}
$$

In fact the same argument allows a bounded number of overlapping translates at each point, with a fixed bound on the number meeting any unit interval and uniformly smooth cutoffs of bounded support.

We use this consequence of (3). If $w_n$ is real, locally representable, spatially Lipschitz with constant at most $C' H_n$ where $H_n\to\infty$, and $\iint\rho_n(w_n)_+\to0$, then

$$
        \iint\rho_n(G_{h H_n^{-1/P}}*_x w_n)_+\to0                      \tag{8}
$$

for each fixed $h>0$. Indeed at radius $H_n^{-2}$ the change in measuring $(w_n)_+$ is $O(1/H_n)$. Apply (3) between these two radii with a fixed exponent large enough, and use positivity to move the positive part inside the convolution. This application does not require (1).

Pass to subsequences with all bounded $H_j$ absorbed in $C$, and all others tending to infinity, ordered from largest to smallest. Assign each frequency to the first range containing it, including reflection, and keep the bounded base separately. Suppose the first $i-1$ unbounded groups have been removed, leaving $g_n^{(i)}$ including the original cutoffs and all remaining terms. We have

$$
        \iint\rho_n(w_n)_+\to0,\qquad
        w_n=G_{\sigma_n}*_x g_n^{(i)},\qquad \sigma_n\to0,
$$

starting with $\sigma_n=0$ and identity convolution. These functions are uniformly locally representable. Their Lipschitz constants are $O(H_i)$ by the remaining support bounds and the smooth cutoffs. By (8), with a diagonal choice of $h_n\to\infty$ sufficiently slow, we may increase the variance to

$$
                \widetilde\sigma_n^2=\sigma_n^2+h_n^2 H_i^{-2/P}\to0
$$

and retain the vanishing measurement of the positive part.

The $i$th group after this convolution has sup norm $o(1)$. For a displacement inside the integral, replace each translated cutoff by its value at the evaluation point. This costs $O(\widetilde\sigma_n)$ since the sum of absolute differences of cutoffs under displacement $y$ is $O(|y|)$ uniformly. The remaining part has sup norm at most a fixed constant times $B\exp(-h_n^2/2)$ by the Fourier multiplier. Remove that group and proceed with the enlarged variance. This works even when ranges overlap. Only finitely many removals are needed.

At the bounded base the remaining functions are uniformly Lipschitz so the accumulated blur can be dropped with error $o(1)$. Apply the single-scale lemma (3) of [moving-measures.md](moving-measures.md) at fixed scale to get the conclusion for the base. Every removed group vanishes after convolution at fixed $h$. To verify this last assertion first convolve by a Gaussian of standard deviation $H_i^{-1/(2P)}$, using the same cutoff argument, then add the remaining variance. This proves (7) by the subsequence criterion.

To deduce observation, use the measurable selection in [moving-measures.md](moving-measures.md) on each cell, now restricting the measure ball to the closed frequency set (1). Inequalities on a cell use $L^1$ tests there. Choose $0\le\phi\le1$ with missing integral less than $\eta L/(2B)$ in the cell. Set the weight to zero on inactive times. Then $(g_n)_+\le1_E$, and the means of $g_n$ on active cells are at least $\eta/2$. As in the global proof a fixed Gaussian of sufficiently large standard deviation gives a positive lower bound throughout every active slice. This contradicts (7) on any escaping sequence.

### A small tail is allowed

For fixed $h>0$ the conclusion (7) is unchanged if, for every $\epsilon>0$, one can achieve (1) up to discarded variation $e_{n,t,Q}$ with

$$
        \iint (G_h*_x\rho_n)(t,x)\sum_Q \phi(x-a)e_{n,t,Q}\,dx\,dt
                   \le\epsilon+o(1).                                 \tag{9}
$$

The parameters in (1) may now depend on $\epsilon$. Start with uniformly bounded variation $B$ on each cell. After discarding all frequencies outside (1), subtract also the scalar $e_{n,t,Q}$ in each local factor. The new tapered function lies below the old one, so the hypothesis of (7) is retained without error. Its difference from the old one after convolution costs at most twice (9) in integrated absolute value. Take the trial limit at fixed $\epsilon$ and then let $\epsilon$ tend to zero. This applies in particular when the variation lost is uniformly small in each cell.

## What remains

The comparison (3) does not by itself reach a fixed positive radius from arbitrarily small ones. A sequence of cellwise minorants could distribute its variation across increasingly many ranges whose endpoints grow faster than every fixed power of the preceding endpoints. Even a bounded local Fourier representation with the required positive mean is an additional assumption for a general measurable detector.

[Detector guide](README.md) · [Localized coefficient count](cell-coefficients.md) · [Checks](../../../checks/moving-line/check_cell_scales.py)
