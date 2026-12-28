# Small terminal values at a prescribed quadratic variation

This lemma is for a possible extension beyond binary frequency trees. All martingales are finite. There is no independence assumption on successive directions. Large jumps are allowed.

## Statement

Let $M_j$ be a martingale in a Euclidean space with differences $X_j$, and $v_j=\mathbb E_{j-1}|X_j|^2$. Assume $B\ge1$ and

$$
|X_j|\le B\sqrt{v_j},\qquad
 \sup_y\Pr_{j-1}(|X_j-y|\le r\sqrt{v_j})\le\omega(r)
                       \quad\text{if }v_j>0 ,
$$

where $\omega$ is nondecreasing with $\omega(r)\to0$ at zero. It suffices to assume the latter condition for predictable centers. For any positive finite target $s$ measurable at the initial time,

$$
\lim_{\epsilon\downarrow0}\sup
 \Pr\left\{|M_m|\le\epsilon\sqrt s,\
                \left|\sum_{j=1}^m v_j-s\right|\le\epsilon s\right\}=0 .
                                                               \tag{1}
$$

The supremum ranges over all lengths, dimensions, starting points, targets and processes obeying the hypotheses for the same $B,\omega$. The variation in (1) is the predictable one. Without the condition on large jumps a single two-point step can land at zero with positive probability.

## A one-step bound

Fix $0<\lambda<1/2$. Set

$$
c=10^{-5}/B^2,\qquad a=c/[16(1+\log(1/\lambda))],\qquad
 V(d,x)=\frac{d^{-a}}{1+c|x|^2/d}\quad (d>0).
$$

For a mean zero vector $X$ with second moment $v\le(1-\lambda)d$ and $|X|\le B\sqrt v$, we have

$$
\mathbb E V(d-v,x+X)\le V(d,x).             \tag{2}
$$

Rescale to $d=1$, writing $t=1-v,\ z=c|x|^2,\ z'=c|x+X|^2$. It suffices to show

$$
t^{1-a}(1+z)\mathbb E(1/(t+z'))\le1.
$$

We have $t^{1-a}\le1-(1-a)v$ by concavity. Put $P=t^{1-a}(1+z)/(t+z)$, so

$$
P\le1-\frac{v((1-a)z-a)}{t+z}.
$$

For $v\le1/2$, use $\mathbb E(z'-z)=cv$ and
$\mathbb E(z'-z)^2\le8czv+2B^2c^2v^2$. The exact second-order expansion of the reciprocal, with last denominator $t+z'\ge1/2$, gives

$$
(t+z)\mathbb E(1/(t+z'))
 \le 1+\frac{v(-c+16cz+4B^2c^2v)}{t+z}.
$$

For $z\le 1/64$ the right side is at most $1-cv/(2(t+z))$, absorbing the possible $av/(t+z)$ excess of $P$. For $z>1/64$ it is at most $1+16czv/(t+z)$, while $P\le1-zv/(2(t+z))$. In both cases the product is at most one.

For $v>1/2,\ z\ge100B^2c$, use

$$
z'\ge z-2B\sqrt{czv},\qquad
 v((1-a)z-a)\ge vz/2\ge2B\sqrt{czv}.
$$

Then $t+z'\ge t^{1-a}(1+z)$ pointwise. In the remaining case $v>1/2,\ z<100B^2c$, we have $z'\le121B^2c$. Thus

$$
\mathbb E\frac{t}{t+z'}\le1-\frac{z+cv}{t+121 B^2c}
                 \le1-z-c/2 .
$$

Since $t^{-a}\le e^{c/16}$, multiplication by $t^{-a}(1+z)$ leaves the upper bound at most one. This proves (2).

## Stopping and large jumps

Divide by $\sqrt s$ to take $s=1$. Start at $d_0=1+2\epsilon$ and subtract each $v_j$ as the process runs. Stop just before the first step with $v_j>(1-\lambda)d_{j-1}$, if there is one. This rule is predictable and leaves the remaining $d$ strictly positive. By (2) the expected potential of the stopped process is at most $d_0^{-a}\le1$. On the target event with no such step we have $d_m\in[\epsilon,3\epsilon]$ and $|M_m|\le\epsilon$. This costs probability at most $(1+c\epsilon)(3\epsilon)^a$.

If the first exceptional step has index $j$, write $d=d_{j-1}$. On the target event $d\ge\epsilon$ and the sum of conditional variances after that step is at most $\lambda d$. Conditional on information through $j$, run the remaining process only until just before this variance budget would be exceeded. Orthogonality of its increments bounds the conditional second moment of its displacement by $\lambda d$. The probability that this stopped displacement exceeds $\lambda^{1/4}\sqrt d$ is at most $\sqrt\lambda$. On the target event the stopped displacement agrees with the full one. Outside this exception,

$$
|M_j|\le(\sqrt\epsilon+\lambda^{1/4})\sqrt d .
$$

The first exceptional step was selected before its value was seen. Thus conditional on information through $j-1$ the probability of the last inequality is at most
$\omega((\sqrt\epsilon+\lambda^{1/4})/\sqrt{1-\lambda})$.
Sum over the disjoint first selections. Send $\epsilon$ to zero first at fixed $\lambda$, then $\lambda$ to zero. This gives (1).

## Uniform phases on a line

For a possible application let the new increment be a trigonometric polynomial of a fresh uniform angle, with no constant term and degree at most $b$, and coefficients measurable with respect to the past. Cauchy–Schwarz gives $B=\sqrt{2b}$ and Parseval gives $v$. After normalizing to $v=1$, the conditional small-ball modulus is uniform by compactness of the coefficient sphere and boundedness of relevant disk centers. A limit violating it would be equal to a constant on a positive-length set, impossible by polynomial uniqueness. In particular both positive and negative powers of the fresh phase may occur. Establishing a predictable target for the bracket in a specific wave decomposition is a separate requirement.

More generally take a fresh real scalar of fixed Schwartz probability density whose Fourier support lies in $[-1/2,1/2]$. A sum of at most $b$ complex exponentials of this scalar with predictable frequencies in $[-C,C]$, separated from zero and one another by at least one, has conditional mean zero and second moment the sum of coefficient squares. Here $B=\sqrt b$. The same compactness argument works with locally uniform convergence on the real axis and truncation of the fixed probability tails. The uniqueness step uses the Vandermonde determinant for distinct real exponents together with zero. This covers bounded branching with comparable but incommensurate child spacings.
