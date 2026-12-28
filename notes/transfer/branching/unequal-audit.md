# Audit of unrestricted ratios between child gaps

The fixed-branching, bounded-depth theorem in [unequal.md](unequal.md) passes this audit. I checked the replacement of the comparable-spacing argument in [branching.md](branching.md), including the uses of (B1)–(B3) and the passage to the limiting chain law. The original separation condition and the insertion construction have different roles. The combinatorial width condition must be imposed only at original nodes. In particular I did not assume it for intermediate groups.

## Counting, geometry and the order of constants

The cut at depth $d$, with earlier leaves included, is a partition into at most $B^d$ groups. Every group has at most its integer width in occupied sites. Thus $n_I\le B^d K R_I$. Jensen gives $H_I\ge n_I^{-\rho}$, hence the weight bound in (2). For a refined node $J$ in the short tree over $I$, the valid leakage estimate is

$$
D_J W_J R_I^{-4}
       \le C_{B,d,K}D_I\delta^a n_I^{\rho a-4}.
$$

Indeed $n_J\le n_I$ and $D_J\le D_I$. One should not assume monotonicity of $W$ here. At most $B-1$ refined internal nodes arise per original split. Distributing $D_I$ to its sites and summing the strictly increasing positive integers $n_I$ on each path yields the claimed bound pointwise, also for $a=0$.

At an insertion step let $G$ be the smallest cut gap of the last run of sorted gap sizes. Each remaining gap is smaller than $G/(4BL)$, unless the remaining list is empty. Their sum is at most $G/(4L)$, and the sum of widths of the underlying original children is at most $G/A$ because $G\ge g_I$. Thus the sum of the new immediate widths is at most $G/(2L)$ for $A\ge4L$. The largest cut gap is at most $(4BL)^{B-2}G$. Adding the bounded number of cut gaps and all group widths gives the fixed comparability constant. This works on every recursive sublist. Each new gap is still an original gap at this split.

The order of constants is consistent. The cube labeling maps in [branching.md](branching.md) have finitely many affine coefficients. Their uncertainty is a constant times the width of a thickened child, independent of the diameter of the parent. The coefficient multiplying $b_{\max}|h|$ in the temporal uncertainty of a four-term product is absolute. The separate term from approximating the spatial offset by its center has size $O(\operatorname{diam} J+1)$. Thus $L$ can first ensure the affine and resonance margins on the relative widths. The resulting comparability constant determines a sufficient cube thickening and a frequency threshold for the remaining errors. Then take $A$ large enough for all absolute gaps to dominate those fixed constants. None of this requires a bound on the original diameter divided by the original minimum gap.

## Refined high terms and the use of (B1)

With these choices the two determining quadruples of each thickened cube determine each other as in [branching.md](branching.md). A labeling with five vertices in one child is constant. The strict inequality for the cube probability polynomial away from a vertex uses the two extreme supported centers, independently of spacings. The near-vertex error remains $O_B(q^{4t})$. Thus the same fixed $\rho>0$ and induction for $P_J\lesssim H_J$ apply on the entire refined tree without a cost per generation.

For any refined split $J$ and two immediate groups the new cross term has offset comparable to $g_J$ and temporal uncertainty $O_{B,L}(g_J)$ in the primitive quartic calculation. Hence the original positive mixed cube count controls it, including any restriction to fixed subsets of those two groups. The pure count induction and the potential $D_JH_J^{1-a}$ give the bounded integrated sum of the sources $\mathcal Q_J$. This statement follows by estimating each ordered pair separately before applying the bounded-pair inequality. It does not require the full new cross sum to be free of cancellations.

At a refined split, the kept four-term label relations have at most one fourth label given three, by spacing of the representatives. Compactness in the finite relation sets and the near-vertex estimate in (B1) need no power gap. The damping lower bound is therefore $c\mathcal L_J$ in the integrated units of [unequal.md](unequal.md). Here one uses $W_s/W_J\ge p_s^\nu(1+aB_{s|J})$ and takes $\nu\le\min(3\beta,1/4)$. For the source estimate retain $a<\rho/(1+\rho)$. The unweighted choice sets both $a$ and $\nu$ to zero.

For discarded products with no triple or a small triply repeated probability, after dividing the fourth power of the probability product by the product of the four damping weights one can bound the result by $\prod p_s^{3-\nu}/(1-p_s)$ with multiplicity. Any probability exceeding one half occurs at most twice in these cases. The other probabilities compensate its small denominator. No decaying width factor is needed here.

## Motion in a refined group, (3)–(5)

Let $i\subseteq l\subseteq s$ lie in the same short tree and set $p=D_l/D_s$, $q=D_i/D_l$. Then

$$
H_s-(pq)^{1+\rho}H_i
   = H_s-p^{1+\rho}H_l+p^{1+\rho}(H_l-q^{1+\rho}H_i).
$$

Dividing by $\delta+H_s$ proves $B_{i|s}\le B_{l|s}+B_{i|l}$. Along with the elementary product-share bound this gives $L_{i|s}\le L_{l|s}+L_{i|l}$. In the definition of $T_s$, the terms outside $l$ together cost at most $(1+a)(1-p)$. Those inside cost at most $p(L_{l|s}+T_l)$. This proves (3), including a terminal $l$. In particular $T_s\le1+a$.

For the heavy triple at $s$, the key decomposition is applied to the signed integral, before choosing a frame or imposing a pointwise heavy restriction. This is legitimate since the terminal weights $D_i/D_s$ sum to one. On the frame of a fixed site of $i$, the velocities inside $i$ differ by $O(g_J/R_I)$, while those elsewhere inside $J$ differ by $O_{B,L}(g_J)$. For $V=s,J$, this gives

$$
\frac{|\partial D_V|}{D_V}\lesssim
         g_J(R_I^{-1}+1-D_i/D_V).
$$

For the derivative of $W_J$, the share of the positive numerator outside $i$, divided by $\delta+H_J$ after normalization by $D_J^{1+\rho}$, is exactly $B_{i|J}$. The denominator derivative has the preceding bound. The factor $\mu$ costs a fixed constant since its logarithmic derivative is bounded and $g_J/R_I\ge b$. This proves the asserted relative derivative bound for $M_J D_i/D_s$ using the two composition inequalities. All the positive share differences can be expressed as sums of nonnegative terms outside a subtree. Polynomial moderation on the time scale $1/g_J$ follows termwise, without dividing by small differences of comparable numbers.

In the frame of the chosen $i$-site the discarded product still avoids temporal frequencies below $c g_J|h|$. The representative discrepancy is unaffected by common translation of all four centers. The small relative widths and fixed comparability control the uncertainty, since the frame belongs to $J$. Subtracting a low-pass convolution of each weight yields the factor $C|h|^{-1}(R_I^{-1}+L_{s|J}+L_{i|s})$. Summing the absolute integrand bounds over $i$ yields the indicated $T_s$. A pointwise choice among different frames after estimating the signed integral would be invalid and is not used.

On $p_s>1/2$, the part with $L_{s|J}$ is absorbed by the two relevant indices in (B1), since $p_j^4\le p_j^{1+\nu}$ and $1-p_j\ge1/2$. Young's inequality on the part with $R_I^{-1}$ gives an arbitrarily small fixed multiple of $p_j X_s^4$, paid since $1-p_s\ge p_j$. The remaining integrand has a factor $|h|^{-4}p_j R_I^{-4}$ with a fixed polynomial time loss from the child correlation bound. The counting estimate above pays it after summing. The $T_s p_j^4 X_j^4$ term is absorbed as for the previous child term.

To check (4), write $x_l=D_l/D_s$. In the expansion of $S_s$ the new term after multiplication is at most $C_B\mathcal Q_s$, since $T_s$ is bounded. For each inherited summand, (3) permits the two estimates

$$
\begin{split}
 D_s W_s x_l^4 L_{l|s} S_l&\le D_s W_s x_l^{1+\nu}L_{l|s} S_l,\\
 D_s W_s x_l^4 T_l S_l&\le D_l W_l T_l S_l .
 \end{split}
$$

The first is part of $\mathcal L_s$ and the second continues the induction. At the end $T_i=0$ at each short-tree terminal, regardless of original descendants. The iteration has bounded length. Its constants need not be below one. They are fixed and multiplied by $C/h_0$ from the signed-integral subtraction. A given lower internal node lies in boundedly many such short-tree sums. Also $D_JW_J\lesssim D_sW_s$ for the heavy triple. Increasing $h_0$ pays the total extra cost by absorbing a small fixed multiple of the integrated sum of the $\mathcal L$'s and adding a bounded multiple of the already estimated sources. The child-minus-parent telescope of $D_JW_JS_J$ has nonpositive total because the leaf high spectra vanish. This proves (5) with no depth loss.

## Recovering the original damping, (6)

Let the edge probabilities on the path from $i$ up to $J$ have product $r$. If the chosen edge has $p\le1/2$, then $1-r\le2(1-p)$. Otherwise use $1-r\le\sum (1-p_{\rm edge})$ and the bounded number of edges. In both cases $D_i/D_s\ge2^{-B}$ because all edges below the chosen one exceed one half. For $x=D_V/D_J$, $r\le xp$, so

$$
D_JW_J r^{1+\nu}\le D_V W_V p^{1+\nu}\le D_s W_s .
$$

The first inequality uses $W_V\ge x^\nu W_J$, and the second uses its counterpart at the next edge.

The reverse expansion of $c_i$ down the path inside $s$ is exact and has bounded length. Its first term is controlled by $\mathcal L_V$ using the full comparison with $1-p$. For each off-path node $O$ at a lower split $Z$, the on-path proportion exceeds one half. Thus $D_O/D_Z\le1/2$, and

$$
D_s W_s (D_O/D_s)^4
    \le D_Z W_Z (D_O/D_Z)^4
    \lesssim D_Z W_Z (D_O/D_Z)^{1+\nu}(1-D_O/D_Z).
$$

The first inequality follows from $W_Z/W_s\ge(D_Z/D_s)^\nu$ and $4\ge1+\nu$. The analogous cross term is paid by $\mathcal Q_Z$ because $D_s^{-3} W_s\le D_Z^{-3} W_Z$. This proves (6) for every short-tree terminal under any short-tree internal node, with the claimed bounded multiplicity. It supplies precisely (B2), whose displayed damping uses only $1-r$. The stronger $L_{i|J}$ term is not needed here.

For the original primitive source use the refined common ancestor at which an ordered pair of original children separates. Enlarging the inverse-density weight to that refined node is valid, since the exponent on the inverse density is three and $\nu<1$. The restricted support tuples are a subset of the full nonnegative cube count. This argument also pays a bounded number of subblock pairs, including those used below. There is no assertion that the fourth power of a partial sum of cross terms is bounded by the fourth power of their full complex sum.

## Mixed estimates, (7) and (B3)

For the original pair $i,j$, let $J$ be its separating refined ancestor. The ratio of the two sides in (7) is $(D_J/D_I)(W_I/W_J)\le(D_J/D_I)^{1-\nu}\le1$. It is legitimate to use this enlargement before freezing since the squared mixed integral is nonnegative. No outside velocity then appears in the weight to be frozen. At each first common ancestor of the refined tree all relative velocities are at most a fixed multiple of $g_J$. The two children being tested have all sites at least $g_J$ apart, even though each original child may be smaller than the corresponding immediate refined child.

At low offsets the uncertainty is $O(g_J+b(|h|+1))=O_{K,B,L}(g_J)$, while the absolute slope is at least $2g_J$. Fourier series for the changed polynomial coefficients on time windows of length $1/g_J$ retain uniform center-relative derivative bounds, since the only coefficient velocities are internal to $i,j$. At power zero no polynomial factor is introduced. The needed sum of normalized fourth powers then follows from (6). At positive degree the Jensen bound requires only that nested original cross spectra are disjoint, which follows from $g_I\ge A b$. For a fixed descendant split $Z\subseteq i$ the fourth-power coefficient transfers with

$$
(1-q_i)W_Z(D_Z/D_i)^{4m-\nu}
       \le (1-p_i)W_Z(D_Z/D_i)^{4m-\nu}.
$$

Since $4m-\nu\ge1$, the latter telescopes along the original path. The number of choices of the other child is bounded by $B-1$.

At high offsets use the original depth-$d$ terminal pieces. A correlation internal to one such piece cannot occur once the cutoff exceeds the piece width and the fixed test bandwidth. The modified cutoff $C_{K,\psi}R_I$ suffices for the later fixed tests. Boundedly many piece pairs arise with widths at most $K R_I$. At common offsets the size of $|h|$ is bounded by a fixed multiple of $b$, with constants allowed to depend on the test. Thus $K R_I |h|\lesssim g_I\le g_J$. The piece product on either side has a phase linear in $h$ up to error $O(g_J)$ and their difference has slope of magnitude at least $2g_J$. As there are boundedly many piece pairs, the polynomial prefactors may be discarded by their unit upper bounds after separating the pairs and before temporal overlap. For each pair the stronger weight in the fourth estimate transfers because

$$
D_J W_J q_i^{1+\nu}(1-q_i)D_i^{-4}
   \le D_Z^{-3}W_Z(D_Z/D_i)^{3-\nu}.
$$

The source at $Z$ has already been paid, with only $d$ levels and boundedly many possible descendants per level entering. For either range the final Cauchy–Schwarz division, on $q_i\ge q_j$, costs at most

$$
W_J q_i^{1-\nu}q_j/((1-q_i)(1-q_j))\le2.
$$

This proves (B3) without any original gap-comparability assumption.

## Descendant tests and conditional laws

For (B6), replacing the outside parent by $J$ gives
$D_J q_i(1-q_i)\le D_I p_i(1-p_i)$,
so the unweighted maximum in (B7) remains controlled. The tested conditions $r_I\ge c$ and $p_i,p_j\ge c$ imply $D_J\ge c^2D$, which explains the square of the threshold constant in the current version. This is enough for the lower bound on $W_J$ at $\delta=\gamma_n/c^{2(1+\rho)}$. After this comparison one can discard the conditions involving outside velocities when estimating from above. The finite net of descendants uses only shares inside the chosen original child. Its comparison of masses and temporal cutoff tails therefore involves only velocities inside $J$, allowing (B7) with the same polynomial losses in a weakened share bound. The immediate side is paid by (6). At large offsets each tested descendant either lies in a single terminal piece, hence contributes nothing, or includes every intersecting piece in its entirety. The earlier bound for the bounded number of piece pairs applies.

As in the audit of [branching.md](branching.md), the squared maximal estimate is used on the region $R\le1$ for the small fourth-moment error denoted there by $R$. The rest has vanishing $D$-measure. The approximation by the finite net requires the nested fourth-power distance bound. Its proof uses the relative gap at the point where a subtree and its complement separate, and the lower bound on that gap in terms of the subtree width. It uses no upper bound on the full original diameter. The new frequencies of each original split lie outside the support of all descendants, since they start above the sum of the child widths after allowing the fixed test radii. Thus the argument for (B4) and the fourth-moment recursion is unchanged.

For (B8) the individual-packet proof needs only absolute isolation. Diffuseness for the new exponent follows from $H\le(\max D_k/D)^\rho$. An original node with gap at most $G$ need no longer have bounded diameter. By (2) it has at most $C_G$ leaves, has normalized local share at most $C_G\sigma$ when all leaf shares are at most $\sigma$, and a path encounters at most $C_G$ such nodes by strict cardinality growth. Thus $\sum_{g\le G} r_I^2\lesssim_G\sigma$. At a bounded count of leaves the packet bound and Cauchy–Schwarz give $|u_I|^2\lesssim_G r_I(1+|y|)^{20}$ in the selected normalization, regardless of their carrier locations. This pays all the formerly bounded-width contributions in (B10)–(B11), including the terminals of the cut off at $G$. Low tests meet only bounded-gap nodes in the uncut minus stopped intensity. For fixed cutoff the additional polynomial coefficient is $O_M(r_I)$, yielding a vanishing sum by the same squared shares. A node carrying a positive lower share cannot have bounded gap on these diffuse cells. The fourth-moment and conditional-moment proofs consequently use exactly the estimates already audited for [branching.md](branching.md). The brackets (B12)–(B14) retain their disjoint side collections and nonpositive conditional covariance.

## The small-value lemma (8)

The induction supplies the uniform conclusion, even when some frequencies tend to infinity much faster than others. To test the assertion, suppose the disk radii tend to zero but the probabilities stay above a fixed positive number. Fix the number of terms along a subsequence. The shift by the least frequency is allowed in the zero-centered problem, and all remaining frequencies are nonnegative. In the bounded-span case compactness preserves every mutual separation and the unit coefficient norm. The limiting analytic exponential polynomial cannot vanish identically because its first derivatives through order one below the number of frequencies give an invertible Vandermonde system, including the zeroth derivative. The limiting zero set has probability zero under an absolutely continuous law.

In the unbounded case localization by $V/R$ changes the probability by at most the total variation distance of the laws of $Z$ and $Z+V/R$, tending to zero by $L^1$ translation continuity. This bound is uniform in the event even though the polynomial defining it varies. After taking limits of the scaled frequencies, the approximation by the grouped sum has uniform error at most

$$
\sqrt m\max_l |\xi_l/R-\alpha_{G(l)}|
$$

for $|V|\le1$. For fixed $r>0$, coefficient vectors of group sums with at least one modulus at least $r$ are contained in a compact set excluding zero. The limiting group frequencies are fixed and distinct. Hence the small-disk probabilities in $V$ tend uniformly to zero for those vectors, by the same compactness argument. A group of original squared coefficient mass at least $1/m$ can be fixed along a further subsequence. Its original frequency separations are unchanged and it has fewer terms because the normalized endpoints zero and one lie in distinct groups. By the induction hypothesis the probability of its modulus below $r$ is at most the earlier uniform modulus at $\sqrt m r$. Sending $r$ down after taking the sequence limit is sufficient. No uniform lower bound on the spacing of different *limiting* groups across all sequences is needed for this contradiction.

For arbitrary disk centers, first finish the zero-centered induction at every order through $B+1$. Then adjoin the negative of the center at zero, permitted by the lower bounds on absolute frequencies. Dividing by the new coefficient norm can only reduce the radius. This order of proof avoids any circular dependence on the centered version. A constant term at the final split is handled using the zero-centered lemma itself.

## Shift estimate (9) and the terminal contradiction

In the selected diffuse normalization $r_T\ge c$ implies $n_T\ge c/\sigma$, where $\sigma\to0$ bounds all leaf shares. For each traversed original split, (2) therefore gives

$$
R_j\ge n_T/(B^d K)\to\infty .
$$

This is uniform along the whole chain at fixed $c$. For successive outward steps the complete earlier node is a child of the next one, so

$$
g_j\le\operatorname{diam}(I_j)\le g_{j+1}/R_{j+1},
       \qquad |d_{ji}|\le\operatorname{diam}(I_j).
$$

The second inequality, with the next node's width control, is what handles arbitrarily large $|d_{ji}|/g_j$. No upper bound on this last quotient is necessary. Geometric gap growth implies the full shift tends to zero in each fixed moment, and the tail of shifts after step $j$ has $L^p$ norm $O_p(1/g_{j+1})$ when nonempty.

For a side subtree write its commonly demodulated field in the form $e^{i d_{ji} y}a_S(y)$. Its recomputed value at the final point and its adapted approximation differ, up to a unit factor, by

$$
e^{i d_{ji}(h-h_{\le j})} a_S(y+h) - a_S(y+h_{<j}).
$$

In particular the adapted approximation retains the oscillation $e^{i d_{ji}y}$ as a function of the base point. Dropping that oscillation would invalidate the orthogonality argument. The local norm bound for $a_S$ follows by Bessel at the center with the spatial polynomial loss. For its derivative, convolve with the derivative of a smooth reproducing kernel rescaled to the width $b_S$. The weighted kernel $L^1$ cost is $O(b_S)$ uniformly for widths at least one. On a unit interval centered at $l$ the squared spatial error is therefore bounded by a constant times

$$
(1+|l|)^{20}r_S(1+|h|+|h_{<j}|)^{20}
  \big(b_S^2 |h-h_{<j}|^2+|d_{ji}|^2 |h-h_{\le j}|^2\big).
$$

This follows by integrating the derivative over the translated segment and using $|e^{ia}-1|\le |a|$. Hölder and the uniform shift moments give (9) using $b_S/g_j\le R_j^{-1}$ and $|d_{ji}|/g_{j+1}\le R_{j+1}^{-1}$. For the last step the latter term is exactly zero. The demodulated inner field has width at most $g_1/R_1$ and no carrier error. Its contribution is bounded by the claimed initial term.

For every fixed shift realization the differences above are differences of constant-phase multiples of translations of the same band field. Thus after multiplication by a fixed Schwartz bump of sufficiently small Fourier radius, their spectra are disjoint for all the different side blocks and the initial subtree. The resulting squared norm of any prescribed partial sum is the sum of the individual squared norms. The Schwartz bump absorbs the polynomial loss in the interval index and $\sum_S r_S+r_T\le1$. Consequently the bound on the supremum *of the expected squared errors* tends to zero, sufficient for any fixed finite list of marked nodes. There is no use of the expectation of a maximum over all partial sums. For the array of amplitudes the sum of the squared errors works directly, and the total expected side energy stays bounded by the disjoint Bessel estimate. This gives the required $L^1$ approximation for the bracket.

The fixed Schwartz density of the independent variables in [branching.md](branching.md) has Fourier support inside $[-1/2,1/2]$. The lower absolute frequency bound and the pairwise separation each remain at least one after scaling. Thus the increment mean is exactly zero, its conditional squared norm exactly the sum of coefficient squares, and the bound by $\sqrt B$ conditional standard deviations is unchanged. Formula (8) gives the arbitrary-center small-disk bound at each nonconstant step. With (9) the convergence in law including the shifted observed indicator and uniform integrability are as in the previous audit. The conditional martingale identities, single-jump exclusion and exponential bound (B15)–(B17) therefore hold. The normalized displacement tails and the last-zero argument (B18)–(B19) use no additional frequency information.

For the last split of (B20) the threshold node itself has $r_T\ge c$, so $R_T\to\infty$ by the same counting argument. There are no later carrier errors in this single step. Its normalized envelope-shift error is controlled by $R_T^{-1}$ in local $L^2$. Use (8) at center zero, permitting the term at frequency zero. The same change of variable on the fixed interval and the selected fourth bounds prove vanishing of the observed child squares. The remaining path has disjoint summed share at most $c$. First take the sequence limit at fixed $c$, then decrease $c$. This gives the uniform path conclusion. The stopped comparison is used only at each fixed sampling degree, and that degree increases after taking the sequence limit. The nonzero analytic limiting diagonal therefore excludes the presumed positive-length zero event.

## Boundary of the verdict

The corrected $c^2$ threshold in the descendant argument, the direct count for refined leakage, and the test-dependent angular cutoff appear in the current version. With these details I found no unsupported transition in (1)–(9) or their uses of (B1)–(B20). The proof still depends on a fixed branching bound, a fixed depth for the width condition, and a sufficiently large minimum separation ratio. It does not establish the unrestricted planar statement.
