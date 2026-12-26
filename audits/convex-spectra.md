# Uniform observation over varying masks

[Manuscript](../papers/convex-spectra.pdf) · [TeX](../papers/convex-spectra.tex) · [Checks](../checks/check_convex_spectra.py)

Separate AI proof checks covered the geometry, the iteration, the constants and the two-shell argument. They found no blocking defect. This is an internal audit without human review or formal verification.

## Attempts to break the proof

1. **Differences parallel to an edge.** Every pair realizing a fixed horizontal difference must be the two extreme points of an entire section. Three equal lengths force both endpoints of the middle section to lie on segments. This covers polygons with parallel sides. A collinear set of three points fails the vertex hypothesis.
2. **Short visits to the mask along a translating line.** Global area does not control the time spent on the mask along each ray. Instead the triangular autocorrelation bounds the exceptional area by $2\pi d$. The argument in Section 4 controls even the Poisson average of the exceptional indicator. It works without periodicity of the direction of the ray.
3. **Nearly flat polygons and vanishing residual weights.** The optimization is over all consecutive vertex blocks of the original polygon. No vertex is removed when its residual reaches zero. At least four vertices are required by the mass cap. The enlarged cap argument bounds the first moment by less than $9q$ before rounding up to $64q$.
4. **Soft projections overlap.** The sum of all Gram entries is at most one by telescoping. Each entry is at most $64q$ by using the earlier step. Squaring and summing gives the variance bound including the factor two for repeated differences. The lower bound on the number of steps uses the upper bound on the residual decrease.
5. **Cost.** Each exponent in the expansion is nonnegative on the entire initial spectrum. The signed expansion costs one exponential and the Poisson inequality costs a second. The bound is too small for practical numerical use.
6. **Moving masks.** A Bloch fiber shears the mask in space at each time. The shear preserves space-time area even if it is not a torus automorphism across the time seam. Extension by zero for shorter intervals changes the density to the active area divided by a full period cell.
7. **Irrational lattices.** Theorem 8 uses packing in bounded boxes, without assuming discrete projections of the dual lattice. The constant depends on lattice separation. Passing to arbitrarily large periods at fixed time would be an error.
8. **Tail amplification.** A sharp cutoff need not preserve invisibility. First fix the inner width to control the tail in norm, then the cap mass, and only then let the outer width tend slowly to infinity. On the outer annulus the recombined multipliers have sum of squares at most one. Bounding the discarded annulus after distributing absolute values over the signed expansion would invalidate this argument.
9. **Static versus moving.** The time filter in Theorem 8 averages observations over shifted intervals. This is why the planar periodic theorem assumes a static detector. The circle theorem does not use that filter.

## Priority check, 25 December 2026

- [Zygmund (1974)](https://doi.org/10.4064/sm-50-2-189-201) is the fourth-moment antecedent. [Fournier, Theorem 1.1](https://arxiv.org/pdf/1407.3019) discusses Yudin's restriction theorem under one-sided spectral support. A global norm comparison does not give a lower bound on every mask of small prescribed area.
- [Burq and Zhu, Theorem 1.2](https://arxiv.org/pdf/2509.23965v2) treat fixed rough observation sets, including measurable space-time sets on the circle and potentials. [Burq, Germain, Sorella and Zhu](https://doi.org/10.1017/fms.2026.10199) study trace and observation for torus eigenfunctions. The comparison here is with one common lower bound for all masks of a given area.
- [Le Balc’h and Martin, Theorems 1.2 and 1.4](https://arxiv.org/pdf/2304.08050) treat fixed measurable periodic observation with potentials and uniformity in the Floquet parameter. Theorem 8 treats free waves and varies the mask at fixed lattice, area fraction and time. The Bloch transform itself is standard.
- [Saucedo and Tikhonov](https://arxiv.org/abs/2603.21950) handle lacunary bands on the line. The hypotheses differ from convex position. [Moving windows](https://hexagonmath.org/2612.07742v1) supplies a related analytic translation method.

**Priority correction.** [Nazarov, Section 3.4, Theorem 3.6](https://www.mathnet.ru/eng/aa397) already implies Theorem 1 and its immediate circle and eigenfunction consequences, with a stronger lower bound. Choose an integer slope preserving all differences of the finite spectrum, restrict to the corresponding circle orbits and average. The manuscript gives the details. The geometric proof is an alternative. Theorem 8 also requires controlling a fixed time interval for a flow with unboundedly many energy levels. The projection argument alone does not establish that result. No firstness claim is made.

## Numerical scope

The script checks the cap bounds on parabolic, circular and sheared spectra, the multiplicity and variance identities, product expansion, and a Gaussian Floquet calculation. The example cap masses are deliberately much larger than the conservative theoretical choice. Finite examples cannot verify the uniform theorem.
