# Uniform anti-concentration with bounded difference multiplicity

Let $P(x)=\sum_{k\in S}a_ke^{ikx}$ on the normalized circle with $S$ any finite subset of integers and $\sum |a_k|^2=1$. Suppose every nonzero integer occurs at most $B$ times as an ordered difference of elements of $S$. Then uniformly for fixed $B$,

$$
            \lim_{\epsilon\downarrow0}\sup_{S,a}
                           |\{|P|\le\epsilon\}|=0.                     \tag{1}
$$

If $0\notin S$, the same assertion holds with an arbitrary target in place of zero, uniformly in that target. Indeed add the constant coefficient and normalize. Difference multiplicities increase by at most two and the new norm is at least the old one.

## An energy observation

Write $P_b(x)=\sum_{k\in S} b_k e^{ikx}$. By Plancherel and Cauchy–Schwarz on the representations of each difference,

$$
        \|P_b\|_4\le (1+B)^{1/4}\|b\|_2 .
$$

For an arbitrary event $E$ and a finite list of unit coefficient vectors $b_1,\ldots,b_J$ on the same $S$, one has

$$
  \sum_{j=1}^J \left|\int_E |P_{b_j}|^2-|E|\right|^2
    \le B\left(1+\max_j\sum_{l\ne j}|\langle b_j,b_l\rangle|^2\right). \tag{2}
$$

Indeed the deviations are the inner products of the matrices $b_j b_j^*$ with the matrix of Fourier coefficients of $1_E$ at pair differences with diagonal set to zero. The squared Hilbert–Schmidt norm of the latter is at most $B$ by Plancherel. The Gram matrix of the test matrices has entries $|\langle b_j,b_l\rangle|^2$, so its norm is bounded by the maximum row sum. In particular disjoint normalized subsums give the bound $B$, regardless of their original masses.

Suppose a contrary sequence $P_n$ has events $E_n$ of measure at least $c>0$ and $\int_{E_n}|P_n|^2\to0$. Let $\mu_n=\sum_k |a_k|^2\delta_k$ denote the normalized coefficient mass measure in trial $n$, and take a median $u_n$ from its support. We allow subsequences throughout.

At the outset one can and does choose, among all subsequences and finite lists of disjoint positive-limiting-mass subsums with normalized measurement tending to zero on the **original** events $E_n$, a list of largest cardinality. Such a list exists by (2), since at least the full sum qualifies and there are at most $B/c^2$ such terms. Replace $P_n$ from the outset by one of these normalized subsums, and use its coefficients, mass measure and median in all that follows. Then no two disjoint subsums of it with positive limiting masses can have vanishing normalized measurements on those same $E_n$, even on a further subsequence.

## A tight spatial frequency scale

Suppose first that along a subsequence there are $R_n\ge1$ such that the images of $\mu_n$ under $k\mapsto y=(k-u_n)/R_n$ converge weakly to a probability $\mu$ on $\mathbb R$. We treat every such case.

Take uniform random $x$ on the circle and consider the fields

$$
               V_n(s)=e^{-iu_n(x+s/R_n)}P_n(x+s/R_n).
$$

Extract convergent joint laws on the countably many rational parameters $s$ together with the indicators $1_{E_n}(x)$ by the uniform second moment and diagonal extraction. Denote the limiting field by $V(s)$ and the limiting indicator by $D$. Its value is zero or one with $\Pr(D=1)\ge c$, and $V(0)=0$ almost surely on $E=\{D=1\}$ by the vanishing measurement. The one-point laws of $V(s)$ are identical. The fourth norm inequality gives uniform integrability of the second moments of every fixed linear combination. In particular

$$
     \mathbb E\left|\sum_{j}d_j V(s_j)\right|^2
               =\int\left|\sum_j d_j e^{is_j y}\right|^2d\mu(y).
$$

These rules identify a linear isometry $L$ from the closed span in $L^2(\mu)$ of the rational exponentials into the limiting $L^2$ probability space, sending $e^{isy}$ to $V(s)$. It obeys the fourth norm inequality on that span by lower semicontinuity and completion. In addition (2) holds there for this event $E$, with inner products taken in $L^2(\mu)$ and with $P_{b_j}$ replaced by $L(b_j)$.

For this last assertion take first finite linear combinations of rational exponentials. At trial $n$, use the corresponding frequency multipliers on the coefficients $a_k$ and normalize. Their Gram entries converge by weak convergence of the rescaled measures. Joint weak convergence with the indicators and the uniformly bounded fourth moments give convergence of the restricted second moments. The common unimodular factor $e^{-iu_n x}$ disappears. Pass by the isometry to arbitrary unit vectors of its domain.

Suppose that the support of $\mu$ is unbounded. For an integer $d\ge1$ and positive rational $s\downarrow0$ define the unit vectors

$$
      b_{d,s}(y)=\frac{(e^{isy}-1)^d}{\|(e^{isy}-1)^d\|_{L^2(\mu)}} .
$$

The denominator is positive for all sufficiently small $s$, by a bounded subset of positive measure away from zero. For each fixed $d$,

$$
                  \int_E |L(b_{d,s})|^2\longrightarrow0.             \tag{3}
$$

Indeed for any fixed integer $j$, $V(js)\to V(0)$ in mean square by the covariance formula. Since the one-point law is unchanged,

$$
   \Pr\{V(0)=0,\ V(js)\ne0\}
       \le \Pr\{0<|V(0)|\le r\}
                      +r^{-2}\mathbb E|V(js)-V(0)|^2\to0
$$

by taking $s\to0$ first and $r\downarrow0$ second. Thus on $E$, outside a set of probability tending to zero, every summand of the finite difference is zero. Apply the fourth norm bound to the normalized combination to get (3).

If $\int |y|^{2d}d\mu=\infty$ for some $d$, the norm of $s^{-d}(e^{isy}-1)^d$ tends to infinity by Fatou. The unit vectors $b_{d,s}$ then tend weakly to zero, since their norms on each bounded set tend to zero. If instead all moments are finite, (3) and dominated convergence show that the normalized monomials $y^d/\|y^d\|_2$ have zero squared observation on $E$ for every $d$. These unit vectors also converge weakly to zero as $d\to\infty$, since for any fixed radius a larger radius has positive tail mass. In either case we have a weakly null sequence of unit vectors with squared measurements tending to zero. Choose arbitrarily many with pairwise inner products at most $1/J$ and measurements at most $c/2$. This contradicts (2) for sufficiently large $J$.

For bounded support, the same finite-difference proof as in (3) shows $L(y^d)=0$ on $E$ for every $d$, including $d=0$. If $\mu=\delta_0$ the conclusion about its support already holds and the normalized differences are unnecessary. By polynomial approximation on a compact interval this gives vanishing of $L(b)$ there for all continuous $b$ on that interval. Continuous bounded multipliers on the whole line with these restrictions have the same conclusion along the original sequence on the original events. To see this approximate in $L^2(\mu)$ by finite linear combinations of rational exponentials. The squared errors at trial $n$ converge to the limiting squared errors by bounded continuity, and for each fixed combination the assertion on $E_n$ follows by joint convergence with the indicators and uniform integrability. If $\mu$ is not a point mass, choose two disjoint continuity intervals of positive mass and approximate their indicators by continuous bounded functions. This gives the two prohibited subsums. Thus the only tight limiting probability allowed is a point mass at zero, since $u_n$ is a median.

## Escape of mass

It remains to consider the situation in which every subsequential weak limit that is a probability after any median-centered scaling $R_n\ge1$ is a point mass at zero. At scale one the original measures cannot converge to this point mass, since the frequencies are integers and the single median coefficient would then have modulus tending to one, contradicting the measured integral. We show that the remaining possibility of escape at every potentially nontrivial scale contradicts (2) as well.

For $0<t<1$ let $r_n(t)$ be the smallest radius $r\ge1$ such that $\mu_n\{|k-u_n|>r\}\le t$. For every fixed $t$, scaling by $r_n(t)$ cannot give a tight subsequence. Indeed any probability limit would be $\delta_0$, impossible if $r_n(t)>1$ along a subsequence because the mass at radius at least $r_n(t)$ then exceeds $t$ by minimality. If $r_n(t)=1$ pass to the preceding scale-one argument. Hence for some $0<s<t$ one can pass to a subsequence on which $r_n(s)/r_n(t)\to\infty$. Otherwise all such ratios would be bounded for each fixed $s>0$, proving tightness.

We may therefore choose radii $R_n$ strictly between these quantiles with $R_n/r_n(t)\to\infty$, $r_n(s)/R_n\to\infty$, and vanishing mass at all comparable radii. For instance subdivide the interval of logarithms into $J_n\to\infty$ equal subintervals whose lengths still tend to infinity. Among the middle half choose a subinterval with mass at most $2/J_n$ in its interior, and take $R_n$ at its logarithmic midpoint. Pass to a further subsequence to get a limiting tail mass $w$ above $R_n$, with $0<s\le w\le t$.

Fix any large finite $J$ and any small fixed $\eta>0$. Repeat this construction $J+1$ times, each time with $t_{j+1}<\eta s_j$. This gives radii $R_{j,n}$ tending to infinity, with successive ratios tending to infinity, vanishing mass at all comparable radii, and limiting tail masses

$$
                     w_j>0,\qquad w_{j+1}\le\eta w_j.
$$

Write $R_j=R_{j,n}$ and split the polynomial after demodulation by $u_n$ into $L_j+A_j+U_j$, with radial ranges $[0,R_j]$, $(R_j,R_{j+1}]$, $(R_{j+1},\infty)$. For each $j$ one may omit $o(1)$ coefficient mass so that the spectra of the three pieces have radii, respectively, $o(R_j)$, between $L_nR_j$ and $o(R_{j+1})$, and above $L_nR_{j+1}$ for some $L_n\to\infty$. Indeed the preceding logarithmic intervals have precisely these properties. The omitted functions cost $o(1)$ in $L^2$ and $L^4$, so for the following computations the original or shortened pieces give the same limit. In particular

$$
 \|A_j\|_2^2\to v_j=w_j-w_{j+1},\qquad
        \int_{E_n}|L_j|^2\le w_j+o(1)
$$

by the vanishing measurement of the full sum and orthogonality of the whole tail.

Put $\rho_j=P_{1/R_j}1_{E_n}$, where the Poisson multiplier on the circle is $e^{-|k|/R_j}$. Then

$$
                  \sum_{j\le J}\|\rho_{j+1}-\rho_j\|_2^2\le1          \tag{4}
$$

by monotonicity of the multipliers and Plancherel. Using the separated frequency ranges just constructed,

$$
 \begin{split}
     \int_{E_n} L_j\bar A_j
       &=\int(\rho_{j+1}-\rho_j)L_j\bar A_j+o(1),\\
     \int(\rho_{j+1}+\rho_j)|L_j|^2
       &=2\int_{E_n}|L_j|^2+o(1).
 \end{split}                                                       \tag{5}
$$

Indeed the product $L_j\bar A_j$ has frequencies much larger than $R_j$ and much smaller than $R_{j+1}$, and $|L_j|^2$ has frequencies much smaller than $R_j$. Their $L^2$ norms are bounded by the fourth norm estimate. Thus (5) follows by moving the self-adjoint multipliers to the products. By Cauchy–Schwarz and the nonnegativity of the Poisson averages,

$$
  \left|\int_{E_n}L_j\bar A_j\right|
      \le (2w_j+o(1))^{1/2}
         \|\rho_{j+1}-\rho_j\|_2^{1/2}\|A_j\|_4 +o(1).
$$

The key point is that the first factor uses only the small tail energy.

Pair the full field on $E_n$ with $\bar A_j$. The measured full-field term is $o(1)$ and the contribution of $U_j$ has modulus at most $\sqrt{w_{j+1} v_j}+o(1)$. Divide by $\|A_j\|_2^2$. For $\eta<1/2$ this yields

$$
       \frac{\int_{E_n}|A_j|^2}{\|A_j\|_2^2}
          \le C_B\|\rho_{j+1}-\rho_j\|_2^{1/2}
                +\sqrt{\frac{\eta}{1-\eta}}+o(1).
$$

The errors tend to zero at fixed $J$ and fixed positive limiting masses. Choose $\eta$ so the second term is below $c/4$. By (4) all but a bounded number of indices have first term below $c/4$. Thus for large $n$, all but a number bounded in terms of $B,c$ have deviation from $|E_n|$ at least $c/3$. This contradicts (2) for the disjoint annuli as $J$ can be arbitrarily large. This completes (1).
