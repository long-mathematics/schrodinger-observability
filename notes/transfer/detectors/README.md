# Moving detectors with controlled spatial patterns

**The unrestricted thickness question remains open.** These notes treat moving detectors on the line. The relevant restrictions concern spatial variation of the pattern, changes with time, and the wave's own spectrum.

## Moving frequencies for arbitrary input spectra

[Moving Fourier measures](moving-measures.md) gives a working proof for minorants with bounded Fourier measure norm **on the entire line at each time**. Neither the frequencies nor their number need stay fixed. For example, take any Boolean combination of a bounded number of periodic arc tests with periods bounded above and with fixed positive coverage of each cell. The periods and phases may change arbitrarily in time. The proof uses [a count of the spatial frequency scales](coefficients.md) at which a wave can maintain a large coefficient. Both steps await independent review. [Finite checks](../../../checks/moving-line/#moving-fourier-measures) are available.

[Independent patterns per cell](cell-scales.md) allows separate Fourier choices in each spatial cell when the frequencies fall in finitely many common ranges. Each range can extend from any $N$ to $N^P$ with fixed $P$. The proof compares spatial averages of the wave at radii related by fixed powers. [Large local coefficients](cell-coefficients.md) gives a uniform count of significant scales in each such range, averaged in local wave mass. Both working proofs await review.

## Results with independent AI reviews

Use the unit time slab and the separated frequency tree from the [progression theorem](../progressions/). At each split the child centers lie on a progression of length $M$ and spacing $G\ge A M b^2$, with child sites within $b\ge1$ of the centers. Here **all** labels may be occupied. The following results impose no bound on how often a difference between labels occurs.

| Detector hypothesis | Conclusion | Review |
| --- | --- | --- |
| In every unit cell at almost every time the detector contains an accepted pattern of fixed positive coverage built from a bounded number of periodic arc tests. Periods and phases can change from cell to cell and instant to instant. | [Adaptive combs](combs.md) gives a uniform positive observation bound. Equation (2) gives the precise class of weights. | [Comb review](audit-combs.md) |
| Each cell admits a real minorant of the detector indicator of mean at least $\eta>0$, represented by a Fourier measure of total variation at most $B$. Negative values are allowed. | [Fourier minorants](wiener.md) allows unboundedly many frequencies and even continuous frequency measures. It suffices that admissible cells carry a fixed positive fraction of the transported mass. | [Minorant review](audit-wiener.md) |

The first proof uses [time rotation at one split](combs.md#2-transfer-for-one-moving-progression-with-temporal-sidebands), then controls all exceptional parents on the same detector. The second proof fixes a finite number of large Fourier coefficients before taking limits. It does not require a uniform rate of decay of the absolute coefficient tails.

## A quantitative estimate for arbitrary spectra

[Moving stripes](../../../checks/moving-line/stripes.md) gives a sharp time estimate for near-total concentration at one spatial phase. The choice of frequency can vary arbitrarily within a factor of two. There is also a version with bounded variation of the squared wavelength, and a consequence for complements consisting of a bounded number of narrow stripes in each period. This test uses the same period throughout a spatial slice and has no frequency-tree hypothesis.

## Linear estimates for arbitrary spectra

The [tangent synthesis argument](../progressions/tangent-synthesis.md) would imply unrestricted transfer if its exponential phase obeyed the required norm bound. The four notes below study the linearized problem. The [angular review](audit-angular.md) covers these four steps.

1. [Spatial averages](aperture.md) permit coarser averaging radii in the selection of one detector weight.
2. [Angular windows](slope.md) separate the contributions of different ray slopes.
3. [The critical range](critical.md) uses transport and a spatial maximal estimate to treat many scales at once.
4. [Iteration](stages.md) gives a bound uniform in the bandwidth for windows of width at most $N^{1-\epsilon}$ at spatial frequency $N$, with $\epsilon>0$ fixed. The estimate for width proportional to $N$ still loses a double logarithm of the bandwidth.

## Drafts awaiting review

* [Common spatial frequencies](lift.md) proposes a polynomial bound for the full nonlinear phase for arbitrary input spectra. The detector must admit a minorant $F(t,x,\lambda x)$ with uniformly bounded derivatives in space and in the angle variables. The same finite vector $\lambda$ must work for all times and cells.
* [Adaptive ancestors](prefix.md) studies propagation of a small observation through a chain of groups whose initial and final masses are comparable. The target must be a leaf or satisfy two quantitative conditions in (P).
* [Rough weights](rough.md) records an outline using the preceding argument and the earlier symbolic cube estimates. The passage through adaptive chains and the final limiting argument still require verification.

The reviews are internal mathematical checks. Neither the restricted results nor the draft arguments establish a uniform bound for all measurable thick sets.

[Transfer guide](../) · [Project overview](../../../README.md)
