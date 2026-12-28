# From a static detector in the plane to a moving detector on the line

**The general thickness problem remains open.** The [plane–line paper](../../papers/plane-line.pdf) reduces it to a question in one spatial dimension. The moving detector may change shape and location at every instant. Its only constraint is a fixed minimum coverage in each interval of the prescribed length at almost every time.

Theorem 1 gives two equivalences. In the first, the observation time may depend on the thickness parameters. In the second, the time is prescribed in advance and the statements quantify over **all** thickness parameters. Bounds and lengths can change in passing between the two geometries. The [audit](../../audits/plane-line-audit.pdf) checks the distinction, including changes of frame, normalization after selecting a frequency band and the return to physical time.

## A sufficient estimate on the line

Write $J=[-1/2,1/2]$, $u=e^{it\partial_x^2}f$ and let $W$ be the average of $|u|^2$ over the interval of radius one centered at $x$. For every $\epsilon>0$, seek $C_\epsilon<\infty$ such that

$$
\int_E W(t,x)\,dx\,dt\ \le
\epsilon\|f\|_2^2+C_\epsilon\int_E |u(t,x)|^2\,dx\,dt
\qquad\text{for every measurable } E\subset J\times\mathbb R . \tag{V}
$$

The constant must be uniform over the allowed inputs and events. Equivalently, for unit inputs, a vanishing measurement forces the local average to have vanishing integral on the **same** event. For unrestricted inputs this would imply observability at every prescribed positive time by spatial iteration and parabolic scaling. Its necessity is unknown. A disproof of the original finite-time statement needs fixed positive coverage over arbitrarily long trials.

## Which spectra are covered?

In the tree results below the input has Fourier support in bands of radius one centered at integer sites. The tree gathers consecutive sites in frequency order. The depth, number of sites, relative masses and phases are unrestricted. The hypotheses apply after choosing the time unit.

| Setting | Conclusion and proof |
| --- | --- |
| Arbitrary spectra at one density range | [Single-density theorem](levels/onelevel.pdf) and [moving boxes](levels/boxes.md). The [ray selection estimate](levels/selected-rays.md) allows each ray to choose its own range, weighted by the mass of that packet. The [moving band tests](levels/marked-bands.md) take the largest response over all nearby bands and widths before averaging in packet mass. The sum over all ranges on a ray is open. |
| Binary tree | [Proof and limits](binary/). For example, at each split it suffices that the gap be at least a large fixed multiple of the sum of child widths raised to any fixed power greater than one. |
| At most $B$ children at each split | [Statement](branching/) and [unequal gaps](branching/unequal.md). The same power condition suffices for fixed $B$. The more general theorem controls widths a fixed number of generations down. |
| Arbitrarily many children at each split | [Progression theorem](progressions/). Child sites lie within $b\ge1$ of centers $v+iG$ drawn from a progression of length $M$, with $G\ge A M b^2$. The occupied labels have uniformly bounded multiplicity of each nonzero difference. |
| Some label sets with unbounded difference multiplicity | [Extension](progressions/extension.md) and [review](progressions/audit-extension.md). The same spacing condition suffices with a uniform fourth norm bound and uniform control of the small values of normalized label polynomials. Two independently varying sparse indices give an example. |

For the last four rows the result is (V) in the indicated class. The proofs in fact bound the transported sum of the individual packet densities. It has a positive integral on every moving thick detector, which gives a positive lower bound for the original measured energy.


A different class permits [coherent Gaussian packet sums with any fixed number of lattice directions](levels/theta-rank.md). The steps, overlap and quadratic phases may vary freely subject to convergence. For a [single one-index series](levels/theta-line.md) the error at penalty $e^s$ in (V) is at most $C/s$. The [matching examples](levels/theta-tail.md) also disprove a proposed bound on reverse relative entropy.

## What changes when the detector has spatial structure?

The [detector guide](detectors/) gives observation bounds when the separated progressions above have unrestricted labels, including consecutive ones. It covers [cellwise periodic patterns](detectors/combs.md) and [signed Fourier minorants](detectors/wiener.md). Both hypotheses allow the frequencies to vary in time and space. A [separate draft](detectors/lift.md) treats arbitrary input spectra with finitely many common detector frequencies. Its nonlinear estimate still awaits review.

For arbitrary line data, [moving Fourier measures](detectors/moving-measures.md) allows new frequencies at each instant under a common variation bound on the entire spatial slice. [Cellwise patterns](detectors/cell-scales.md) allows independent choices in every cell when the frequencies lie in finitely many common ranges, each extending from any $N$ to $N^P$ with fixed $P$. These working proofs await independent review.

## Reading the unbounded branching proof

1. The [cube estimate](partitions/cube.md) accounts for the interference created when a frequency group splits. Its loss is uniform in the number of children.
2. The [integrated estimates](progressions/estimates.md) control mixed products from different splits. The [stopping argument](progressions/stopped.md) samples $N$ paths from the root. A pair survives intact with probability $(1-r)^N$, where $r$ is the density share of its first common ancestor. Under bounded multiplicity the remaining squared error is $O_K((2N+1)^{-1})$ in the diffuse limit.
3. A [uniform small-value estimate on the circle](progressions/ap-sidon.md) excludes cancellation on a positive fraction of an angular period at a single split. Its [review](progressions/audit-sidon.md) treats both compactness at one frequency scale and escape across every scale.
4. Read the [conditional moment and martingale argument](branching/branching.md) from (B6) onward with the [changes for unbounded branching](progressions/transfer.md). They propagate a vanishing observation to the stopped groups on the original event. First hold $N$ fixed in the sequence limit, then increase it. See the [first review](progressions/audit-transfer.md) and [second review](progressions/transfer-review.md).

## Why the dense case is different

[Consecutive frequencies](binary/dense-test.md) give logarithmic growth in the second moment of an individual mixed correlation. The same example still has a small final stopped variance on the full space-time torus. Also, a normalized Dirichlet kernel tends to zero almost everywhere at a single time. Neither fact produces low observation throughout a long free evolution.

[Recombination](partitions/recombine.md) allows the intervals in a frequency partition to change with the time and the detector. Small measured energies of all pieces imply a small measured first moment of the full wave. Reversing this implication would be an additional step.

[Fast clocks](partitions/fast-clocks.md) tests a proposed counterexample using many short refocusing opportunities. It permits arbitrary new labels, repeated differences and phase resets across a sequence of periodic waves. The clock budget and grid resolution matter. The example below quadratic resolution uses different inputs at different stages.

A different approach uses [one common detector weight](progressions/spatial-test.md) and [Hilbert transforms along the rays](progressions/tangent-synthesis.md). The remaining sufficient estimate is (2) there. The signed linear term is controlled. The [angular estimates](detectors/stages.md) treat parts of the linearized synthesis. The nonlinear term (9) for arbitrary detectors remains open. A [full-period form](levels/magnetic.md) identifies the phase with a magnetic line integral and gives an exact exponential threshold at small mesh.

## Reproducibility and status

The [verification guide](../../checks/plane-line/) lists the scripts, reference outputs and dependencies. Each directory above includes the relevant internal reviews. These AI-generated working proofs have no claim of formal verification, external peer review or priority.

[Problem brief](../thick-set-observability-problems.md) · [Project overview](../../README.md)

