# Schrödinger observability and wave damping

**How much of a wave can a detector miss?** Imagine coloring a fraction of every square in the plane. The coloring can be irregular, disconnected and different in each square. If we record the wave only on the colored region, must we capture some fixed fraction of its energy?

For the free Schrödinger equation, this is the **thickness question**. A measurable set $A$ is thick if it covers at least a fraction $\eta>0$ of every square of some fixed side length $L$. For a given time $T>0$, we ask for a positive constant $c$ such that

$$
\int_0^T \int_A |e^{it\Delta}f(x)|^2\,dx\,dt \ge c\,\lVert f\rVert_2^2 .
$$

The same bound has to work for arbitrarily high frequencies. **The general planar question remains open here.** The working proofs below establish uniform bounds by restricting either the geometry of the detector or the distribution of the wave across positions and directions.

[Plane–line equivalence](papers/plane-line.pdf) · [Transfer results](notes/transfer/) · [Nested frequency scales](papers/nested.pdf) · [Band reduction](notes/bands.md) · [Cycling arrays](notes/comb.md) · [Packet overlap](papers/stairs.pdf) · [Moving detectors](papers/moving-line.pdf) · [Overlapping strips](papers/strips.pdf) · [Growing periods](papers/periods.pdf) · [Ray intersections](papers/intersections.pdf) · [Diffuse angular momentum](papers/diffuse.pdf) · [Angular interference](papers/angular.pdf) · [Radial detectors](papers/radial.pdf) · [One spatial period](papers/cylinders.pdf) · [Open problems](notes/thick-set-observability-problems.md)

## What if the number of binary digits grows?

The [time-averaged estimate](papers/digit-time.pdf) allows all $2^r$ subset sums of $r$ powers $B^{b_j}$ with a bound independent of $r$. The integer base must be sufficiently large. The exponent sums $b_i+b_j$ for $i\le j$ must be distinct, and the gaps between successive exponents must have a common lower bound tending to infinity with the index. A thick detector may change at every time. For these same spectra a thick detector can miss almost all the energy at a single instant.

[Proposition 4](papers/digit-time.tex) gives a planar result with these frequencies in one coordinate and fixed-order lacunary sums in the other, with arbitrary offsets. The [audit](audits/digit-time.md) explains how many spatial differences can give exactly the same temporal frequency for regularly spaced digit positions. The case of unrestricted consecutive frequencies remains open.

## Can exact resonances coexist with uniform observation?

**Yes, for a fixed number of lacunary summands.** Take all sums of at most $r$ distinct powers of two, thicken each frequency by a fixed width and translate the whole spectrum arbitrarily. A moving thick detector on the line sees a uniform fraction of the wave at every time. For $r=2$, one difference already has arbitrarily many representations, and the triples $(0,3,3)$ and $(1,1,4)$ agree in both sum and energy.

The [deterministic proof](papers/cancellation.pdf) counts differences after removing common summands. It also covers more general lacunary sequences. For a static thick detector in the plane, Theorem 5 applies when the transverse spectrum has this form and the frequencies obey $|\zeta|\le C(1+|\xi|)$. The constant depends on $r$. The [audit](audits/cancellation.md) explains why a uniform bound for growing $r$ would need time evolution.

The separate [phase estimate](papers/phase.pdf) allows arbitrary spectra and a detector chosen after independent phase rotations on any fixed positive arc. It leaves individual exceptional phase choices open.

## Can a static detector be replaced by a moving one?

**The planar question is equivalent to its moving version on the line.** At almost every time, let a detector cover a fixed positive fraction of every interval of a given length. Its position and shape may change arbitrarily. Must it see a uniform fraction of every free wave in some finite time? [Theorem 1](papers/plane-line.pdf) shows that a positive answer for all lengths and coverage fractions would settle the planar question, and conversely. The equivalence also holds for a prescribed positive time when both statements quantify over all thickness parameters. The [audit](audits/plane-line-audit.pdf) checks the two time regimes separately.

The [transfer results](notes/transfer/) prove observation on the line for waves with arbitrarily many separated frequency groups, even when the grouping has unbounded depth. The [progression theorem](notes/transfer/progressions/) also allows the number of children at each split to grow. Its spacing and label conditions still exclude general dense spectra. A [calculation for consecutive frequencies](notes/transfer/binary/dense-test.md) shows why one estimate in the proof fails there, even for an observable family.

A [ray selection estimate](notes/transfer/levels/selected-rays.md) tests general spectra. Follow each unit frequency packet at its own velocity and record the total local packet density. If a thick moving detector misses asymptotically all the energy, even the most frequent factor-of-two density range on each ray must occupy vanishing time on average in packet mass. The estimate leaves open what happens when the density changes through many ranges.

The [moving detector results](notes/transfer/detectors/) allow consecutive labels at every separated split when the detector contains periodic patterns or admits a minorant represented by a Fourier measure of bounded total variation. The detector may choose new frequencies in every cell at every time. The guide lists the reviewed estimates and the drafts still awaiting review.

A [new working proof for arbitrary line waves](notes/transfer/detectors/moving-measures.md) allows the detector frequencies to change at every time if a single Fourier measure of uniformly bounded total variation gives a minorant on the whole spatial slice. This includes thick patterns built from a bounded number of periodic arc tests of bounded periods. The proof counts [frequency scales with a large coefficient](notes/transfer/detectors/coefficients.md) and awaits independent review.

[A spatially localized version](notes/transfer/detectors/cell-scales.md) lets each cell choose its own frequencies when they fit into a bounded number of common ranges, each of the form $[N,N^P]$ with fixed $P$. The choices can also change freely in time. A [local count](notes/transfer/detectors/cell-coefficients.md) bounds the average number of scales with a large coefficient between one and $N$ by a constant times $1+\log\log(3+N)$. These proofs also await review.

Two earlier steps explain the role of time. [Sparse bands](papers/sparse-bands.pdf) can be separated on the same detector once the observation interval is long enough relative to their gap and the span condition holds. The [ray recurrence paper](papers/ray-recurrence.pdf) bounds interference through a frequency tree and constructs observable waves that defeat its recurrence test.

[Proof guide](notes/transfer/) · [Independent AI reviews](notes/transfer/progressions/audit-transfer.md) · [Reproducible checks](checks/plane-line/)

## What the detector can see

| Geometry | Result |
| --- | --- |
| Growing square periods | When a pattern repeats every $N$ units along both axes, a time proportional to $N$ suffices uniformly. At shorter times the proof covers high frequencies. |
| Rings and shells | In every dimension from two upward, thickness characterizes observation from measurable radial sets at every positive time. The initial wave can have arbitrary angular dependence. |
| A pattern repeating in one direction | A single period suffices in the plane. The bound uses an upper limit on its length. There is no condition of repetition in the other direction. |
| Overlapping detectors | A finite union of radial or singly periodic components in the plane can be thick even if each component has arbitrarily large gaps. The components may have different centers, directions and periods. |
| Arbitrary thick planar detector | We can observe a wave with a positive fraction of its energy in a single angular window per energy interval, or with enough energy spread across angular momentum within narrow directions. The remaining modes may interfere arbitrarily. |
| Moving detector on the line | Every convex or concave translation of a thick set works at every positive time. The lower bound is independent of the speed and curvature. |
| Moving detector on the circle | A lower bound depends only on the observed space-time area fraction over one period. Some time slices can be empty. The convex-spectrum proof is an alternative to a deduction from [Nazarov’s theorem](https://www.mathnet.ru/eng/aa397). |

### Can a wave hide as the period grows?

Suppose $N$ is an integer and a detector covers at least a fraction $\eta$ of every lattice unit square. Its pattern can change completely as $N$ increases. For a square pattern repeated every $N$ units along both axes, two results give a positive lower bound on the average signal.

* At $T\ge \tau N$, the [growing-period theorem](papers/periods.pdf) covers every wave. Its bound depends only on $\tau$ and $\eta$ for unit data.
* For all sufficiently large $T$, the [overlapping-strip theorem](papers/strips.pdf) covers waves supported above frequency $c_0 M^2$, where $M=\max(1,N/T)$ and $c_0>0$ is fixed. The starting time and bound can depend on $c_0$ and $\eta$. At $T=\sqrt N$ the cutoff is proportional to $N$.

In both regimes, a deletion occupying at most a fraction $\kappa$ of each cell captures at most $C\sqrt{\kappa}$ of the average signal.

**What would it take to lower the quadratic cutoff?** Imagine a detector on the line that may move or change shape at every instant, while covering a fixed fraction of every interval of a given length. Must it capture a uniform fraction of every wave over sufficiently long times?

The paper shows that even dividing the planar cutoff by $\log(2+M)$ would answer this moving question affirmatively. Conversely, a positive answer on the line would lower the planar cutoff to $c_0 M^{4/3}$. A negative answer would give a counterexample to the full planar thickness conjecture. The [moving-detector experiments](checks/strips/) and the [proof audit](audits/strips.md) explain what remains open.

An explicit twelve-wave example shows how small the signal can be. Even with half of every unit square covered, the observed fraction can fall below **3.33%** for any prescribed duration. The [counterexample search](checks/periods/) also explores waves on several nearby energy circles. None of the trials shows that the fraction can approach zero at fixed coverage.

### Can a detector move too fast?

On the line, even an arbitrarily fast detector sees a uniform fraction of the wave if its position follows a convex or concave path. The [moving-detector paper](papers/moving-line.pdf) also allows a rough perturbation of that path, including almost every Brownian path with a bound that can depend on the realization.

**One fixed detector captures the entire open question.** For each coverage fraction, build an open set containing every finite sequence of admissible rational patterns on unit cells. Slide it forward in steps. At stage $n$ the detector holds still for most of each $1/n$ time interval, then travels $n$ units during the final $1/n^2$. Shifting the initial wave selects which sequence of patterns it sees.

For every fixed observation time, the worst observed fraction in this experiment converges to the infimum over all measurable moving detectors with that coverage in every lattice unit cell. Each stage has a positive bound. **Can the limit be zero for every duration at some fixed coverage?**

Repeated refocusing is one way a wave might try to hide. The paper rules it out for periodic Gaussian frequency combs as bandwidth divided by period grows, even when the detector can change at every instant. The [18 numerical trials](checks/moving-line/) test more general superpositions. Their values are estimates for particular waves. The [audit](audits/moving-line.md) explains why these tests leave the limit open.

A [quantitative line estimate](notes/transfer/levels/theta-line.md) treats Gaussian packet sums with arbitrary overlap, equal steps in position and momentum, Gaussian weights and quadratic phases. For shifts through distance one, the mass where shifted intensity exceeds the original by a factor $e^s$ is at most a constant times $1/s$ on a fixed time interval. [Refocusing examples](notes/transfer/levels/theta-tail.md) show the order is sharp and exclude two proposed proofs by uniform logarithmic and derivative bounds. A [qualitative extension](notes/transfer/levels/theta-sums.md) allows any fixed number of these waves to be added before measuring, with independent parameters and arbitrary cancellation. These working proofs await independent review.

[Finite periodic waves and persistent zeros](checks/moving-line/sine.md) give three rigorous upper bounds on the line. At half coverage a moving detector can see less than **12.5139%** of the energy for any prescribed duration. For each fixed finite periodic input, the optimal full-period measurement as coverage tends to zero has linear or cubic order. The cubic case occurs exactly when there is a persistent line of zeros.

[Moving stripes at arbitrary frequencies](checks/moving-line/all-stripes.md) rules out another way to hide. Fix a number of stripes per period and an upper bound on the period. If the unobserved region fits inside that many stripes of sufficiently small relative width in each period, the wave is observable. The period and the stripe centers may all change at every instant. [An estimate without periodicity](checks/moving-line/clusters.md) allows separate clusters in each cell when the widths and spacings meet its scale condition.

### How many times must we narrow the frequency band?

A wave packet can meet many other packets for a short time. If the combined density can be predicted on $M$ equal time intervals, a wave that escapes observation would give another escaping wave in a frequency band of width about $M$. Can we keep narrowing the band until ordinary spatial sampling applies?

The [nested observation paper](papers/nested.pdf) proves that a fixed number of these predictions suffices. It also gives a different test that works with arbitrarily many levels. Change the detector once, then add up the interference from all the lower levels. Each pair of frequencies separates at just one node. The proof gives a joint bound when the densities at the different levels satisfy the estimates in (4). A second version permits adjacent bands using a time-independent threshold in each group.

**For every fixed $d$ we constructed waves that need exactly $d+1$ predictions.** Even choosing time intervals separately on each ray cannot reduce that number to $d$. The depth can grow without bound and the waves are still observable for every choice of phases. This rules out a counterexample based solely on forcing more prediction steps.

The [audit](audits/nested.md) and [finite phase searches](checks/nested/) explain the limitations. We do not know how to control the total interference cost for arbitrary waves. Uniform staircase observation and the full planar thickness question remain open.

### Can shorter observation intervals isolate an escaping wave?

If the local packet density can be tracked on $M$ equal time blocks, a wave escaping observation must yield an escaping frequency band of width about $M$. The [band reduction](notes/bands.md) allows any energy share in a single packet. It uses a modified detector that remains uniformly thick.

In the plane a bounded prediction grid gives observation on a spectral sector. For shells of radius $R$ with vanishing squared-energy width, a grid of $O(\sqrt R)$ blocks would turn a counterexample into one on the moving line. We have no proof that this grid always suffices.

Two tests let the interval length change along a single ray. The [first](notes/adaptive.md) can switch between a small packet fraction and a bound on interactions of nearby frequencies. The [second](notes/squared-log.md) improves the logarithmic cost for small packets.

**Can both tests fail on observable waves?** Yes. In the [cycling construction](notes/multiscale.md), the density changes so often that tracking it requires very short intervals. Adding [many tones to each packet](notes/comb.md) defeats both tests for every tight assignment of intervals. The band reduction still proves observation for every choice of phases. The [independent checks and priority comparison](audits/bands.md) explain what remains open.

### What would a wave escaping the staircase look like?

Split the wave into bands of unit frequency width and follow each at its group velocity. A packet can travel a long way in one second. Other packets cross its path, sometimes by the thousands. The [changing scales theorem](papers/stairs.pdf) tests how much their combined local energy varies during the trip.

**Try two times on the same path.** Pick a ray in proportion to its packet energy, then sample two times independently. If the ratio of the total smoothed densities at those times stays between fixed positive bounds outside an arbitrarily small fraction of samples, observation is uniform over all moving thick detectors. The bounds may depend on the tolerated fraction. This test applies to sequences of waves, including ones whose bandwidth grows without limit.

A branching construction defeats this test over the full interval. Its packets encounter so many different densities that no single prediction for each ray works. Yet **every choice of phases in the construction is observable**. Comparing times within shorter blocks works, provided individual packets contribute sufficiently little to the total density. The theorem even allows different rays to use different block lengths.

The [audit](audits/stairs.md) explains the remaining restriction. The [finite searches](checks/stairs/) let an adversary adjust both the phases and the observed pixels. They illustrate how a detector can miss much of the signal while the question of a uniform positive lower bound stays open.

### Why angular interference matters

Two angular modes can largely cancel where a detector is active. One example in the [angular paper](papers/angular.pdf) uses a detector made of patterned rings. Even as the angular orders move farther apart, the cancellation stays substantial. At half coverage on the rings, the limiting fraction recorded from the normalized sum is $1/2-1/\pi$, about 18.2%.

The main bound treats all interfering modes together. In each unit interval of squared frequency, we can choose a different origin and a different interval of angular indices. At frequency $R$, its width can grow proportionally to $1+R$. If the chosen windows together contain a fixed positive fraction of the squared norm, the **whole wave** has a uniform observation bound.

A possible counterexample would have to spread its mass so widely that every such choice captures a vanishing fraction. The theorem also gives a polynomial cost as the relative window width increases. [Read the adversarial checks](audits/angular.md).

### What if no angular window catches much?

Two waves can both use a wide range of angular momenta for very different reasons. In one, even the part traveling nearly due east uses many angular momenta. In the other, each direction uses a narrow band, but the band changes as the direction turns.

The [diffuse angular momentum paper](papers/diffuse.pdf) treats both examples. For the first, resolve directions to within roughly $1/R$ radians at frequency $R$ and group angular indices into blocks of length $R$. A block counts as light if it holds at most a fraction $H/R$ of its direction’s energy, for a fixed $H$. If the light blocks together hold a fixed positive share after localization, **the entire wave is observable**. The second example is handled by following a smooth curve of rays through the places where the rays meet.

For some irregular families of rays, the overlap estimate in that paper counts a comparable cost at every scale. A finite four-corner Cantor set is an example. [Read the proof checks and priority comparison](audits/diffuse.md).

### When rays cross at many scales

The [ray-intersection paper](papers/intersections.pdf) groups neighboring directions until their combined local energy reaches a threshold. Randomly shifting the boundaries of the groups keeps the cost of interference from accumulating at every scale.

For a unit wave on a thin spectral shell, let $D$ be the sum of the smoothed energies in narrow directions. Define

$$
M=\int_{\mathbb R^2}D(x)^2\,dx .
$$

A detector of any fixed positive thickness sees the wave if a fixed fraction of its energy lies in at most $C/M$ unit squares. The squares can be scattered anywhere. In the four-corner example, there are $4^n$ packets at frequency $R=256\cdot 4^n$. Their phases can be chosen independently. The proof finds enough energy on just $O(R^2/n)$ squares, using two [projection estimates by Peng, Tang and Zheng](https://hexagonmath.org/2612.01998v2).

A second test compares the density at a point with its average along a ray. It gives conditional bounds for both observation and small deletions. Rays focused through one point can escape both density tests, even though an angular window catches them. **Neither general question is settled.** [Read the audit and limitations](audits/intersections.md).

### A detector without any period

Take the points in the plane where the fractional part of the squared distance to the origin is below one half. The resulting rings get thinner farther out. This set is thick, yet it contains no positive-area subset that repeats under a nonzero translation. The [radial proof](papers/radial.pdf) covers it by controlling every angular momentum with one constant.

### What if we remove a little from every square?

In the plane, let the removed part fill at most a fraction $\kappa$ of each unit square. The [density note](notes/density-deletion.pdf) bounds the fraction of signal it can capture, up to time-dependent constants, by

$$
\sqrt{\kappa\,\log\log(10+R)}
$$

for data of frequency at most $R$. The [cylinder estimate](papers/cylinders.pdf) gives $C\sqrt{\kappa}$ with no frequency factor for any deletion having a single period of bounded length. The [endpoint analysis](notes/planar-endpoint.pdf) gives a different criterion based on how the wave distributes energy across directions. It also gives a local norm test for the weaker goal of ruling out near-total concentration. **Removing the double logarithm for all measurable deletions and all waves remains open.**

There is a different tradeoff if we control what disappears on large squares. We can remove entire fixed-width strips at heights $1,4,9,16,\ldots$ forever. A square of side $r$ can lose area of order $r^{3/2}$. The [subquadratic theorem](papers/subquadratic-deletions.pdf) preserves the original observation time even for a deleted area of order $r^2/\log^p(2+r)$ with $p>1$, uniformly over all large squares. This condition excludes a fixed positive fraction at every scale.

## Manuscripts

| Question | Paper | Supporting material |
| --- | --- | --- |
| Can the number of active digits grow? | [Observation on binary spectra with Sidon exponents](papers/digit-time.pdf) | [TeX](papers/digit-time.tex) · [Audit](audits/digit-time.md) · [Checks](checks/check_digit_time.py) |
| Can a difference repeat arbitrarily often? | [Repeated differences and observation of free waves](papers/cancellation.pdf) | [TeX](papers/cancellation.tex) · [Audit](audits/cancellation.md) · [Checks](checks/check_cancellation.py) |
| Can a detector adapt to random phases? | [Phase perturbations and thick observation of free waves](papers/phase.pdf) | [TeX](papers/phase.tex) · [Audit](audits/cancellation.md) · [Checks](checks/check_phase.py) |
| Does the moving line capture the entire planar problem? | [Planar Schrödinger observation and arbitrary moving thick sets on the line](papers/plane-line.pdf) | [TeX](papers/plane-line.tex) · [Audit](audits/plane-line-audit.pdf) · [Checks](checks/plane-line/) |
| How many frequency groups can be treated together? | [Transfer estimates for separated spectra](notes/transfer/) | [Unbounded branching](notes/transfer/progressions/) · [Extension](notes/transfer/progressions/extension.md) · [Review](notes/transfer/progressions/audit-extension.md) |
| How short can an observation interval be? | [Separating frequency bands on sparse observation intervals](papers/sparse-bands.pdf) | [TeX](papers/sparse-bands.tex) · [Audit](audits/sparse-bands.md) · [Checks](checks/plane-line/check_sparse_bands.py) |
| Can interference be summed across all scales? | [Ray recurrence and a telescoping interference bound](papers/ray-recurrence.pdf) | [TeX](papers/ray-recurrence.tex) · [Audit](audits/ray-recurrence.md) · [Checks](checks/plane-line/check_ray_recurrence.py) |
| How many predictions are needed? | [Observation through arbitrarily many frequency scales](papers/nested.pdf) | [TeX](papers/nested.tex) · [Audit](audits/nested.md) · [Checks](checks/nested/) |
| Can a wave hide where many packets cross? | [Observation at changing scales of packet overlap](papers/stairs.pdf) | [TeX](papers/stairs.tex) · [Audit](audits/stairs.md) |
| Can a detector move too fast? | [Moving thick detectors, convex paths and Talbot refocusing](papers/moving-line.pdf) | [TeX](papers/moving-line.tex) · [Audit](audits/moving-line.md) |
| Why does the quadratic cutoff matter? | [Overlapping rational strips and moving detectors](papers/strips.pdf) | [TeX](papers/strips.tex) · [Audit](audits/strips.md) |
| Can a wave hide as the period grows? | [How far must a periodic counterexample go?](papers/periods.pdf) | [TeX](papers/periods.tex) · [Audit](audits/periods.md) |
| What if rough rays cross at many scales? | [Planar observation at the scale of ray intersections](papers/intersections.pdf) | [TeX](papers/intersections.tex) · [Audit](audits/intersections.md) |
| What if the angular momentum is spread out? | [Diffuse angular momentum and observation of planar Schrödinger waves](papers/diffuse.pdf) | [TeX](papers/diffuse.tex) · [Audit](audits/diffuse.md) |
| Can other modes cancel the signal? | [Angular momentum windows for observation on the plane](papers/angular.pdf) | [TeX](papers/angular.tex) · [Audit](audits/angular.md) |
| Can we control every angular momentum at once? | [Observation from radial sets and uniformity in the Bessel order](papers/radial.pdf) | [TeX](papers/radial.tex) · [Audit](audits/geometries.md) |
| Can different patterns be combined? | [Observation of planar Schrödinger waves from unions of singly periodic sets](papers/cylinders.pdf) | [TeX](papers/cylinders.tex) · [Audit](audits/geometries.md) |
| Can one bound work for every detector of a given area? | [Uniform observation of Fourier sums in convex position](papers/convex-spectra.pdf) | [TeX](papers/convex-spectra.tex) · [Audit](audits/convex-spectra.md) |
| How much can we erase at large scales? | [Schrödinger observation after deletions of subquadratic volume growth](papers/subquadratic-deletions.pdf) | [TeX](papers/subquadratic-deletions.tex) · [Audit](audits/subquadratic.md) |
| What happens at the planar endpoint? | [Small planar deletions](notes/planar-endpoint.pdf) · [Density note](notes/density-deletion.pdf) | [TeX](notes/planar-endpoint.tex) · [Density source](notes/density-deletion.tex) · [Audit](audits/endpoint.md) |
| When should a detector switch on? | [Moving windows and intermittent observation of the free Schrödinger equation](papers/moving-windows.pdf) | [TeX](papers/moving-windows.tex) · [Hexagon v2](https://hexagonmath.org/2612.07742v2) · [Audit](audits/AUDIT-OBSERVATION.md) |
| When does rough damping force decay? | [Polynomial wave decay for measurable thick damping](papers/thick-damping.pdf) | [TeX](papers/thick-damping.tex) · [Hexagon v2](https://hexagonmath.org/2612.07763v2) · [Audit](audits/AUDIT-THICK-WAVES.md) |
| What can a detector with empty interior see? | [Observing free Schrödinger waves through hyperplane slices](papers/slices.pdf) | [TeX](papers/slices.tex) · [Audit](audits/AUDIT-SLICES.md) |
| Can a whole infinite strip disappear? | [Schrödinger observation after deletions of linear volume growth](papers/linear-deletions.pdf) | [TeX](papers/linear-deletions.tex) · [Audit](audits/AUDIT-DELETIONS.md) |

The last four titles correspond to the older file labels VII–X. Use the standalone titles for citations. The [original archive](https://github.com/long-mathematics/aging-oscillators#observation-archive) preserves existing links and the exact submitted bibliography revisions for VII and VIII. The reading copies here use independent titles and updated repository links. The related papers on [gradient stability](https://github.com/long-mathematics/aging-oscillators/blob/main/papers/V.pdf) and [interval Gramians](https://github.com/long-mathematics/aging-oscillators/blob/main/papers/VI.pdf) describe the finite-dimensional observation problem.

[Read the examples and proof ideas](EXAMPLES.md) covering optimal schedules, rough damping, slices and strips.

## Finite experiments

At time $T=1/2$, choose the least number of pixels in each unit cell that covers at least half its area. The table shows the smallest observed mass found for a unit state, divided by the full signal $T$.

| Side | Actual coverage | Fraction detected | Search |
| --- | ---: | ---: | --- |
| [2](checks/mask-2.txt) | 1/2 | 9.4394% | All 1,296 masks, numerical eigenvalues |
| [3](checks/mask-3.txt) | 5/9 | 17.7073% | Local search |
| [4](checks/mask-4.txt) | 1/2 | 9.3292% | Local search |

The local results are numerical upper estimates for the minimum. The odd grid has greater coverage. These three values cannot establish a trend.

Run the scripts with assertions enabled, Python 3.10 or newer, NumPy and SciPy. The optional search rewrites the three witness masks. Its last step checks the result by direct integration with the original time interval.

~~~sh
for f in checks/check_*.py; do python "$f" || exit 1; done
OPENBLAS_NUM_THREADS=1 python checks/search.py
(cd papers && sha256sum -c SHA256SUMS)
~~~

[PDFs, LaTeX and source bundles](papers/) · [Checks](checks/) · [Audit reports](audits/)

The manuscripts are attributed to Christopher D. Long and were primarily generated by AI. Claude drafted the density note and problem brief. The checks are internal. No human verification, formal proof or external peer review is claimed.
