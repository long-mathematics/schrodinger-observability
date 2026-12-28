# Local densities and translation estimates

28 December 2026. The planar problem remains open in these notes. These are working proofs, counterexamples to intermediate estimates and tests for future attempts. No claim of priority or publication is made.

## The original objective

For every $0<\eta\le1$, do there exist $T,c>0$ such that every static measurable plane set meeting each lattice unit square in area at least $\eta$ satisfies

$$
T^{-1}\int_0^T\int_A |e^{it\Delta}f|^2\ge c\|f\|_2^2 ?
$$

The research note [plane-line.pdf](../../../papers/plane-line.pdf) and its separate audit reduce this to arbitrary moving thick slices on the line, via the stationary shell and the exact circle dispersion. The same note handles the separate prescribed-time reduction. The proofs of the reductions, scale conventions and prior checks are in the source bundle [plane-line.zip](../../../papers/plane-line.zip).

On the line, failure would give unit waves observed with fractions tending to zero for arbitrarily long durations at fixed length and coverage. Scaling to a unit time interval makes the mesh tend to zero. A fixed-duration negative example alone would not establish such failure.

## A sufficient estimate still missing

Let $J=[-1/2,1/2]$, $u=e^{it\partial_x^2}f$, $\rho=|u|^2$, and $W(t,x)=\tfrac12\int_{-1}^1\rho(t,x+h)\,dh$. For each $\epsilon>0$ seek a finite $K_\epsilon$ independent of the input and the measurable event such that

$$
\int_E W\le\epsilon\|f\|_2^2+K_\epsilon\int_E\rho
       \quad \text{for every } f\in L^2(\mathbb R),\ E\subset J\times\mathbb R . \tag{V}
$$

Here (V) denotes the global form of the equivalent local estimate from the earlier note. The missing limit is exactly $\lim_{K\to\infty}\sup_{\|f\|_2=1}\int(W-K\rho)_+=0$. This would suffice even for every fixed duration by iteration of the convolution, scaling and coverage. Necessity of (V) for the original problem is unknown. An arbitrary event witnessing failure of (V) need not supply a moving thick detector.

## What to read first

* **[onelevel.pdf](onelevel.pdf)** proves transfer on any one dyadic range of the transported packet density. The supremum over the location of the range is inside the limit. There is no coverage assumption on the event.
* **[selected-rays.md](selected-rays.md)** allows the range to be chosen separately on each packet ray. For thick slices, two independent times on a packet sampled in its own mass must see a density ratio escaping every compact subinterval of $(0,\infty)$ in an invisible sequence.
* **[marked-bands.md](marked-bands.md)** tests the observed energy of every smooth frequency band on tubes following that band for a time inversely proportional to its width. Each sampled packet location can choose the largest normalized response over all nearby bands, all widths and one density range per test. The estimate uses one common retained detector. It leaves open how to force a large response inside a short tube.
* **[boxes.md](boxes.md)** upgrades this to a range chosen separately on each of an arbitrary number of moving boxes in an arbitrary partition of time. On time intervals of length $\tau$, smoothing is at $\sqrt\tau$ and the permitted box width is at least $\sqrt\tau+H\tau$ for frequency radius $H$. For thick slices at mesh at most $\sqrt\tau$, the escape of the density from each chosen range holds even on the whole box.
* **[cone-obstruction.md](cone-obstruction.md)** disproves an attempted extension of the scalar holomorphic estimate to varying amplitudes. **[singleray.md](singleray.md)** realizes the obstruction along an actual Schrödinger ray with the actual packet density. This ray has zero spatial measure. **[spatial.md](spatial.md)** proves that the same example satisfies the full spatial transfer test by matching every fixed moment after a short random translation.
* **[chirp.pdf](chirp.pdf)** and **[profiles.md](profiles.md)** prove a stronger form of the translation estimate for arbitrary periods and quadratic phases when the normalized coefficient profiles are precompact after removing the chirp. This includes flat intervals. **[phase.md](phase.md)** treats phase randomization, Gaussian displacements and a deterministic digit construction that defeats the unlocalized Hilbert–Schmidt bound while satisfying (V).
* **[laplace.md](laplace.md)** gives a positive packet equation in moving coordinates. Its determinant controls short translations of the wave modulus after integration against the reciprocal of local density. A space-time boundary estimate for the unweighted version leaves an extra term under this normalization.
* **[theta-line.md](theta-line.md)** proves (V) for Gaussian packet sums with arbitrary overlap, equal steps in position and momentum, Gaussian weights and quadratic phases. The bound is of order $1/s$ at penalty $e^s$. **[theta-tail.md](theta-tail.md)** proves sharpness using periodic Gaussian refocusing, gives the leading tail coefficient and disproves the proposed uniform reverse-entropy and weighted Fisher bounds.
* **[theta-sums.md](theta-sums.md)** allows a fixed number of coherent sums of this type, with independent lattice parameters, polynomial weights of fixed degree and arbitrary cancellation before normalization. The [local argument](analytic-curves.md) separates the real growth rates and uses continuous polynomial curves on a compact nilmanifold.
* **[theta-rank.md](theta-rank.md)** allows any fixed number of lattice directions with coupled phases and Gaussian weights. The [time estimate](theta-reduction.md) selects a common subgroup using polynomial lattice metrics. Allowing unbounded dimension with uniform estimates would imply the same conclusion for all line data by density.
* **[window-entropy.md](window-entropy.md)** bounds the full-period relative entropy between a Gaussian spatial average and an arbitrary averaging window of positive mass. It also bounds the set of shifts giving low observation. The [sharpness calculation](window-sharpness.md) gets the leading constant as the narrow Gaussian width tends to zero. The limiting point measurement is still open.
* **[squeeze.md](squeeze.md)** proves a sharp bound across all widths of Gaussian packets and a monotonicity formula with a nonnegative derivative in the direction of narrower windows. With a spatial blur, (V) is equivalent to uniform decay of two positive integrals measuring spatial variation and frequency variance at small scales.
* **[translation.md](translation.md)** proves the global equivalence, an exponential lower bound on the necessary penalty and a Jensen formula. **[green.md](green.md)** gives an equivalent regularized disk condition. **[oscillator.md](oscillator.md)**, **[reciprocal.md](reciprocal.md)** and **[center-angular.md](center-angular.md)** develop the full-angle formulation, an exact reciprocal identity for positive tests on the center coordinate and a weighted estimate in a fixed oscillator frame. None gives the needed bounds for arbitrary angle-dependent position weights.
* **[landau.md](landau.md)** proves uniform convergence of balanced mask averages on every single Hermite window, even when its order tends to infinity with no rate condition. It also controls small collections of orders.
* **[angular-prefix.md](angular-prefix.md)** controls the complex holomorphic detector multiplier on the whole initial sum of angular orders up to $N=o(\ell^{-2})$ as the mesh $\ell$ shrinks. The relative approximation can fail at a fixed multiple of that scale.
* **[projected-shells.md](projected-shells.md)** controls translations of the line projections of a planar intensity in angular mean by the cube root of the product of shell width and displacement. With a constant magnetic field this gives a linear estimate for all superpositions in a band of Landau levels. A stronger multiplier bound fails on whole bands.
* **[magnetic.md](magnetic.md)** gives an exact phase integral for the full-period oscillator. An invisible sequence would force exponential growth of its norm at every positive parameter. The long-distance part of the squared norm still needs an upper bound.
* **[audit.md](audit.md)** records the independent checks and open transitions.

## Reproduction

Run the following with Python 3 and pdfLaTeX in this directory. The script uses only the standard library with assertions enabled. Its reference output is [check_reciprocal.out](check_reciprocal.out).

    python3 check_reciprocal.py
    pdflatex -halt-on-error verifyone.tex
    pdflatex -halt-on-error verifyone.tex
    pdflatex -halt-on-error verifychirp.tex
    pdflatex -halt-on-error verifychirp.tex

The two resulting PDFs are included under the short names [onelevel.pdf](onelevel.pdf) and [chirp.pdf](chirp.pdf). The analytical results do not rely on the quadrature.

[Back to the transfer results](../README.md)
