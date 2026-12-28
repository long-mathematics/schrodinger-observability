# Mixed pairs with tiny amplitudes, then a signed high-frequency estimate

This note uses [ap-mixed.md](ap-mixed.md) throughout. It concerns the actual immediate child correlations and the high range $|h|>H\ge h_0$. It does not assert the analogous polynomially weighted sums on all descendants. Fix $\epsilon,q,T$ from [ap-mixed.md](ap-mixed.md) and assume its estimates. Set

$$
  \Gamma_{ij}^{>H}=\int_{|h|>H}g_i(h)\overline{g_j(h)}dh,
 \qquad
  \mathfrak C_I^{>H}=\sum_{i\ne j} p_i p_j\Gamma_{ij}^{>H}.
$$

Recall that $g_i=c_i/(m_i T)$, $m=m_I$, $p_i=m_i/m$, $r_I=m_I/D_{\rm root}$. Use $H_I$ for the symbolic angular cube of [ap-low.md](../partitions/ap-low.md), with $H$ denoting only the frequency threshold. One objective here is

$$
 \lim_{H\to\infty}\limsup_{\xi\downarrow0}\sup_{\rm arrays}
    \sum_I \mathcal A\,r_I m_I 1_{\{H_I\le\xi\}}\,
                           |\mathfrak C_I^{>H}|=0.                    \tag{R1}
$$

This says nothing about the parents where $H_I$ stays large.

## Uniform removal of tiny amplitudes at large arity

For dyadic $0<\delta<1/4$ consider just the true parents with AP length $M\ge C\delta^{-4}$ for a sufficiently large absolute $C$. Take $G_i(h)$ as in [ap-mixed.md](ap-mixed.md) and a smooth $0\le\vartheta\le1$ equal to zero on $[0,1/4]$ and one on $[1,\infty)$. Put

$$
        b_i(h)=\vartheta(G_i(h)^2/\delta^2)g_i(h),\qquad
        \Gamma_{ij}^{b,>H}=\int_{|h|>H}b_i\bar b_j\,dh .
$$

Then

$$
 \sup_{H\ge h_0}\sum_{I:M\ge C\delta^{-4}}\mathcal A
   \sum_{i\ne j}\frac{m_i m_j}{m} a_i a_j
       |\Gamma_{ij}^{>H}-\Gamma_{ij}^{b,>H}|^2=o_{\delta\downarrow0}(1).
                                                                    \tag{R2}
$$

In particular

$$
 \sup_{H\ge h_0}\sum_{I:M\ge C\delta^{-4}}\mathcal A\,r_I
        \sum_{i\ne j}\frac{m_i m_j}{m}
       |\Gamma_{ij}^{>H}-\Gamma_{ij}^{b,>H}|=o_{\delta\downarrow0}(1).
                                                                    \tag{R3}
$$

To prove (R2), take the dyadic amplitude partition in [ap-mixed.md](ap-mixed.md) chosen by the differences of dilates of $\vartheta$, such that $b_i$ is exactly the sum of retained ordinary amplitudes and the other ordinary amplitudes have sizes at most $C_1\delta$. This is possible since $A_0\asymp M^{-1/4}$ is at most $\delta/4$ here. Restrict the $h$ inputs to $|h|>H$ without changing $G_i$ or $a_i$. This restriction is independent of the base point and only decreases each absolute bound in (M7)–(M9). All spectral and derivative claims there apply verbatim, since $h$ and $h-\lambda$ are fixed during the time cancellations. The ordinary terms in the difference have one amplitude $A\le C_1\delta$ and the other $B\ge A$, allowing either order. Their summed norm in (R2) before squaring is at most

$$
    C\mathcal X^{1/2}\sum_{A\le C_1\delta}
                      (1+|\log A|)^{3/2} A^{\epsilon/8}=o(1)
$$

by the last estimate of [ap-mixed.md](ap-mixed.md) and (M1). The two bottom contributions there, in squared norm, cost at most

$$
    C\mathcal X\sup_{M\ge C\delta^{-4}}
            \log(2M)\left(R_0 A_0^{\epsilon/2}+R_0^{-2}\right)
              =o(1),\qquad R_0=C_* A_0^{-\epsilon/4}.
$$

This proves (R2). Cauchy–Schwarz gives (R3) because the other factor uses

$$
  \sum_I\mathcal A r_I^2\sum_{i\ne j}\frac{m_i m_j}{m}
    (a_i a_j)^{-1}\lesssim
       \sum_I\mathcal A r_I\sum_i m_i(1-p_i)(1+S_i/T^4)\lesssim1 ,
$$

by the unweighted inheritance estimate and the squared mass telescope. This argument gives the same $o(1)$ with arbitrary additional base-point restrictions or bounded multipliers at the individual pair level in (R3).

## Bounded arity for fixed $\delta$

For $M<C\delta^{-4}$ one can use the original pair test directly. In fact for these parents

$$
   \lim_{\xi\downarrow0}\sup_{H\ge h_0}\sup_{\rm arrays}
      \sum_I\mathcal A\,r_I m_I 1_{\{H_I\le\xi\}}
             \sum_{i\ne j}p_i p_j |\Gamma_{ij}^{>H}|=0               \tag{R4}
$$

for each fixed $\delta$. Use the following heavy-side estimate directly.

For fixed $a\in(0,1/16]$ let $W=(1+H_I/\xi)^{-a}$. The pairwise temporal overlap estimate of [part2.md](../binary/part2.md) (4), with all factors evaluated on this true parent, gives

$$
 \sum_I\mathcal A m_I W
                 \sum_{i\ne j} p_i p_j|\Gamma_{ij}^{>H}|^2
 \lesssim_\delta
 \sum_I\mathcal A m_I W
                 \sum_{i\ne j} p_i p_j\sqrt{S_i S_j}.                \tag{R5}
$$

Indeed in the $i$-frame the time spectrum of $c_i(h)\bar c_j(h)$ lies in $2(j-i)Gh+[-C_\delta G,C_\delta G]$. Freeze the positive scalar weight $\mu m_I W p_i p_j/(m_i^2m_j^2T^4)$, on intervals of length $1/G$. It is uniformly moderate by the fixed span and the weight regularity in [ap-low.md](../partitions/ap-low.md). After a bandlimited cutoff the unit $h$ slices have bounded frequency overlap. Plancherel and Cauchy–Schwarz in each slice give (R5) after summing back the cutoffs and using $T\ge1$.

In the terms $p_i\ge p_j$ one has $p_i p_j\lesssim p_i^{1/2}(1-p_i)(1-p_j)$. Thus Cauchy–Schwarz, using the bounded number of partners, controls (R5) by the geometric mean of the unweighted bound $\mathcal T$ and

$$
     C_\delta\sum_{I,i}\mathcal A m_I p_i^{3/2}(1-p_i)W S_i .
$$

This last sum vanishes with $\xi$ by (L5) in [ap-low.md](../partitions/ap-low.md). To see this split at $H_I=\sqrt\xi$, applying (L5) below and $W\le\xi^{a/2}$ above. Reversing the order covers all terms. Since $W\ge2^{-a}$ on $H_I\le\xi$, the squared mass telescope and another Cauchy–Schwarz yield (R4).

## Damping the small labels at large arity

Fix $\delta$ and consider again $M\ge C\delta^{-4}$. For $0<\gamma\le1/2$ I claim

$$
   \limsup_{H\to\infty}\sup_{\rm arrays}
        \sum_I\mathcal A\, m_I
             \int_{|h|>H}\left|\sum_i p_i(1-p_i^\gamma)b_i(h)\right|^2dh
        \le C_\delta\gamma .                                        \tag{R6}
$$

In particular the right side tends to zero when $\gamma$ is subsequently decreased. The usefulness of the amplitude cut is the estimate

$$
     \sum_{I,i}\mathcal A\,m_i(1-p_i)\int |b_i|^2
       \lesssim \delta^{2-q}\mathcal X\lesssim_\delta1                 \tag{R7}
$$

by $|g_i|\lesssim G_i$ and (M5) in [ap-mixed.md](ap-mixed.md). For individual high-frequency errors we also use

$$
 \sum_{I,i}\mathcal A m_i(1-p_i)
       \int_{|h|>H}|h|^{-2}|g_i|^2\lesssim H^{-1}
                                                                    \tag{R8}
$$

for $H$ large by (Q3) of [ap-q.md](ap-q.md).

At a fixed large $|h|$, filter $m_i b_i$ by replacing the scalar multiplier of $c_i$ in this expression by a convolution on the label frame in time and space. Take Fourier radii $G|h|^{1/10}$ and $|h|^{1/10}$ as in (M9) of [ap-mixed.md](ap-mixed.md). Denote the result by $m_i z_i$. Similarly filter the scalar multiplier in $m_i^{1+\gamma} b_i$ and call the result $m_i^{1+\gamma}z'_i$. Moderation and relative derivatives of $m_i$, (M6) applied to the fixed cut, and Taylor subtraction give

$$
     |z_i-b_i|+|z'_i-b_i|\le C_{\delta,N}|h|^{-N}|g_i| .
                                                                    \tag{R9}
$$

In particular (R7) holds for $z_i,z_i'$ up to constants by (R8). In an artificial block $J$ of size $s$ both filtered quantities before division by mass powers have time spectra in the frame at label $i_0\in J$ centered at $-2(i-i_0)Gh$ with error $O(sG|h|^{1/10})$. Nonzero terms require $|h|\lesssim b$, so the raw error is $O(sG+b^2)$. We may assume the block has a nontrivial split, so $s\ge1$.

Write $t_i(J)=m_i/m_J$ for $i\in J$ and define

$$
   Y_J=\sum_{i\in J}t_i(J)z_i,\qquad
   B_J=\sum_{i\in J}t_i(J)^{1+\gamma}z_i,\qquad L_J=Y_J-B_J .
$$

Define $B'_J$ by replacing $z_i$ by $z'_i$. For $J=L\cup U$, set $p=m_L/m_J$, $q'=m_U/m_J$. Then

$$
      L_J=p[L_L+(1-p^\gamma)B_L]
            +q'[L_U+(1-(q')^\gamma)B_U].
$$

At a leaf $L_J=0$. In squaring the first term, use

$$
 p^2|L_L+(1-p^\gamma)B_L|^2
       \le p |L_L|^2 + \frac{p^2(1-p^\gamma)^2}{1-p}|B_L|^2
       \le p |L_L|^2+C\gamma^2 p(1-p)|B_L|^2.
$$

Indeed $1-p^\gamma\le\gamma\log(1/p)$ and $\sqrt p\log(1/p)\lesssim1-p$. The same bound holds for $U$. Moreover on any grid tree

$$
 \sum_J\sum_{L\text{ child of }J}
        m_L(1-m_L/m_J)|B_L|^2
      \le \gamma^{-1}\sum_i m_i(1-p_i)|z_i|^2 .                      \tag{R10}
$$

Use Jensen with weights $t_i(L)$ and sum the path factors $(1-p)t_i(L)^{2\gamma}$, bounded by $(t_i(L)^{2\gamma}-t_i(J)^{2\gamma})/(2\gamma)$ for $2\gamma\le1$. Since $1-p_i^{2\gamma}\le1-p_i$ this proves (R10), also for $B'_L$ and their difference with the respective input values.

The recursion and (R10) therefore prove (R6) for the $z_i$ if the following signed cross term tends to zero after integration over $|h|>H$ and summation over true parents:

$$
      \mathcal S\,m_J p q'
               (Y_L-p^\gamma B_L)\overline{(Y_U-(q')^\gamma B_U)} .
                                                                    \tag{R11}
$$

Here $\mathcal S$ denotes the shifted-grid averaging with time and space integration as before. To pass from $z_i$ to $b_i$ in (R6), Jensen on the error of the sum uses $(1-p_i^\gamma)^2\le1-p_i$, so (R8) and (R9) apply.

## Signed cross term

Put $R_z=\mathcal A\sum_i m_i(1-p_i)|z_i|^2$ at this parent and fixed $h$, defining $R_{z'}$ and $R_{z-z'}$ analogously. The quadratic version of (11)–(12) of [ap-source.md](ap-source.md) gives

$$
  \mathcal S\, m_J p q'(|Y_L|^2+|Y_U|^2)\lesssim R_z.               \tag{R12}
$$

Only the filtered spectral bound and the weight $\mu/m_J$ are needed there. The Jensen deficit telescope is at most $2R_z$ regardless of the values of $z_i$. Thus in (R11) both occurrences of $B$ may first be replaced by $B'$ at an error

$$
           C_\gamma R_{z-z'}^{1/2}(R_z+R_{z'})^{1/2}
$$

by Cauchy–Schwarz, (R10) and (R12). Its sum over parents and integral over high $h$ tends to zero by (R7)–(R9).

As in [ap-source.md](ap-source.md) take dyadic $\omega=2^{-d}\asymp |h|^{-2/5}$. Partition each side of $J$ into cells of size $\omega s$ and retain all cross pairs $V\subseteq L,W\subseteq U$ except the central pair. Their summands in the modified (R11) are

$$
    \frac{m_Vm_W}{m_J}
     \left(Y_V-(m_V/m_J)^\gamma B'_V\right)
     \overline{\left(Y_W-(m_W/m_J)^\gamma B'_W\right)} .
$$

On expansion the scalar weights of the unnormalized filtered products are $\mu m_J^{-1-k\gamma}$ for $k=0,1,2$. The far cell pairs have spectral gap $c\omega sG|h|$. Thus after time cancellation their absolute integrated cost is bounded by $C/(\omega|h|)$ times the corresponding unsigned bound with coefficients $m_Vm_W/m_J$ and squares of $Y_V,Y_W,B'_V,B'_W$.

For the $Y$ squares the sum of these majorants without the prefactor costs $C(1+d)R_z$ under $\mathcal S$, by (R12) and the first $d$ generations of the Jensen deficit telescope as in [ap-source.md](ap-source.md). For the $B'$ squares the cost is at most $C d\gamma^{-1}R_{z'}$. To see this, on a fixed grid bound the coefficient on $|B'_V|^2$ by $m_V(1-m_V/m_J)$. Jensen gives $m_V|B'_V|^2\le\sum_{i\in V}m_i t_i(V)^{2\gamma}|z'_i|^2$. Along each terminal path,

$$
 (1-m_V/m_J)t_i(V)^{2\gamma}
   \le (t_i(V)^{2\gamma}-t_i(J)^{2\gamma})/(2\gamma).
$$

Summing the right side over pairs $V,J$ exactly $d$ levels apart telescopes with multiplicity at most $d$ and total cost at most $d(1-p_i)/(2\gamma)$. This proves the bound for $B'$ without lower bounds on any ratios.

The omitted pair $V,W$ forms a centered interval $K$ of size $2\omega s$. Its absolute value is bounded by

$$
       C\frac{m_Vm_W}{m_K}
            (|Y_V|^2+|Y_W|^2+|B'_V|^2+|B'_W|^2).
$$

Upon averaging this costs $C\omega(R_z+\gamma^{-1}R_{z'})$ by changing the size with the same midpoint and applying (R10), (R12). All far and central errors thus tend to zero in the required sum by (R7)–(R9). This proves (R6).

## Deducing (R1)

For each fixed $\delta$ and $\tau>0$,

$$
 \lim_{\xi\downarrow0}\sup_{\rm arrays}
  \sum_I\mathcal A m_I 1_{\{H_I\le\xi\}}
       \sum_{p_i\ge\tau}p_i(1-p_i)\int |b_i|^2 =0 .                     \tag{R13}
$$

Indeed $\int |b_i|^2\lesssim \delta^{-2}\int G_i^4$ on the high range. In the latter convolution Jensen produces the high-frequency fourth power integrals at spatially displaced points. For displacements bounded by any fixed $L$, all masses, their sums, and the factors $p_i,1-p_i$ are comparable and $H_I$ changes by a bounded factor by positivity and homogeneity of its defining formula. Thus (L5) in [ap-low.md](../partitions/ap-low.md) gives vanishing on these displacements. For larger displacements use the polynomial losses for $m_i(1-p_i)$, the decay of $w_0$ and the unweighted $\mathcal T$ estimate to make the cost uniformly small. All these assertions are uniform in the further cutoff $H\ge h_0$.

Split the remaining labels into $p_i\ge\tau$ and $p_i<\tau$, with $\tau<1/2$. The sum of absolute mixed terms touching the former is negligible as $\xi\downarrow0$ by Cauchy–Schwarz with the pair masses $m_I p_i p_j$, using (R13) on that label and (R7) on the other. On the latter set, the absolute value of the signed sum of the off-diagonal terms is bounded by

$$
      \int_{|h|>H}\left|\sum_{p_i<\tau}p_i b_i\right|^2dh
                    +\sum_{p_i<\tau}p_i^2\int |b_i|^2 .
$$

The second contribution after summation is $O_\delta(\tau)$ by (R7). In the first write the field as

$$
       \sum_i p_i(1-p_i^\gamma)b_i
       -\sum_{p_i\ge\tau}p_i(1-p_i^\gamma)b_i
       +\sum_{p_i<\tau}p_i^{1+\gamma}b_i .
$$

The first squared norm costs $O_\delta(\gamma)$ in the high-frequency limit by (R6). The second is negligible by (R13) and $(1-p_i^\gamma)^2\le1-p_i$. The third costs $O_\delta(\tau^{2\gamma})$ by Jensen and (R7). In these estimates the external factor $r_I$ and event can be dropped for nonnegative quantities whenever they are unnecessary.

Use (R3) for removal and (R4) for the bounded-length parents. With the choices $\delta,\gamma,\tau$ fixed take $\xi\downarrow0$ and then $H\to\infty$. The remaining upper bound is an error tending to zero with $\delta$ plus $C_\delta(\gamma+\tau+\tau^{2\gamma})$. Taking $\tau\downarrow0$, then $\gamma\downarrow0$, then $\delta\downarrow0$ proves (R1).

The argument does not address mixed terms with an arbitrary subset of the small labels inside the signed sum. At this step (R3) and the large-label removal allow absolute values on individual pairs, but the small-label aggregate requires the time cancellations in (R11).
