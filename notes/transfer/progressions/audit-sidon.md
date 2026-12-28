# Audit of [ap-sidon.md](ap-sidon.md)

**Verdict.** The argument proves (1) uniformly for each fixed bound $B$ on nonzero ordered difference multiplicity. It also proves the stated uniform version for an arbitrary constant target when $0\notin S$. I found no gap in the concentration or escape alternatives, or in the limiting quantifiers. The proof gives a qualitative conclusion.

## Initial selection

Failure of (1) supplies a fixed $c>0$, numbers $\epsilon_n\downarrow0$, and examples with $|E_n|\ge c$, $\int_{E_n}|P_n|^2\le\epsilon_n^2$. The more general contradiction setup in the note is thus sufficient. The constant target statement follows by adjoining frequency zero with coefficient equal to the negative target. The new norm is $(1+|\mathrm{target}|^2)^{1/2}\ge1$, and at most two new representations arise for each nonzero difference. The restriction on the original zero frequency is essential, since a single constant polynomial could otherwise coincide with the target.

Plancherel for $|P_b|^2$ gives a zero-difference term $\|b\|_2^4$ and at most $B\sum_{k\ne l}|b_k b_l|^2$ from the other differences. The off-diagonal matrix used in (2) has squared Hilbert–Schmidt norm at most $B(|E|-|E|^2)$. Its tests against $b_jb_j^*$ give the deviations, and the Gram matrix of those tests has entries $|\langle b_j,b_l\rangle|^2$. The row-sum bound proves (2).

In particular, for any qualifying list on a common subsequence, $Jc^2\le B$ by taking limits of the lower bounds for the squared deviations. If this already fails for the full sum there is an immediate contradiction. Otherwise the feasible list sizes form a nonempty bounded set of positive integers, so a maximum is attained. Upon renormalizing a selected member, any two prohibited disjoint subsums on a further subsequence would still have positive limiting masses in the original trial, by multiplying by that member's positive limiting share. Their normalized measurements would be unchanged. The other members of the original list still qualify on this subsequence. This justifies maximality through all further extractions on the same events.

## A tight limit

Write $\widetilde\mu_n$ for the rescaled measures. Joint extraction on the countable rational set, together with the indicators, is justified by coordinatewise second moments and tightness of the product laws. For instance choose coordinate disks with summable upper bounds for the excluded probabilities. The median $u_n$ is an integer, so $V_n(s)$ is a translate of a well-defined demodulated polynomial on the circle. Thus all one-point laws agree. For arbitrary fixed finite combinations,

$$
\mathbb E\Big|\sum_j d_j V_n(s_j)\Big|^2
      =\int\Big|\sum_j d_j e^{is_j y}\Big|^2\,d\widetilde\mu_n(y).
$$

The fourth moments are at most $(1+B)(\sum_j|d_j|)^4$, which gives uniform integrability of the squares, including after multiplication by the indicator. This proves the limiting isometry and $V(0)=0$ on the limiting event $E$. Lower semicontinuity gives the fourth norm bound with the actual limiting $L^2(\mu)$ norm, hence it extends to the completed domain. For each finite list of rational exponential combinations the normalized coefficient vectors have converging Gram entries, and restricted second moments converge by the same uniform integrability. Thus (2) passes first to finite combinations and then by $L^2$ approximation to the closed span. No identification of this span with all of $L^2(\mu)$ is needed in the unbounded case.

For fixed $d$, if $\mu\ne\delta_0$ then $0<a\le |y|\le b<\infty$ has positive $\mu$-mass for some $a,b$, making the difference denominator positive for $0<s<2\pi/b$. The covariance formula gives $V(js)\to V(0)$ in mean square for each fixed $j$. Equality of one-point laws gives

$$
\Pr(E,\ V(js)\ne0)
    \le \Pr(0<|V(0)|\le r)+r^{-2}\mathbb E|V(js)-V(0)|^2 .
$$

Taking positive rational $s\downarrow0$ followed by $r\downarrow0$ makes this vanish. The union bound is over the fixed $d+1$ coordinates only. On the remainder of $E$ the numerator of the finite difference is exactly zero. The fourth norm bound for the normalized vector controls the exceptional set by its square-root probability, independently of the size of the denominator. This is the crucial justification for (3).

If a $2d$-th moment is infinite, Fatou gives divergence of the $L^2$ norm after dividing the numerator by $s^d$. On a bounded interval the divided numerator is bounded in modulus by $|y|^d$, so the normalized vectors converge weakly to zero by truncating any fixed $L^2$ test. If all moments are finite, the divided numerators converge in $L^2(\mu)$ to $i^d y^d$ by domination. The normalized monomials consequently have observation zero, at each fixed $d$. On unbounded support they are weakly null since their norm on $|y|\le R$ is at most $(R/L)^d/\sqrt{\mu\{|y|\ge L\}}$ for fixed $L>R$. Either route gives a weakly null sequence of unit vectors with measurement tending to zero. Choosing $J$ of them successively with pairwise inner products at most $1/J$ and measurements below $c/2$ would force

$$
Jc^2/4\le B(1+(J-1)/J^2),
$$

which is impossible for large $J$.

For compact support the same argument gives all polynomials in the domain and vanishing on $E$, with the constant supplied by $V(0)$. Polynomial approximation on a compact interval extends this to continuous functions on the interval. For a bounded continuous multiplier $f$ on the line, approximate its restriction in $L^2(\mu)$ by a finite rational exponential combination $g$. At trial $n$ the squared error of the corresponding fields on $E_n$ is at most $\int |f-g|^2\,d\widetilde\mu_n$, converging to the limiting error by bounded continuity. The restricted trial norm for $g$ tends to zero. The same approximation works for an interval indicator whose boundary has zero $\mu$-mass, by the bounded almost-everywhere continuity criterion for weak convergence. Hence two disjoint continuity intervals of positive mass give two prohibited subsums on the original events, with positive limiting norms before normalization. This rules out a nonpoint compact limit. The median property passes to the two closed half-lines, forcing a point limit to be $\delta_0$.

## Escaping mass and order of choices

The remaining argument is valid on every further subsequence. At scale one, convergence to $\delta_0$ would imply that the single median coefficient has squared modulus tending to one by integrality. The other coefficients would have vanishing $L^2$ norm, contradicting the event measurement. At scale $r_n(t)>1$, minimality gives mass greater than $t$ on the closed region of rescaled radius at least one. This also precludes convergence to $\delta_0$. The case $r_n(t)=1$ is covered by the preceding scale-one argument. Thus no subsequence is tight at this scale. If all ratios $r_n(s)/r_n(t)$ were bounded for each fixed $0<s<t$, the rescaled measures would be tight, by taking $s$ arbitrarily small. A fixed $s>0$ and a subsequence with diverging ratio follow.

The logarithmic subdivision can be made with $J_n$ divisible by four and with both $J_n$ and the subinterval length tending to infinity. A middle subinterval with interior mass at most $2/J_n$ exists by disjointness. Each fixed multiplicative neighborhood of its logarithmic midpoint eventually lies strictly inside that subinterval. Boundary atoms cause no issue. The new radius has limiting tail mass in $[s,t]$ after extraction. Repeating a fixed finite number of times with $t_{j+1}<\eta s_j$ preserves previous limits and gives $R_{j+1}/R_j\to\infty$ since $r_n(t_{j+1})\ge r_n(s_j)$. All limiting annular masses $v_j=w_j-w_{j+1}$ are positive and at least $(1-\eta)w_j$. For fixed $J$ one can simultaneously omit the interiors of the chosen logarithmic subintervals, losing $o(1)$ in coefficient mass and hence $o(1)$ in both field norms $L^2,L^4$. This gives the three separated frequency ranges with a common diverging separation factor. All normalized tests may use the original disjoint annuli.

Orthogonality of the tail gives $\|1_{E_n}L_j\|_2\le\|1_{E_n}P_n\|_2+\sqrt{w_j}+o(1)$, after the common demodulation. For (4) it is the Fourier symbols that are monotone in $j$, with total increment at most one at any frequency. For (5) the frequencies of $L_j\overline{A_j}$ have moduli much larger than $R_j$ and much smaller than $R_{j+1}$, even with both signs allowed. The difference symbol tends uniformly to one there. On $|L_j|^2$ the sum symbol tends uniformly to two. The $L^2$ product bounds from the fourth norm estimate justify moving the multipliers in the integrals. The omission errors also tend to zero by Hölder.

With $\Delta\rho=\rho_{j+1}-\rho_j$, positivity gives $|\Delta\rho|\le\rho_{j+1}+\rho_j$. Weighted Cauchy–Schwarz yields

$$
\left|\int\Delta\rho\,L_j\overline{A_j}\right|
   \le (2w_j+o(1))^{1/2}\|\Delta\rho\|_2^{1/2}\|A_j\|_4 .
$$

After pairing the full field with $A_j$, dividing by the annulus mass costs only a bounded factor $\sqrt{w_j/v_j}\le\sqrt2$ in this term, for $\eta<1/2$. The upper tail costs $\sqrt{w_{j+1}/v_j}\le\sqrt{\eta/(1-\eta)}$. No inverse lower bound for $v_j$ uniform in $J$ is needed in the errors.

For explicit quantifiers, first choose $\eta<1/2$ with $\sqrt{\eta/(1-\eta)}<c/4$. The constant $C_B$ on the Poisson term can be fixed independently of $\eta,J$. By (4) at most $K=(4C_B/c)^4$ indices can have that term at least $c/4$. Choose a finite integer $J>K+9B/c^2$, perform the $J+1$ extractions, and only then take $n$ large on that subsequence so that all finitely many errors after division are below $c/6$. At least $J-K$ annuli have deviation at least $c/3$, contradicting (2) for the orthogonal normalized annuli. Their identity may depend on $n$, since (2) applies to the whole list at each trial. This completes the uniform contradiction.
