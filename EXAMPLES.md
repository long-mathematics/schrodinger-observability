# Detectors, waves and decay

[Back to the manuscripts](README.md)

## When should you switch on a detector?

Consider a free quantum particle on the unit interval with zero boundary values. A detector watches only part of the segment and can run for half a period. Should it stay on for one continuous stretch?

[Paper VII](papers/moving-windows.pdf) gives an exact answer. **Watch the first and third quarters.** This schedule maximizes the minimum signal over all unit-norm initial states for every observation subinterval. For a detector covering the segment from 1/24 to 1/4, it beats every continuous half period. The reason comes from arithmetic. Differences of integer squares are odd or divisible by four. The two observation windows cancel the interference terms in both cases.

Even a badly timed schedule works if the total active time is positive. For the free Schrödinger equation on a standard torus in any dimension, a fixed nonempty open region and a fixed time horizon, the cost of recovering the initial squared norm grows at most like $\exp(C/\mu)$ as the active time $\mu$ shrinks. The bound holds however that time is split up. On the Dirichlet interval, this uniformity answers [the question following equation (34) of Hante, Sigalotti and Tucsnak](https://arxiv.org/pdf/1108.4327v2#page=10).

The exponential dependence has a physical explanation. If the detector misses a ball, put a narrow Gaussian packet inside it and switch the detector on for one short interval. Only an exponentially small tail reaches the detector during that time. This gives the matching order for the worst schedule on the torus and in Euclidean space.

### From observation to damping

In Euclidean space, a bounded, nonnegative, uniformly continuous detector works exactly when its average signal weight has a positive lower bound on every cube of some fixed size. This answers [Green and Kleinhenz’s first question](https://arxiv.org/pdf/2604.11695v1#page=4) in every dimension, with the same bound on cost for intermittent observation. The proof moves a small window at the velocity of each Fourier mode. This cancels the linear part of the phase and brings Jensen’s inequality into play.

Their second question asks about wave decay. Paper VII gives a result for **time-independent damping**. Suppose every cube of some fixed size contains a ball of a common positive radius where the bounded nonnegative damping stays above a fixed positive threshold. The balls may be irregularly spaced. With one extra derivative of initial regularity, the wave energy is integrable over time and satisfies

$$
E(t) \le \frac{C}{1+t}\left(\lVert u_0\rVert_{H^2}^2+\lVert v_0\rVert_{H^1}^2\right).
$$

This includes zero mass. For each fixed initial state, $tE(t)$ tends to zero. Across all initial states the displayed rate is optimal at zero mass, even for constant damping.

[Proofs and scope](papers/moving-windows.pdf) · [Audit and prior work](audits/AUDIT-OBSERVATION.md) · [Reproducible checks](checks/check_observation.py)

### Can damping work without a single open ball?

**Yes.** Imagine putting a piece of a fat Cantor set in every unit cell. The damped patches can have positive volume yet contain no open ball, and their positions can vary from cell to cell.

[Paper VIII](papers/thick-damping.pdf) answers [Green and Kleinhenz’s second question](https://arxiv.org/pdf/2604.11695v1#page=4) for bounded, nonnegative, time-independent damping in every higher dimension. With one extra derivative of data, **uniform polynomial energy decay holds exactly when the average damping has a positive lower bound on all cubes of some fixed size.** This includes massless waves.

Suppose the damping exceeds a fixed positive threshold on at least a fraction $\eta$ of each such cube. For every exponent $0 < \gamma < 2\eta/(d-1+2\eta)$ the paper proves

$$
E(t) \le C_\gamma (1+t)^{-\gamma}
\left(\lVert u_0\rVert_{H^2}^2+\lVert v_0\rVert_{H^1}^2\right).
$$

For example, half coverage in the plane gives every exponent below one half. The paper gives a logarithmic correction at the upper endpoint. The best rate for arbitrary measurable damping remains open.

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
