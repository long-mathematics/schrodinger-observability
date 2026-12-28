# Superlinear gaps in the continuous hierarchy

This note verifies the strengthening in [part2-powers.md](part2-powers.md) and gives an independent argument for its mixed variances. It uses the notation of [part2.md](part2.md) and [part2-continuous.md](part2-continuous.md). Throughout replace the gap condition by

$$
g\ge A(b_L+b_R)^{1+\epsilon}                              \tag{S1}
$$

for each fixed $0<\epsilon\le1$. Here $A$ is a sufficiently large constant allowed to depend on $\epsilon$. There is no rank bound. All conclusions of the original two notes persist. Larger exponents follow by monotonicity. The endpoint of proportional gaps is not covered.

## Leakage and shifts

Write $\eta=\epsilon/(1+\epsilon)$, take $a=\min(1/8,\eta)$, and retain the separate case $a=0$. The high cube estimate (8) requires only a large proportional gap. For inherited correlations, the unbalanced products still dephase for $b_L+b_R\ll g$. The residual in (9) after Young costs at most $C\delta^a D_I g^{a-4\eta}$ up to time factors, since $W_I\le\delta^a(\#I)^a\lesssim\delta^a g^a$ and $b_L/g,b_R/g\lesssim g^{-\eta}$. This is summable on every branch. The damping in (10) works throughout $0<a\le1/8$, with constants allowed to depend on $a$. Thus (2), (3) and the high-source summability hold under (S1).

On an ascending leaf path the bandwidth at the $j$-th step is at most $C|d_j|^{1-\eta}$ and $|d_{j+1}|\gtrsim |d_j|^{1+\epsilon}$. The error in (13) remains summable, since

$$
\sum_{|d_j|>K}|d_j|^{-\eta}
        (1+\log(2+|d_j|)+|\log\alpha|)
     \lesssim_\epsilon K^{-\eta}(1+\log(2+K)+|\log\alpha|)
$$

for the logarithmic regularization $\alpha$. Thus heavy leaves are handled as before.

For (14) use approximation in spatial $L^2$ of the doubled cell. Localized smooth reproduction and the polynomial local $L^2$ bounds give $\|a'_j\|_{L^2(3Q)}\lesssim b_j$ and $\|a_j\|_{L^2(3Q)}\lesssim1$, with $b_j=C|d_j|^{1-\eta}$. Indeed the differentiated reproduction kernel is bounded by $C_N b_j^2(1+b_j |x|)^{-N}$. The same derivative bound holds for the core with the first retained bandwidth. Thus the discarded argument shift costs $O(|d_j|^{-\eta})$ in local $L^2$, and the phase from later shifts costs $O(|d_j|/|d_{j+1}|)=O(|d_j|^{-\epsilon})$. Summing gives $O_\epsilon(K^{-\eta})$ for the terminal scalar error and the vector of retained sibling errors in $L^2(2Q;\ell^2)$, uniformly over the angles. By Chebyshev both errors are at most $K^{-\eta/2}$ off a set of base-point probability $O_\epsilon(K^{-\eta})$. Apply the original martingale argument there, with the enlarged terminal threshold and with a fixed positive lower bound for the retained squared steps for fixed $\sigma$ and large $K$. Alternatively use the integrated form in [continuous-audit.md](continuous-audit.md). Thus (14) and (15) remain valid once the mixed estimates below are supplied.

## Boundedly many subclusters restore the overlap

Fix a split $I=L\cup R$ and write $b=b_L+b_R$. Subdivide each child by $J=J(\epsilon)$ further tree generations, stopping at leaves if necessary. Choose $J$ so that $(1+\epsilon)^{-J}\le\epsilon$. Each final piece $C$ has

$$
b_C\le b^{(1+\epsilon)^{-J}}\le b^\epsilon\le g/b
$$

by (S1) applied repeatedly. There are at most $2^J$ pieces in each child.

For pieces $C,D$ on the same side let $c_{C,D}$ be the correlation with integrand $u_C\overline{u_D}$. Retain only $|h|\ge h_0$ in all the following correlations. In the frame of $v\in L$ choose representative sites $v_C,v_D$. At fixed $|h|\lesssim b$ the time spectrum is contained in

$$
-(v_C+v_D-2v)h+[-C_1g,C_1g].
$$

Indeed the exact product has time frequency $-(\xi+\zeta-2v)(\xi-\zeta)$, where $|\xi-\zeta-h|\le1$, the sum differs from $v_C+v_D$ by $O(g/b)$, and all sites are within $O(g)$ of $v$. This also applies to sums of products with scalar factors independent of time on the frame line. For a fixed pair on the left and a fixed pair on the right the product of the first correlation with the conjugate of the second has time center of slope at least $2g$ in modulus as a function of $h$. After the time cutoff, the unit $h$-intervals again have bounded overlap in time Fourier space. Summation over piece pairs costs a constant depending only on $J$.

It remains to check that splitting each side into these pieces does not destroy the cancellation needed in (2), especially at polynomial power zero.

## Quartic budget for the pieces

For child $L$ of $I$ put

$$
U_{L,m}=D_L^{-4}\sum_{C\ne D\subseteq L}
          \int |c_{C,D}|^4\,dh
      +\sum_{C\subseteq L}(D_C/D_L)^{4+4m} S_{C,m}.
$$

Here $C,D$ range over the final pieces, $m$ is a nonnegative integer and $S_{C,m}$ is defined in Section 3 of [part2-continuous.md](part2-continuous.md), with $S_{C,0}=S_C$. Define $U_{R,m}$ analogously. We claim

$$
\sum_I \iint \mu D_I W_I pq
             (p^{2a}U_{L,m}+q^{2a}U_{R,m})\,dx\,dt
        \lesssim_{\epsilon,m}\delta^a.                             \tag{S2}
$$

Include also $a=0$. We check the left terms. Both children together cost only a bounded factor.

For $C\ne D$, let $A'$ be their splitting ancestor. All product pairs in $c_{C,D}$ cross that split. Applying the proof of (8) at $A'$ with only these pairs allowed gives the same upper bound as for the full new correlation, since the mixed cube estimate there sums nonnegative majorants. Its integration weight suffices because

$$
D_I W_I pq p^{2a}D_L^{-4}\le W_{A'}D_{A'}^{-3}.             \tag{S3}
$$

Indeed $W_I\le (D_I/D_{A'})^{2a}W_{A'}$, and the ratio of the two sides is at most $q(D_{A'}/D_L)^{3-2a}$. There are boundedly many possible ancestors $I$ and piece pairs for each $A'$, since the depth difference is at most $J+1$. Sum the high-source bounds from (8).

For $m\ge1$, the diagonal-piece sum in $U_{L,m}$ is at most $S_{L,m}$, directly from the definition since $4+4m\ge1+4m$ and the final pieces are disjoint. Apply the original positive-power extension of (2). Its proof uses (8), (2) and the reversed ancestor telescope, independently of the mixed estimate.

For $m=0$ use a pointwise decomposition. Call the smaller child light, breaking ties by a fixed rule. For each final $C$, follow the path from $L$ to $C$ and let $Q$ be its last light child on that path, or $L$ if none occurs. All edges after $Q$ follow the heavy side. Consequently on $|h|\ge h_0$,

$$
c_C=c_Q-\sum_{\text{steps from }Q\text{ to }C}
                            (c_{\rm light\ sibling}+e_{\rm parent}).
$$

Here $e$ is the sum of the two new cross correlations. There are at most $J$ steps. The inequality for a fixed finite sum raised to the fourth power gives

$$
\sum_C D_C^4 S_C\lesssim_J
        D_L^4 S_L+
       \sum_{Q\ {\rm light}}D_Q^4 S_Q+
       \sum_{A'\ {\rm split}}\int|e_{A'}|^4\,dh ,
$$

where the sums cover the bounded-depth subdivision inside $L$. This inequality is pointwise even though the choice of light children depends on $(t,x)$. The first term is paid by (2), and the last by (S3) and (8). For a light $Q$ with parent $P$ and $s=D_Q/D_P\le1/2$, the coefficient of $S_Q$ is bounded by

$$
D_I W_I pq p^{2a}(D_Q/D_L)^4
  \le D_P W_P (D_P/D_L)^{3-2a}s^4
  \le 2D_P W_P s^{1+2a}(1-s).
$$

This is an allowed term of (2) at $P$, up to that constant. Only bounded multiplicity is introduced by the fixed depth. Thus (S2) is proved.

## Mixed bounds and final comparison

In each final diagonal piece $C$, the restriction of $T_{L,m}$ to pairs in $C\times C$ equals $(D_C/D_L)^m T_{C,m}$. Its time-series freezing as in (16) therefore costs at most the corresponding term in $U_{L,m}$, up to fixed degree constants and the polynomial displacement factors absorbed by the Schwartz cutoff. Explicitly, each coefficient of a splitting node $A'\subseteq C$ in the series, after factoring out the summable Fourier-index weight, is bounded at time $t$ by

$$
C_m(1+|g(t-t_0)|)^{C_m}
             (D_C/D_L)^m(D_{A'}/D_C)^m.
$$

Apply the original positive-power Jensen estimate inside $C$ for $m>0$, or retain the whole $c_C$ for $m=0$. On a pair of distinct final pieces $C,D$, the scalar $(D_{A'}/D_L)^m$ is common to the whole piece and bounded by one. The corresponding frozen coefficients cost only a bounded factor. The bounded temporal overlap just proved now yields the analogue of (16), with its right side controlled by

$$
C_{\epsilon,m,n}\sum_I\iint\mu D_I W_I pq
                                \sqrt{U_{L,m} U_{R,n}}\,dx\,dt.
$$

On $p\ge q$ use (S2) for the left and the unweighted estimate for the right, reversing sides otherwise, as in (3). This gives $O_{\epsilon,m,n}(\delta^{a/2})$. In particular $m=n=0$ proves (4). All remaining deductions, including the fourth moment estimate and expansion of the stopped polynomial test, are unchanged. This proves (11) with the hypothesis (S1).

## Audit of [part2-powers.md](part2-powers.md)

The independently derived high/low split there is simpler than the all-frequency subdivision above. I found no gap. For $|h|\le g_I^\eta$, the uncertainty $O((b_L+b_R)(|h|+1))$ is $O(g_I)$, which leaves the uncut low correlations intact. For $|h|>g_I^\eta$, every contributing split $A'$ has $g_{A'}>\tfrac12g_I^\eta$, so only boundedly many generations contribute. This last inequality should be displayed with $\tfrac12 g_I^\eta$ to avoid any ambiguity about an exponent. Iterating (S1) to depth $d$ yields $b_C\le(2g_I)^{(1+\epsilon)^{-d}}$, since $b_I\le2g_I$. Taking $(1+\epsilon)^{-d}<\eta/2$ and then $A$ sufficiently large makes $b_C<\tfrac12g_I^\eta$. Any larger contributing split is strictly above the terminal pieces. This also shows that all multiplicity constants depend only on the fixed exponent.

One simplification for the high range is to omit freezing of the polynomial coefficients completely. For a fixed left pair $U,V$ and right pair $U',V'$, there is one common scalar coefficient for their product, independent of $h$, of modulus at most one. Apply the inequality for a bounded finite sum squared before the time integration. Drop the scalar factors outside each resulting squared $h$-integral, then use the original unweighted overlap proof for that pair. Only the low range still needs the original Fourier-series handling. The required quartic payment for high pairs is exactly (S3) above. The heavy-path extraction in (S2) is unnecessary with this split.
