# Angular interference on the plane

[Manuscript](../papers/angular.pdf) · [Source](../papers/angular.tex) · [Checks](../checks/check_angular.py) · [Radial and cylinder dependencies](geometries.md)

## Verdict

Two independent AI readings of the assembled proof and separate checks of the angular projection identity and the transport estimate found no blocking mathematical defect. The main theorem is a lower bound for arbitrary measurable thick masks subject to a concentration hypothesis on the wave. It permits an arbitrary interfering remainder. The unrestricted planar conjecture remains unresolved here.

The main proof is self-contained. The two spectral corollaries use additional results. The one-sided band corollary uses the simultaneous dyadic estimate from the cylinder paper. The bounded-difference corollary uses Nazarov and the uniform radial theorem. No human referee or formal proof checker has certified these arguments.

## Attempts to invalidate the bound

1. **Cancellation by the omitted modes.** Observing a projection does not suffice to observe the original wave. In Section 2 the projection is used only as a test vector. The full frame inner product equals the projected squared norm. Its discarded part is small by Cauchy–Schwarz, so a fixed amount of the *original* wave lies in the selected phase-space region.
2. **Unbounded angular center.** Directly estimating the angular derivative loses a factor of the distance from the origin. Subtracting the radial energy residual cancels the parallel momentum error. After division by the stated weight, the transverse coefficient is at most one and the radial coefficient is at most one for frequency length between half and twice the reference frequency. The remaining Gaussian moments are finite. The projection only uses one unit energy bin, so no spatial moment or energy bound on the interfering remainder is required.
3. **Caustics.** The unweighted overlap bound fails close to tangencies. The clipped Jacobian has a zero, but its negative logarithm has bounded Poisson integral because the crossing speed is at least one. For the largest angular error term at very large radius the admissible angle has length of order inverse frequency. Retaining the original radial window when enlarging the spatial cells is important here.
4. **Quantifiers.** Fix the retained fraction first. Choose heat time sufficiently large for the Poincaré error and only then the width of the phase-space region. Its overlap grows quadratically in the relative spectral width. The Poisson mass is positive and independent of that width. This gives a polynomial bound at fixed fraction, with no uniform claim as the fraction tends to zero.
5. **Changing origins.** Projections on distinct energy bins are orthogonal even with different origins because every rotation about a fixed point preserves the Laplacian. The scalar time filter commutes with each projection. Only a bounded number of bins meet the selected energy neighborhood, and the proof integrates over a set of filter parameters with probability bounded below.
6. **An infinite number of bands.** For the first corollary, a bound on each individual dyadic output would lose the number of scales. The summed estimate in the cylinder manuscript is essential. After choosing one normalized output, a fixed ratio range meets boundedly many of the original bands. The lower bound for a single angular window permits leaving all other modes in place.
7. **Large separation.** Opposite Gaussian vortices with a smaller growing order offset defeat any estimate making every cross integral small solely from order separation. The detector compensates their relative phase by a radial shift of an angular pattern. The tangential divergence has no normal flux across ring boundaries. The diagonal limits are positive and the normalized sum still has a positive limit.
8. **Can the concentration hypothesis be automatic?** A Fourier transform supported on angular arcs of total length much smaller than inverse frequency passes arbitrarily little mass through any linearly growing window. This follows from Cauchy–Schwarz at each frequency radius, uniformly even under translations. It demonstrates a limitation of the test. It gives no invisible wave.

## Priority comparison, 25 December 2026

- [Nazarov, Section 3.4, Theorem 3.6](https://www.mathnet.ru/eng/aa397) treats bounded multiplicity of nonzero differences. [Saucedo and Tikhonov, Theorem 2.2](https://arxiv.org/pdf/2603.21950) recall this estimate. That input accounts for the angular step in the second corollary. It also requires a [priority correction](convex-spectra.md) to the earlier polygon result. Consecutive growing bands have unbounded multiplicity, and the unrestricted remainder can have arbitrary spectrum.
- [Moving windows](https://hexagonmath.org/2612.07742v1) and [linear deletions](../papers/linear-deletions.pdf) supply the analytic time and Gaussian transport methods. The distinction to check here is the joint use of angular momentum and energy to capture a projected mass in the full state, and the weighted overlap at a tangency.
- [Green and Kleinhenz](https://arxiv.org/abs/2604.11695) impose a geometric condition. [Le Balc’h and Yu](https://arxiv.org/abs/2602.18371) use decaying spatial scales. [Jaye and Sethi](https://doi.org/10.1007/s00041-026-10252-4) study Fourier–Bessel spectral concentration. None of the statements checked supplies the arbitrary-mask, unrestricted-remainder conclusion of Theorem 1.

Searches included indexed papers, arXiv and Hexagon results for angular momentum, thick sets, radial and angular spectra, moving-window observation, Fourier–Bessel estimates and measurable detectors. No matching full result was located. This is a provisional comparison, with the access limits recorded in the linked geometry audit.

## Numerical scope

The script checks Gaussian moments, rotation commutators, the angular algebra, the three overlap regimes and the vortex integral. The three computed errors for the compensated ring contribution were approximately 0.01168, 0.000488 and 0.0000194. They illustrate convergence of the example. They cannot establish an operator inequality.
