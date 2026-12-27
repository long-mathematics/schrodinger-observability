# Observation through arbitrarily many frequency scales

27 December 2026 · [Working paper](../papers/nested.pdf) · [TeX](../papers/nested.tex) · [Reproduction](../checks/nested/)

## Verdict

I found no remaining gap in the new arguments on a second, adversarial reading. I checked the collective estimate by duality, tested finite identities with exact arithmetic, and compared the numerical integration with an independent quadrature procedure. The same AI carried out the research and this review. No outside referee, separate reviewer or proof assistant has certified it.

**Uniform staircase observation remains open.** The new results establish the following.

- A fixed chain of predictions measured on the original wave suffices. Its observation constant may depend on the chain length.
- A different criterion controls unbounded depth with one change to the detector and the total cost (4). A version allowing adjacent bands uses time-independent thresholds. Neither estimate supplies the thresholds for every input.
- For every fixed $d$, the example has prediction depth exactly $d+1$ for the tests defined here. It even defeats adaptive $d$-step tests. For growing $d$ the failure assertion concerns simultaneous success at one fixed factor. Per-step tightness need not imply joint tightness with an increasing number of steps.
- All choices of phases on the constructed trees are observable. Failure of prediction alone provides no counterexample to observation.

The analytic estimates (3) through (12) and the random construction can be evaluated independently of the [earlier band reduction](../notes/bands.md). Passing from (5) to observation uses that reduction. The fixed-depth statement additionally uses the bounded-grid result of [changing scales](../papers/stairs.tex).

## Fixed depth and inherited densities

1. **A sharp cut is unsafe.** The quantity in (2) is formed from smooth unit packets. Reapplying the partition changes the data at the boundaries. For each cut only a bounded number of packet indices can change, and the uniformly shifted partition gives probability $O(1/M)$ that any fixed index falls there. Plancherel controls the new boundary mass, including spill outside the interval. The expectation used here is for a sum, so selecting a shift with both good properties is legitimate.
2. **An arbitrarily weak neighbor is allowed.** For a cell $J$ of length $P$, both radius sums contain their own cell and are bounded above by sums on three cells. For the full daughter density use $P=M$. Sum $a_k/B_{I,k}$ over interior indices of $J$ before using the three-cell bound on $A_k$. This sum is at most one. Reversing the roles gives the other inequality even when boundary masses change by unbounded factors. No denominator is replaced by an average over other daughters.
3. **Selecting one daughter.** Count daughters with probabilities proportional to their norm squares. This cancels the denominator of normalization in bad mass and in the observation integral. Choosing a threshold for each of a countable list of accuracies and using Markov with a summable budget yields one subsequence. Taking the best daughter separately for each test would not give the conclusion.
4. **Dependence on depth.** Labels and the new mask are needed only at a fixed number of applications. Repeated filling or a countable union of exceptional sets would require quantitative estimates. The direct argument (5) avoids this iteration.

## Second derivation of the main bound

Fix an arbitrary test $g$ of modulus at most one on the slab, and put $g_\lambda=g\mathbf1_{G_\lambda}$ extended by zero. Pair the retained terms of the proof with this test. For fixed projection size $b$ and pair $(k,l)$ let $P_{klb}$ be the orthogonal Fourier projection onto the region (11). A pair occurs at its unique splitting node $C$. The projection must be applied after summing all the active time intervals at that node. The dual norm obeys

$$
 \sum_{\lambda,k,l}\lambda\|P_{klb}g_\lambda\|_2^2
 \lesssim b^2\sum_\lambda\lambda |G_\lambda|\lesssim b^2.
$$

Indeed the transverse frequency determines $m$ within bounded factors, the second inequality in (11) for the sheared output confines $k$ to an interval of length $O(b)$, and the first confines $l$ to an interval of length $O(b)$. The test may be complex and may depend on the wave.

The other factor after weighted Cauchy–Schwarz is the square root of

$$
 \sum_{\lambda,k,l}\lambda^{-1}
 \left\|\sum_{J:s_{CJ}\le q_C\lambda}
 B_{klJb}u_k\overline{u_l}\right\|_2^2 .
$$

Use weighted Cauchy–Schwarz over $J$ with $\theta_{Jm}$. Its sum is uniformly bounded because nonzero tapers have support intervals of length at least $1/G_C$ and $m\ge G_C/2$. After squaring, the remaining $J$ term has the geometric weight $\sum_{\lambda\ge s_{CJ}/q_C}1/\lambda\le2q_C/s_{CJ}$. Replace its time tail by $\theta_{J,G_C/2}$ before summing gaps. On either side of $k$, the sum of increments $D_l$ against $(1+D_{kl}/s_{CJ})^{-2a}$ is at most $s_{CJ}/(2a-1)$ by right endpoint integration. It follows that the second factor is bounded by $C_a b^{-a}(\sum_C q_C E_C)^{1/2}$. Summing $b^{1-a}$ over dyadic $b$ proves the dual estimate. This uses the activated intervals, not a bound obtained by summing separate norms over generations.

### Attempts to break the estimate

- **Rapid motion.** The affine changes use $x+v+2kw/m$ and $t+w/m$. Every intervening packet sees displacement $v+2(k-i)w/m$. The possibly huge absolute carrier $k$ cancels. Taking frequency projections in unshifted coordinates would lose this property.
- **Very short intervals.** An interval shorter than $1/G_C$ may have zero taper. Its entire cost is included in $N_C E_C/G_C$. Removing zero tapers is needed in the translated tail count.
- **Variable thresholds.** Differentiation of a time-dependent step across a boundary would not be legitimate. Each term uses a constant $s_{CJ}$ and its own smooth time taper. The high projection pieces are summed in absolute integral even after selecting arbitrary levels, by disjointness of the level sets.
- **A cell with a small exceptional subset.** The local estimate controls integrated energy on a whole cell. It cannot bound that energy by the density mass of a small arbitrary subset. The definitions in (4) use the supremum or infimum on the whole unit cell. This repairs a problem in the initial version. On exceptional cells the new projected terms are controlled by (8) and weighted area, independently of the old terms.
- **Adjacent bands.** Proposition 4 retains only gaps above 32. The smooth time weight is bandlimited, so its projection alone vanishes for $b>1$. Subtraction of its constant-in-space contribution gains the small factor $\min(1,D_C/s_C)$. The residual bounded-bandwidth function may change sign. Its spatial integral is still at least one half and the argument uses $L^1$ sampling.
- **Zero signal with a modified mask.** The root square sum is observed on the filled mask from the band reduction. The shift and the tree are chosen after this mask is fixed. No claim transfers vanishing observation of growing frequency bands back to the initial detector.

## Construction

1. **Order of limits.** Fix $m,d$ first. At each stage choose the clock before $n$ and $B$. The expression $L/n$ can be extremely large but is independent of $n$. Thus $\log n$ can dominate both the off-block harmonic contribution and the required separation cost. The final $B$ is a multiple of the integer thinning divisor. There is no polynomial size claim.
2. **Scale accounting.** Every complete preceding copy contributes its previous per-leaf second moment. Other partners at a first split of remaining depth $r$ number at most $T B^r/b_*$. Integrating one independent uniform displacement gives a factor $1/(W B^r |t-t_i|)$. The new term is comparable in upper bound to $(T/W)M n A_j\log n/b_*$. The geometric increase of $A_j$ bounds the sum over earlier stages.
3. **Projection length.** Jensen is applied to the probability of covering a spatial point by a single child, averaged over its possible support. Only the first $L-1$ levels require $B$ independent children. The prescribed time exclusions permit one choice of $B$ for every $R\ge1$ because the enlarged support costs $(1+R)/B$. Ignoring one harmonic term leaves the same order of magnitude.
4. **Deleting collisions.** Count the lost fraction before any deletions. A stage collision eliminates a whole preceding copy, but those copies all have equal raw counts. The union bound over stages uses no independence after deletion. Rounding once changes a position by at most one half and a velocity by at most one. The margin in the velocity exclusion absorbs both all descendant shifts and rounding.
5. **One realization at every level.** The variables bounding the two tails in (18) use raw copies, are invariant under the enclosing translations and are integrable after dyadic weighting. For fixed $m,d$ the final stage can raise every preceding copy count enough for the weak law. Markov is used separately for the root. The intersection with small deletion has positive probability. Neither individual phases nor choices of labels enter these events.
6. **Adaptive radii.** The lower bound uses just the whole level-$j$ copy inside any radius $K\ge W_j$, and the upper bound uses the whole wave. By (13) the remaining logarithmic variation is less than a third of one type spacing. This removes any assumption that a cutoff respects the tree or is fixed during an interval. On a ray the integral is taken with $D_k$, which is constant in the ray coordinate. Using $D$ as the ray weight instead would invalidate the time count.
7. **Joint and marginal success.** On the exceptional set of the clock argument there is no constraint. Outside it and the union of the $O(d^2)$ possible skipped-stage events, each successful step can remove at most one stage. The union estimate tends to zero. At growing depth this rules out simultaneous success on positive mass for a fixed factor. It does not rule out one failure on each ray placed at a different step on different rays.

## Priority comparison

I searched web and arXiv records, arXiv full text and indexed Hexagon results for moving controls, measurable space-time observation, Euclidean thickness, weighted square functions, wave envelopes and projection lengths. The closest sources I located are below.

| Reference | Overlap and distinction |
|---|---|
| [Huang, Wang and Wang](https://arxiv.org/abs/2003.11263), [Su, Sun and Yuan](https://arxiv.org/abs/2309.00963) | Static one-dimensional observability and quantitative bounds. Here the spatial subset may be changed at every instant. |
| [Burq and Zhu](https://arxiv.org/abs/2509.23965) | Positive-measure space-time observation on the fixed one-dimensional torus. Uniformity under changing real-line masks and scales is additional. |
| [Green and Kleinhenz](https://arxiv.org/abs/2604.11695), [Le Balc'h and Yu](https://arxiv.org/abs/2602.18371) | Geometric control or thickness at varying spatial scales. Neither hypothesis gives the present assertion for every moving slice. |
| [Kim and Ko](https://arxiv.org/abs/2511.04503v3), Theorems 1.1 and 1.4 | Weighted upper estimates for the parabola. The curvature count is classical. Our use of one splitting node and a threshold depending on the node and time interval controls a signed sum of interference terms. |
| [Cairo et al.](https://arxiv.org/abs/2611.22465) | Power losses for local Mizohata–Takeuchi bounds. A loss for an upper bound does not construct vanishing observation on a uniformly thick mask. |
| [Zhang](https://arxiv.org/abs/1801.06904), [Vardakis and Volberg](https://arxiv.org/abs/2205.14559), [recent four-corner estimate](https://arxiv.org/abs/2612.32861) | Projection length estimates. The construction here requires several prescribed time schedules and a lower bound on prediction depth even for adaptive intervals. |
| [Earlier project notes](../notes/bands.md), [cycling construction](../notes/multiscale.md), [ray intersections](../papers/intersections.tex) | Direct antecedents for the one-step reduction, branching estimate and density cutoff. The present work adds the multi-step transfer, joint estimate (9), a gap-free variant and the strict hierarchy of prediction tests. |

I found no matching statement of the combined results or unconditional solution of the staircase problem in the sources reviewed. This is a scoped comparison. It cannot rule out a different formulation or an unindexed recent result.

## Reproduction

Run the commands in [checks/nested](../checks/nested/). The arithmetic tests and finite phase searches do not establish the analytic estimates or simulate the full asymptotic construction. For the dependencies see the [previous six checks](bands.md#reproduction).
