# Independent audit of unequal gaps

I read [unequal.md](unequal.md) against the full argument in [branching.md](branching.md), including the distinction between refined nodes for the quartic estimates and original nodes for the stopping and martingale arguments. The revised proof passes this audit, including (7)–(9). The result is restricted to fixed branching, the bounded-depth width condition (1) and sufficiently large fixed minimum separation ratio.

## Geometry and quartic telescope

The final-run construction works. Inside any invocation there are at most $B-1$ gaps. The uncut gaps together have length at most the smallest cut gap divided by $4L$, as do the original widths. After joining, the total of the new widths is thus small enough. The largest cut gap is at most $(4BL)^{B-2}$ times the smallest one, giving the required fixed diameter ratio. Each invocation uses a subset of the original children and their original separating gaps.

The constant choices are consistent. Fix $L$ large for the uniqueness of thickened cube labels and for the coefficient of $|h|$ in the unbalanced spectrum test. There the uncertainty from widths is $O(\sum b_s\,|h|)$ with an absolute constant. The possibly large diameter ratio multiplies the additive uncertainty from the unit ambiguity of $h$ and is absorbed into $h_0$ after fixing $L$. The new-source quartet test uses a thickening radius depending on that fixed diameter ratio. Take the original $A$ large afterwards for all absolute gaps to dominate the threshold and thickening. The refinement does not itself need the original bounded-depth property.

The derivative estimate after splitting $M_J=\sum_{i\subseteq s} M_J D_i/D_s$ holds in the fixed frame of $i$. Velocities within $i$ differ by $O(g_J/R_I)$, and all others in $J$ by $O_{B,L}(g_J)$. The contribution outside $i$ to the derivative of the numerator of $H_J$, relative to $\delta+H_J$, uses

$$
B_{i|J}=B_{s|J}+(D_s/D_J)^{1+\rho}
                  (\delta+H_s)B_{i|s}/(\delta+H_J)
              \le B_{s|J}+B_{i|s}.
$$

The corresponding inequality for $1-D_i/D_J$ is immediate. The relative derivative of $D_i/D_s$ uses only the first-power mass terms. All these bounds are moderate because the $B$ numerators are nonnegative sums. Crucially the signed integrals are estimated in fixed frames before testing pointwise whether $s$ is heavy. The resulting error from summing the extra derivatives is precisely governed by $T_s$.

At a short-tree edge $s\to l$ with share $p$, expansion of $c_s$ gives the term $D_s W_s p^4 S_l$. The part with $L_{l|s}$ is paid by the local damping. The inequality $D_s W_s p^4\le D_l W_l$ carries the $T_l$ part, since $4\ge1+\nu$. Iterate only up to the bounded short-tree depth. Terminal $T_i$ vanishes. This proves (4). For heavy $s$ the root factor $D_J W_J$ costs at most a fixed multiple of $D_s W_s$, so the extra damping is absorbed in the summed telescope by increasing $h_0$. The other leakage costs

$$
C\delta^a \sum_{I\ {\rm original}}D_I n_I^{\rho a}R_I^{-4}
       \lesssim_{B,d,K}\delta^a D.
$$

Here each refined weight satisfies $W_J\le \delta^a n_I^{\rho a}$, and after distributing to individual sites the path sum is bounded by a constant times $\sum_{n\ge1}n^{-4+\rho a}$. The integer $n_I$ need only strictly increase along the original path.

For (6), if the chosen edge share $p$ is at most $1/2$, the total share loss is at most $2(1-p)$. Otherwise the largest single loss bounds the total loss up to $B$. In both cases the path below that edge has shares above one half. The comparison with $D_VW_Vp^{1+\nu}$ follows from $W_V/W_J\ge(D_V/D_J)^\nu$. Off-path child terms are at most half the mass of their immediate parents, so their fourth power weights are paid by the $1+\nu$ damping. The residual cross terms are paid by their own high-source terms. These uses cost bounded multiplicity.

For new terms of an original split, moving to the separating refined node increases $D^{-3}W$. A restriction to subblocks would not imply monotonicity of the integrated fourth powers directly. The proof correctly retains only the restricted tuples in the nonnegative mixed cube majorant in the support estimate, hence the full-pair bound pays for the restriction.

## Mixed temporal bounds from (7) onward

Put $r=D_J/D_I$. The ratio of the original weight to the enlarged one is $r W_I/W_J\le r^{1-\nu}\le1$. This is valid for a nonnegative integrand before localization. All density denominators in the enlarged weight use velocities in $J$, which have bounded diameter in units of $g_J$ even if the original velocities in $I$ do not. The sites of $i,j$ are in distinct immediate children of $J$, so the absolute slope of the paired correlations is at least $2g_J$.

On $|h|\le C_K R_I$, each product has uncertainty $O_{B,L}(g_J+b(1+|h|))=O_{B,L,K}(g_J)$, since $bR_I=g_I\le g_J$. The normalized ratios of descendants within $i,j$ have bounded derivatives in frame time scaled by $g_J$. Freezing the polynomial coefficients by summable Fourier series therefore works at fixed degrees on windows of length $1/g_J$. A common temporal phase for each pair of series indices does not change the overlap. For positive polynomial degree the charge is $(1-q_i)W_Z(D_Z/D_i)^{4m-\nu}$, where $q_i\ge p_i$. Replacing $1-q_i$ by $1-p_i$ gives precisely the original ancestor sum. Only boundedly many choices of the other child occur. Degree zero uses the unsplit sum and (6).

For a fixed modified test $\psi=\chi\phi$, a threshold $C_{K,\psi}R_I$ with $C_{K,\psi}>2K+2\operatorname{rad}(\operatorname{supp}\widehat\psi)+10$ excludes all internal products of any terminal piece of width $K R_I$. The support implies $|h|\lesssim_\psi b$, so the center uncertainty from each piece is at most $O_\psi(KR_I b)=O_{K,\psi}(g_J)$. The changes from the original spatial test multiply the additive $g_J$ uncertainty by a test-dependent constant only. Each high product on two fixed pieces has a single scalar polynomial coefficient independent of $h$ on each side; it can be dropped after Cauchy–Schwarz over the bounded list of piece pairs. At a fixed splitting node $Z\subseteq i$, the comparison

$$
D_J W_J q_i^{1+\nu}(1-q_i)D_i^{-4}
      \le D_Z^{-3}W_Z (D_Z/D_i)^{3-\nu}
$$

follows from $W_J\le (D_J/D_Z)^\nu W_Z$. A fixed $Z$ is used at most $d$ original ancestor levels. The estimate for modified high-source terms needs no new cube radius: for each fixed pair use convolution in $h$ of the original correlation with $(2\pi)^{-1}\widehat\phi$. For low-range mixed tests above cutoff $H>h_0+\operatorname{rad}(\operatorname{supp}\widehat\phi)$, the same convolution accesses only the original high range. All constants may depend on the fixed spatial test. These estimates prove (B3) via the branching Cauchy–Schwarz step with $q_i+q_j\le1$.

The net argument in (B6) needs $r_I\ge c$, $p_i,p_j\ge c$, and $D_T\ge cD_j$ for the selected descendant on the second side. Hence $D_J\ge c^2D$ and $\delta=\gamma_n/c^{2(1+\rho)}$ is sufficient, as in the revised version. Drop the remaining original-parent requirements before the temporal overlap proof. The enlarged weight, the net representatives and the lower bounds on the new fractions involve only velocities within $J$. The unrestricted maximal sum from (B7) is paid by $D_J q_i(1-q_i)\le D_I p_i(1-p_i)$, up to bounded multiplicities. Center share lower bounds degrade only by a fixed polynomial in the distance in units $1/g_J$, so the Schwartz tails absorb the losses. The fourth-power difference estimate for close nested representatives uses the separation from the smaller subtree to its complement compared with its own width, which follows from the original proportional gap alone. Retain the restriction $R\le1$ at (B6) as in the revised [branching.md](branching.md).

## Conditioning and selection

A node with bounded gap may now have arbitrarily large diameter. Its **cardinality** is nevertheless bounded by $B^d K R_I$. Thus at a diffuse selected point with all shares at most $\sigma$, the nodes of gap at most $G$ have shares $O_G(\sigma)$ and each leaf occurs in a bounded number of them by strict cardinality growth. The resulting sum of their squared shares is $O_G(\sigma)$. The pointwise bound $|u_I(y)|^2\lesssim n_I r_I(1+|y|)^{20}$ then gives negligible fourth-power contributions for any fixed test, including terminal subtrees in (B11). For (B10) the coefficient $1-(1-r_I)^M\le M r_I$ supplies the extra smallness at every fixed $M$. Thus weak limits of squared fields still have the analytic means prescribed by the leaf square sums.

The conditional fourth bound in (B11) uses the exact low-frequency telescoping of real inner products only above a sufficiently large fixed gap. Each ordered full inner product is nonnegative. One must apply the common coefficient to those full products before separating high and low ranges, as in [branching.md](branching.md). Constants from the fixed test occur only in error terms sent to zero; the resulting conditional fourth constant remains independent of the test radius. The conditional covariance comparison needs only the two fixed-test high estimates in (B6), the common polynomial local bounds and the weak convergence of low correlations. Unequal gaps cause no further issue for (B12) through (B14), since those use counts of macroscopic side branches, first moments and the resulting covariance estimates rather than widths.

## Unbounded frequencies and the martingale, (8)–(9)

The elementary proof of (8) works even if normalized frequencies have arbitrarily many different sizes, subject to the fixed term count. The induction is first for a disk about zero. Subtracting the least frequency leaves its probability unchanged. For span $R\to\infty$ the density error after adding the independent $V/R$ is bounded by

$$
\sup_{|h|\le 1/R}\|p_Z(\cdot-h)-p_Z\|_1=o(1).
$$

This is an error in the law itself, so no bound on the derivative of the original polynomial is needed. The grouped polynomial in $V$ has a uniform approximation error bounded by
$\sqrt m\,\max_l|\xi_l/R-\alpha_{G(l)}|$, after the common frequency shift. At least two groups occur since the normalized extremes are zero and one. If a grouped amplitude has modulus at least a fixed $r>0$, compactness gives the uniform small-ball estimate in $V$, even allowing one zero frequency, since its target is zero. A group whose original coefficient subvector has norm at least $1/\sqrt m$ is handled by induction after normalization at threshold $r\sqrt m$. The order of limits in the proof, first the sequence index then $r\downarrow0$, is correct. For arbitrary disk centers the extra constant coefficient is permitted only because the other frequencies stay at least one from zero. This condition holds at every martingale step. The final isolated split may include frequency zero and is tested only against the disk about zero.

For (9), diffuseness and $r_T\ge c$ imply $n_T\ge c/\sigma\to\infty$. Each nonempty chain has $R_j\ge n_T/(B^dK)$. The estimate

$$
g_j\le\operatorname{diam}(I_j)
                  \le g_{j+1}/R_{j+1}
$$

follows because the preceding chain node is a child of the next one. It yields geometric growth, and $|d_{ji}|\le\operatorname{diam}(I_j)$ even when the ratio to $g_j$ diverges. The displacement tails thus have $L^p$ norms $O_p(1/g_j)$. The signed frequencies $d_{ji}/g_j$ avoid zero by one, and distinct values are separated by at least one. With the Fourier support of the sampling density in $[-1/2,1/2]$, the conditional mean is exactly zero and the conditional second moment is precisely the sum of the individual squared amplitudes, even for opposite signs.

For a side component write its commonly demodulated field as $e^{id y}a(y)$. The true shifted term is $e^{id(y+h)}a(y+h)$, and the adapted term is $e^{id(y+h_{\le j})}a(y+h_{<j})$. In particular the adapted term still has the full carrier in $y$. The envelope error on a unit spatial interval about $l$, conditional on all shifts, is bounded in $L^2$ by

$$
C\sqrt{r_S}(1+|l|)^{10}
 (1+|h|+|h_{<j}|)^{10}
             b_S |h-h_{<j}|.
$$

The carrier error has the same bound with the last factor replaced by $|d|\,|h-h_{\le j}|$. Use the two corresponding tail bounds, $b_S/g_j\le R_j^{-1}$, $|d|/g_{j+1}\le R_{j+1}^{-1}$, and Hölder for the moments of the other factors. This gives (9), with the last tail absent at the last step. The core estimate uses the same calculation without the carrier phase. The disjoint bands stay disjoint after a single small enlargement by a bandlimited Schwartz majorant, so all squared errors of fixed-angle partial sums add after multiplying by the majorant. Absorbing polynomial cell growth into its tails yields $o(1)$ for each marked partial sum and the vector of errors, uniformly in the choice of mark. No expectation of the supremum of all partial sums is required.

As a result the common space of the base point and independent shifts yields the same limiting law as in (B15). Translation tends to zero in every fixed $L^p$; convergence of the laws including the event indicator uses a spatial change of variables, not continuity of that indicator. Second-moment uniform integrability follows from the slightly enlarged local fourth bounds and the $L^2$ errors. Variance sums have the required $L^1$ approximation by the vector bound and Cauchy–Schwarz. Formula (8) supplies (B16); (B17) uses only the uniform bounded-increment estimate in units of the conditional standard deviation. The terminal-zero argument (B18)–(B19) and the selection of a last node of mass at least $c$ in (B20) are therefore unchanged. At the last split its own $R_T$ diverges and the single-shift envelope errors vanish with $1/R_T$. This last application does not need an upper bound on the frequency span. I found no remaining gap in (8) or (9).
