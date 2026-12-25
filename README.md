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

[Read the examples and proof ideas](EXAMPLES.md) covering optimal schedules, rough damping, slices and strips.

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
