# Schrödinger observability and wave damping

**How much of a wave can a detector miss?** On a circle, let the detector change shape at every instant. Give it a fixed share of space and time over one period. Even if we choose the detector after seeing the wave, it must record a positive fraction of the signal. The fraction can be tiny, but the same bound works for every waveform and every detector with that coverage.

[Read the proof](papers/convex-spectra.pdf) · [Check the assumptions](audits/convex-spectra.md) · [Explore the open problems](notes/thick-set-observability-problems.md)

## Where the geometry matters

| Setting | What the estimates give |
| --- | --- |
| Moving detector on the circle | A lower bound depending only on space-time area fraction over one period. The time slices may be empty. |
| Moving detector on the line with spatial period $L$ | The same fraction over time $L^2/(2\pi)$, by decomposing the wave into periodic components with a phase shift. |
| Static periodic detector in the plane | A common bound for every positive observation time, fixed lattice and positive area fraction. The shape may vary arbitrarily. |
| Static detector on the plane with no periodicity | Uniform estimates for several geometries. A positive fraction in every unit cell alone remains an open question here. |

A detector is **thick** if it fills at least a fixed positive fraction of every cube of some fixed side length. The central question is whether every such measurable detector observes all free Schrödinger waves in higher dimensions. For a fixed time $T>0$, the desired inequality is

$$
\int_0^T \int_S |e^{it\Delta}f(x)|^2\,dx\,dt \ge c\,\lVert f\rVert_2^2 .
$$

The constant must work at arbitrarily high frequency. Even experiments with very large finite matrices cannot establish this by themselves.

### What if we remove a little from every square?

In the plane, let the removed part fill at most a fraction $\kappa$ of each unit square. The [density note](notes/density-deletion.pdf) bounds the fraction of signal it can capture, up to time-dependent constants, by

$$
\sqrt{\kappa\,\log\log(10+R)}
$$

for data of frequency at most $R$. The [endpoint analysis](notes/planar-endpoint.pdf) removes the frequency dependence for a fixed periodic pattern and for waves satisfying a condition on how their energy is distributed across directions. It also gives a local norm test for the weaker goal of ruling out near-total concentration. **Removing the double logarithm for all measurable deletions and all waves remains open.**

There is a different tradeoff if we control what disappears on large squares. We can remove entire fixed-width strips at heights $1,4,9,16,\ldots$ forever. A square of side $r$ can lose area of order $r^{3/2}$. The [subquadratic theorem](papers/subquadratic-deletions.pdf) preserves the original observation time even for a deleted area of order $r^2/\log^p(2+r)$ with $p>1$, uniformly over all large squares. This condition excludes a fixed positive fraction at every scale.

## Manuscripts

| Question | Paper | Supporting material |
| --- | --- | --- |
| Can one bound work for every detector of a given area? | [Uniform observation of Fourier sums in convex position](papers/convex-spectra.pdf) | [TeX](papers/convex-spectra.tex) · [Audit](audits/convex-spectra.md) |
| How much can we erase at large scales? | [Schrödinger observation after deletions of subquadratic volume growth](papers/subquadratic-deletions.pdf) | [TeX](papers/subquadratic-deletions.tex) · [Audit](audits/subquadratic.md) |
| What happens at the planar endpoint? | [Small planar deletions](notes/planar-endpoint.pdf) · [Density note](notes/density-deletion.pdf) | [TeX](notes/planar-endpoint.tex) · [Density source](notes/density-deletion.tex) · [Audit](audits/endpoint.md) |
| When should a detector switch on? | [Moving windows and intermittent observation of the free Schrödinger equation](papers/moving-windows.pdf) | [TeX](papers/moving-windows.tex) · [Hexagon](https://hexagonmath.org/2612.07742) · [Audit](audits/AUDIT-OBSERVATION.md) |
| When does rough damping force decay? | [Polynomial wave decay for measurable thick damping](papers/thick-damping.pdf) | [TeX](papers/thick-damping.tex) · [Hexagon](https://hexagonmath.org/2612.07763) · [Audit](audits/AUDIT-THICK-WAVES.md) |
| What can a detector with empty interior see? | [Observing free Schrödinger waves through hyperplane slices](papers/slices.pdf) | [TeX](papers/slices.tex) · [Audit](audits/AUDIT-SLICES.md) |
| Can a whole infinite strip disappear? | [Schrödinger observation after deletions of linear volume growth](papers/linear-deletions.pdf) | [TeX](papers/linear-deletions.tex) · [Audit](audits/AUDIT-DELETIONS.md) |

The last four titles correspond to the older file labels VII–X. Use the standalone titles for citations. The [original archive](https://github.com/long-mathematics/aging-oscillators#observation-archive) preserves existing links and the exact submitted bibliography revisions for VII and VIII. The reading copies here use independent titles and updated repository links. The related papers on [gradient stability](https://github.com/long-mathematics/aging-oscillators/blob/main/papers/V.pdf) and [interval Gramians](https://github.com/long-mathematics/aging-oscillators/blob/main/papers/VI.pdf) describe the finite-dimensional observation problem.

<details>
<summary>Examples and proof ideas from the four earlier papers</summary>

## When should you switch on a detector?

Consider a free quantum particle on the unit interval with zero boundary values. A detector watches only part of the segment and can run for half a period. Should it stay on for one continuous stretch?

[Paper VII](papers/moving-windows.pdf) gives an exact answer. **Watch the first and third quarters.** This schedule maximizes the minimum signal over all unit-norm initial states for every observation subinterval. For a detector covering the segment from 1/24 to 1/4, it beats every continuous half period. The reason comes from arithmetic. Differences of integer squares are odd or divisible by four. The two observation windows cancel the interference terms in both cases.

Even a badly timed schedule works if the total active time is positive. For the free Schrödinger equation on a standard torus in any dimension, a fixed nonempty open region and a fixed time horizon, the cost of recovering the initial squared norm grows at most like $\exp(C/\mu)$ as the active time $\mu$ shrinks. The bound holds however that time is split up. On the Dirichlet interval, this uniformity answers [the question following equation (34) of Hante, Sigalotti and Tucsnak](https://arxiv.org/pdf/1108.4327v2#page=10).

The exponential dependence has a physical explanation. If the detector misses a ball, put a narrow Gaussian packet inside it and switch the detector on for one short interval. Only an exponentially small tail reaches the detector during that time. This gives the matching order for the worst schedule on the torus and in Euclidean space.

### From observation to damping

In Euclidean space, a bounded, nonnegative, uniformly continuous detector works exactly when its average signal weight has a positive lower bound on every cube of some fixed size. This answers [Green and Kleinhenz’s first question](https://arxiv.org/pdf/2604.11695v1#page=4) in every dimension, with the same bound on cost for intermittent observation. The proof moves a small window at the velocity of each Fourier mode. This cancels the linear part of the phase and brings Jensen’s inequality into play.

Their second question asks about wave decay. Paper VII gives a result for **time-independent damping**. Suppose every cube of some fixed size contains a ball of a common positive radius where the bounded nonnegative damping stays above a fixed positive threshold. The balls may be irregularly spaced. With one extra derivative of initial regularity, the wave energy is integrable over time and satisfies

$$
E(t) \le \frac{C}{1+t}\left(\|u_0\|_{H^2}^2+\|v_0\|_{H^1}^2\right).
$$

This includes zero mass. For each fixed initial state, $tE(t)$ tends to zero. Across all initial states the displayed rate is optimal at zero mass, even for constant damping.

[Proofs and scope](papers/moving-windows.pdf) · [Audit and prior work](audits/AUDIT-OBSERVATION.md) · [Reproducible checks](checks/check_observation.py)

### Can damping work without a single open ball?

**Yes.** Imagine putting a piece of a fat Cantor set in every unit cell. The damped patches can have positive volume yet contain no open ball, and their positions can vary from cell to cell.

[Paper VIII](papers/thick-damping.pdf) answers [Green and Kleinhenz’s second question](https://arxiv.org/pdf/2604.11695v1#page=4) for bounded, nonnegative, time-independent damping in every higher dimension. With one extra derivative of data, **uniform polynomial energy decay holds exactly when the average damping has a positive lower bound on all cubes of some fixed size.** This includes massless waves.

Suppose the damping exceeds a fixed positive threshold on at least a fraction $\eta$ of each such cube. The energy estimate holds for every exponent in the range

$$
E(t) \le C_\gamma (1+t)^{-\gamma}
\left(\lVert u_0\rVert_{H^2}^2+\lVert v_0\rVert_{H^1}^2\right),
\qquad 0 < \gamma < \frac{2\eta}{d-1+2\eta}.
$$

For example, half coverage in the plane gives every exponent below one half. The paper gives a logarithmic correction at the displayed threshold. The best rate for arbitrary measurable damping remains open.

The key is to look at waves with nearly the same frequency. An imaginary translation selects a small patch on the frequency sphere. Real translations then test the actual damped set, however fragmented it is. The cost grows only polynomially with frequency. The argument also answers the [polynomial part of Suzuki’s Problem 2](https://arxiv.org/pdf/2212.02481v2#page=6) for fractional Klein–Gordon equations of every positive order.

The data space matters. An undamped strip can carry high-frequency packets for arbitrarily long times. With only finite energy, some initial states have no polynomial rate at all.

[Proof and counterexample](papers/thick-damping.pdf) · [Audit and prior work](audits/AUDIT-THICK-WAVES.md) · [Reproducible checks](checks/check_thick_waves.py)

### Can we observe a quantum particle through a set with empty interior?

[Paper IX](papers/slices.pdf) gives a positive answer for detectors built from hyperplane slices. In the plane, imagine a detector made of horizontal and vertical line segments. The segments can sit at heights and offsets drawn from fat Cantor sets. The pattern can change from cell to cell, and the detector can contain no open ball.

The theorem requires a fixed segment length and a positive fraction of eligible centers in every sufficiently large square for each orientation. In higher dimensions the segments become disks in hyperplanes whose normals span the space. **The observation cost is independent of frequency for every positive time.** The proof uses the time frequency of the wave to recover the spatial coordinate missing from each slice. The integrable energy bound for damped waves then holds in this geometry as well.

**Does volume fraction alone suffice for Schrödinger observation?** This remains open here. A product of nowhere dense sets can have positive volume without containing a disk in any hyperplane. Paper IX reduces the general question to a sequence of finite matrix problems. Each minimum is positive. The missing step is a lower bound that holds as the matrices grow.

[Proofs and reductions](papers/slices.pdf) · [Audit and prior work](audits/AUDIT-SLICES.md) · [Matrix and Fourier checks](checks/check_slices.py)

### How much of a detector can disappear?

Imagine a working detector spread across the plane. Erase an entire strip of fixed width, stretching to infinity. You can also punch a dense collection of tiny holes of finite total area through what remains. **Every observation time that worked before still works.** The cost can increase.

[Paper X](papers/linear-deletions.pdf) proves this in every dimension $d\ge2$ whenever the volume erased in each cube of side $r\ge1$ is at most $Ar$, for a fixed $A$. The comparison even works for an individual wave. A wave that becomes invisible to a thick detector cannot be hiding most of its mass in a single tube of fixed width.

For the finite matrices, suppose the original least eigenvalue is at least $b>0$ and the replacement keeps the required fraction of each unit cell. If the same deletion bound holds up to the side $N$ of the torus, the new least eigenvalue is at least

$$
c(1+A)^{-C}.
$$

The constants are independent of $N$. With only the cell condition, the proof gives a lower bound that **decreases** as a power of $N$. The remaining challenge is a wave spread over many spatial regions and many frequencies at once.

[Comparison theorem](papers/linear-deletions.pdf) · [Audit and prior work](audits/AUDIT-DELETIONS.md) · [Checks](checks/check_deletions.py)

### Two open problems

1. **Uniform small deletions.** Can a high-frequency wave in the plane keep almost all its mass on a set that fills only a tiny fraction of every unit cell? The current upper bound on that mass fraction is of order $(\kappa\log\log R)^{1/2}$ at frequency $R$ and density $\kappa$. A bound that tends to zero with $\kappa$ and does not depend on $R$ is still missing.
2. **The main goal.** Is every thick measurable set in the plane observable for the free Schrödinger equation?

[Self-contained brief for anyone who wants to work on them](notes/thick-set-observability-problems.md) · [Working note with the log log estimate](notes/density-deletion.pdf) · [TeX](notes/density-deletion.tex)

Claude drafted the working note. The [endpoint analysis](notes/planar-endpoint.pdf) gives a further sufficient condition and explains why the original summation can lose even for uniformly distributed directions.

</details>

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
