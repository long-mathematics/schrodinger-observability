# Independent audit of [transfer.md](transfer.md)

**Verdict.** The transfer argument passes under the hypotheses of (T) in [stopped.md](stopped.md). I found no new loss depending on the number of children, path length, net cardinality, or maximal occupied label. The allowable constant depends on the fixed multiplicity bound $K$ and the previously fixed AP separation and test parameters. The result covers finite arrays uniformly with no common bound on their size. The unrestricted planar and moving-line problems remain outside this theorem.

I checked the changes against (B6)–(B20) of [branching.md](../branching/branching.md), the high and bounded angular estimates audited in [audit-endgame.md](audit-endgame.md), and the uniform small-value estimate audited in [audit-sidon.md](audit-sidon.md). Below are the points where the argument could have lost uniformity.

## Test changes and regularity

Use $\chi=\psi_0^2$ with the positive bandlimited $\psi_0$ from [ap-select.md](ap-select.md). For clarity the new test is denoted $\Psi=\chi\phi$, with $\phi$ real bandlimited Schwartz. If $H>h_0+2R_\phi+2$, then on $|h|>H$ the convolution for $c_i^\Psi$ sees only $|h|>h_0$ in the original correlation. Thus the high $q$ and fourth-power integrals are bounded by their originals times fixed constants. For a negative weight $a_i$ in (M2) keep the original $U_i$. The new full fourth-power integral divided by its normalization is $O_\phi(U_i)$ by convolution on the full line. Jensen and moderation of the original $U_i$ therefore still give $\int (G_i^\Psi)^4\lesssim_\phi U_i$. In all uses of (M5) for the modified problem the restricted input range is $|h|>H$, so low original frequencies do not enter the $q$-sum. The residual terms in the Hölder estimates may still use the original $S_i$. The convolution also transfers (Q3) since $|h|$ and the old absolute frequency are comparable at the permitted displacements.

In a label frame the spatial reproduction radius becomes $1+R_\phi$. The time differentiation estimate (M6) keeps powers $b^{2d}$ with test-dependent constants by residual-band reproduction. In another frame at label distance $l$, the frequency error is at most $C_\phi(lG+b(|h|+1))$ for a single correlation, and $C_\phi(sG+b^2)$ in a block of size $s$ for differences of two frequencies on one label. Taking $H$ and a minimum retained spacing $G_*$ large at fixed $\phi$ handles the bounded-range dephasing. In the variable subdivision, $l\ge1$ and $l\gtrsim\alpha s$ are both used, so these fixed large choices need not grow as $\alpha$ decreases. The tensor low cutoff in (M2) and the initial frequency for the proof of (R1) may be increased at fixed $\phi$. There is no change in the exponents or in convergence of the amplitude sums.

For the bounded range $H<|h|\le H'$, truncate the tree just before true splits with $G<G_*$. A child that splits has spacing at most a constant times the parent's child radius, hence the retained tree is an initial part of each path. The terminal groups have uniformly bounded cardinality at fixed $G_*$, including singletons. Their original symbolic weights $H_C$ satisfy $H_C\ge(\# C)^{-3}$ by the diagonal terms. The terminal contributions to the unweighted quadratic telescope cost $O_{\phi,H,H'}(1)$, and to the weighted telescope $O_{\phi,H,H'}(\delta^a)$. Any retained source contributing in this interval has $G\lesssim_{\phi}H'+1$, so it too has bounded cardinality, with only boundedly many such ancestors along a path. The weighted source vanishes by the same bound, or by the earlier source estimates. Thus the bounded-range proof of (A2) and the high tail (R1) give the modified signed estimate by taking the diffuse limit first at fixed $H'$, then increasing $H'$. The local-to-root step may use the second bound of (M1) obtained directly from the modified (M2) and the original unweighted quartic bound. For the original test $\chi$ one uses (A1) directly at $h_0$.

A fixed finite decay order suffices. On the slab, normalized local squared norms of a group on $[j,j+1]$ are $O(\langle j\rangle^{20}r_C)$ and individual normalized packet squares have the same pointwise growth. For $\psi_0\asymp\langle y\rangle^{-2n}$, the relevant sums for a packet Fourier majorant, a correlation, and a single-leaf fourth power are bounded by multiples of

$$
\sum_j\langle j\rangle^{10-2n},\qquad
  \sum_j\langle j\rangle^{20-4n},\qquad
  \sum_j\langle j\rangle^{40-8n}.
$$

All converge already for $n\ge6$. The residual derivative estimate for translations uses the same local squared-norm growth as the undifferentiated field, with the extra bandwidth factor. All higher fixed derivatives in the scalar filter arguments are handled by smooth reproducing kernels and the relative bump derivative estimates. They do not require increasing the spatial decay order. Taking $n$ large once as in the earlier notes is sufficient. The spatial averaging kernel $w_0$ in (M5) and the time cutoffs have their own decay requirements, which are unchanged here.

## Local fourth powers and the variable descendant

At a retained split the inherited and new terms have disjoint Fourier supports. Also at most $K$ of the new ordered pairs contribute at a given $h$. Thus, with the test $\Psi$,

$$
\int |c_I^\Psi|^2\le \sum_i\int |c_i^\Psi|^2
                   +(1+K)\sum_{i\ne j}\int c_i^\Psi\overline{c_j^\Psi}.
$$

Indeed the full inner products on the right equal $2\pi\int\Psi^2|u_i|^2|u_j|^2$, using the centered test coordinates. The coefficient on each pure child is one. For the original $\chi$, all true splits may be retained. Iterating up to a subtree $T\subseteq C$ leaves its own fourth power with coefficient one, and every split that is included contributes its *whole* signed mixed sum. The low cost and the other terminal leaf squares are bounded by $C_K(m_C^2-m_T^2)$ by telescoping. The high sum is bounded by the same $D^2R$ for every choice of $C,T$. Its $D$-weighted normalized first moment on the diffuse locus tends to zero by (A1).

Writing $u_C=u_T+w$, the integral of the linear term in $w$ in $\chi^2|u_C|^4$ vanishes. The support of $\chi^2 |u_T|^2\bar u_T$ after reflection is confined to the band of $T$ enlarged by at most its diameter and a fixed additive radius, whereas all other sites in $C$ are separated by the gap at its first outside ancestor. The quartic convexity remainder is at least $|w|^4/3$. Hence the nested difference has normalized fourth power $O_K(|r_C-r_T|+R)$. This justifies the continuity estimate for an adaptive descendant. Merely knowing a fourth moment bound on the whole field would not establish this difference estimate.

The proof of (B7) uses Jensen with the actual weights $m_O/m_j$ of omitted children on the path, whose sum is at most one. Along that path the $e_{A'}$ have disjoint spectral supports. Take the supremum by including all eligible $A'$ and all children $O$ at $A'$ with $1-m_O/m_{A'}\ge c$. These inequalities follow for every actual omitted child because a different child contains $T$ of mass at least $c m_j$. For a fixed $A'$ the path sum of $1-p_j$ over eligible ancestors is at most $1+\log(1/c)$. In the source charge $m_j^{-3}\le m_{A'}^{-3}$, and on omitted children the missing factor $1-m_O/m_{A'}$ costs at most $c^{-1}$. Thus (D2) and the unweighted source estimate pay for (B7), with polynomial growth in $c^{-1}$ and no arity factor.

## Grid expectation and net count

On a qualifying pair $r_I,p_i,p_j\ge c$, one has $r_i\ge c^2$ and

$$
b_{ij}\ge m_Ip_i^2p_j\ge c^4D,\qquad
   H_i\le H_{\rm root}/r_i^4\le \xi/c^8 .
$$

For $\delta=\xi/c^8$ the weight $W_i$ is bounded below. Given the maximizing tuple at the target point, selected independently of the auxiliary grid, the probability of its far event is at least $1/2$. This permits replacing $D$ by a constant multiple of the expected far weight $b_{ij}W_i$, with $\mu$ comparable to one on the slab. The normalization $1/(m_i m_j)$ is at least $1/D^2$. On the target event any fixed bounded-gap parents are eventually excluded by their bounded site counts and $r_I\ge c$.

For the net, freeze a particular first separating grid interval $J$, a pair, a line of the $i$ frame, and a time interval of length $1/(sG)$. All mass ratios within $J$ are moderate on this scale, including those of descendants in $j$. The root and the whole true parent need not be moderate. In cumulative mass order at the center, the descendants in $j$ are intervals. Rounding both endpoints to bins of width $\alpha$ gives at most $(1+\lceil1/\alpha\rceil)^2$ classes and symmetric difference at most $2\alpha m_j$ there. Every qualifying descendant is represented when the center cutoff is $c'\asymp c$. At any point in the original interval the symmetric difference is $O(\alpha m_j)$. The representative may be chosen by a fixed ordering of the finite tree. For sufficiently small $\alpha$ at fixed $c$, the two nodes must be nested, since disjoint nodes of these shares cannot have such a small symmetric difference.

The time overlap bound at each representative uses only the inclusion $T\subseteq j$. At normalized distance $2^l$ in the translated cutoff tails, its share is at least $c''2^{-Cl}$. The fourth-power bound on that side, normalized by $m_j^4$, has factor $(m_T/m_j)^4\le1$. Therefore the right side of the overlap estimate is bounded using the common maximal input

$$
v_j=\left(\sup_{T\subseteq j:\,m_T\ge c''2^{-Cl}m_j} S_T\right)^{1/2}
$$

and $u_i=W_i\sqrt{S_i}$, up to the fixed test constants. At any time and for each grid pair there are $O(2^l)$ eligible interval centers at this distance and $O(\alpha^{-2})$ representatives per center. Polynomial costs in $2^l$ are absorbed by the Schwartz cutoff. The inputs $u_i,v_j$ at this stage are independent of the net choices and the grid. Thus (P4), Cauchy–Schwarz and (B7) bound the representatives' cost by

$$
C_{\alpha,c,\Psi}
    \left(\sum_{I,i}\mathcal A\,m_i(1-p_i) W_i S_i\right)^{1/2}.
$$

This tends to zero by (C4) below $H_i=\sqrt{\delta}$ and $W_i\le\delta^{a/2}$ above that threshold.

The approximation error is needed only at the single maximizing tuple on each point's far event. With normalization $D^{-2}$, Plancherel and the preceding fourth differences bound it by $C_{\Psi,K}(\alpha+R)^{1/4}(1+R)^{3/4}$. This error is uniform over the far grids. Take their expectation with the original $D$ weight for this term, before charging the representative contribution with $b_{ij}W_i$. On $R\le1$, the integrated squared error is $O_{\Psi,K}(\sqrt\alpha+o(1))$ by the integrated first moment of $R$. No grid, net or ancestor multiplicity multiplies it. This gives precisely the restricted (B6) by sending $\xi$ to zero first, then $\alpha$ to zero. The excluded $R>1$ region has vanishing $D$-mass.

## Selected cells and conditional moments

In (B8) the individual $k$-ray normalizing mass is constant along the ray. On $D_k\ge cD$ the single heat argument of [onelevel.tex](../levels/onelevel.tex) has the same uniform cone bounds after division by its square root. The ray measures sum to a bounded mass; the half-heat inputs have bounded total squared norm by Gaussian overlap. A compact cutoff on the demodulated band recovers a whole packet by the actual site gaps. This argument has no branching dependence. The failure of (V) gives a positive lower bound for the $D$-mass because the local average $W\lesssim D$. Removing heavy sites by (B8) and taking a slowly decreasing maximum share threshold preserves a positive lower bound. The cube comparison of (T) follows also directly from its three-direction count, interpolation of $F_{1/4}$ and $F_{1/2}$, and the diagonal terms of (L1). It ensures that the signed estimates and (S) apply on fixed spatial enlargements of the resulting locus.

Fubini and spatial moderation give a positive mean observed length in the normalized cell selection. The mean normalized measurement vanishes. The contribution to $w*X_{\rm root}$ beyond a fixed large distance is uniformly small in integral, while $D\lesssim w*X_{\rm root}$, so one may enforce a nonzero local leaf-square limit. All remaining errors to impose are a countable list of vanishing costs in the center measure $D\,dx\,dt$. In particular at each fixed $N$ the cost from (S) is the supremum of $|L_C-B_C|/D^2$ in this measure. The pointwise low bound for $B_{\rm root}/D^2$ is $C_K/(2N+1)$ by the path integral of the decreasing function $(1-r)^{2N}$. The high error is bounded by a constant times $R$ uniformly in $N,C$. Diagonal selection thus gives (B9) with a common $C_K$. This is stronger than simply selecting by an integrated bound for each $N$.

The proof of (B10) uses bounded spectral radius of the test to exclude all large-spacing nodes. The rest have boundedly many sites and bounded path multiplicity at each fixed radius. Before multiplication by $1-(1-r_I)^N\le N r_I$, their absolute tested costs are $O(m_I)$ with a test-dependent constant. Their maximum $r_I$ tends to zero by diffuseness. This yields the weak convergence needed for the conditional means after applying (B9) and then increasing $N$. Tightness of the countable joint laws and uniform integrability of the squares follow from the selected weighted fourth moment estimates. The common demodulation does not change these intensities. The leaf-square functions have fixed bandwidth two, polynomial local bounds, and subsequential analytic limits by smooth reproduction on complex disks.

For (B11) the high contribution to a macroscopic pair vanishes by the selected (B6). For an individual subtree with test $\Psi$, iterate the split fourth-power inequality only at gaps large enough that all new correlations are above $H$ and disjoint from the inherited range. The terminal groups have bounded cardinality, hence vanishing total squared share. In the low range the sum of ordered inner products is the original low squared norm minus the terminal low squared norms. In the high range the absolute value after summing ordered pairs at each node is precisely the selected signed error. The common coefficient $1+K$ is used before separating the ranges. Plancherel, weak convergence of low correlations and lower semicontinuity for the joint laws thus prove both conditional inequalities after localization by real Schwartz test factors. The constant in the fourth-moment conclusion is independent of their spectral radii. Only the preliminary error estimates need test-dependent constants.

The identities in (B12) use the same sampled leaves for every subtree. On hitting the terminal $T$ all intervening nodes are split, while a miss costs $O(e^{-Nc})$ by the local bounds for disjoint cuts. Each side field has replacement error $O(Nr_S^2)$ in $L^1$. The two nested finite lists in (B12) first bound the limiting atomic tail, then at fixed $N$ control the maximum remaining share times $N$. This still works for infinitely many limiting atoms from a single split. It proves convergence and uniform integrability of the bracket sums on the fixed interval and a fixed enlargement. All distinct macroscopic atoms are eligible pairs for (B6) at some fixed rational cutoff, so (B11) gives nonpositive conditional covariance. The $L^2$ tail argument therefore proves (B13)–(B14), including the case of a positive total mass loss at a single split with no positive individual limiting share.

## Demodulation and sampling

Fix the terminal carrier $k_*$ for the whole chain. At split $j$, put $d_i=(i-i_0)G_j$, and write the already commonly demodulated side field as $f_i(y)=e^{id_i y}A_i(y)$. The residual $A_i$ has bandwidth at most $2b_j+1$. With $h_{>j}$ the sum of later shifts the exact identity is

$$
f_i(y+h)=e^{id_i(y+h_{<j})}e^{i(i-i_0)Z_j}
                 e^{id_i h_{>j}} A_i(y+h).
$$

The sampled term has the same first two factors times $A_i(y+h_{<j})$. Thus the initial spatial phase is included, and the low derivative estimate applies to $A_i$ only. The inner term $u_T$ after common demodulation has the corresponding residual bandwidth at the first step.

One can replace $M_j$ by the length between the first and last occupied labels inclusive. For a nontrivial split it is at least two. The diameter of the current parent is then at least $(M_j-1)G_j-2b_j$ and at most $2b_{j+1}$ when there is a next outer split. This gives $M_jG_j\lesssim b_{j+1}$, so $G_{j+1}\gtrsim G_j^2$. Every node with share bounded below has unbounded spacing along the diffuse sequence if it splits. Thus the smallest step in a nonempty chain of this kind tends to infinity, and the total shift is uniformly $o(1)$ for all samples of the bounded $Z_j$'s.

On each side, the weighted $L^2$ errors are at most

$$
C\sqrt{r_{S_{ji}}}
      \left(b_j/G_j+M_jG_j/G_{j+1}\right),
$$

with the second summand omitted on the final step. The first factor in parentheses follows by the derivative of the residual envelope and the second by the phase estimate above. For fixed shifts each difference is supported on the corresponding original band after common demodulation. Translation changes its Fourier phase only. Multiplication by $\chi$ preserves disjointness of the child bands at each split, so Plancherel sums the squared bounds over the children. Summing the resulting norms across steps costs $O(\sum_j G_j^{-1/2})=o(1)$. For the vector of side fields the same estimates and the summed share bound give the $L^1$ error for the bracket by Cauchy–Schwarz. This is where an absolute sum of the individual child norm bounds would have introduced a false dependence on arity.

Conditionally on the base $y$ and previous angles, the new increment is a trigonometric polynomial of one fresh uniform angle with distinct nonzero integer frequencies $i-i_0$. The common carrier recentering preserves their nonzero difference multiplicity bound. Orthogonality gives mean zero and variance $v_j$, and the fourth moment bound is $(1+K)v_j^2$. The arbitrary-target version of [ap-sidon.md](ap-sidon.md) applies uniformly whenever $v_j>0$. The joint law with the observed indicator can be compared after translating the indicator and the true fields together by $h$. For fixed angles this is a change of variable with vanishing endpoint discrepancy and a uniformly small shift in the initial coordinate. Tightness and bounded continuous testing suffice. The coefficients and indicator need no common modulus of continuity. The indicator stays outside the finite and limiting filtrations.

One uses the compact set of marks exactly as in [branching.md](../branching/branching.md). A limiting gap has adjacent finite approximants obtained from the complementary interval containing its midpoint. Coincident limiting endpoints from different choices have identical field and bracket limits by the local norm bound on the vanishing share between them. Uniform integrability justifies testing the martingale identities against bounded continuous functions of finitely many earlier marked values and $y$. The conditional small-disk bound passes to each gap by the open event $\{|M_s|<\epsilon,\ V(s,t)>\alpha\}$, first with $\alpha>0$ fixed. This proves (B15)–(B16).

## Fourth moments after stopping and the last split

For the stopped displacement process the decision to retain a step is predictable, since its variance is already known. Expanding the fourth power of $S+\Delta$, the terms other than the canceled linear term are bounded in conditional expectation by a constant times

$$
|S|^2v+|S|v^{3/2}+v^2\lesssim |S|^2v+v^2 .
$$

This uses the conditional fourth norm bound, regardless of the angular symmetry. Sum over kept steps and use the maximal fourth norm bound for the submartingale $|S|$, conditional on the initial coordinate. Solving the resulting quadratic inequality gives $\mathbb E|S_{\rm end}|^4\lesssim_K\mathbb E (V')^2$ with $V'\le\min(V,d)$. On $V<d$ the stopped and original displacements agree. The left test with the strict cutoff is lower semicontinuous and the right test is bounded continuous on nonnegative variances. Nonnegative continuous factors in $y$ permit passage to conditional inequalities, first for a countable dense list and then for all endpoints by conditional $L^2$ continuity and lower semicontinuity. Taking rational $d$ down to zero gives zero displacement on zero bracket. Increasing it to infinity and using (B14) gives a conditional fourth moment at most $C_K m(s,t)^2$. The normalized squared displacements are therefore uniformly integrable. The proof does not require a predictable version of the limiting bracket.

At a fixed good $y$ this is sufficient for the last-zero proof in (B19). In the no-successor case the posterior probabilities converge in $L^2$ since the fields converge in $L^2$ and the past sigma fields increase. The conditional variance identity makes the normalized conditional second moment tight by its unit expectation. The posterior argument then gives vanishing of the normalized square on the last-zero event in probability and in mean. Replacing the posterior by the event indicator in the bracket identity is justified by (B14) and the new fourth moment bound. The disjoint normalized bracket shells have variance bounded uniformly and pairwise nonpositive covariance, so their averages tend to one in $L^2$, giving the same contradiction. An immediate successor is handled by (B16).

At the final split of $T$, common demodulation at a site of a chosen child makes this child the zero harmonic. The target is now zero, so the zero-target version of the small-value theorem applies even with a constant term. The inherited contribution has squared $L^2$ norm bounded by the full correlation's squared norm by disjointness with the new part. It is precisely the weighted square integral of the sum of child intensities up to Fourier normalization. This supplies uniform integrability of that sum. The translated-field approximation and the $L^1$ comparison of intensities follow by the same quadrature, and endpoint discrepancies cost $o(1)$ by uniform integrability. Thus all child intensities vanish in total on the observed event. The next path child has share below $c$, so its further side branches and leaf cost $O(c)$. For fixed $c$ the argument applies to an arbitrary sequence of paths after subsequence extraction. Sending $c\downarrow0$ yields the supremum outside the observed integral in (B20).

For each fixed sample count $N$, all terminal groups of the sampling rule lie among the sampled leaves and the side branches on those $N$ paths. Positivity bounds their observed integral by $N$ times the path supremum. Only after the sequence limit does one send $N\to\infty$ in (B9). The analytic nonzero leaf-square limit and the positive minimum observed length exclude the resulting vanishing measurement. This proves the claimed transfer of vanishing observations to $D$ and hence to $W$ for the specified class.
