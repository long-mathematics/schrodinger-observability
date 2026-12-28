# Bounded branching with unequal gaps

**The planar problem remains unresolved.** This result extends the moving-line estimates from binary to any fixed branching number, even with arbitrarily unequal spacings inside a split. No publication or priority claim is made.

## The result

Take $J=[-1/2,1/2]$, $u=e^{it\partial_x^2}f$, and $W(t,x)=\frac12\int_{-1}^1|u(t,x+y)|^2dy$. For a class of spectra the conclusion (V) is that for every $\epsilon>0$ there is a finite $C_\epsilon$ such that

$$
\int_E W\le\epsilon\|f\|_2^2+C_\epsilon\int_E|u|^2
$$

for all members and measurable $E\subset J\times\mathbb R$. Vanishing measurement implies transfer for normalized sequences if and only if this holds, by contradiction since $\int W=\|f\|_2^2$.

The frequency support lies in finitely many bands of half-width one at integer sites, with arbitrary data there. The number of sites and the tree depth may grow without bound. Fix $B\ge2,\ d\ge1,\ K\ge1$. Group the sites by a tree of consecutive blocks with two through $B$ children at each split and individual sites as leaves. For each split $I$ into children $i$, set

$$
b_U=1+\operatorname{diam}(U),\qquad
 R_I=\frac{\min_{i\ne j}\operatorname{dist}(i,j)}{\sum_i b_i}.
$$

For sufficiently large fixed $A=A(B,d,K)$, impose $R_I\ge A$ and $b_U\le K R_I$ for every descendant $d$ generations below $I$, using leaves on shorter paths. Then (V) holds uniformly in this class. The proof controls the stronger transported density $D$ in place of $W$, with its fixed kernel given in [part2.md](../binary/part2.md). The local Bessel estimate gives $W\lesssim D$. Spatial moderation and $\int D=\|w\|_1\|f\|_2^2$ imply $\int_E D\ge c(L)\eta\|w\|_1\|f\|_2^2$ for detectors covering fraction $\eta>0$ of each lattice interval of length $L$ at almost every time. Thus the estimate for $D$ implies uniform observation in this class, taking its tolerance smaller than half that lower bound for unit data. The time unit may be changed by parabolic scaling with the conditions imposed in the new units.

For instance $g_I\ge A(\sum b_i)^\lambda$ at every split with any fixed $\lambda>1$ is sufficient with an appropriate depth. In fact the width of a child is at most $b_I^{1/\lambda}$ for $A\ge1$. A descendant at depth $d$ has width at most $(\sum b_i)^{1/\lambda^{d-1}}$. Choose $d$ with $1/\lambda^{d-1}\le\lambda-1$. The bounded-depth condition permits other growth as well.

## Reading and verification

* **[branching.md](branching.md)** proves the fixed branching result with comparable gaps and power separation. It develops a weighted cube estimate, a stopped comparison and a conditional martingale proof treating opposing displacements at the same split. Its equation labels start with B.
* **[unequal.md](unequal.md)** gives the additional estimates and replacements for the stated theorem. Refining the tree for moment estimates and returning to the original tree for sampling avoids any upper bound on the gap ratios. A small-value estimate for sums of a bounded number of exponentials allows unbounded scaled frequencies. The chain approximation uses a local squared error estimate and disjointness of the shifted spectra.
* The binary directory includes the binary calculations and the individual-band proof by the maximum principle. **[subquadratic.md](../binary/subquadratic.md)**, **[siblings.md](../binary/siblings.md)**, **[onelevel.tex](../levels/onelevel.tex)**, **[bracket.md](../binary/bracket.md)** and **[intervals.md](../binary/intervals.md)** give background or alternative steps.
* **[audit-branching.md](audit-branching.md)** and **[branching-audit.md](branching-audit.md)** record independent AI reviews of the comparable-gap argument. **[unequal-review.md](unequal-review.md)** and **[unequal-audit.md](unequal-audit.md)** review the extension. The author of the comparable-gap proof was one of the reviewers of the extension. These checks use mathematical reasoning and do not constitute formal verification. The version here restricts (B6) to the required event where the fourth moment error is at most one. The enlarged parent in the unequal-gap argument has share at least $c^2$ when both successive thresholds are $c$. The modified frequency cutoff can depend on the fixed test.
* Run `python3 verify.py` with assertions on. The expected output in **[verify.out](verify.out)** covers 18,660 ordered lists testing the construction, including equality at the grouping threshold, and 2,700 rational tests of a nested loss comparison. The analytic proof is independent of the tests.

## Open step

The first transfer note reduces the original planar problem to moving observation on the line for some finite time at every coverage. Unrestricted (V) would suffice even for prescribed time. Its necessity is unknown. For a negative solution one must retain the same positive coverage at arbitrarily long durations.

The local martingale step needs a uniform estimate on the probability of a small terminal contribution from one split. Even separated integer frequencies do not have the estimate (8) of [unequal.md](unequal.md) for arbitrarily many coefficients. The normalized Dirichlet kernel tends to zero at almost every point of a period. That fact concerns a single spatial profile. In the free evolution, quadratic temporal phases usually destroy the alignment. Conversely the mixed comparison (B3) cannot be used directly on general dense blocks, as shown in [dense-test.md](../binary/dense-test.md) in the binary notes. The missing estimate is joint in time and space and must retain the original event across the splits.

[Back to the transfer results](../README.md)
