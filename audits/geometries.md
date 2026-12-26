# Radial sets, cylinders and unions

[Radial paper](../papers/radial.pdf) · [Cylinder paper](../papers/cylinders.pdf) · [Bessel checks](../checks/check_radial.py) · [Cylinder checks](../checks/check_cylinders.py)

## Scope of review

Independent AI proof reviews examined the constituent estimates and then the assembled manuscripts. No blocking defect was found after clarifying positivity of the thickness fraction, measurability in mixtures, and the treatment of reflections. These are working proofs. No human review, external peer review or formal verification is claimed. Both arguments compare vanishing observation with vanishing observation against a local average. This permits combining components with gaps. Neither argument proves the comparison for every planar mask.

## Uniformity in the Bessel order

- The realization is specified by the unitary Hankel transform. This matters at order zero. No classical boundary trace is assumed at the singular endpoint.
- With a fixed residual cutoff, the Landau bound gives a local squared mass bound of order inverse energy to the power one third at high energy, uniformly in order. At bounded energy the contribution from a short interval at zero tends to zero, and large order is handled by the Bessel series. The residual cutoff is removed after these limits.
- At bounded local coefficients the limit has two spatial derivatives and one time derivative locally in squared norm. A density point supplies two vanishing spatial traces as functions of time. Zero extension introduces no boundary source. A quadratic supporting surface with spatial normal component one allows Holmgren uniqueness to propagate away from the trace.
- The steep turning-point calculation must precede normalization on a short interval. The limiting measure on the allowed side has density proportional to the inverse square root of the distance to the turn. Its total mass on the half-line is infinite unless the coefficient vanishes. The distributional identity also excludes a point mass at the turn.
- Sampling by averaged observed mass and normalizing by unweighted mass are different operations. Their ratio has a bounded expectation under the chosen law. A summable weight on neighboring intervals yields simultaneous local bounds. A nonvanishing normalized slope forces the selected interval to remain within bounded distance of an excluded steep turning point.
- In an oscillatory patch the exact Liouville transform leaves a bounded forcing term multiplied by the small parameter squared. Variation of constants gives an error of first order in that parameter. The two coefficients are vectors in time. Their inner product gives a single phase, so a sublevel estimate works against an arbitrary measurable radial weight.
- Angular summation is legitimate for each radial component about its own center. A general detector couples modes. For a finite union, the comparisons are applied separately before summing cube averages.

## Cylinder and planar transfer

- At bounded energy, truncating to finitely many vertical modes need not preserve invisibility. Heat regularization at a fixed positive time preserves it by submean. Analytic compactness in the vertical variable permits transfer to the mean before the heat time goes to zero.
- The simultaneous dyadic lemma is a weighted area integral. The mixed Hessian of the log potential is of order the small parameter, and the pure harmonic-majorant second derivative is bounded below by minus four times its square. The height cutoff has integrable second derivative uniformly at both ends. The auxiliary variables are passive. This controls the entire sum over scales.
- The largest vertical mode must be taken separately on each long interval. The two endpoint traces enter the total variation when changing variables under translation. The summed translation error is proportional to elapsed time, uniformly in the scale. A short fixed interval suffices for Jensen, and the logarithm of the overlap factor is Poisson integrable.
- A small individual weighted mass does not imply a small individual unweighted mass. The proof first restricts to fibers with nontrivial coverage, removes heavy modes there by Parseval and then uses two different mass measures in the disk selection. Gaussian tails give a fixed positive weighted capture before the target disk mass is chosen.
- The modes are grouped at the exact frequency centers. On one branch the curvature separates the centers of the nonzero difference convolutions. The zero difference is retained as a function of the continuous coordinate. The width for estimating the variance is fixed before choosing the disk mass. Invisibility is transferred only on a wider shell, which grows slowly after the disk mass is fixed.
- The square-root small-deletion upper bound uses local fourth moments and a one-sided dyadic decomposition. It needs one bounded spatial period. Passing to unbounded periods in both directions would lose the integer gap. The lower estimate for unions permits different directions and incommensurable periods, with dependence on the number of components and period bound.
- The global area fraction counterexample loses all fixed-scale thickness. An alternative example, the radial quadratic-phase detector in the radial paper, is thick and contains no positive-measure singly periodic subset, even modulo null sets. So the two criteria have distinct reach.

## Priority comparison, 25 December 2026

- [Le Balc’h and Martin, Theorems 1.2 and 1.4](https://arxiv.org/pdf/2304.08050) treat a fixed doubly periodic detector and allow potentials. [Niu and Zhao, condition (G) and Theorem 1.5](https://arxiv.org/pdf/2502.09312) use open product regions with periodicity in the Euclidean variables. The cylinder comparison allows arbitrary measurable masks and gives a uniform implication even without thickness.
- [Green and Kleinhenz](https://arxiv.org/abs/2604.11695) study a geometric control condition and [Le Balc’h and Yu](https://arxiv.org/abs/2602.18371) treat decaying scales. These hypotheses differ from fixed-scale measurable coverage of the union.
- [Huang, Wang and Wang](https://doi.org/10.1007/s00220-022-04454-2) give the line result and related turning-point methods. [Chen, Liu and Liu](https://arxiv.org/abs/2610.09850) give a related uniform thick-mask estimate for the absolute-value potential. The local wave comparison and compactness methods have close precedents. The latter preprint was checked through indexed material, with direct PDF access unavailable.
- [Wei, Duan and Xu](https://doi.org/10.1007/s00041-026-10235-5) characterize half-line observation. The comparison uses [their preprint](https://arxiv.org/pdf/2307.09592), especially Theorems 1.2 and 1.4, Proposition 3.3 and Remark 3.5. The frequency-position constant there is allowed to depend on the order. [Jaye and Sethi](https://doi.org/10.1007/s00041-026-10252-4) also treat Fourier–Bessel spectral intervals. A result for one order or radial data does not by itself sum over unbounded angular momenta.
- [Xu](https://doi.org/10.3934/eect.2026054) is a relevant 2026 Bessel-type observability paper. The journal restricted access to its full text. Its abstract and bibliographic record were checked. A full theorem-by-theorem exclusion of overlap with this paper remains outstanding.

The searches included arXiv, indexed Hexagon results and journal records. The specific comparisons sought were uniformity over orders and rough masks for every prescribed time, and transfer to an averaged weight without individual thickness. No matching simultaneous result was located in the material examined. No absolute priority claim follows.

## Reproducibility

Run the scripts linked above with assertions enabled. They check identities and finite examples including the critical Bessel order, the linear turning equation, forcing under the Liouville transform, the logarithmic Hessian and curvature spacing. They cannot rule out defects in compactness or limiting arguments.
