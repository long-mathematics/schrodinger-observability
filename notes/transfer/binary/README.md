# Binary trees and a dense obstruction

**The planar problem remains unresolved.** The proofs here are mathematical working notes with separate AI reviews. They have not been formally verified. No priority claim is made.

## Connection to the planar problem

For every fixed $0<\eta\le1$, do there exist $T,c>0$ such that every measurable static detector $A$ meeting every lattice unit square in area at least $\eta$ satisfies

$$
\frac1T\int_0^T\int_A|e^{it\Delta}f|^2\,dx\,dt\ge c\|f\|_2^2
$$

in the plane? The first transfer note, [plane-line.pdf](../../../papers/plane-line.pdf), treats the equivalence with moving thick slices on the line, separately for some finite duration and for all prescribed durations. The local density note formulates a stronger sufficient line estimate and proves it for any one density range at a time. This section treats all density ranges together in a restricted family.

On $J=[-1/2,1/2]$, set $u=e^{it\partial_x^2}f$ and $W(t,x)=\tfrac12\int_{-1}^1 |u(t,x+y)|^2dy$. The unrestricted sufficient estimate is

$$
\forall\epsilon>0\quad\exists C_\epsilon<\infty\quad
 \int_E W\le\epsilon\|f\|_2^2+C_\epsilon\int_E|u|^2
 \quad \text{for all } f\in L^2(\mathbb R),\ E\subseteq J\times\mathbb R
 \text{ measurable}.                                           \tag{V}
$$

It is equivalent by normalization to transfer of vanishing measurement along arbitrary unit sequences. Necessity for the primary question has not been established. In particular a counterexample for arbitrary events would still need to give thick moving observations at arbitrarily long durations.

## A theorem for unbounded binary trees

The input has Fourier support in finitely many unit half-width frequency bands indexed by integer centers. Their number is unbounded. Use any binary tree of successive groups in frequency order. Write $b_U=1+\operatorname{diam}(U)$ for a group of centers. At a split into $L,R$ put $b=b_L+b_R$ and $g=\operatorname{dist}(L,R)$. In particular, for every fixed $\lambda>1$, (V) holds in this class under

$$
g\ge A_\lambda b^\lambda
$$

at every split, for a sufficiently large fixed $A_\lambda$. This allows arbitrary shapes and positions of the envelopes, phases, unequal mass splits and distinct gaps at the same depth. More generally one can use a fixed number of generations to make the descendant bands narrow enough for the time-frequency overlap argument.

The actual conclusion controls the transported positive density $D=\sum_k w*|u_k(0)|^2(x-2kt)$, with $w(y)=(1+y^2)^{-10}$. It dominates $W$ up to an absolute constant. If a moving detector covers at least $\eta$ of each lattice interval of length $L$ at almost every time, its integral of $D$ is at least $c(L)\eta\|w\|_1\|f\|_2^2$, by comparability on each interval. Take half of this normalized constant as tolerance in the estimate for $D$. This gives a positive lower bound in the stated class without deleting any part of the detector. No computable optimal constant is asserted. A chosen time unit can be changed by parabolic dilation with the band and gap hypotheses imposed in the resulting units.

## Proof guide

1. **[part2.md](part2.md)** gives the integrated fourth moments and estimates for correlations at all nodes at once. An affine cube crossing a binary split can change sides along only one cube direction. This yields a summable source term. Time dephasing bounds the inherited terms without choosing a frame after absolute values.
2. **[part2-continuous.md](part2-continuous.md)** proves transfer first under quadratic gaps. Select independent leaves using their shares at a base point, and split every node hit by a selection. The probability that a pair stays together is a polynomial of its common ancestor's share. Spatial random translations propagate the small observation to every selected path. The estimates on mixed terms show that the average sum of terminal squares is close to the sum of leaf squares. The number of sampled paths is held fixed through the sequence limit.
3. **[part2-powers.md](part2-powers.md)** handles every fixed $\lambda>1$ by distinguishing small and large differences. Only a bounded number of generations enter the high range. **[subquadratic.md](subquadratic.md)** gives a second derivation.
4. **[part2-switch.md](part2-switch.md)** replaces the growth at every level by a condition on widths several levels down, initially allowing the gap ratio to depend on tolerance.
5. **[part2-fixed.md](part2-fixed.md)** establishes the strongest binary version. Fix $d,K_0$. Require $R_I=g/b\ge A$ and every descendant at depth $d$ to have width at most $K_0R_I$, using a leaf if the path ends earlier. Here $A$ can be fixed sufficiently large before the tolerance or coverage is chosen. At most $2^d K_0R_I$ leaves can then lie under that split. The count increases strictly up each path and pays for the remaining errors. A separate heavy-band proof by the maximum principle avoids the variation estimate when the widths grow unevenly.
6. **[cascade.md](cascade.md)** gives a separate proof with a Haar small-value estimate for binary digit progressions whose rank may grow subject to its equation (1). Its proof uses the circular martingale in **[siblings.md](siblings.md)**. The physical conclusion alone follows from the general binary theorem without its extra rank assumption.

The independent reviews cover the cascade ([audit-cascade.md](audit-cascade.md)), continuous paths ([audit-continuous.md](audit-continuous.md) and [continuous-audit.md](continuous-audit.md)), power gaps ([audit-powers.md](audit-powers.md)) and the change of gap hypothesis ([audit-switch.md](audit-switch.md)). A missing initial spatial phase in the martingale was corrected in the bundled proof. In the notation of the path calculation the exponential contains $d_j(x+H_{<j})$. The base point is initial information. This correction keeps both the conditional uniform angle and the frequency support of the error. The closing display delimiter was also repaired.

## The dense obstruction

**[dense-test.md](dense-test.md)** tests the actual mixed comparison in the new proof. On two consecutive halves of $m$ equal arithmetic modes the temporal mean of the squared normalized mixed correlation is

$$
\frac{24}{\pi^2}
  \left(\frac83\log 2-\frac{11}9-\frac\pi6\right)\log m+O(1).
$$

Even one node violates an absolute bound. Summing with the parent weights over a balanced depth-$d$ tree costs order $d^2$. A broad envelope realizes the obstruction with genuine normalized line inputs. Yet direct orthogonality of ordered space-time differences gives a final stopped variance at most $1/(2M+1)$ in the periodic model for every normalized coefficient vector and every tree, where $M$ is the number of sampled paths. The line realization is also estimated. The obstruction is to the proof, and does not give invisible waves.

## Other approaches retained for further work

**[bracket.md](bracket.md)** proves a martingale estimate when the total predictable variance is close to a positive target fixed by the initial information. Conditional directions may change, and individual steps may be large. The proof uses a supermartingale until a step would nearly exhaust the target. **[intervals.md](intervals.md)** gives a complementary inequality using the martingale of the event's conditional probabilities. These are auxiliary probability results. Their application to a general spectral tree remains open.

**[part2-digit.md](part2-digit.md)** investigates approximate area coincidences for binary digits in a fixed large base, beyond the bounded-depth hypothesis. Its angular estimate has a local flatness hypothesis. **[digit-resonances.md](digit-resonances.md)** treats a different set of arithmetic arrays using a random quadratic form on the digit labels. These two exploratory notes are included for continuity. They are outside the independent review of the main hierarchy result, and no main theorem depends on them.

## The first missing assertion

In the unrestricted problem (V) above is still unproved. More specifically, in the polynomial stopping strategy it is unknown whether for all diffuse invisible sequences of general line waves the sum of squared sibling fields on the **original** detector tends to zero when averaged with the local leaf shares, and whether the resulting positive sum approaches a fixed-bandwidth expression in integrated absolute value as the number of paths tends to infinity. In the general setup use the earlier smooth overlapping packet partition, averaging over shifted binary grids and retaining nearby off-diagonal pairs in the fixed-bandwidth expression. This differs from the isolated leaves in the present notes.

The two steps in the restricted proof are (15) and the consequence of (18) in [part2-continuous.md](part2-continuous.md). Disjoint sibling bands and the small relative width along paths justify the first. The cube estimate and the bounded number of refinements to recover temporal orthogonality justify the second. Both features can fail in dense groups. The arithmetic calculation excludes extending (4) of [part2.md](part2.md) directly. Further efforts should preserve the signs of the mixed contributions beyond the common-ancestor grouping, or produce a near-invisible hierarchy with synchronized refocusing on a single detector. The prescribed-time and higher-dimensional objectives remain open here.

## Verification

Run the following in this directory with Python 3 and assertions enabled.

    python3 check.py

The reference output is [check.out](check.out). The calculations use integer or rational arithmetic until the display stage. There are 30 binary cube tests, nine arithmetic moment computations including all frequency collisions, four direct enumerations of the raw quadruples, and 90 comparisons between the signed ordered-pair expansion and the stopped variance identity for flat, irregular and highly unbalanced tree masses. These finite checks do not prove the analytic implications.

[Back to the transfer results](../README.md)
