# The AP mixed terms carrying a positive stopping power

This note handles all the polynomial terms with at least one positive exponent in the mixed comparison of [part2-continuous.md](../binary/part2-continuous.md) under the hypotheses of [ap-source.md](ap-source.md). It does not depend on the longer argument of [ap-mixed.md](ap-mixed.md). It uses the fourth-power source estimates and their symbolic cube weights from [ap-low.md](../partitions/ap-low.md).

Write $m_J=D_J$, $m=m_I$, $p_i=m_i/m$ for an immediate child of $I$, $r_I=m_I/D_{\rm root}$. Define, for integer $k\ge0$,

$$
     T_{i,k}(h)=\sum_{A\subseteq i\text{ split}}(m_A/m_i)^k e_A(h),
  \quad S_{i,0}=S_i,\quad
     S_{i,k}=\sum_{A\subseteq i\text{ split}}
           (m_A/m_i)^{4k+1}m_A^{-4}\int |e_A|^4dh\qquad(k\ge1),
$$

$$
     Z_{ij;k,l}=\frac{1}{m_i m_j}
                      \int_{|h|\ge h_0} T_{i,k}\overline{T_{j,l}}\,dh.
$$

The zero power on an immediate child gives the high part of its correlation. I claim for $k\ge1,l\ge0$ that

$$
 \sum_I\mathcal A\, m_I \sum_{i\ne j} p_i^2p_j|Z_{ij;k,l}|^2
                            \lesssim_{k,l}1,                         \tag{P1}
$$

$$
 \lim_{\xi\downarrow0}\sup_{\rm arrays}
 \sum_I\mathcal A\,r_I m_I 1_{\{H_I\le\xi\}}
       \sum_{i\ne j} p_i^{1+k}p_j^{1+l}|Z_{ij;k,l}| =0 .               \tag{P2}
$$

Reflect for the case $k=0,l\ge1$. The same result follows with the event at the root, even when each term is additionally multiplied by a bounded measurable factor. This is sufficient for all positive powers in the polynomial stopping expansion, since their additional factors of $r_I$ are at most one.

## Positive powers on descendants

At each $h$ the contributing nodes $A$ in a child are pairwise incomparable by spectral separation. Jensen with weights $m_A/m_i$ therefore bounds the normalized fourth power integral of $T_{i,k}$ above by $S_{i,k}$ when $k>0$. The same holds for arbitrary additional coefficients bounded by one in modulus on each $A$. For $k=0$ no additional coefficient is used.

Fix $W_i=(1+H_i/\delta)^{-a}$ for a fixed $0<a\le1/16$, and also allow the unweighted case $W_i=1$. For each $k\ge1$,

$$
  \sum_{I,i}\mathcal A\,m_i(1-p_i)W_i S_{i,k}
       \le \sum_A \mathcal A\, W_A m_A^{-3}\int |e_A|^4 dh .           \tag{P3}
$$

Indeed the weight on a fixed source $A$ at successive ancestors has factor

$$
     (1-p_i) W_i (m_A/m_i)^{4k}
        \le (1-p_i) W_A(m_A/m_i)^{4k-4a}
$$

by the monotonicity of $m_i^4 H_i$. Since $4k-4a\ge1$, these sum to at most $W_A$ by telescoping. Thus (P3) is bounded for the unweighted case and vanishes in the weighted case as $\delta\downarrow0$. For the zero power we use only the unweighted bound $\mathcal T\lesssim1$.

## An angular coupling

Take a randomly shifted dyadic grid on the AP labels as in [ap-dyadic.md](ap-dyadic.md). An ordinary label pair $i\ne j$ has probability at least $1/2$ of being separated for the first time down the tree at a size $s\le4|i-j|$. Indeed the smallest dyadic size at least $2|i-j|$ has this property with probability at least $1/2$, since the labels share an interval at that size with probability $1-|i-j|/s$. Smaller splitting sizes have the required upper bound as well. The grid can be taken over all sizes, or with top truncation followed by a limit. A fixed finite list has a common ancestor almost surely and only finitely many nontrivial splits.

At a first separation $J=L\cup U$ of the labels with $i\in L,j\in U$, assign

$$
                       b_{ij}=\frac{m_i^2m_j}{m_Lm_J}.
$$

Use both orientations. Pointwise $b_{ij}\ge m p_i^2p_j$. Retain only geometrically far pairs $|i-j|\ge s/4$, and take the grid expectation. This pays at least half of the coefficients $m p_i^2p_j$ at every pair. For nonnegative $u_i,v_i$ there is the bound on each grid

$$
       \sum_{i\ne j} b_{ij}u_i v_j
           \lesssim
       \Big(\sum_i m_i(1-p_i)u_i^2\Big)^{1/2}
       \Big(\sum_j m_j(1-p_j)v_j^2\Big)^{1/2}.                         \tag{P4}
$$

First use the unmodified $L^2(m_i)$ norms on both sides. This is the quadratic version of the averaging operator in [ap-inheritance.md](../partitions/ap-inheritance.md). The row sums are $m_i(1-p_i)$ by telescoping $m_i/m_L-m_i/m_J$. Jensen on the row operator gives squared norm at most

$$
       \sum_U d_U \langle v\rangle_U^2,\qquad
       d_U=\frac{m_U}{m_Lm_J}\sum_{i\in L}m_i^2 ,
$$

with mass averages. The sum of $d_L,d_U$ is the child sum minus the parent value of the potential $m_J^{-1}\sum_{i\in J}m_i^2$, so $\sum_{U\subseteq K}d_U\le2m_K$ including the entering edge. The dyadic Carleson embedding follows by integrating the level sets of the averages and using the $L^2$ dyadic maximal inequality on the finite weighted tree. This proves the unmodified bound. If no $p_i$ exceeds $1/2$ it gives (P4). Else remove the unique dominant index $d$ first. The remaining terms are bounded as above. For terms involving $d$, $b_{dj}$ and $b_{jd}$ are each at most $m_j$, and $\sum_{j\ne d}m_j\le2m_d(1-p_d)$. Cauchy–Schwarz now gives (P4).

## Applying time Plancherel

At each retained pair the weighted estimate reads

$$
     \mathcal A b_{ij} W_i |Z_{ij;k,l}|^2
             \le C_{k,l}\mathcal A b_{ij} W_i\sqrt{S_{i,k}S_{j,l}} .
                                                                    \tag{P5}
$$

All varying scalar factors outside $Z$ are moderate in the label $i$ frame on time scale $1/(sG)$, with constants independent of $\delta$ and of the full parent span. This uses only masses in $J$ and the symbolic weight at $i$. At fixed $h$ every cross product between correlations in $i$ and $j$ has time spectrum in

$$
             2(j-i)G h+[-CsG,CsG]
$$

since $b^2\le G$. Thus on the natural time intervals of this split the unit $h$-slices have bounded overlap after multiplication by a common bandlimited cutoff, because $|i-j|\ge s/4$. For the nonconstant powers use exactly the Fourier expansion in the proof of (16) of [part2-continuous.md](../binary/part2-continuous.md). More explicitly, along a label-frame line on an interval centered at $t_0$ expand each $(m_A(t)/m_i(t))^k$ multiplied by a fixed smooth cutoff in $sG(t-t_0)$ supported on $(-2,2)$ and equal to one on the interval. Its period-four coefficients are bounded by

$$
        C_k(1+|n|)^{-3}(m_A(t_0)/m_i(t_0))^k.
$$

Use the corresponding expansion for $l>0$. Keep the entire unweighted high correlation together if $l=0$. For each pair of Fourier indices the time phase is common to the $h$-integral. Apply the squared triangle inequality with summable weights and Plancherel in time for the frozen coefficients. On each unit slice use Cauchy–Schwarz in $h$. Summing the slices yields the integral of the squared products with the common squared time cutoff. Cauchy–Schwarz in $h$ and the incomparable-node Jensen estimate give the right side of (P5), up to polynomial factors in $1+|sG(t-t_0)|$. These and the moderation of the scalar $\mu b_{ij} W_i/(m_i m_j)^2$ are absorbed by the Schwartz cutoff when summing over the time translates. This proves (P5).

Sum (P5), apply (P4) to $u_i=W_i\sqrt{S_{i,k}}$, $v_j=\sqrt{S_{j,l}}$, and take expectation. Since $W_i^2\le W_i$, Cauchy–Schwarz and (P3) prove (P1) and

$$
     \lim_{\delta\downarrow0}\sup_{\rm arrays}
       \sum_I\mathcal A\,m_I\sum_{i\ne j} p_i^2p_j W_i |Z_{ij;k,l}|^2=0.
                                                                    \tag{P6}
$$

## The event

On the terms $p_i<\tau$ use (P1) and Cauchy–Schwarz. The residual squared factor is bounded by

$$
       \sum_I\mathcal A\,r_I^2m_I
                \sum_{i\ne j,\,p_i<\tau} p_i^{2k}p_j^{1+2l}
                     \lesssim\tau
$$

by $k\ge1$ and the squared mass telescope. On $p_i\ge\tau$ and $H_I\le\xi$ take $\delta=\xi/\tau^4$, since $H_i\le H_I/p_i^4$. Thus $W_i\ge2^{-a}$, and (P6) gives the limit at each fixed $\tau$. Then send $\tau$ to zero. This proves (P2). Finally $H_I\le H_{\rm root}/r_I^4$ and the terms with $r_I<\beta$ cost $O(\sqrt\beta)$ by (P1) and the factor $r_I^2$ above. Thus the root-event version follows as well.
