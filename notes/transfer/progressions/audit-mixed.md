# Independent check of [ap-mixed.md](ap-mixed.md) and [ap-child.md](ap-child.md)

Both arguments pass under the earlier finite-array hypotheses, the positive polynomial-tail spatial test of [ap-select.md](ap-select.md), and a sufficiently large fixed exponent for the time weight. I found no missing arity factor, uncontrolled integral, or additional smoothness assumption. The conclusions here concern the stated AP separation $G\ge A M b^2$. They do not imply the general thickness conjecture.

## Mixed estimates

I checked (M3) using the actual cube $B_i$, for which all derivatives of the logarithm obey the required scale bounds. For $u_i=B_i\le1$, $\beta=1/16$, the low error is bounded by a constant times

$$
(u_iu_j)^{1/2-\sigma}\max(u_i^{-\beta},u_j^{-\beta})
       \le u_i^{1/2-\sigma-\beta},
$$

also with the indices reversed. The high filter error has the same or a better exponent by the per-frequency square estimate. The heavy-label logarithm is absorbed strictly above $1/4$. On the light paths the loss from squaring is $2\sigma$, so the diagonal is paid by $B_i^{1/2-2\sigma}(S_i+\langle t\rangle^C)$ with the usual $m_i(1-p_i)$ weights. In the signed estimate the unfiltered squared multiplier costs $O(u^{32\sigma})$ on a dyadic range of scale $u$ where the multiplier is nonzero. This leaves a summable exponent since $1/3+32/1024<2/5$. The filtered error contributes $O_N(u^{1-2N} B_i^{1-2\sigma}\langle t\rangle^C)$ on the same range even where the unfiltered multiplier vanishes. The weighted tensors are used throughout the recursion. This avoids any accumulation of individual approximation errors over the scales.

The $r=q$ inherited estimate in [ap-q.md](ap-q.md) has sufficient uniformity here. The carrier discrepancy of a retained pair is at least $c\alpha sG|h|$, and its bandwidth after centering is at most $C((b+2^{-d}sG)|h|+sG)$. In the integrated derivative argument the two weights combine exactly by Hölder, and both obey polynomial moderation at the finer bandwidth scale. The convexity and central-cell bounds used in (Q1) hold uniformly on $2\le r\le4$.

For (M4), at fixed $d,h$ in one parent frame the time frequencies after cutoff still have width $O(MGb)$. The centers are separated by $2|d|G^2$. Disjoint slightly larger smooth projections suffice. The measure of the $i$-th copy of the line is $b_i^2\,dt$. Hence the interpolated operator has $q$-th power bound $C m_{\rm center}^{q-2}$, and multiplying by the frozen factor $m_{\rm center}^{1-q}$ gives $C/m_{\rm center}$. The remaining factor $b_i^{2-q}$ is exactly the one required in (M4). Moderation and Schwartz decay of the cutoff justify unfreezing all these weights. The argument requires no integer exponent in the interpolation.

In the bootstrap, $4(1-\alpha)+2\alpha=q$ and the $B_i B_j$ weights cancel. Plancherel applies since the same real test is used for both factors of the mixed product. The low part costs $O(T^2)$. In the residual sum after Cauchy–Schwarz the part with $S_i^{2\rho}$ has weight

$$
(B_i B_j)^{2\kappa} T^{4-8\rho} S_i^{2\rho}
       \le C S_i+C(B_i B_j)^{2\kappa/(1-2\rho)}T^4.
$$

This avoids using any extra time moment of the unweighted quartic estimate. For the second assertion of (M1), Hölder leaves the factor $r_I^4(U_iU_j)^{3\rho}$ under the original pair measure. Its constant part is paid by

$$
\sum_{I,i}r_I m_i(1-p_i)
    =\frac{m_{\rm root}^2-\sum_k m_k^2}{D_{\rm root}}\le D_{\rm root}.
$$

The remaining part is dominated by the unweighted quartic estimate, since $6\rho<1$ and $T\ge1$. Thus (M2) suffices for both conclusions. The bootstrap is between finite quantities for each finite array by finite bandwidth, local bounds and integrability of the time weight.

### Local regularity and the bottom terms

The positive test of [ap-select.md](ap-select.md) can have fixed finite decay order throughout. In particular high derivatives of the band-limited wave are taken by differentiated reproduction kernels with arbitrary fixed decay, while each spatial derivative of the positive test is bounded by a constant times the same test. If $f=\psi F$ for the demodulated local wave, the squared parallelogram norm of four independent translates is bounded by $\int |\widehat{|f|^2}|^4$, up to Fourier normalization. This follows directly by Fourier inversion and Hölder, with translating phases of modulus one. The bound on the truncated free propagator from [ap-mixed.md](ap-mixed.md) thus gives polynomial moderation of $U_i$ at scale $1/G$ in the label frame since $b^2\le G$. The derivative estimates follow by the same argument with derivative kernels.

The centered definition of $c_i$ is important. Spatial reproduction after demodulating by $h$ costs a fixed convolution bound, and the time derivative in the label frame sees only the residual bandwidth on the two waves. Local weighted $L^2$ bounds after any fixed number of differentiations use the same polynomial power of physical time. The derivative order affects the constants and the factor $b^{2d}$. Thus $T$ can be fixed before the high Taylor orders. The coefficient $m_i(1-p_i)$ is spatially moderate as a product and ratio of positive sums. Taking $L$ sufficiently large gives (M5), $|g_i|\lesssim G_i$ and $\int G_i^4\lesssim U_i$. With spatial derivatives on $w_0$, the one-derivative Cauchy–Schwarz bound and the higher absolute bounds give (M6). On the support of a differentiated cutoff the loss per frame derivative is at most $C b^2/A_0\lesssim C G$. The cutoff is a smooth function of the square, so this also covers zeros of $G_i$.

In (M7) Cauchy–Schwarz bounds the integral by the fourth-power integral of one factor. On a size-$A$ piece this costs $O(A^\epsilon X_i)$. The use of $m_J\le m$ in the bottom case occurs before expansion of the nonnegative absolute square. The high-$\lambda$ cancellation can then use this smaller interval and its velocity scale. The raw product on a frame line has frequency centered at $2(j-i)G\lambda$ with error $O(dG+b^2)$, since each spatial frequency difference is pinned to its respective $h$ or $h-\lambda$ up to a bounded error. The multiplier derivatives are bounded relative to the positive coefficient, even if the cutoff itself vanishes. Subtracting the convolution of the entire scalar multiplier therefore costs $C_N|\lambda|^{-N}$ times that coefficient. The high contribution uses the full factors in (M7). At each distance scale the sum with $m_J^{-1}$ is controlled by bounded overlap and $1-m_i/m_J\le 1-p_i$. Finally

$$
\log(2M)(R_0 A_0^{\epsilon/2}+R_0^{-2})
   \lesssim\log(2M)(M^{-\epsilon/16}+M^{-\epsilon/8})
$$

is uniformly finite. This is where the dependence of the cutoff on the true AP length is needed.

### Ordinary terms

With $h'=h-\lambda$ the full inner products of the ordinary rank-one tensors are squared moduli. The sum with reciprocal amplitude prefactors has nonnegative entries and dominates the desired mixed pair in either order. On the support of one ordinary factor, $G_i\gtrsim A$ gives $\int |g_i^A|^2\lesssim A^{-2}U_i$ and $\lesssim A^{2-q}X_i$. These give the second bound in (M8) with room to spare. Filtering the scalar multiplier in $m_i K_i$ at fixed $h,\lambda$ is legitimate despite its dependence on both variables. Its derivatives relative to $a_i/(m_i T^2)$ after removal of the explicit amplitude prefactor obey the normalized bounds at time scale $1/G$ and spatial scale one. Taylor subtraction gives (M9) by (M7) on the full factors. The low error is $O(R A^{\epsilon/2})=O(A^{3\epsilon/8})$, and the high error has arbitrary power gain in $A$ by increasing the Taylor order at the fixed positive $\eta$. This establishes (M10).

On a light path the telescoping sum of $(1-m_L/m_J)m_i/m_L$ is bounded by $A^8 U_i^{-2}/4$, which makes the full norm cost $O(A^2 X_i)$ and forces $p_i\le1/2$. For the other paths $a_i(1+\log(4A^{-8}U_i^2))\lesssim1+|\log A|$. The dyadic maximal estimate in (M11) applies to the finite grid probability given by $p_i$. When $p_k>1/2$, setting the $k$-th value to zero controls all pairs avoiding $k$. The two remaining contributions total at most $2\sqrt{X_k}\sum_{j\ne k}m_j\sqrt{X_j}$, paid by $(m-m_k) X_k+\sum_{j\ne k}m_jX_j$. This accounts for the small factor $1-p_k$ on the dominant label without differentiating any path condition.

At fixed $\lambda$, the frequency spread of the *filtered* label products is at most $CsG|\lambda|^{\eta/4}$ in a frame belonging to the block. Outside the central cell pair, the separation is at least $c\omega sG|\lambda|$. The ratio tends to infinity as $|\lambda|^{3\eta/4}$. Taking a fixed sufficiently large lower cutoff permits the full cell estimate. The Schwartz low-pass in the gap yields $C_N(\omega|\lambda|)^{-N}$, with constants independent of cells and arity. The generation factor is only $O(\log|\lambda|)$ by the variance telescope. For $N>3/\eta$ this term is absorbable with the central cost $2\omega$, proving (M12) using (11) of [ap-source.md](ap-source.md). Compact spectral support on each frame line can be interpreted in tempered distributions as in that proof. The degree of polynomial growth of the filtered coefficients is bounded independently of the Taylor order. A fixed sufficiently large decay exponent in $\mu$ suffices.

Interpolation of the two dyadic bounds in (M8) with second weight $2\eta$ leaves the exponent $-\eta$ on $u$, and $(1-2\eta)\epsilon/2-12\eta>\epsilon/4$ on $A$. The $U_i^{2\eta}$ factor is absorbed by $a_i^2$. Summation after taking square roots costs a convergent series dominated by $C\sum_{A} A^{\epsilon/8}(1+|\log A|)^{3/2}$, with $A$ dyadic. This proves (M2) with the asserted uniformity.

## Child-weight strengthening

The proof of (D9) controls exactly the losses of the downward jumps. Subtracting the positive jump term from $T_W$ leaves that same estimate, so (C2) is available. In particular $T_W\ge-o(T)$, and increasing a fixed coefficient of $T_W$ later is harmless after adjusting the error.

For a light or balanced child $s$, its own adverse jump creates no excess above the minimum if it realizes that minimum. The only possible excess in $W_s-g_s=\min(W_s,W_J)$ over $w_J$ comes from the sibling's adverse jump, bounded by $C_\tau\nu$ under the stated proportion condition. The resulting $w_J m_Jpq|Y_s|^4$ is controlled by $Cw_J(N_J^0+\Delta_J)$. At the heavy child with sibling proportion $q<\tau$, one uses $|Y_s|^4\lesssim |Y_J|^4+q^4|Y_{\rm sibling}|^4$. Equations (C2), (D10) and (D1) now yield (C3), with $\tau$ sent to zero after $\nu$.

For the terminal comparison, on the considered path the sum of $1-r_s$ is at most $1+\log(1+\sigma)<2$. The excess of $W_i$ over $W_s$ is bounded by the sum of $g$'s strictly below that edge. Exchanging the finite sums gives the coefficient two in the path bound. All but the last edge have $r_s\ge1/(1+\sigma)$, hence the total negative jump there is at most $C\nu\sum(1-r_s)$. The last one costs at most one, and telescoping the signed jumps bounds the sum of the positive jumps as claimed. Each path child and each parent of a charged off-path sibling contain at most one possible such terminal by the share $1/(1+\sigma)>1/2$. The off-path term is $O(\sigma^3 T)$ before division by the lower path bound, hence $O(\sigma^2 T)$ afterward. This proves (C1).

The symbolic weight $H$ of [ap-low.md](../partitions/ap-low.md) has the restriction and first-derivative properties required in (D3)–(D10), and its singleton artificial group at label $i$ has value $H_i$. Using $W=(1+H/\delta)^{-a}$ uniformly at both kinds of nodes, the sum of the weighted deficits telescopes to at most the weighted source of (L4). On $H_i\le\gamma=\delta$ the child weight is at least $2^{-a}$. Taking the error tolerance first, then choosing a sufficiently small fixed $a$, then sending $\delta$ to zero proves (C4). The event in this argument is defined using the actual child in the given tree. This check provides no estimate for the same expression with the event defined using the parent instead.
