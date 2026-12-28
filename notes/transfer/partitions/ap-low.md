# An angular cube bound for the weighted source

This note continues [ap-source.md](../progressions/ap-source.md) and [ap-select.md](../progressions/ap-select.md). All statements on sources in this note assume their estimates. The combinatorial estimates and the verification of the weights below do not use them. Use the hypotheses of [ap-source.md](../progressions/ap-source.md), in particular the AP spacing $G\ge A M b^2$ for parent label length $M$ and child radii $b\ge1$. Let $m_I=D_I$, $p_i=m_i/m_I$. The labels at each split can be a proper subset of the indicated progression.

## A weight that sees label resonances

Use $H_k=1$ at an individual site and recursively use

$$
H_I=\sum_{\gamma}\prod_{\epsilon\in\{0,1\}^3}
              p_{\gamma(\epsilon)}^{1/2}H_{\gamma(\epsilon)}^{1/8}.       \tag{L1}
$$

Here $\gamma$ ranges over the affine integer cubes in the labels of the immediate children. This includes all degenerate cubes. For artificial subgroups $J$ at the split, restrict the same formula to the labels in the subgroup, replacing the probability by the conditional probability on $J$. The constant labeling terms give

$$
m_I^4 H_I\ge \sum_i m_i^4 H_i\ge \sum_{k\in I} D_k^4 .
$$

More generally $m_J^4H_J$ decreases on restriction. The geometric cubes in the thickened supports used for the actual $P_I$ necessarily have affine labels since each face has signed label sum of magnitude at most $4(b+a_0)/G<1$, where $a_0$ is the fixed thickening radius. Three face reflections and induction from a single site then give $P_I\le C_* H_I$ with a single constant, using $C_*$ at the leaves and taking eight eighth roots of this constant at each subsequent step. We may use this same $C_*$ in $B_I=P_I/C_*$.

The proof of (1) of [cube.md](cube.md) applies to $H$. Indeed it only uses the numerical bound by the right side of (L1), partial matching of the two quadruples and the label inequality (2) there. In the latter proof one can use point representatives at the labels with zero error in the face condition. Thus $0<H_I\le1$ at positive mass, and for any $\theta>1/4$

$$
\sum_I m_I\sum_i p_i(1-p_i) H_i^\theta\le C_\theta D.            \tag{L2}
$$

In these formulas and below, empty groups are ignored. The sum in (L2) runs over true splitting nodes.

The functional $m_I^4H_I$ is nondecreasing in each site mass and homogeneous of degree four, directly by (L1) written in unnormalized form. Thus if all masses change by factors in $[L^{-1},L]$, the functional changes by a factor in $[L^{-4},L^4]$. Its logarithmic derivative along any path is bounded by four times the largest absolute logarithmic derivative among the site masses, by differentiation and Euler's identity. In particular all the first-derivative and moderation requirements of [ap-dyadic.md](../progressions/ap-dyadic.md) hold with $H_J$ in place of $P_J$, including on the artificial groups. The higher derivatives of the actual $B_i$, used for the selector, concern $P_i$ and are unchanged. The proof of (D4) holds using the single-site lower bound above. Hence the weight $W_I=(1+H_I/\delta)^{-a}$, $0<a\le1/16$, is admissible in both the source time localization and the inheritance proof.

## The surviving angular sum

Fix $0<\eta<1$ and $T>1$ for the pair selection in [ap-select.md](../progressions/ap-select.md), using $T$ for the truncation threshold there. Retain only pairs $i\ne j$ with at least one label from $\mathcal G=\{i:H_i\ge\eta\}$ and with

$$
\int |c_{ij}(h)|^4/(m_i m_j)^2\,dh\le C T^2\langle t\rangle^C .
$$

The selection can depend on $(t,x)$ and can impose further conditions. By time resonance in [ap-source.md](../progressions/ap-source.md), followed by absolute values, the four ordered pairs contributing to a retained term have common nonzero difference $d$. Their first entries satisfy $i_1+i_2=i_3+i_4$. These are precisely the two faces of an affine label cube in the order $00,11,10,01$, with third step $-d$. The count is with ordered vertices even if a face degenerates. Applying Hölder in $h$ and dividing by $m_I^3$, the integral of these absolute products costs at most

$$
C T^2\langle t\rangle^C m_I F
$$

where $F$ sums $\prod_v\sqrt{p_{\gamma(v)}}$ over these cubes. We claim

$$
F\le C_\eta H_I^{1/4}
                \sum_i p_i(1-p_i) H_i^{1/2}.                           \tag{L3}
$$

Choose one good vertex on each of the four edges in direction three. Sum over the sixteen choices and drop all other constraints, including $d\ne0$ for the moment. Put $g=\sum_{\mathcal G}p_i$. The pure label cube sum for $\sqrt{p}\,1_{\mathcal G}$ is at most $g^4$ by partial matching, and at most $H_I/\eta$ by (L1). That for $\sqrt p$ is at most one. Three face reflections on the integers give, for each choice, the upper bound

$$
\min(g^2,(H_I/\eta)^{1/2})\le g(H_I/\eta)^{1/4}.
$$

If every good label has $p_i\le1/2$, then $g\le 2\eta^{-1/2}\sum_i p_i(1-p_i)H_i^{1/2}$, proving (L3).

Otherwise let $k$ be the good label with $p_k>1/2$. Now $H_I\ge\eta/16$. Restore $d\ne0$ and discard the other selections. At each fixed $d$, apply discrete convolution Young to $a_i=\sqrt{p_i p_{i-d}}$ extended by zero, obtaining the bound

$$
\Big(\sum_i a_i^{4/3}\Big)^3
                  \le(\sum_i a_i)^2\sum_i a_i^2\le\sum_i p_i p_{i-d}.
$$

After summation $F\le1-\sum p_i^2\le2(1-p_k)$. The summand for $k$ now gives (L3). This last step is essential if the mass distribution is almost a point mass.

## Weighted limit

For fixed $\eta,T$, multiply (L3) by $W_I$, use $W_I H_I^{1/4}\le\delta^a$, and sum using (L2) with $\theta=1/2$. Since $\int D(t,x)\,dx$ is independent of $t$ and the fixed time weight absorbs the polynomial factors, the total retained cost is $O_{\eta,T}(\delta^a)$ for normalized data. The discarded cost tends uniformly to zero as $\eta\downarrow0,\ T\to\infty$ by [ap-select.md](../progressions/ap-select.md). Thus, for each fixed $0<a\le1/16$,

$$
\lim_{\delta\downarrow0}\ \sup_{\rm arrays}
       \sum_I\mathcal A\, m_I^{-3} W_I \int |e_I(h)|^4\,dh=0 .          \tag{L4}
$$

The supremum here runs over unit arrays at fixed sufficiently large separation constant, independently of length, arity and depth. Combined with (D5), this yields, for every fixed $\sigma>0$,

$$
\lim_{\gamma\downarrow0}\ \sup_{\rm arrays}
      \sum_I\mathcal A\, 1_{\{H_I\le\gamma\}} m_I
            \sum_i p_i^{1+\sigma}(1-p_i) S_i =0.                       \tag{L5}
$$

Indeed choose the error tolerance of (D5) first, then a sufficiently small fixed $0<4a\le\sigma$, then take $\delta=\gamma\downarrow0$. Use $W_I\ge2^{-a}$ on the specified event. The total Jensen deficit is bounded by the unweighted source estimate. This is a statement about quartic correlations and does not yet prove observation. A flat long AP of singleton children can have $H_I$ bounded away from zero despite vanishing maximum share.
