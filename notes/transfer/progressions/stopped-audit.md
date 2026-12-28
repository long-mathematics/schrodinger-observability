# Independent audit of [stopped.md](stopped.md)

Verdict: (S) and (T) follow from the cited mixed estimates under the stated AP assumptions. The supremum over $C$ is over true nodes with their full descendant trees. It does not include arbitrary pruned collections of descendants. The proof uses only fixed $N$ in each limiting argument, and fixed $K$ for (T).

## Survival and the exact mixed expansion

The leaf sampling law is the global law $D_k/D$ even when starting at a proper subtree. For leaves with first common ancestor $A\subseteq C$, a hit of $A$ automatically hits every ancestor up through $C$. Thus that pair is separated if and only if $A$ is hit. If $A$ is unhit the procedure may stop even earlier on their path, but the pair remains together in that case too. Its survival probability is exactly $(1-r_A)^N$. Diagonal leaf squares have coefficient one and cancel against $X_C$. This computes the Fourier transform of the expectation before taking the squared norm, as required by the definitions of $Y_{N,C}$ and $L_C$.

An ordered child-pair term at a true split has support $|h-(i-j)G_I|\le 2b_I+3$. All descendant correlations inside a single immediate child have support $|h|\le2b_I+3$. The assumed large separation therefore excludes every pair of distinct, nested splitting nodes from the mixed integral. Leaf correlations are entirely below the fixed high cutoff and the new terms all lie above it. These facts also verify $T_{i,0}=c_i$ in the high region. The Fourier shift to $y-x$ has modulus-one phase and Parseval contributes $1/(2\pi)$.

For incomparable splitting nodes, group the ordered terms by their unique lowest common ancestor $I$. Each strict descendant on the $i$ side has $r_A=r_i m_A/m_i$, yielding precisely the polynomial in $r_i^k T_{i,k}$. With the notation of [ap-powers.md](ap-powers.md) and $a_k=(-1)^k\binom Nk$, the exact identity is

$$
\frac{L_C-B_C}{D}
 =\frac1{2\pi}\sum_{I\subseteq C\text{ split}}
      r_I m_I\sum_{k,l=0}^N a_k a_l r_I^{k+l}
             \sum_{i\ne j}p_i^{1+k}p_j^{1+l} Z_{ij;k,l}.
$$

Indeed $m_i m_j/D=r_I m_I p_i p_j$. All pairs are ordered, so no extra factor of two is needed. An immediate child without any splitting descendant has zero contribution on its side.

For $k+l>0$, the root-event version of (P2) in [ap-powers.md](ap-powers.md) bounds even the individual absolute values. The extra $r_I^{k+l}$ is bounded by one and the binomial constants are harmless at a fixed $N$. For $k=l=0$, take the absolute value only after summing all ordered child pairs at each $I$. This is exactly (A1) in [ap-signed.md](ap-signed.md). Taking the supremum over $C$ after this grouping is legitimate because a given true parent either occurs with every ordered child pair or does not occur. Thus one can majorize the supremum by the sum over all true parents of the absolute values of their complete contributions.

For the equivalent local-to-root reduction, $m_I^4H_I\le D^4H_{\rm root}$ by recursive restriction. For $r_I\le\beta$, telescope $m_I^2-\sum_i m_i^2$ below the maximal such nodes and divide by $D$. Their masses sum to at most $D$ and are individually at most $\beta D$. The resulting weight bound $\beta D$, combined with the $3/2$ moment in (M1) and Hölder, gives $O(\beta^{1/3})$. On the unit slab all fixed time weights have bounded reciprocals. These checks prove (S) conditionally on the mixed estimates.

## The diffuse event under bounded multiplicity

The four edges in one cube direction are ordered by the three-bit vertex coordinates. Fixing a nonzero step $d$ in one of the three directions, one may discard the consistency relations among those four parallel edges. Their independent sum is bounded by $K^3\sum_{i-j=d}p_i^{4t}p_j^{4t}$ by Hölder, including repetitions. A nonconstant cube is counted at least once in the sum over directions and nonzero steps. Consequently $F_{1/4}\le1+3K^3$.

For $q=1-\max p_i$ and $3/8\le t\le1/2$, the nonconstant contribution is bounded by

$$
3K^3\left(2(1-q)^{4t}q^{4t}+q^{8t}\right)
              \le9K^3 q^{3/2}.
$$

The constant contribution is at most $(1-q)^3+q^3=1-3q(1-q)$. This proves the claimed uniform estimate near a vertex, including $q=0$. Away from a fixed such neighborhood $q<q_0(K)$, the strict label deficit in [cube.md](../partitions/cube.md) gives $F_{1/2}\le1-cq_0$. Hölder at $t=1/2-\theta/8$ gives

$$
F_t\le (1+3K^3)^{\theta/2}(1-cq_0)^{1-\theta/2},
$$

which is at most one for sufficiently small $0<\theta<1$. This choice works simultaneously in both regimes.

Writing $z_I=\max_{k\in I}D_k/m_I$, the induction in (L1) uses $z_i\le z_I/p_i$, hence each factor $p_i^{1/2}H_i^{1/8}$ is at most $z_I^{\theta/8}p_i^{1/2-\theta/8}$. The eight factors give the claimed $H_I\le z_I^\theta$, with equality at a single leaf. Thus the event in (T) is contained in that in (S) for $\xi=\lambda^\theta$.

## Diagonal and path summation

At a fixed $h$ only one ordered label difference can occur. Cauchy–Schwarz with the uniform upper bound $K$ followed by Parseval gives

$$
(2\pi)^{-1}\int |e_I|^2
       \le K\sum_{i\ne j}\int\chi^2 |u_i|^2 |u_j|^2
       =K(2\pi)^{-1}\sum_{i\ne j}\int c_i\overline{c_j}.
$$

The key point is that the same coefficient $K$ multiplies the complete ordered sum. The low frequencies cost at most $C K m_I^2(1-\sum p_i^2)$ by bounded bandwidth and the local packet estimate. The high part is bounded in total by the zero-power signed estimate used above, after multiplying by $(1-r_I)^{2N}/D$. The extra factor $(1-r_I)^{2N}$ is common to the complete sum and at most one, and $K$ is fixed.

For the low part, distributing each term to leaves in the successive children uses $\sum_i m_i(r_I-r_i)=m_I^2(1-\sum p_i^2)/D$. Along a path, the intervals $[r_i,r_I]$ have disjoint interiors and cover $[r_k,1]$, where $k$ is its leaf. The summand uses the minimum of $(1-s)^{2N}$ on each interval. The sum is therefore at most $\int_0^1(1-s)^{2N}\,ds=1/(2N+1)$. Integrating against the density costs an absolute constant for unit inputs. The diagonal contributions are nonnegative, so $\sup_C B_C\le B_{\rm root}$. With (S), this proves (T) with a limiting bound uniform in $N$, although the convergence in (S) was only needed separately at each fixed $N$. No propagation from an invisible full field to the stopped measurement follows solely from these two conclusions.
