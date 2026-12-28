# Fixed branching with unrestricted ratios between the gaps

Working proof. The reference for the notation (B1)–(B20) is [branching.md](branching.md), with binary calculations in [part2.md](../binary/part2.md), [part2-continuous.md](../binary/part2-continuous.md) and [part2-fixed.md](../binary/part2-fixed.md). We distinguish the original nodes, which enter the stopping rule, from intermediate groups used only for some of the moment estimates.

## Statement

Use the unit bands and the slab in [branching.md](branching.md). Fix $B\ge2,d\ge1,K\ge1$. At each split $I$ into $2$ through $B$ consecutive groups $i$ set

$$
b_U=1+\operatorname{diam}(U),\qquad b=\sum_i b_i,\qquad
 g=\min_{i\ne j}\operatorname{dist}(i,j),\qquad R_I=g/b .
$$

Assume for sufficiently large $A$ that

$$
R_I\ge A,\qquad b_U\le K R_I\quad
 \text{for every descendant }U\text{ at depth }d\text{ below }I,       \tag{1}
$$

using a leaf if a branch ends earlier. Impose no upper bound on $\operatorname{diam}(I)/g$.
The conclusion is the same full transfer $\int_E|u|^2\to0\Rightarrow\int_E D\to0$ for every sequence of unit inputs with these fixed parameters. In particular all fixed positive coverages give uniform observation in this class. As before,

$$
n_I=\# I\le B^d K R_I,\qquad
        H_I\ge n_I^{-\rho},\qquad W_I\le\delta^a n_I^{\rho a}.   \tag{2}
$$

We will use $\sum_I D_I W_I R_I^{-4}\lesssim\delta^a D$, since the integers $n_I$ increase strictly on an ascending path and $\rho a<1$.

## Insertions inside a split

Within each original split form a finite tree whose terminal blocks are the original children $i$. At each internal split of this short tree insist on minimum gap $g_J$ at least $L$ times the sum of the widths of its immediate groups and diameter at most $C(B,L)g_J$. Here $L$ is a sufficiently large constant depending only on $B$.

To do so order the consecutive gaps within this run increasingly, $h_1\le\cdots\le h_e$, where $e\le B-1$. Find the lowest gap in the final run ending at $h_e$ for which successive ratios are at most $4BL$. Cut at all gaps of that run. The remaining smaller gaps have total length at most $h_{\min\ {\rm cut}}/(4L)$, as do all original child widths combined if $A\ge4L$. Each new group has width equal to the sum of its constituent widths plus the intervening gaps minus one per join. This proves the separation, and the diameter bound follows from the bounded number of gaps in the run. Recurse within each new group containing more than one original child. The depth is at most $B-1$.

Call this the refined tree. Its high-source and cube estimates in [branching.md](branching.md) apply with parameters uniform in the original split. Choose $L$ large for geometric separation, including the finitely many cube affine maps and the spectral nonresonance margin. Next fix the comparability constant, choose the cube thickening and frequency threshold $h_0$ sufficiently large, and then $A$ large enough for all absolute gaps to dominate both. In frame estimates a center uncertainty contributes $O(b_{\max}|h|+\operatorname{diam}(J))$, so only the coefficient on the second term needs to depend on comparability. The new-source time test costs constants depending on the same fixed parameters. In particular every refined gap is at least its original $g$. Use the same $H,W,\nu=(1+\rho)a$ for every node in both descriptions.

## Paying for motion inside a refined group

We establish (B2) on the refined tree. Write $S_s=\int_{|h|\ge h_0} X_s(h)^4\,dh$, $X_s=|c_s|/D_s$. At a refined split $J$ let $s$ be a child, $p_s=D_s/D_J$, and set

$$
B_{s|J}=\frac{H_J-p_s^{1+\rho}H_s}{\delta+H_J},\qquad
 L_{s|J}=1-p_s+aB_{s|J}.
$$

These definitions also apply to a more distant descendant with its actual share. Define

$$
T_s=\sum_{i\subseteq s} (D_i/D_s)L_{i|s},
$$

where $i$ ranges over original children in this short tree. Thus $T_i=0$ at the terminals. At any further short-tree split of $s$ into $l$,

$$
T_s\le C (L_{l|s}+T_l)\quad
                        \text{for each } l .                         \tag{3}
$$

The terms outside $l$ cost at most $C(1-D_l/D_s)$. For the others use $1-pq\le1-p+1-q$ and $B_{i|s}\le B_{l|s}+B_{i|l}$, by expanding the numerator and using $\delta+H_s\ge(D_l/D_s)^{1+\rho}(\delta+H_l)$.

In the inherited quartic calculation the error requiring a width gain was the unbalanced triple at a heavy $s$ and a different $j$. In this signed integral expand its weight $M_J=\mu D_J^{-3}W_J$ as the sum of $M_J D_i/D_s$ over original children $i\subseteq s$. For each summand choose the frame of a fixed site in $i$, throughout the integral. The same spectral gap for the unbalanced product persists in this frame. On that frame line the derivative of the new weight in absolute value divided by the weight is bounded by

$$
C g_J (R_I^{-1}+ L_{s|J}+L_{i|s}) .
$$

Indeed the velocity spread on $i$ is bounded by $b_i\le g_J/R_I$. All other velocities relative to this frame are $O(g_J)$. The relative derivative of $D_i/D_s$ thus costs at most $C g_J(R_I^{-1}+1-D_i/D_s)$. For $M_J$ use (6) of [part2.md](../binary/part2.md) with the $1+\rho$ power and the two composition inequalities behind (3). All positive factors have polynomial moderation on time scale $1/g_J$, including the terms in the nonnegative numerators defining $B$.

The convolution subtraction for the discarded terms of [branching.md](branching.md) gives in units of $\mu D_J W_J$ a pointwise absolute integrand majorant

$$
C |h|^{-1}p_s^3 p_j X_s^3 X_j
                   (R_I^{-1}+L_{s|J}+T_s)
$$

after summing over $i$. Only here separate off $p_s>1/2$. The nonheavy estimates are unchanged with the enlarged constant. The $L_{s|J}$ term is absorbed as in (B1). The first term is paid by an arbitrarily small fraction of the same damping plus $C|h|^{-4}p_jR_I^{-4}(1+|t|)^C$, summable by (2) since $D_JW_J\le D_I\delta^a n_I^{\rho a}$ and every original split has at most $B-1$ refined splits. The $T_s$ term costs

$$
C|h|^{-1} T_s(X_s^4+p_j^4 X_j^4).
$$

The second part is absorbed at $j$ since $1-p_j\ge1/2$.

For the first part let

$$
\mathcal L_J=D_J W_J\sum_s p_s^{1+\nu}L_{s|J} S_s,\qquad
 \mathcal Q_J=D_J^{-3} W_J\int |e_J(h)|^4\,dh ,
$$

with $e_J$ the refined high cross sum. Its source $\mathcal Q_J$ has already been paid by the cube telescope. We claim

$$
D_s W_s T_s S_s\le C_B\sum_{J'\subseteq s}
                             (\mathcal L_{J'}+\mathcal Q_{J'}),       \tag{4}
$$

with only splits of this short tree in the sum. Use $c_s=e_s+\sum_l c_l$, so $S_s\lesssim_B D_s^{-4}\int |e_s|^4+\sum_l(D_l/D_s)^4 S_l$. Bound the first term after multiplication by $C_B\mathcal Q_s$, and for each other term use (3). The part containing $L_{l|s}$ is paid by $\mathcal L_s$, the other by $D_l W_l T_l S_l$ since $W_l/W_s\ge(D_l/D_s)^\nu$. Iterate at most $B-1$ times. This proves (4). Because $p_s>1/2$, $D_JW_J\lesssim D_s W_s$. Summing (4) in these uses costs bounded multiplicity, so the extra damping is absorbed by increasing $h_0$ once. This proves

$$
\sum_{J\ {\rm refined}}\iint\mu(\mathcal L_J+
                          \mathcal Q_J)\lesssim \delta^a              \tag{5}
$$

also at $a=0$. The unchanged absorption and source calculations preceding (B2) use the separation and comparability fixed in the construction of the refined tree.

## Returning to the original children

For any internal $J$ in a short tree and any terminal $i$ below $J$, put $r=D_i/D_J$. We have

$$
D_J W_J r^{1+\nu}(1-r)S_i
     \lesssim_B \sum_{V\subseteq J}(\mathcal L_V+\mathcal Q_V) ,      \tag{6}
$$

with only the short-tree internal nodes on the right. Ascend from $i$ to $J$. Choose the first edge whose child share is at most $1/2$, or if none exists the edge of largest share loss. Write $s\subset V$ for that edge, $p=D_s/D_V$. Thus $1-r\le C_B(1-p)$, and every traversed edge strictly below it has share $>1/2$. In particular $D_i\ge 2^{-B}D_s$. Also

$$
D_J W_J r^{1+\nu}\le D_V W_V p^{1+\nu}\le D_s W_s .
$$

Expand $c_i=c_s-\sum_O c_O-\sum_Z e_Z$ along the path between $s$ and $i$, with off-path children $O$ and splits $Z$. The bounded number of terms and the lower mass ratio give

$$
S_i\lesssim_B S_s+\sum_O (D_O/D_s)^4 S_O+
                        D_s^{-4}\sum_Z\int|e_Z|^4 .
$$

The first term is paid by $\mathcal L_V$ at the chosen edge. For the others, $D_Z W_Z\gtrsim_B D_s W_s$ at all intervening nodes. Each off-path child has proportion at most $1/2$ at its own parent, so its fourth power share is paid by the damping there. This proves (6).

In particular (B2) follows for the original tree. More generally it holds when each original split $I$ is replaced in its summand by any internal $J$ of its short tree and the terminals under $J$ are treated as its children. We can even sum over all such $J$, since the extra multiplicity in (6) is bounded.

We also have the integrated high-source estimate for every original $e_I$, and for any bounded number of its restricted ordered pairs of subblocks of two distinct original children, with weight $\mu D_I^{-3}W_I$. For each ordered pair use the first short-tree node $J$ separating those children. The weight only increases on using $\mu D_J^{-3}W_J$, since $W_J/W_I\ge (D_J/D_I)^\nu$. Now use the actual source estimate (8) of [part2.md](../binary/part2.md) at this refined node for the corresponding two immediate groups, retaining only tuples from the desired subblocks. The nonnegative mixed cube count is bounded by that of the entire pair. This uses the majorizing cube integral before its Cauchy–Schwarz estimate. It does not require monotonicity of $|e_J|^4$ under restriction. Bounded multiplicity and the high-source telescope pay all such terms.

## Mixed estimates on the original tree

Let $i\ne j$ be original children of $I$, and $J$ their first common ancestor in its short tree. Write $q_i=D_i/D_J,\ q_j=D_j/D_J$. In the nonnegative left side of (B3) the physical weight can be enlarged before any localization:

$$
D_I W_I p_i p_j\le D_J W_J q_i q_j .                   \tag{7}
$$

Here $p_i,p_j$ are the original fractions. This follows since $D_J/D_I\le W_J/W_I$. All velocities occurring under the enlarged weight are within $O_{B,L}(g_J)$ of one another, and the distance between any two sites of $i,j$ is at least $g_J$.

The original polynomial powers involve only descendants of $i,j$ and are unchanged. Use time windows of length $1/g_J$ in the frame of an $i$-site. For the low range $|h|\le C_K R_I$, the uncertainty in the mixed time spectrum is
$O_{B,L}(g_J+b(|h|+1))=O_{B,L,K}(g_J)$.
The absolute slope is at least $2g_J$. Thus the local Fourier series and bounded-overlap proof of (16) in [part2-continuous.md](../binary/part2-continuous.md) applies with the enlarged weight, counting the original subtrees below $i,j$. At polynomial power zero the needed fourth sums are (6). For positive powers the Jensen bound there holds because two nested original splits have disjoint cross frequency supports. For each splitting descendant $Z\subseteq i$, the ancestor charge for degree $m\ge1$, after removing $D_Z^{-3}\int |e_Z|^4$, is bounded by

$$
(1-q_i) W_Z (D_Z/D_i)^{4m-\nu}.
$$

Use $1-q_i\le1-p_i$ and the bounded multiplicity of the chosen pairs. This telescopes along original ancestors exactly as for (B3). The preceding original high-source bound applies at $Z$.

On the remaining high range, only original splitting nodes strictly above depth $d$ below $I$ can enter. Split into original depth-$d$ pieces of width $\le K R_I$ or earlier leaves. Each piece-pair product on either side has representative-sum uncertainty $O(K R_I)$, so at common offsets $|h|\lesssim b$ the mixed temporal uncertainty costs $O_{B,L,K}(g_J)$ and the slope is still at least $2g_J$. Apply the bounded-piece argument of [part2-fixed.md](../binary/part2-fixed.md). Drop each scalar polynomial prefactor after separating the bounded number of pairs by the squared triangle inequality. A restricted pair from a splitting node $Z\subseteq i$ is paid with the stronger weight since

$$
D_J W_J q_i^{1+\nu}(1-q_i)D_i^{-4}
 \le D_Z^{-3}W_Z (D_Z/D_i)^{3-\nu}\le D_Z^{-3}W_Z.
$$

The original high-source bound for restricted pairs was proved above. Each $Z$ occurs only for $d$ original ancestor levels, each with a bounded number of pairs. Apply the same proof on the other side, at both exponents, and then the original Cauchy–Schwarz estimate using $q_i+q_j\le1$ as in (B3). This proves (B3) on both ranges. It includes the case of no polynomial factors.

For (B6), (B7) holds on the original tree by (B2) and the original high-source bound just proved. It holds also when the outside parent of the tested child is replaced by $J$ as in (7). Indeed for child $i$ the unweighted factor $D_J q_i(1-q_i)\le D_I p_i(1-p_i)$, and the supremum over its descendants is unchanged. For the low range choose the net of possible descendants and freeze the weights at each $1/g_J$ interval center. A share lower bound $c$ for each of $i,j$ in $I$ implies the same lower bound in $J$, while $D_T/D_j$ for a tested descendant $T$ is unchanged. Thus all the conditions for the larger weight and the net use only velocities within $J$. At the tested points $D_J\ge c^2D$ and $H_J\le\gamma_n/c^{2(1+\rho)}$ since the same holds by that share lower bound directly from $H_{\rm root}$. Use (6) on the immediate side and (B7) on the net side, as in [branching.md](branching.md). In the high range use the same bounded list of refined piece pairs as above. As in (B6), a descendant inside one piece has no high terms, and otherwise the relevant whole pieces are either included or excluded. All fixed test changes by convolution, truncation to small fourth moment error, and the approximation of a nested descendant in the mass metric use exactly the same estimates as in [branching.md](branching.md).

Use $\delta=\gamma_n/c^{2(1+\rho)}$ in that application. Take real bandlimited Schwartz factors $\phi$ or the constant one. For fixed $\psi$ in the variants of (B3), (B5), (B6), use $C_{K,\psi} R_I$ in place of $C_K R_I$. This absorbs the extra correlation radius in the cutoff excluding all internal piece terms. On the low range $b(|h|+1)=O_{K,\psi}(g_J)$. In the high range the support still gives $|h|\lesssim_\psi b$. All gaps below any fixed threshold can be excluded when applying the modified estimates for (B5) and (B6).

## Local laws

(B4) and (B5) follow unchanged on the original tree. The new terms of an original split have frequency support disjoint from all its descendants' terms, since the diameter of any child plus the fixed correlation radius lies below the minimum cross separation minus that radius. The fourth inequality just before (B4) has the same proof. If $H_{\rm root}\ge\gamma>0$, the maximum leaf share is at least $\gamma^{1/\rho}$. Exclude these points on the event by the individual packet argument of [part2-fixed.md](../binary/part2-fixed.md).

One change to (B8)–(B11) is needed. Nodes with bounded $g$ may have large diameter. But by (2) they have bounded cardinality. In a diffuse selected cell let $\sigma\to0$ bound the leaf shares. For $g\le G$, $n_I\le C_G$ and $r_I\le C_G\sigma$, and no site can occur in more than $C_G$ such nodes by strict increase in cardinality. Thus $\sum_{g\le G} r_I^2=O_G(\sigma)$. In the normalized cell coordinates the packet bound gives

$$
|u_I(y)|^2\lesssim n_I r_I (1+|y|)^{20}.
$$

Thus the sum of fourth moments of such nodes against any fixed Schwartz test is negligible. Include leaves separately with the same conclusion. This supplies the omitted contributions below a fixed gap in (B10) and (B11). In (B6) such nodes are absent for large indices since $r_I\ge c$. We obtain (B11) and consequently (B12)–(B14), which use no new frequency information.

## A uniform small-value lemma

Let $Z$ have a fixed Schwartz probability density. For $1\le m\le B$, $\sum |a_l|^2=1$, and real frequencies separated in pairs by at least one,

$$
\sup\Pr\left(\left|\sum_{l=1}^m a_l e^{i\xi_l Z}\right|
                                      \le \epsilon\right)\to0
                      \quad(\epsilon\downarrow0),                    \tag{8}
$$

where the supremum is over these parameters. When every $|\xi_l|\ge1$, the disks can be centered arbitrarily. Add the negative of the disk center at frequency zero in that case, and renormalize by the new coefficient norm, at least one. It thus suffices to prove (8) with the bound $B+1$.

Induct on $m$, the case $m=1$ being immediate. Subtract the least frequency. If the maximum $R$ stays bounded along a contrary sequence, take limits of all parameters. The limiting polynomial is nonzero by the Vandermonde determinant and analytic, so dominated convergence outside its null zero set gives a contradiction.

Otherwise take $R\to\infty$. Replace $Z$ by $Z+V/R$ with $V$ independent uniform on $[-1,1]$. This changes the density by $o(1)$ in $L^1$. Pass to limits of all $\xi_l/R$, grouping identical limits $\alpha_G$. The extreme groups are distinct. The shifted sum differs uniformly by $o(1)$ from

$$
\sum_G e^{i\alpha_G V} A_G(Z),\qquad
                A_G(Z)=\sum_{l\in G} a_l e^{i\xi_l Z}.
$$

Conditional on $Z$ with $\max_G |A_G(Z)|\ge r>0$, the disk probability tends uniformly to zero by the same compactness argument, now in $V$ with fixed distinct frequencies and bounded coefficients. Pass to a fixed group with coefficient norm at least $1/\sqrt m$. The probability that its $|A_G|<r$ tends uniformly to zero as $r\downarrow0$ by induction, since this group has strictly fewer terms. This proves (8).

## Translation and conclusion

Take the same chain as in (B14), with $r_T\ge c>0$. Order its splits $I_j$ from the innermost to the outermost and use the same normalized fields and displacements $d_{ji}$. Write $R_j=R_{I_j}$ and $g_j=g_{I_j}$. Now only the lower bound $|d_{ji}|/g_j\ge1$ and pairwise separation by at least one remain. These suffice for (8) with arbitrary centers, and for conditional orthogonality with the bandlimited law for $Z_j$ in [branching.md](branching.md). The phase of the term is already included at the current point $y+h_{<j}$ before multiplication by $\exp(i d_{ji}Z_j/g_j)$.

For adjacent steps,

$$
g_j\le\operatorname{diam}(I_j),\qquad
    |d_{ji}|\le\operatorname{diam}(I_j)\le g_{j+1}/R_{j+1}.
$$

The diameter of each side block plus one is at most $g_j/R_j$, as is $b_T$ at $j=1$. By (2) and diffuseness, $\inf_j R_j\gtrsim n_T\to\infty$. In particular $h=\sum_j Z_j/g_j\to0$ in every fixed $L^p,\ p\ge1$, and each tail starting at $j$ has norm $O_p(1/g_j)$ by the geometric growth of gaps.

Here is the approximation estimate, uniform over all marked subchains. A side block $S$ at $I_j$ has normalized envelope with local $L^2$ norm on a unit interval centered at $l$ bounded by $C(1+|l|)^{10}\sqrt{r_S}$, and its derivative has the additional factor $C b_S$ by reproduction at that width. Subtract the adapted term from the actual term at $y+h$. The argument shift of this envelope costs $b_S|h-h_{<j}|$, and the carrier phase costs $|d_{ji}|\,|h-h_{\le j}|$, with $h_{\le j}$ the partial sum through $j$. The resulting squared error integrated over the interval and the randomness is bounded by

$$
C(1+|l|)^{20}r_S(R_j^{-2}+R_{j+1}^{-2}),                  \tag{9}
$$

using zero for the absent last term. Indeed Hölder absorbs the spatial weight along the shifts by uniform moment bounds. The core $T$ has the bound with $r_T R_1^{-2}$, by demodulation at its own site.

For fixed shifts each error has spatial spectrum in its respective block after the same common demodulation. Multiply by a fixed Schwartz majorant of the cell with small Fourier support and apply orthogonality. The square of the norm of any partial error sum on the cell is bounded in expectation by the sum of (9) with its interval weight absorbed by the majorant. This is $o(1)$ since $\sum_S r_S+r_T\le1$. The vector estimate follows by direct summation, giving the required $L^1$ bracket approximation by Cauchy–Schwarz. The same proof works on any fixed enlargement.

Consequently the joint law and uniform integrability arguments through (B15) hold, (8) gives (B16), and (B17)–(B19) use no upper bound on the scaled frequencies. At the single final split of (B20), $R_T\to\infty$ by (2), and one translation $Z/g_T$ has the same envelope approximation for each child. Now allow frequency zero and use (8) centered at zero. The remainder of (B20), sampling and contradiction by (B9) are unchanged. This proves the statement under (1).

The proof still depends on fixed branching, fixed depth in (1), and a large fixed minimum separation. In particular it does not handle a full consecutive string of integer frequencies.
