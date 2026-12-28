# Stopped squares with unbounded branching and bounded difference multiplicities

Use the line wave, positive spatial test $\chi$, mass $m_I=D_I$, ratios $p_i=m_i/m_I$ at each true split and $r_I=m_I/D$ from the AP estimates. Write $J=[-1/2,1/2]$. The labels are integer subsets of a length-$M_I$ progression at each split and the site radii $b_I\ge1$ around the child centers $v+iG_I$ satisfy $G_I\ge A M_I b_I^2$ for sufficiently large fixed $A$. There are no common bounds on $M_I$, the number of occupied labels or the depth. Use the positive polynomial-tail spatial test of [ap-select.md](ap-select.md), chosen at least one around the unit interval, and $H_I$ from [ap-low.md](../partitions/ap-low.md).

## Formula with no restriction on multiplicities

At each base point $(t,x)$ choose $N\ge1$ independent leaves according to their global shares. In a subtree $C$, starting with $C$, split every hit node until stopping at an unhit node or a leaf. Let $Y_{N,C}(t,x;y)$ be the expectation of the sum of the squared fields on the final groups at $(t,y)$, and $X_C(t,y)$ the sum of individual leaf squares. The choices are from the full root even when starting at $C$. Define

$$
L_C=\int \chi(y-x)^2|Y_{N,C}(t,x;y)-X_C(t,y)|^2\,dy,\qquad
 B_C=\frac{1}{2\pi}\sum_{I\subseteq C\ {\rm split}}
                           (1-r_I)^{2N}\int |e_I(h)|^2\,dh.
$$

Use the unnormalized spatial Fourier transform $\widehat f(h)=\int f(y)e^{-ihy}dy$. The following limit holds for every fixed $N$:

$$
\lim_{\xi\downarrow0}\sup_{\rm arrays}
 \int_{J\times\mathbb R}1_{\{H_{\rm root}\le\xi\}}
      D^{-1}\sup_C |L_C-B_C|\,dx\,dt=0.                              \tag{S}
$$

The supremum inside the integral may include the full root.

Indeed a pair with first common ancestor $I$ survives just when $I$ is unhit, with probability $(1-r_I)^N$. Thus the spatial Fourier transform of the difference multiplied by the test, in the variable $y-x$, is $\sum_{I\subseteq C}(1-r_I)^N e_I$. Different ancestral levels on a single path have disjoint supports. After removing the diagonal, group the remaining ordered pairs by the true lowest common ancestor $I$ of their two splitting nodes. For each immediate child $i$ the sum from its subtree is

$$
\sum_{k=0}^N (-1)^k\binom Nk r_i^k T_{i,k},
$$

using [ap-powers.md](ap-powers.md). In particular $T_{i,0}$ is exactly the high part of $c_i$. Dividing the mixed terms by $D$ gives the prefactor $r_I m_I p_i p_j$. If either exponent is positive, expansion of $r_i=r_I p_i$ and (P2) of [ap-powers.md](ap-powers.md) bound even the sum of individual absolute pair contributions by $o(1)$ on the stated event. For two zero exponents keep all ordered child pairs together at $I$. Formula (A2) of [ap-signed.md](ap-signed.md) controls each fixed bounded high range, and (R1) of [ap-tail.md](ap-tail.md) the tail, with the order of limits $\xi\downarrow0$ first at fixed frequency cutoff. Equivalently use (A1) in [ap-signed.md](ap-signed.md). To pass from the local event $H_I\le\gamma$ to the root event use $H_I\le H_{\rm root}/r_I^4$ when $r_I$ is bounded below. For $r_I\le\beta$, Hölder with (M1) of [ap-mixed.md](ap-mixed.md) costs $O(\beta^{1/3})$, since

$$
\sum_{I:r_I\le\beta}r_I m_I(1-\sum p_i^2)\le\beta D
$$

by telescoping squares below the disjoint maximal such nodes. The fixed polynomial weights are bounded above and below on $J$. Taking the supremum over $C$ costs nothing since each retained true parent contributes its entire group. This proves (S).

## A class where the diagonal is controlled

Suppose in addition that at each split, each nonzero difference of labels occurs at most $K$ times as an ordered difference, for some fixed $K\ge1$. The following holds uniformly for every fixed $N$:

$$
\limsup_{\lambda\downarrow0}\ \sup_{\rm arrays}
 \int_{J\times\mathbb R}1_{\{\max_k D_k\le\lambda D\}}\,
                   D^{-1}\sup_C L_C\,dx\,dt\lesssim \frac{K}{2N+1}.    \tag{T}
$$

In particular, the branching numbers at every split may be arbitrarily large. A finite subset of the powers of two gives one example of labels with $K=1$, by the exact power of two in any nonzero difference.

First we show $H_I\le(\max_{k\in I}D_k/m_I)^\theta$ for some $0<\theta<1$ depending on $K$. Put $F_t(p)=\sum_\gamma\prod_v p_{\gamma(v)}^t$ on the affine label cubes. Every nonconstant cube has a nonzero step in at least one of three directions. After fixing that direction and step $d$, bound the contributions by allowing arbitrary independent assignments to the four parallel edges. By Hölder the resulting upper bound is

$$
\left(\sum_{i-j=d}p_i^tp_j^t\right)^4
                    \le K^3\sum_{i-j=d}p_i^{4t}p_j^{4t}.
$$

Thus $F_{1/4}\le1+3K^3$, and if $q=1-\max p_i$ is sufficiently small depending on $K$, then $F_t\le1$ uniformly for $3/8\le t\le1/2$. Indeed the constant assignments contribute at most $(1-q)^{8t}+q^{8t}$, and all other terms cost $O(K^3 q^{4t})$. Away from this neighborhood, the uniform strict gap for $F_{1/2}$ from (2) in [cube.md](../partitions/cube.md) applies. Interpolation by Hölder between $1/4$ and $1/2$ gives some $t=1/2-\theta/8$ with $F_t\le1$ for all laws. Substituting the induction hypothesis at each child of (L1) proves the desired estimate since $\max_{k\in i}D_k/m_i\le p_i^{-1}\max_{k\in I}D_k/m_I$. Thus the event in (T) lies in the event in (S) with $\xi=\lambda^\theta$.

At each fixed $h$ only one nonzero label difference can contribute to $e_I$. Hence Cauchy–Schwarz and Plancherel give

$$
\frac{1}{2\pi}\int |e_I|^2
    \le K\sum_{i\ne j}\int \chi^2|u_i|^2|u_j|^2
    =\frac K{2\pi}\sum_{i\ne j}\int c_i\overline{c_j}\,dh .
$$

The common positive coefficient $K$ allows us to retain the signed sum on the right. On the unit slab the low part costs $C K m_I^2(1-\sum p_i^2)$ by the local bounds on $c_i$. The high part after multiplication by $D^{-1}(1-r_I)^{2N}$ and summation has integral $o(1)$ on the event, by exactly the zero-power signed estimate used in (S), since the external factor is at most one. For the low part distribute each term along paths to leaves, obtaining

$$
\sum_I D^{-1}m_I^2(1-\sum p_i^2)(1-r_I)^{2N}
   =\sum_k D_k\sum_{I\to i\ {\rm on\ path\ to}\ k}
                         (r_I-r_i)(1-r_I)^{2N}\le\frac D{2N+1}.
$$

Indeed use the minimum on each interval $[r_i,r_I]$ of the decreasing function $(1-s)^{2N}$, then integrate on $[0,1]$. Since $\sup_C B_C\le B_{\rm root}$, this and (S) prove (T).

## Remaining limitations

The estimate (T) concerns the stopped intensity and the leaf-square sum. The later argument in [transfer.md](transfer.md) supplies propagation of an initially invisible measurement to this stopped intensity under the difference condition. A proof based on spatial translations alone would need uniform small-value control on a whole split. For an arbitrary progression without the multiplicity condition one still has (S), but even the displayed bound for $\int |e_I|^2$ loses a factor that can grow with the number of children. The AP gap hypothesis and the event in (S) also exclude general dense spectra. No conclusion here requires an upper bound on the number of true splitting levels.
