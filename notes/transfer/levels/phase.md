# Phase choice in a putative failure of (V)

Working record. No deterministic failure has been found. The following estimate rules out a broad random-phase search even when the detector is optimized after all the phases are revealed.

## A global formulation

On a time slab of length one, set

$$
W(u)(t,x)=\tfrac12\int_{-1}^1 |u(t,x+h)|^2\,dh,\qquad
 F_K(u)=\int (W(u)-K|u|^2)_+\,dt\,dx .
$$

The functional is exactly the supremum over all measurable $E$ of the signed difference of the two measurements. For unit inputs $0\le F_K\le1$. A global version of (V) asks if $\sup F_K\to0$ as $K\to\infty$, for unit free waves on the centered slab. This is equivalent to the local version.

For local to global take compact Fourier support and choose any $H$ beyond the threshold with support radius at most $P=\sqrt H$. For $v(t,y)=\sqrt P\, u(Ht,Py)$, sum the local estimate over all translated unit cells in $y$. The $p_*$ weights sum to a fixed constant by bounded overlap of the translated decaying weights and spatial Plancherel. Transforming back gives the global inequality on arbitrary masks. Compact support can be removed by $L^2$ approximation and unitarity, with the constants fixed.

For the reverse (fixed-cut localization suggested by the primary collaborator), in original local variables write $g=u(0)$. Fix smooth $a$ supported in $[-10,10]$ and equal to one on $[-8,8]$, and smooth $\psi$ supported in $[-2,2]$ and equal to one on $[-1,1]$. Replace $g$ by $g'=\psi(D/H)(ag)$. Then $\|g'\|^2\lesssim p_*$ by the local Bessel bound. Indeed at time zero for every unit interval centered at $j$, $\|g\|_{L^2(I_j)}\lesssim(1+|j|)^{30}\sqrt{p_*}$. In the whole shifted range $|y|\le 2,\ |t|\le1/(2H)$, the error is $e^{-itD^2}\psi(D/H)((1-a)g)$. Its kernel for $|z|\ge6$ is

$$
(H/2\pi)\int e^{iH(z\xi-tH\xi^2)}\psi(\xi)\,d\xi
       =O_M(H^{1-M}|z|^{-M}),
$$

since $|z-2tH\xi|\ge |z|-2$. Repeated integration by parts gives the estimate because the second derivative of the phase inside parentheses is bounded and higher ones vanish. Summing the unit-interval bounds therefore makes the error $O_M(H^{1-M}\sqrt{p_*})$ for arbitrary $M>32$. Undoing the scale on the truncated wave, apply the homogeneous global inequality with tolerance $\varepsilon'$ and constant $K_{\varepsilon'}$, then restore the error by the squared triangle inequality on both sides. Choose $\varepsilon'$ small in terms of the desired $\varepsilon$, and finally $H_0$ large enough to absorb $O_M((1+K_{\varepsilon'})H^{2-2M})$. This proves the uniform local estimate.

## Uniform phase estimate

In the actual local test $Q$ from Section 8 normalize $p_*=1$. Split the datum into groups $G$ of consecutive unit bins of total width at most $P$, and write $p_G=\sum_{j\in G}p_j$. Let

$$
u_\theta=\sum_G e^{i\theta_G}u_G,\quad
 X=\sum_G |u_G|^2,\quad W(v)=\frac P2\int_{-1/P}^{1/P}|v(t,y+h)|^2\,dh,\quad
 Y=\sum_G W(u_G).
$$

For independent uniform circle phases, any $\alpha>0$ admits $K_\alpha<\infty$, independent of the configuration, such that

$$
\Pr\{\sup_{E\subset Q} \int_E [ W(u_\theta)-K_\alpha|u_\theta|^2]\,dm>\alpha\}
 \ \le\ C_\alpha\max_G p_G .
$$

The supremum includes data-dependent masks, and the blocks may have arbitrarily high peaks.

To prove it, first $\int_Q X+\int_Q Y\lesssim1$ by the local Bessel estimate. Also for each $\gamma>0$ some $A_\gamma$ gives

$$
\int_E Y\le \gamma + A_\gamma\int_E X\quad (E\subset Q).
$$

Indeed at each time and for each block demodulate and rescale space by $P$. The spectrum now has bounded diameter. On each unit cell of this coordinate divide by the square root of the $(1+|x|^2)^{-100}$-weighted squared norm centered on the cell. The normalized inputs are locally bounded entire functions with any compact complex bounds uniform, by smooth reproduction and Cauchy–Schwarz. On a set where the original squared integral tends to zero, so does the averaged shifted integral. If the sets have measure bounded below, this follows by analytic uniqueness on taking subsequences and weak-star limits of their indicators. Otherwise it follows from the uniform bound on the enlarged cell. This gives the epsilon-with-cost inequality by contradiction on the normalized cell. On summing back over cells meeting the scaled $Q$, over the blocks and over time, the normalization weights times cell lengths have bounded sum by the local Bessel estimate, including its polynomial bound on distant unit windows. This proves the claim.

For each point with $X>0$, the variable $u_\theta/\sqrt X$ is a sum of independent circle variables with squared coefficients summing to one. Uniformly in these coefficients its probability of modulus at most $r$ tends to zero as $r\downarrow0$. Indeed along any contrary sequence either a coefficient stays bounded below and conditioning on the rest gives an arc of length $O(r)$, or the largest coefficient tends to zero and the law tends to the isotropic nondegenerate Gaussian by the bounded triangular-array central limit theorem. Write this small probability bound as $\rho(r)$. Also $\mathbb E W(u_\theta)=Y$ and $\mathbb E W(u_\theta)^2\le2Y^2$ by the circle fourth moment and Minkowski.

For $F_K=\int_Q (W(u_\theta)-K|u_\theta|^2)_+\,dm$, the region $Y>2A_\gamma X$ costs at most $2\gamma$ in expectation by the deterministic inequality. Elsewhere the part $|u_\theta|\le r\sqrt X$ costs $O(\rho(r)^{1/2})$ by Cauchy–Schwarz. On the rest positivity requires $W(u_\theta)> Kr^2Y/(2A_\gamma)$, hence its cost is $O(A_\gamma/(Kr^2))$. Choosing $\gamma,r$ small and then $K$ large gives $\mathbb E F_K<\alpha/2$.

For any two phase vectors, the local Bessel inequality bounds the difference of the fields in $L^2(dm)$, including all indicated spatial shifts, by
$C(\sum p_G|e^{i\theta_G}-e^{i\theta'_G}|^2)^{1/2}$.
Thus $F_K$ is $C(1+K)\sqrt{\max p_G}$-Lipschitz in the Euclidean angular metric. The Poincare inequality on the product torus (Fourier expansion) bounds its variance by the squared Lipschitz constant. Chebyshev proves the probability estimate.

This excludes a diffuse configuration with independent phases as a typical counterexample, whatever the line geometry. It does not exclude an exceptional deterministic alignment of the phases.

## Heisenberg shifts and a Hilbert–Schmidt estimate

Let $g$ be a unit datum with spectrum in $[-N,N]$, $u=U(t)g$, $E$ any finite-area measurable subset of $[-1/2,1/2]\times\mathbb R$, and $B=\int U(-t)1_{E_t}U(t)\,dt$ as a bounded positive operator. For $z=(a,b)$ put $V_zg=e^{ibx}g(x-a)$, and let $\Gamma_r$ be centered planar Gaussian with covariance $r^2 I$. Use

$$
B_r=\int V_z^* B V_z\,d\Gamma_r(z),\qquad
 \rho_r=\int |V_zg\rangle\langle V_zg|\,d\Gamma_r(z),\qquad
 M_r=\langle g,B_rg\rangle.
$$

Free propagation shifts the intensity by $a+2bt$. Thus $B_r$ replaces $1_E$ by its spatial convolution with the Gaussian of variance $r^2(1+4t^2)$. For $r$ dyadic, or any fixed geometric grid,

$$
\sum_{r>0}r^{-1}\|B_r-B\|_{HS}^2\lesssim |E|.
$$

Indeed the Fourier-space kernel at $(\xi,\eta)$ is a constant times the time transform at $\eta^2-\xi^2$ of

$$
(e^{-r^2(\xi-\eta)^2(1+4t^2)/2}-1)\widehat{1_{E_t}}(\xi-\eta).
$$

The Jacobian from $(\xi,\eta)$ to the differences of frequencies and squares is $2|\xi-\eta|$. The assertion follows by time Plancherel at fixed frequency difference $h$ and $\sum_r r^{-1}\min(1,r^4 h^4)\lesssim |h|$. The kernel identity first follows for Schwartz tests by Fubini, hence also identifies the HS operator.

For $\rho_r$ let $G=\pi^{-1/4}e^{-x^2/2}$, and $\mu_g(dz)=|\langle g,V_zG\rangle|^2 dz/(2\pi)$, a probability by Plancherel. For $0<r\le1$,

$$
\|\rho_r\|_{HS}^2\lesssim
 \iint \exp(-c r^2 |z-z'|^2)\,d\mu_g(z)d\mu_g(z').
$$

Here is a proof with all Fourier integrals for probabilities unnormalized. The left side is $(4\pi r^2)^{-1}\int e^{-|w|^2/(4r^2)}|\langle g,V_wg\rangle|^2\,dw$ by expanding the trace, composing Weyl translates and subtracting independent Gaussians. At $w=(s,h)$,

$$
\left|\int e^{i(bs-ah)}\,d\mu_g(a,b)\right|^2
  =e^{-(s^2+h^2)/2}|\langle g,V_wg\rangle|^2.
$$

Integrating first in $b$ enforces the difference $s$ between the two spatial coordinates, then the Fourier integral of the product of translated Gaussians gives the displayed factor. For $r\le1/2$ the extra exponential is absorbed by the Gaussian in $w$ at the cost of enlarging its variance by a fixed factor. Inverting that Gaussian gives the estimate. For larger $r$, the purity is nonincreasing by the Gaussian semigroup and convexity of the HS norm, so adjust the absolute $c$.

The semigroup also gives $M_{\sqrt2 r}-M_r=\operatorname{tr}((B_r-B)\rho_r)$. For $a\le1$ in the grid of ratio $\sqrt2$, Cauchy–Schwarz thus yields

$$
|M_1-M_a|^2\lesssim |E|\sum_{a\le r<1} r
 \iint e^{-c r^2 |z-z'|^2}\,d\mu_g(z)d\mu_g(z').
$$

If $M_0\to0$, then $M_{L/N}\to0$ for every fixed $L$, uniformly if $L$ stays bounded. At each time dilate space by $N$, use the bounded bandwidth analytic argument for bounded shifts as above and discard Gaussian tails by unitarity. Meanwhile $M_1$ dominates an absolute constant times the average measurement on the unit interval of shifts, by the lower bound for the Gaussian density. Consequently for $|E|\lesssim N$, an obstruction requires

$$
\lim_{L\to\infty}\limsup_N \ N \sum_{L/N\le r<1} r
   \iint e^{-c r^2 |z-z'|^2}\,d\mu_g(z)d\mu_g(z')>0
$$

on a subsequence. In particular any bound $\mu_g^{\otimes 2}\{|z-z'|\le h\}\le C(h/N)^\beta$ for $1\le h\le N$ with fixed $\beta>1$ rules out a failure, since dyadic Gaussian tails and then a geometric sum bound the displayed expression by $O_\beta(L^{1-\beta})$.

This estimate has a genuine critical regime. A one-dimensional regular law gives $r\|\rho_r\|_{HS}^2$ of order $1/N$ per scale. The estimate alone is weaker there than an area hypothesis of the form $|E|\int D^2\lesssim1$ combined with a stopped sum. In fact the untruncated sum of the Gaussian potentials is comparable, up to constants, to the regularized inverse-distance energy, the familiar intersection scale. The new proof identifies how a mask consumes HS norm over the different resolutions but does not prevent simultaneous loss at many of them.

The same expectation estimate and Markov give $\Pr(F_K>\alpha)\to0$ as $K\to\infty$, even for nondiffuse packet arrays. The variance estimate is preferable at a fixed $K_\alpha$ when the individual packet weights are small.

## Coherent arithmetic arrays

The independent proof in [chirp.tex](chirp.tex) treats all fixed nonzero Schwartz coefficient shapes $F(n/N)$, arbitrary period and arbitrary quadratic chirp, including broad-envelope realizations on the line. It obtains the positive-part test with translation averaging after taking positive parts, which is stronger than the global form of (V). Poisson summation turns the intensity into a two-dimensional lattice series. In the compact regime a small physical time average becomes shear of the lattice. The transformed theta distribution either has dense translation support, in which case almost every torus character precludes an atom at zero, or a vertical vector, in which case persistent zeros are preserved by the allowed spatial translations. A reduced-fraction estimate controls the vertical character and the cusp. This rules out smooth coherent arithmetic envelopes as a source of a disproof, but has no uniformity when the coefficient shape itself varies arbitrarily.

## A deterministic obstruction to the unlocalized HS estimate

Take integers $m\to\infty$, $B=m^4$, $N=B^m$, $D=B(1-1/m)$, and $t_i=(i-1/2)/m-1/2$ for $1\le i\le m$. For a digit vector $0\le d_i<D$ use

$$
k=\sum_i d_i B^{m-i},\qquad a_k=-2\sum_i t_i d_i B^{m-i}.
$$

There are $M=D^m\asymp N$ carriers. The graph $k\mapsto a_k$ is uniformly Lipschitz. If the first digit differing is $i$, of difference $h\ge1$, and $r=B^{m-i}$, then $k-l=hr+O((1-1/m)r)$, hence $|k-l|\ge r/m$. Moreover

$$
X_k(t)-X_l(t)=2(t-t_i)(k-l)+O(r/m),\qquad X_k(t)=a_k+2kt,
$$

by summing $(B/m)\sum_{j\ge1}j B^{-j}$. Taking $t=0$ proves the claim.

Use arbitrary phases in the unit input $M^{-1/2}\sum c_k e^{ikx}g(x-a_k)$, $|c_k|=1$, with unit Schwartz $g$ spectrally supported in $(-1/10,1/10)$. Put
$D_*(t,x)=M^{-1}\sum_k (1+|x-X_k(t)|^2)^{-10}$.
On the unit slab $J=[-1/2,1/2]$, the translated intensity $W$ above is at most $CD_*$ by the local Bessel bound. At each time take $i$ with $|t-t_i|\le 1/(2m)$. For each prefix before digit $i$, all the projected centers are in one interval of length $O(B^{m-i+1}/m)$ by the same sum. Enlarging by any fixed radius $R$, the union has length $O(N/m+RN/B)$. Its complement carries $O(R^{-19})$ of $D_*$, hence also of $W$. This gives arbitrarily high mass in relative length $O_R(1/m)$ in an ambient cell of length $O(N)$.

For $T_\gamma=\{t\in J: |t-t_i|\ge\gamma/m\ \forall i\}$, $0<\gamma<1/10$,

$$
\int_{T_\gamma}\int D_*^2\lesssim_\gamma m/N,
 \qquad \int_J\int D_*^2\asymp (\log N)/N .
$$

For the first estimate each distinct pair costs at most $C/|k-l|$ before normalization by $M^2$, integrating the two envelopes in $x$ and then $t$. For $h=1$ the sum for fixed prefix and neighboring digits is bounded by the full integer sum $\sum_{0\le a,b<r}(r+a-b)^{-1}\lesssim r$. For $2\le h\le C/\gamma$ use $|k-l|\gtrsim hr$ with at most $r^2$ choices of tails. The number of prefixes and first digits for each fixed $h$ is at most $B^i$, hence the cost is $O_\gamma(N)$ per $i$. For $h>C/\gamma$ on the retained times the separation is $\gtrsim \gamma h r/m$, giving the extra factor $(1+\gamma h r/m)^{-5}$ by integration of the tail. The sum in $h$ weighted by $1/h$ is bounded for $r\ge B$, and costs $O_\gamma(\log(2m))$ for $r=1$, which occurs just once. This proves the first bound. For the second upper bound sum the unrestricted pair estimate over all integers. For the lower bound use central digits $m/4\le i\le 3m/4$ and $10\le h\le D/2$. Both centers coincide at a time within $O(1/(mh))$ of $t_i$, so the pair costs $\gtrsim1/(hr)$. For each $i,h$ there are $\gtrsim Nr$ pairs since $D^j\gtrsim B^j$ for $0\le j\le m$. Sum over $h,i$.

Consequently any common test event with $\int_E W\ge\alpha>0$ has area at least $c_\alpha N/m$, by removing times outside $T_\gamma$ for sufficiently small fixed $\gamma$, using $\int W(t)=1$, then Cauchy–Schwarz. Yet the Husimi purity above is at least $c/(rN)$ for $N^{-1}\le r\le1$. Indeed the Husimi law has a fixed positive mass in a bounded neighborhood of the graph, by the Schwartz decay of the individual transforms and summable overlap in modulation (apply Cauchy–Schwarz with weights $\langle p-k\rangle^{-2}$). Cover that neighborhood by $O(Nr)$ balls of radius $C/r$ using the graph bound. Cauchy–Schwarz on a subordinate partition gives the stated lower bound for the Gaussian pair integral, and the actual purity has the same lower bound by the Fourier identity, since the extra Gaussian factor is at most one. Thus even for a uniform Lipschitz graph

$$
|E|\sum_{A/N\le r<1} r\|\rho_r\|_{HS}^2\gtrsim_\alpha \log B
$$

for every fixed $A$ and sufficiently large $m$. This is an obstruction to the raw HS proof, not a disproof of (V). Rare angular intervals omitted in $T_\gamma$ account for the loss.

## Why the digit arrays satisfy (V)

Apply the single-level theorem in [onelevel.tex](onelevel.tex) with the partition supported in $(-4/5,4/5)$, hence equal to one on $[-1/10,1/10]$. Then $D\asymp D_*$ uniformly, since convolving the polynomial weight with the fixed initial packet intensity preserves comparability. Given a tolerance, discard the complement of $T_\gamma$ for small fixed $\gamma$, then the complement of the projected intervals enlarged by a sufficiently large fixed $R$. Their total $W$-cost is small as proved above. On these intervals $D<c m/N$ costs $O_R(c)$ since their total area is $O_R(N/m)$, while on $T_\gamma$ the range $D>Cm/N$ costs $O_\gamma(1/C)$ by the second moment. Thus only boundedly many dyadic levels remain after tolerable losses. The single-level theorem yields (V), uniformly in all packet phases.

## Counterexample to the arbitrary weighted cone estimate

For integer $n\to\infty$, $Q=n^2+10$, $a=1/2$, $\nu_j=2\pi Q^j$, put

$$
F(z)=\prod_{j=1}^n(1+a e^{-i\nu_j z}),\qquad
 b(t)=\max_{0\le k\le n}\prod_{j\le k}|1+a e^{-i\nu_jt}|.
$$

For $|s|\le Br$ the ratio of each low factor at $t+s-ir$ to its modulus at $t$ is at most $\exp(C_B\nu_j r)$ when $\nu_jr\le1$, and the product of the higher factors costs at most $\exp(a\sum_{\nu_j r>1}e^{-\nu_j r})$. Both exponents are bounded. Thus the required cone estimate holds at every height with constants independent of $n$.

For uniform $t\in[0,1]$ the variables $\log|1+a e^{-i\nu_j t}|$ differ from independent copies of $X=\log|1+a e^{2\pi i U}|$, $U$ uniform on $[0,1]$, by at most $C/Q$ in a coupling: retain the first base-$Q$ digit of each $Q^jt\bmod1$, replace subsequent digits by independent uniforms, and use Lipschitz continuity. The variable $X$ is bounded, has mean zero by the power series of the logarithm, and has strictly positive variance. The central limit theorem and $n/Q=o(1)$ give $|E_n|\ge c>0$ for $E_n=\{t:\log |F(t)|\le-\sqrt n\}$. There $|F(t)|\le e^{-\sqrt n} b(t)$ and a maximizing prefix has length $k<n$. Put $d=\nu_{k+1}$. On $1/d\le r\le2/d$, the product of the other factors has modulus comparable to $b(t)$: earlier logarithms change by $O(\sum_{j\le k}\nu_j/d)=O(1/Q)$ and later logarithms cost $O(\sum_{l\ge1}e^{-Q^l})$. The logarithmic derivative term of index $k+1$ has modulus at least $a e^{-2}d/(1+a)$, and the remaining terms cost $O(d/Q+d\sum_{l\ge1}Q^l e^{-Q^l})$. Hence $|F'(t-ir)|\gtrsim d b(t)$ on this interval and

$$
\int_{E_n}\int_0^4 r|F'(t-ir)|^2/b(t)^2\,dr\,dt\gtrsim1.
$$

The failure persists for the full set $E=[0,1]$ and continuous positive weights, by using $\max(b(t),e^{\sqrt n}|F(t)|)$, which coincides with $b$ on $E_n$. This does not realize a Schrödinger wave with the required self-normalization.
