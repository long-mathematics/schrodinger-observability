# Audit of moving thick detectors on the line

[Working paper](../papers/moving-line.pdf) · [Source](../papers/moving-line.tex) · [Numerical checks](../checks/moving-line/)

26 December 2026. AI-assisted mathematical review, including separate proof and counterexample analyses and an independent adversarial AI reading of the principal arguments. The final line change of variables and numerical appendix were checked separately in the drafting pass. No human review, formal verification or priority certification is claimed.

## Verdict

The arguments support the stated special cases, reduction and exclusions. **Unrestricted moving observation is unresolved.** For each fixed coverage we need a single duration with a strictly positive lower bound over all states and all masks. To refute it we need one fixed coverage for which the infimum vanishes for every duration. Decay of the bound as coverage tends to zero, or failure only for short times, would be insufficient.

## Proof checks

| Potential failure | Check |
| --- | --- |
| Analytic propagation could lose a factor for each frequency band. | Apply the outer factor to the original function before summing. Submean from half the height introduces the Poisson extension of the mask. The two derivative square integrals have bounded total norm after taking the invisible limit for fixed exponential parameter. Only then let the parameter grow. |
| Removing the Hardy denominator could introduce a persistent error. | Each band uses two consecutive height differences. The additional squared errors are summable in the squared heights and tend to zero at each fixed height. The later smooth cutoffs are a fixed finite family once the relative bandwidth is fixed. |
| A boost might change the detector being tested. | Transport the detector with the state in each auxiliary computation, then return to the original coordinates. Slice thickness is invariant. The flux estimate uses a single initial supporting line for the convex path. |
| A very steep path might match the selected group velocity. | After subtracting that line, on one of the two interior intervals the path velocity has opposite sign to the carrier. The reciprocal relative velocity has both size and total variation bounded by a constant divided by carrier frequency. No bound on acceleration is invoked. |
| Smoothing could lose the endpoint exponent. | Integrate the primitive difference by parts in space against the demodulated density. This supplies the small relative bandwidth. Choose the smoothing multiplier large, then the bandwidth small, then pass to high frequency. The Brownian argument gives a random path-dependent constant using integrated increments. |
| Noninteger shifts can break the unit-cell condition. | Fill the whole line during ramps for the lower limit. The normalized cost is at most the ramp time fraction. In the opposite direction approximate a fixed trial on a bounded window before increasing the step count. The translated word on each hold uses a disjoint block with the negative shift. |
| Every staircase is observable, so the limit might seem positive. | The variation and Lipschitz bounds diverge. A sequence of positive infima can tend to zero. Smooth ramps do not remove this issue. |
| Fractional revivals have parity cancellations. | The squared finite Fourier transform leaves two possible differences for even denominators. Exactly one parity survives, doubling the spacing. The packet prefactor squared is bandwidth divided by width-to-spacing ratio. |
| Large quadratic phases invalidate compactness of the packet sum. | For bounded chirp use injectivity of convolution with a complex Gaussian. Otherwise remove the common chirp, extract coefficients on the unit circle and use equidistribution of the resulting graphs. The limiting constant Fourier coefficient in the auxiliary variable is nonzero for every spatial point. |
| A short observation interval might sit at a revival. | The rational count includes exterior centers and the inverse interval-length term. The small-denominator contribution tends to zero with period divided by bandwidth for each fixed positive duration. The tail costs a constant times the squared separation threshold plus a vanishing term. |
| An arbitrary background could cancel the Gaussian profile. | Apply a Gaussian filter to the entire wave first. Strong local convergence and differentiation make the comparison error small relative to the filtered norm. Fix the relative filter width before taking the sequence limit. Weak convergence on a circle is insufficient for this argument. |
| A focus can escape the time interval. | For any auxiliary time use the more distant end quarter. The scaled reciprocal time has uniformly bounded positive Jacobian there. The new frequency variable is minus the old position divided by twice the scale. Plancherel recovers the full mass in the tested interval, even for unbounded focus times. The weak-profile conclusion here is for the line only. |

The periodic searches deliberately used three different phase patterns, with a spread constraint. The grid detector is admissible for the lattice convention, and broad truncation transfers each fixed finite trial to the line in the limit. The integrated values are quadrature estimates. Agreement between two rules gives no lower bound. None of the 18 runs or the analytic exclusions covers all possible diffuse superpositions.

## Priority and scope

The comparison covered static thickness, moving observation and moving boundaries, time-dependent controls, measurable space-time sets on tori, Talbot revivals and quadratic theta sums, including searches of arXiv and Hexagon. The following distinctions matter.

* [Huang, Wang and Wang](https://doi.org/10.1007/s00220-022-04454-2) treat the static line problem. The present flux bound is uniform in the convex path and allows a time-varying primitive.
* [Burq and Zhu](https://arxiv.org/abs/2509.23965) include measurable space-time sets on a fixed one-dimensional torus. Passing to arbitrary periods, masks and fixed physical observation time needs additional uniformity.
* [Achache and Hoang](https://doi.org/10.1007/s10883-023-09640-6) change the domain of the evolution. Here the detector moves in the whole line.
* [Berry and Klein](https://doi.org/10.1080/09500349608232876) and [Cellarosi and Marklof](https://doi.org/10.1112/plms/pdw038) give classical context for fractional revivals and theta transformations. The issue here is a lower bound against masks selected after seeing the intensity, uniform in the period and initial chirp.
* Earlier work in this project includes [moving windows](https://hexagonmath.org/2612.07742), [simultaneous projections](../papers/cylinders.pdf), [convex spectra](../papers/convex-spectra.pdf) and the [planar reduction](../papers/strips.pdf). The planar consequences are conditional on that last argument. The moving-line proofs do not require the planar reduction.

No exact antecedent for the combination of hypotheses and conclusions was located in this search. Classical tools include Logvinenko–Sereda sampling, Hardy space estimates, Galilean and pseudoconformal symmetry, Poisson summation and rational approximation. The search cannot exclude equivalent formulations or recent unindexed work.
