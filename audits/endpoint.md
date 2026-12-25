# Small deletions and the planar endpoint

[Density note](../notes/density-deletion.pdf) · [Endpoint analysis](../notes/planar-endpoint.pdf) · [Problems](../notes/thick-set-observability-problems.md)

The unrestricted estimate is open here. The working notes and this review are AI-generated and have no human or formal verification.

## What the calculation establishes

- The density note uses a quarter-arc before pairing. Without this restriction, nearly antipodal differences defeat the asserted overlap count. At separation of order $R/r$, the localized squared-radius uncertainty is $O(R/r)$, the Jacobian is bounded below by a constant times $R^2/r$, and the ratio of image area to Jacobian is $O(1/r)$. The two weighted factors have different roles. The angular sum controls the product factor and the sum over fat rectangles controls the multiplier factor.
- The interpretation of the original angular sum needed correction. Even $a_n=2^{-n}$ gives order $\log L$ when the denominator is the tail sum plus $1/L$. The loss in this argument cannot by itself force sparse directions. This example gives no lower bound for the observation cost.
- In Theorem 2 of the endpoint note, group levels from $2^j$ to just below $2^{j+1}$. Each group has at most a constant times $2^j$ different dyadic width classes. The two factors then cost $C2^j\kappa_R$ and $CB_j$ on unit data. Absent levels contribute zero. Cauchy–Schwarz with a summable geometric weight proves the moment implication. A single pair separated at a very late level shows why the moment is an additional condition.
- In Theorem 1 dual lattice separation is essential. For long differences two bounded boxes suffice. For short ones, thicken the annular strip by a fraction of the separation. The boundary contribution to its area is at most a constant times the shell width. This yields a fourth-moment estimate with no frequency dependence at fixed lattice. The estimate deteriorates when the dual separation tends to zero.
- Theorem 3 is an equivalence for the weak question. Dilate both state and deletion when changing shell width. A smooth Fourier truncation of a compact time cutoff has tails, which must be subtracted. In the reverse direction the cell threshold gives an exceptional fraction at most $\epsilon$ and residual squared norm at most $\sqrt\epsilon$. The spatial dilation makes the shell width tend to zero while the cell density still tends to zero. The stronger problem requires uniform integrability.

## Priority and limitations

[Carbery and Seeger](https://doi.org/10.1093/qjmath/51.2.155) are the antecedent for the tile decomposition. [Carbery, Iliopoulou and Wang](https://doi.org/10.4171/RMI/1463) use a different density exponent with a frequency loss. [Barceló, Bennett and Carbery, Theorem 1.2](https://doi.org/10.1017/S1446788708000694) prove a sharp double logarithm for radial measures tested with a family of rectangles of different eccentricities. That functional is different from the second moment at a single aspect ratio in the density note. Its counterexample does not settle this endpoint.

[Kim and Ko](https://arxiv.org/abs/2511.04503) study weighted wave envelopes. [Cairo](https://arxiv.org/abs/2502.06137) precludes simply invoking the general Mizohata–Takeuchi conjecture. [Le Balc’h and Martin](https://arxiv.org/abs/2304.08050) supply the periodic comparison. The fixed-lattice upper bound uses standard fourth-moment reasoning. The norm equivalence is elementary. No priority claim is made for either. The earlier Claude calculation is credited in the density note. Its historical numerical runs were not independently reproduced here.

For moving detectors, see the [separate audit](convex-spectra.md). Uniformity at fixed period does not resolve the unrestricted moving-detector problem on the line.
