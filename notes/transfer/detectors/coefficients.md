# How many spatial frequency scales can carry a large coefficient?

28 December 2026. AI-generated working proof, awaiting independent review. The estimate here applies to arbitrary line data and to **any fixed positive** coefficient threshold. It uses two entropy lemmas from [the near-invariance argument](../../../checks/moving-line/all-stripes.md). The application to observation in [moving-measures.md](moving-measures.md) still requires a hypothesis on the detector.

## Statement

Write $e(z)=\exp(2\pi iz)$, use the spatial characters $e(x\xi)$ and let $U(t)$ have multiplier $e(-t\xi^2)$. For $\|f\|_{L^2(\mathbb R)}=1$, $0<\alpha\le1$ and dyadic $R\ge1$ set

$$
 A(t,r)=\int |U(t)f(x)|^2 e(rx)\,dx,\qquad
 m_R=\left|\left\{t\in[0,1]:\max_{R\le r\le2R}|A(t,r)|\ge\alpha\right\}\right|.
$$

Then

$$
 \boxed{\#\{R:m_R\ge m\}\le C_\alpha\log^2(2/m)\qquad (0<m\le1).}       \tag{1}
$$

In particular

$$
 \sum_R\min(m,m_R)\le C'_\alpha m\log^2(2/m) .                        \tag{2}
$$

Indeed integrate (1) from zero to $m$. The constants can be very large as $\alpha$ decreases. All the frequencies on an octave can be tested at once. The significant octaves may drift to infinity with the datum.

The same conclusions hold for the multiplier $\exp(-it\xi^2)$ in the characters $\exp(ix\xi)$ on any fixed bounded time interval, with adjusted constants and $m$ bounded by its length. This follows by changing units, translating time by unitary propagation, and using finitely many unit intervals. Each resulting octave intersects at most a fixed number of the original octaves, and the finitely many below frequency one are harmless. In (1)–(2) for an interval of length $T$ one may use $\log(2T/m)$.

## Extracting almost commuting pairs

Put $[x,y]=x_1y_2-x_2y_1$. We use the following elementary selection fact. For a probability law of unitary operators $B_x$ with $\langle B_x f,f\rangle\ge\alpha$ real, and any $\beta>0$, there is a set of probability at least $\kappa(\alpha,\beta)>0$ such that under its conditional law the following holds. For two independent samples $x,y$, put $v_x=B_x f$, $w_x=B_x^*f$ and use bars for conditional means on the set. Then except with probability at most $\beta$,

$$
 |\langle v_x,v_y\rangle-\|\bar v\|^2|\le s,\qquad
 |\langle w_y,w_x\rangle-\|\bar w\|^2|\le s,\qquad s=\alpha^2/100 .
 \tag{3}
$$

Here and below one can take a separable Hilbert space and measurable vectors. To prove this, start with the whole law. If (3) fails with probability greater than $\beta$, at least one of the two Gram entries has mean squared deviation greater than $\beta s^2/2$. For the first entry split its deviation as

$$
 \langle v_x-\bar v,v_y\rangle+\langle\bar v,v_y-\bar v\rangle .
$$

By averaging, some real or imaginary component of a scalar product of $v$ against a fixed vector of norm at most one has variance at least $c=\beta s^2/16$. The other case gives the same conclusion for $w$. This scalar random variable lies in $[-1,1]$. Each of its positive and negative deviations from its mean has expectation at least $c/4$, since the absolute deviation is at most two. Split at its mean. Each side has probability at least $c/8$, and each conditional mean differs from the old one by at least $c/4$ in the chosen component. Thus on average the potential $\|\bar v\|^2+\|\bar w\|^2$ increases by at least $c^2/16$, by the variance decomposition. Keep the side with larger potential. The potential never exceeds two, so this process stops in boundedly many steps with the stated positive fraction.

Apply the fact to $x=(r,2rt)$ with $|A(t,r)|\ge\alpha$. Take $B_x$ to be $U(-t)e(rX)U(t)$ times a scalar of modulus one giving positive expectation, where $X$ here denotes position. Before the scalar this acts by $g(z)\mapsto e(rz+tr^2)g(z+2rt)$. With scalar products linear in the first variable,

$$
 \langle v_x,v_y\rangle=e(-[x,y])\langle w_y,w_x\rangle .
$$

Both real means in (3) are at least $\alpha^2$ by projection onto $f$. Their difference in absolute value is at most $2s$ on a good pair, since the Gram entries have the same modulus. Hence $|1-e(-[x,y])|\le4s/\alpha^2$. Call a pair bad if

$$
                    \operatorname{dist}([x,y],\mathbb Z)>1/100 .
$$

Under the selected law the probability of a bad pair is at most $\beta$. Here $\beta$ will be a sufficiently small absolute constant.

## Choosing one inner distribution and many outer distributions

Take any finite list of $N$ distinct octaves counted in (1), in increasing order. On each octave choose $t$ uniformly on its indicated set, taking the least admissible $r$ at each $t$. This is measurable by compactness and continuity of $A$. Start with the equal mixture of these laws, retaining the octave label. After the selection above each surviving law within a label is still uniform in $t$ on a subset. Write $p_i$ for its label probability. Then $p_i\le1/(\kappa N)$. Labels with $p_i\ge1/(4N)$ each have a retained set of times of measure at least $\kappa m/4$.

Keep labels meeting this last probability threshold and having bad-pair probability at most $\sqrt\beta$ against an independent draw from the full selected law. Their total probability is at least $3/4-\sqrt\beta$. Let the first such label have radius $r_0$. Discard that label from the outer list and discard any others with bad-pair probability greater than $\beta^{1/4}$ against that first label. By averaging the additional loss is at most $\beta^{1/4}$. Unless $N\le 8/\kappa$, which already suffices, the remaining list has at least $\kappa N/4$ entries. Denote its laws by $Y_R$ and its last radius by $R_*$.

In the first label retain just the points with bad-pair probability at most $1/100$ against $Y_{R_*}$. This loses at most $100\beta^{1/4}$ of that label. Write $X$ from now on for this final random point in the first octave, and $F$ for its retained set. Set $p=\kappa m/8$. We have the following facts.

* $X$ and each $Y_R$ have uniform $t$ on sets of measure at least $p$. In particular $\Pr(X\in B_s(z))\le Cs/(p r_0)$, since projection onto $t$ is $C/r_0$-Lipschitz there.
* Every $x\in F$ has bad-pair probability at most $1/100$ against $Y_{R_*}$. Against any outer law the bad-pair probability averaged in $X$ is at most $2\beta^{1/4}$. All pair probabilities here use independent samples.

## Packing with errors

If each $x$ in $F_R\subset F$ has bad-pair probability at most $1/100$ against $Y_R$, each of $F_R,F_R+F_R,F_R-F_R$ has at most

$$
                          C_\gamma r_0 R/p                           \tag{4}
$$

points separated by $b=\gamma/R$, for any fixed $0<\gamma<1$. To verify this, let $\mu$ be uniform on any $M$ such separated points and $L(y)=\int e([z,y])d\mu(z)$. For each sum or difference choose one representation. With probability at least $0.98$ its determinant with $Y_R$ lies within $2/100$ of an integer. Thus $\mathbb E\operatorname{Re}L(Y_R)>0.9$. The set where $\operatorname{Re}L\ge3/4$ has projection of length at least $c p$ in $t$. The bound $\|\nabla L\|_\infty\le C r_0$ gives disjoint disks of radius $c'/r_0$ on which $|L|\ge1/2$, numbering at least $c''pRr_0$. Indeed take a maximal separated family and project its doubled disks to cover the good directions. All these disks lie in the ball of radius $6R$. The Gaussian Fourier identity gives

$$
 c p R/r_0\le\int e^{-|y|^2/R^2}|L(y)|^2dy
  =\frac{\pi R^2}{M^2}\sum_{z,z'}e^{-\pi^2R^2|z-z'|^2}
  \le C_\gamma R^2/M,
$$

using separation for the last bound. This proves (4).

Let $G_b$ be centered plane Gaussian noise of covariance $b^2 I$, independent of $X$. Define $X_b=X+G_b$, its independent copy $X_b'$, and

$$
 S_b=(X_b+X_b')/\sqrt2,\quad D_b=(X_b-X_b')/\sqrt2,\quad
 J(b)=\tfrac12 I(S_b;D_b)
     =\tfrac12(\mathsf h(S_b)+\mathsf h(D_b))-\mathsf h(X_b)
$$

with differential entropy $\mathsf h$ in nats. All entropies are finite by Gaussian smoothing and bounded clean support. The identity follows by orthogonal change of variables. $J$ is nonnegative and nonincreasing with the width by data processing. At $b_*=\gamma/R_*$ apply (4) with $F_{R_*}=F$. By covering each clean sum and difference with balls of radius $b_*$, the corresponding smoothed entropy is at most $\log(C_\gamma r_0/(p b_*))+2\log b_*+C$. This follows by including the ball index and using the conditional second moment about the center. The density of $X_{b_*}$ is at most $C/(p r_0 b_*)$, by integrating the Gaussian on successive rings and using the ball probability of $X$. Thus

$$
                 0\le J(b)\le C_\gamma+2\log(1/p)\qquad(b\ge b_*).    \tag{5}
$$

At every other outer radius $R$, take $F_R$ as all the points passing the $1/100$ test. It has $X$ probability at least $1-200\beta^{1/4}$. By (4), enlarging a ball cover of $F_R$ by a fixed factor to allow Gaussian noise, there is a Borel set $V_b$ with

$$
 \Pr(X_b\in V_b)\ge 0.95,\qquad |V_b|\le C_\gamma r_0 b/p,
 \qquad b=\gamma/R .                                                 \tag{6}
$$

We use the full support bound only at the last radius. Dropping a fixed exceptional probability at every radius in a differential entropy bound could otherwise cost an unbounded error.

## Counting resolutions

Take two outer radii $R_1<R_2$, $a=\gamma/R_1$, $b=\gamma/R_2$. Couple $X_a=X_b+G_{\sqrt{a^2-b^2}}$ with fresh noise, independently for each copy. There are two points $y_1,y_2$ of the second outer law differing by at least $p/2$ in $t$, each with bad-pair probability against $X$ at most $4\beta^{1/8}$. Indeed Markov's inequality leaves more than three quarters of that law.

For either $y$ form $K=\operatorname{round}([X_b,y])$ and $K'$ from the copy. We use (8) and (9) of [all-stripes.md](../../../checks/moving-line/all-stripes.md). In (8) two independent integer laws give an entropy gain of at least $d>0$ for the two sums if either has maximum atom at most $1-\delta$, where $\delta=1/64$. In (9), with $P=(X_a,X_a')$, the conditional chain rule gives

$$
 J(b)-J(a)\ge
 \tfrac12\big[\mathsf H(K+K'\mid P)+\mathsf H(K-K'\mid P)
      -\mathsf H(K\mid X_a)-\mathsf H(K'\mid X_a')\big]-e_0.
$$

Here $\mathsf H$ is discrete entropy. The only change needed is the error for predicting $K\pm K'$ by rounding the corresponding sum or difference of the two unrounded determinants. Its discrepancy belongs to $\{-1,0,1\}$ and vanishes when both clean pairs are good and both Gaussian perturbations of the determinants have modulus below $1/8$. Its nonzero probability is at most

$$
              q_0=8\beta^{1/8}+4\exp(-1/(2(40\gamma)^2)).
$$

Indeed $|y|\le5R_2$. We can use $e_0=q_0\log(2e/q_0)$ for small $q_0$. Take $\beta$ and $\gamma$ so small that $e_0<d\delta/2$ and the previous probability estimates hold. These choices precede that of $\kappa$.

If $J(b)-J(a)<d\delta/2$, conditional independence and the entropy gain imply that except on a set of $X_a$ probability at most $\delta$ the law of $K$ given $X_a$ has an atom exceeding $1-\delta$. The most likely integer, with measurable tie breaking, predicts $K$ with failure probability at most $2\delta$. Predict both integers for $y_1,y_2$ and invert the linear forms. Since $|[y_1,y_2]|\ge p R_2^2$, the rounding tolerance $1/2$ gives a measurable predictor $g$ with

$$
              \Pr\big(|X_b-g(X_a)|\le C_\gamma b/p\big)\ge1-4\delta .
$$

This forces $b/a\ge c_\gamma p^3$. In fact for every predictor the probability of this success **and** $X_a\in V_a$ is bounded by

$$
 \begin{aligned}
 &\int_{V_a} \frac{C}{a^2}\Pr\big(|X_b-g(z)|\le C_\gamma b/p\big)\,dz\\
 &\hspace{20mm}\le C_\gamma \frac{r_0 a}{p}\frac1{a^2}
                                      \frac{b}{p^2r_0}
      = C_\gamma b/(a p^3).
 \end{aligned}
$$

Use the fresh noise density bound since $a\ge2b$, (6), and the ball probability for $X$, unchanged as an upper bound after independent convolution. The same probability is at least $0.95-4\delta$.

Consequently every jump by at least $C_0\log(2/p)$ dyadic steps, with a sufficiently large absolute $C_0$, costs at least $d\delta/2$ in $J$. Greedily keep outer radii separated by that many steps, starting from the smallest and always keeping the next possible one. By (5) only $O(\log(2/p))$ can be kept. Each accounts for $O(\log(2/p))$ original outer radii. Since there were at least $\kappa N/4$ of those and $p=\kappa m/8$, this proves (1).

[Detector guide](README.md) · [Finite checks](../../../checks/moving-line/check_coefficients.py)
