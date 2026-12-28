# Alternating moderate and very large gaps

This replaces the power separation in [part2-powers.md](part2-powers.md) by a bounded-depth width condition and a large constant ratio. The result quantifies a useful portion of the fixed-ratio question, though it does not treat all fixed-ratio trees.

Use the setting of [part2.md](part2.md). Fix an integer $d\ge1$ and $K_0\ge1$. For each node $I$ with children $L,R$ write $b=b_L+b_R$, $g=g_I$. Assume

$$
g\ge A b,\qquad
 b_U\le K_0 g/b
      \quad\text{for each descendant at depth }d\text{ below }I .
                                                               \tag{1}
$$

If a branch ends earlier we use its leaf instead. Then for every $\epsilon>0$ there exist $A,C<\infty$ depending on $d,K_0,\epsilon$ such that

$$
\int_E D\le \epsilon+C\int_E |u|^2                 \tag{2}
$$

for every event on the slab and all such unit inputs. In particular this gives observability on moving thick slices of each fixed positive coverage if the minimum ratio is taken sufficiently large depending on the coverage. The parameter order matters. This claim does not give the full uniform limit for one fixed minimum ratio.

The class of examples is genuinely larger than a power gap at every split. For example construct a complete tree by doubling translated copies of each previous level. With $d=2$, gaps can alternate between a very large one chosen freely and a next one of order the preceding gap times a factor comparable to the width *two* levels back, as long as all minimum ratios are respected. By making the very large gaps sufficiently large one obtains ratios growing slower than every fixed power of the child width along the other levels.

## Two changes to the proof

To prove (2) by contradiction take a sequence with $A\to\infty$, vanishing observation and $\int_E D$ bounded below. We argue in this limit. Constants below are uniform in sufficiently large $A$.

First, the unweighted form of (2) of [part2.md](part2.md) holds without a power assumption. In fact for $a=0$ the denominator weights do not involve the collision probability $H$. The two damping coefficients in (10) dominate $pq$ separately. Thus all cubic and two-by-two terms in (9) are absorbed directly by $C h_0^{-1}pq(X^4+Y^4)$, even for very small $q$, and no $g$-summation of the remainders is needed. For $a=1/8$, separate the $b_L/g$ and $b_R/g$ terms in (9). Their total absolute cost in integrated units is now at most

$$
C A^{-1}\sum_I\iint\mu D_I pq (S_L+S_R)
                        \lesssim A^{-1}.
$$

Indeed $W_I\le1$, and $X^3Y\le X^4+Y^4$. The other terms are absorbed as before. Thus the right side in (2) of [part2.md](part2.md) becomes $C(\delta^a+A^{-1})$. All subsequent uses are valid with this replacement, taking the sequence limit first. For mixed variance use the split of [part2-powers.md](part2-powers.md) at $|h|=C_{K_0}g/b$ instead of $g^\theta$. Below this threshold one has $b(|h|+1)\lesssim_{K_0}g$. Above it all primitive nodes appearing are strictly above depth $d$ for a sufficiently large threshold constant, by (1). Splitting to depth $d$ gives individual widths $\le K_0g/b$, so at all possible offsets $|h|\lesssim b$ the paired temporal uncertainty is $O_{K_0}(g)$. The remaining proof is exactly the bounded-generation argument. Consequently (5) of [part2.md](part2.md) holds uniformly, and the right side in (16) of [part2-continuous.md](part2-continuous.md) is now $C_{m,n,d,K_0}(\delta^a+A^{-1})^{1/2}$ when $a=1/8$.

Second, in the spatial martingale argument retain the entire path, starting from the single leaf. There is no low-frequency core deletion. The approximation by the adapted circular phases holds uniformly in local $L^2$ with error $O(A^{-1})$. Here is why there is no loss for a long sequence with a slow rate of separation. With the normalization of Section 2 of [part2-continuous.md](part2-continuous.md), put $m_j=D_{\text{new sibling}}(x_0)/D(x_0)$, using $m_0$ for the leaf share. Their sum is one. The actual translated increment minus its adapted version, viewed as a function of the base point, has spectrum in the same sibling bands demodulated by $k$, for every fixed realization of the shifts. On each unit interval at integer distance $l$ the $L^2$ bound for the demodulated envelope is $C(1+|l|)^{10}\sqrt{m_j}$, with derivative bound larger by a factor $C b_{\text{new sibling}}$. This follows from local Bessel and smooth reproduction as in [part2-powers.md](part2-powers.md). The discarded shift has size $O(1/|d_j|)$, the phase error from later shifts is $O(|d_j|/|d_{j+1}|)$. Hence the error in the increment has that local bound times $C/A$. The initial leaf translation has the same bound with index zero, since $|d_1|\gtrsim A$. After multiplication by a fixed bandlimited Schwartz bump majorizing the doubled cell all these errors are orthogonal for distinct siblings and the leaf. The squared norm is therefore $O(A^{-2}\sum_jm_j)$. The vector of amplitudes has the same squared-error bound by summing directly.

The martingale stopping argument now gives (14) of [part2-continuous.md](part2-continuous.md) with *no diffuse restriction*, because the initial amplitude itself is included. Specifically no exit before radius $r$ implies initial squared amplitude at most $r^2$, and the other predictable squared increments are controlled by stopping as before. On taking $A\to\infty$, the approximation errors vanish in probability. The case without increments is immediate. Uniform integrability gives the same unrestricted (15).

For clarity, this also removes the logarithmic argument for heavy cells in this limit. On a cell meeting $\{H_{\rm root}\ge\gamma\}$ choose a leaf of share $\gtrsim\gamma$ at its center. The unrestricted (15), or its cell version, makes the selected leaf integral on $E$ vanish in total. If the event occupied a fixed fraction of cells of positive total $D$-mass, then after deleting the large-distance tails as in Section 1 of [part2-continuous.md](part2-continuous.md) the selected leaf would have a definite local norm after normalization by $\sqrt{D(x_0)}$. This contradicts analytic uniqueness on the cell for the demodulated unit-band leaves, by compactness of their polynomially bounded normalized family. Thus (12) follows. The remaining argument through (19) is unchanged, since the only additional error tends to zero with $A^{-1}$ before changing the polynomial degree.

## Remaining issue

For a general fixed-ratio hierarchy even as the permitted minimum ratio tends to infinity, the number of generations needed to reach width $O(g/b)$ can diverge. The mixed variance argument above then has an uncontrolled factor. The spatial martingale and the two integrated angular telescopes preceding mixed variance do not have this loss.
