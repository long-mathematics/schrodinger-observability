# Growing square periods

[Manuscript](../papers/periods.pdf) · [Source](../papers/periods.tex) · [Reproduction instructions](../checks/periods/README.md)

Internal adversarial review, 26 December 2026. The analytical checks below are a second derivation by the same AI system. The numerical reconstruction uses a separate implementation. No human referee, independent external review or formal verification is claimed.

## What survives the checks

For a measurable detector periodic under both translations of length $N$ along the coordinate axes, assume coverage at least $\eta$ in each lattice unit square. All bounds concern observation divided by elapsed time. They hold on every twisted fiber and hence on the plane.

* At $T\ge\tau N$ the lower bound is uniform in the period and in the mask. A deletion of fraction at most $\kappa$ per cell captures at most $C_\tau\sqrt{\kappa}$.
* For $T\ge N^\alpha$ with fixed $0<\alpha<1$, both bounds hold above physical frequency $c_0\max(1,N/T)^{2+\delta}$ for every fixed $c_0,\delta>0$. The constants may deteriorate as these parameters shrink.
* The explicit twelve-wave examples give upper bounds on the possible lower constant. They cannot furnish decay at fixed density by passing to higher carriers on the same circle.

## Attempts to break the argument

1. **Measure normalization.** Probability measure on each period cell is essential for the difference estimate and for the cost of a discarded tail. Multiplication by a broadened bump followed by integrating its center over a period cancels the common bump integral in the sampling inequality, even for signed or complex sums at exponent one. The carrier may be modulated away. The lift to the rotated cover has degree $|v|^2$ and preserves probability norms.
2. **Artificial time leakage.** The lower bound uses a cutoff supported inside the observed interval. Its derivative contributes exactly the squared derivative norm divided by $T^2$ after integrating over temporal frequency. The upper bound uses a bandlimited majorant and is allowed to use the whole time axis. Interchanging these arguments would leave uncontrolled tails. A static detector is essential.
3. **Propagation on the bad part of the mask.** On an orbit, a visit to the mask with Poisson average below $d$ bounds the mask time in the surrounding unit interval by $2\pi d$. Integrating the unweighted submean, changing variables back and summing the unit-interval Poisson suprema therefore costs $O(d)$. This remains valid on closed or stationary orbits and for varying translation vectors.
4. **Many outputs and discarded mass.** The filter count may grow as the selection mass $q$ decreases. Fix it before passing to the sequence limit. The telescoping pointwise sum of filter weights is at most one, so the squared sum is at most one too. This prevents a factor $1/q$ from multiplying the discarded squared mass. The lower bound on the output mass is independent of both $q$ and the tail parameter. Choose the tail first. For the grouped assertion the within-group terms are subtracted before using uniqueness.
5. **Repeated long differences.** The explicit example with $N=s^4$ gives unbounded multiplicities even at radius comparable to $N^{3/2}$. The short-time argument never uses a global bounded count there. For a fixed difference the midpoints of two realizations have longitudinal components at most $w/|h|$ along that difference. The perpendicular components differ by $O(w/R)$ on the same side. Opposite signs would invalidate this calculation without the sector restriction.
6. **Rational directions.** Subtracting two frequencies cancels the twist exactly. Both endpoints, rather than just one, have small dot product with the primitive difference direction. Two distinct primitive directions in enlarged strips would have integer determinant between zero and one in absolute value, an impossibility. A point near a random boundary belongs to an enlarged strip, so its deletion probability has no multiplicative factor for the number of directions.
7. **New seams.** The longitudinal period is genuine. The transverse seams introduced by copying can spoil one cell. A square of side 12 contains an intact square of side five on one side of the seam for large transverse period. For the upper bound a unit square meets at most two copies, each controlled by finitely many original cells. The copied rectangle need not tile the original torus.
8. **Transverse window.** The expectation of the unnormalized squared norm equals one, with potentially large fluctuations. Use the norm-biased law to control both normalized observed mass and weighted Fourier tails. Distinct original transverse frequencies on a longitudinal line differ by integer multiples of $2\pi/P$, so averaging the shift over $P$ removes all their cross terms. A twist in either coordinate is allowed.
9. **Independent line count.** For retained points on a fixed line, squaring the transverse coordinate maps each sign to an interval of length at most $2G/T$ with derivative at least $2b$ on the original data. Enlarging its inverse image by $J/H$ gives $O_J(1)$ grid positions. For fixed difference the possible transverse coordinates vary by $O_J(Y/H)$. The circle graph has slope $O(Y/R)$ there, with additional horizontal uncertainty $O_J(Y/(RH))$. Dividing the resulting span by the exact grid spacing $2\pi/(N|v|)$ gives $O_J(1+M^{\gamma-\delta}G^3)$ lines. This is a count per difference, so there is no sum over lines or over directions in the constant.
10. **Deletion at arbitrarily small density.** A fixed truncation error would swamp the desired bound. The upper argument instead expands each rounding error in an absolutely convergent Taylor series, with sum of norm factors at most $\exp(\pi/2)$. Averaging in the shift pays for merged frequencies. The exterior intensity after removing strip squares has bounded integral of its absolute value and bounded high-frequency variance. This avoids summing a triangle inequality over all strips.
11. **Mixed data.** Projecting an unobserved solution onto an arbitrary frequency set need not preserve the cancellation. The necessary condition on the radius is obtained after temporal selection, with an outer tail tending to zero and affine sector multipliers. It gives no lower bound for unrestricted data at sublinear time. Nor does any argument here rule out periods growing faster than every power of the time.

## Computational checks

The integer calculation uses rational enclosures and arbitrary precision totals. A pixel score before summing over pixels is bounded in modulus by $144(B+8)$ in the notation of the certificate, within signed 64-bit range. The absolute rounding allowance is charged even if the ordering of two nearby pixels changes. The strict bounds in the manuscript exceed the rounded upper endpoints in the log.

The growing-period search is numerical. A second implementation computes the two spatial antiderivatives using exponential differences, evaluates time independently by Gaussian quadrature and checks the entire bottom eigenpair, normalization, shell and cell constraints. It shares no FFT or matrix assembly code with the optimizer. The cover regression tests include a non-axis direction, a nonzero twist, both orders of the two period lengths and a collision case with 81 frequencies rounding to 48. The reconstructed values agreed within $10^{-12}$. These are finite regression tests. No statement about a limiting minimum follows.


## Priority comparison

The search covered arXiv, web-indexed Hexagon material, journal records and the earlier manuscripts in this repository. Search terms included growing period, scale-free sampling, rough tori, high-frequency control, thick sets, spectral projectors on annuli, and resonant directions.

| Related work | Overlap and limitation of the comparison |
| --- | --- |
| [Kovrijkine, Theorem 3](https://arxiv.org/abs/math/0012186) and [Nazarov, §3.4](https://www.mathnet.ru/eng/aa397) | Sampling on bounded bands and sparse spectra is prior work. A bounded number of exact circles is insufficient for the proposed counterexample. |
| [Anantharaman and Macià](https://doi.org/10.4171/JEMS/460) | Resonant directions and lower-dimensional propagation on tori have an established theory. Their observability statement concerns open subsets on a fixed torus. |
| [Burq and Zworski](https://doi.org/10.5802/ahl.19), [Le Balc'h and Martin](https://arxiv.org/abs/2304.08050) and [Burq and Zhu](https://arxiv.org/abs/2509.23965) | Respectively, rough two-torus control, planar periodic observation including potentials, and rough space-time observation criteria. The constants for a given set cannot simply be used for an arbitrary sequence of varying masks, periods and twists. |
| [Germain and Rydin Myerson](https://doi.org/10.1017/fms.2022.18) | Spectral projectors and thin annuli. A global norm estimate on the rescaled torus may lose powers of scale and does not on its own give the lower bound. |
| [Green and Kleinhenz](https://arxiv.org/abs/2604.11695) | Euclidean sufficient conditions and propagation. The cell hypothesis here allows arbitrarily rough masks and imposes a growing square period. |
| [Convex spectra](../papers/convex-spectra.pdf), [diffuse angular momentum](../papers/diffuse.pdf) and [slices](../papers/slices.pdf) | Earlier work in this repository supplies the affine filters, selection method, signed sampling and gluing argument. |

I found no exact match for the combined time, period and frequency bounds in the sources checked. The parts most worth comparing further are the reduction to disjoint primitive strips and the change of transverse period with a uniform count after rounding. This search cannot establish priority. The note makes no claim to have introduced the Weyl denominator, rational directions, the underlying sampling estimates or the general thickness question.

