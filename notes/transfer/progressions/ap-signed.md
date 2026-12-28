# Signed aggregate mixed correlations at an AP split

Use the assumptions and notation of [ap-mixed.md](ap-mixed.md) (in particular (M1), (M2), and their amplitude estimates), the symbolic weights of [ap-low.md](../partitions/ap-low.md), and the positive spatial test and $\mu$ there. For clarity use $I$ for a true parent with mass $m=m_I$, children $i$ with $p_i=m_i/m$, and $r_I=m_I/D_{\rm root}$. Let

$$
f_i=c_i/m_i,\qquad
    Z_{ij}=\int_{|h|\ge h_0} f_i(h)\overline{f_j(h)}\,dh.
$$

Then for the unit time slab,

$$
\lim_{\gamma\downarrow0}\sup_{\rm arrays}
 \int_{\{H_{\rm root}\le\gamma\}}
       \sum_I r_I m_I\left|\sum_{i\ne j} p_i p_j Z_{ij}\right|\,dx\,dt=0.
                                                                    \tag{A1}
$$

The absolute value is taken after summation over immediate child pairs at each parent. This placement is essential. The argument does not estimate polynomial factors from stopped descendants.

We prove first the local version with event $H_I\le\gamma$ placed inside the sum over $I$. This implies (A1). Indeed $H_I\le H_{\rm root}/r_I^4$ by the diagonal terms of (L1), and

$$
\sum_{I} r_I m_I \sum_{i\ne j}p_i p_j\le D_{\rm root}.
$$

For $r_I\le\beta$ the last bound improves to $\beta D_{\rm root}$ by taking the disjoint maximal such subtrees and telescoping the squared mass drops on each. Hölder with the second estimate of (M1) gives $O(\beta^{1/3})$ for these nodes, even with individual absolute values. All norms on the unit slab may freely be estimated above using $\mathcal A$ and fixed polynomial time denominators.

## Bounded angular range

Fix a finite $H>h_0$. We claim that

$$
\lim_{\gamma\downarrow0}\sup_{\rm arrays}
 \sum_I\mathcal A\,1_{\{H_I\le\gamma\}}m_I
          \int_{h_0\le|h|\le H}
               \left|\sum_{i\ne j}p_i p_j f_i(h)\overline{f_j(h)}\right|dh=0.
                                                                    \tag{A2}
$$

Use the quadratic case of (Q1) in [ap-q.md](ap-q.md) and use $\Delta_J,N_J,N_J^0$ there on the artificial grid of immediate children. Write $W_J=(1+H_J/\delta)^{-a}$ and $\nu=4a$, with $H_J$ the symbolic cube on the artificial subgroup. We spell out the quadratic adaptation of [ap-dyadic.md](ap-dyadic.md) to avoid assuming the quartic proof for other exponents.

At fixed $h$ put

$$
T_W=\mathcal A\left(\sum_i m_i W_i |f_i|^2-m_I W_I |Y_I|^2\right),
       \qquad T_0=\mathcal S\Delta_J.
$$

Here $Y_I=\sum p_i f_i$, and generally $Y_J$ uses only inherited correlations. The notation $o(T_0)$ uses (D5)'s order of limits, first $\delta\downarrow0$, then $\nu\downarrow0$. The required estimate is

$$
\mathcal S\left[m_Jpq W_J
              (p^\nu |Y_L|^2+q^\nu |Y_R|^2)\right]
                           \le C T_W+o(T_0).                         \tag{A3}
$$

Use $w_J=\min(W_J,W_L,W_R)$, $d_R=(W_J-W_R)_+$, $d_L=(W_J-W_L)_+$ as before. For the signed drift term now use

$$
Z_J(h)=2\Re(C_L\overline {C_R})/m_J,\qquad C_s=m_sY_s .
$$

One has $|\mathcal S(d_R Z_J)|=o(T_0)$. To verify this, subdivide the two halves into cells $U,V$ at a fixed large depth $d$ below $J$ as in (D7), using any fixed small dyadic central relative half-width $\alpha$. No nonlinear replacement is needed. The central pairs combine to the exact cross term between the two halves of $K$, multiplied by $d_R m_K/m_J$. In absolute value its average costs at most $2\alpha\mathcal S N_J$. For the far pairs choose a frame in $U$, use the spectral gap from the proof of (D7), and differentiate the multiplier $\mu d_R/m_J$. The convolution error is bounded by

$$
C_\alpha\mathcal S\left[
        m_Jpq\sum_{U,V} r_U t_V |Y_U|\,|Y_V|
        \left(\nu+d_R(2^{-d}+b/(sG)+1-m_U/m_J)\right)\right],
$$

with the same notation $r_U=m_U/m_L,t_V=m_V/m_R$ and label size $s$. All first derivative and moderation bounds used here are provided by (L1) and (D3)–(D4). The quadratic version of (D8) holds: the term measuring $|Y_U-Y_L|^2$ is bounded by $\sup_q(d_R q)\cdot d T_0=o(T_0)$ at fixed $d$, and the term with $|Y_L|^2$ uses the same path estimate, now with the quadratic Jensen identity. Thus Cauchy–Schwarz disposes of the final proportion. The other terms cost $C_\alpha(d+1)(\nu+2^{-d}+C\delta^a)T_0$. This proves the drift claim as in (D7), by taking $d\to\infty$ before $\alpha\to0$. Interchange the children for $d_L$.

Now (D9) holds with the quadratic definitions. Indeed on $q<\eta$ the exact calculation is

$$
\Delta_J-m_R|Y_R|^2
           =m_Jpq|Y_L|^2-m_Jq^2|Y_R|^2-Z_J
           \ge N_J^0-Z_J-C\eta N_J .
$$

Use this inequality for the part $d_R\Delta_J$, retain $w_J\Delta_J$, and use (D6) on the heavy child. Reflect when $p<\eta$. On the balanced part both losses cost $C_\eta\nu N_J$. The two signed drift terms are included over the whole domain exactly as in (D9). Therefore

$$
\mathcal S\big(w_J\Delta_J+(W_J-w_J)N_J^0\big)
                                   \le T_W+o(T_0).                  \tag{A4}
$$

The proof of (D10) also applies, using the tests $w_J m_U m_V Y_U\bar Y_V/m_J$. Here are all changes to the replacement step. Denote by $B_J,B_J^w$ the unweighted and weighted first $d$ generations of quadratic Jensen costs as in (D11). Mark increments by its two rules, with parameter $\tau$. In $Y_U-Y_J=G_U+B_U$ the estimates are now

$$
w_Jm_Jpq\,\mathbf E_L|G_U|^2\lesssim_d\tau^{-d\nu}B_J^w,\qquad
 m_Jpq(\mathbf E_L|B_U|)^2\lesssim_d\tau B_J.
$$

Indeed the first estimate uses the same consecutive share comparisons. For the second use Cauchy–Schwarz on paths meeting a tiny child, which have probability at most $d\tau$. The heavy-child increment has squared mass cost at most $\tau\Delta_Z$ at any split $Z$ with sibling share below $\tau$. Expanding the bilinear test and using that the degree on either cell side is at most one, the replacement by the constant $|Y_J|^2$ costs

$$
\epsilon w_J N_J^0+C_{d,\epsilon}\tau^{-d\nu}B_J^w
                              +C_d \tau^{1/2}(N_J^0+B_J).
$$

For the omitted central interval use $|Y_J|^2\le|Y_K|^2+2|Y_J||Y_K-Y_J|$ and $(m_K/m_J)w_J\le W_K$, so the averaged first term costs at most $2\alpha\mathcal S(W_J N_J^0)$, the second the same replacement error as above. The far pairs satisfy the same first derivative convolution bound $C_\alpha/|h|$ times the absolute majorant, using the bilinear spectral gap. Fix $\alpha=2^{-8}$, then $d$ and the large absolute $h_0,A$ as in (D10). Use $\mathcal S B_J^w=d\mathcal S(w_J\Delta_J)$, let $\tau\downarrow0$ last and absorb using (A4). This gives $\mathcal S(W_J N_J^0)\le C T_W+o(T_0)$. Finally (D13)'s argument is unchanged, replacing $q^4$ by $q^2$ for a tiny sibling. This proves (A3).

On any grid, expanding at first common ancestors and using (D3) gives

$$
m_I W_I\left|\sum_{i\ne j}p_i p_j f_i\bar f_j\right|
      \le \sum_J W_J |Z_J|.
$$

Since the heavier share is at least $1/2$, each summand is bounded by a fixed constant times the geometric mean of $N_J$ and the quantity on the left of (A3) before averaging. Average the grid and apply Cauchy–Schwarz in all parameters. The unweighted sum on the bounded angular range is $O_H(1)$ by (Q3). The sum of the $T_W$ is bounded by the weighted sources by telescoping. At a contributing true parent $G\lesssim H$, so all label spans, child radii and numbers of sites are bounded in terms of $H$ by $G\ge AMb^2$. Thus $W_I\lesssim_H\delta^a$ at each source. The corresponding unweighted source sum is $O_H(1)$ as in the proof of (Q3). Consequently the sum of the left side of (A3) tends to zero in the stated order of limits. Taking $\delta=\gamma$ and using $W_I\ge2^{-a}$ on $H_I\le\gamma$ proves (A2).

## Large angular frequencies and reductions

For $|h|>H$, write $g_i=f_i/T(t)$, $X_i,G_i,U_i$ as in [ap-mixed.md](ap-mixed.md), so in particular

$$
\sum_{I,i}\mathcal A m_i(1-p_i)X_i\lesssim1 .
$$

Here $T$ is bounded above and below on the slab. Fix a small dyadic amplitude threshold $l>0$, and first consider parents of label length $M>M_0$, with $M_0$ so large that the bottom amplitude $A_0$ of that note is below $l/10$. In each high field retain only the sum of ordinary amplitude pieces of scale at least $l$, namely $\theta_i(h)g_i(h)$, where $\theta_i$ is a smooth cutoff in $G_i(h)^2$, supported on $G_i(h)\gtrsim l$. We may choose a fixed dyadic partition across all parents, absorbing constants in the support conditions.

The error in (A1) is uniformly small as $l\downarrow0$, $M_0\to\infty$. Indeed apply the proof of (M2) with the extra fixed restriction $|h|>H$ on all fields, and sum only the omitted pieces. Its argument is valid for this restriction since it is independent of $(t,x)$, the diagonal majorants still use the original $X_i,U_i$, and no derivative in $h$ is used. The bottom squared cost is bounded by a constant times

$$
\sup_{M>M_0}\log(2M)\left(A_0^{\epsilon/4}+A_0^{\epsilon/2}\right).
$$

The other omitted pieces cost in norm at most a constant times the tail below $l$ of the convergent series of square-root bounds following (M12). For a pairwise error $E_{ij}$ in these integrals, Cauchy–Schwarz bounds its total first absolute cost in (A1) by the norm from (M2) times

$$
\left(\sum_I \mathcal A r_I^2
         \sum_{i\ne j}m_I p_i p_j (U_i U_j)^\rho\right)^{1/2}
     \lesssim 1 .
$$

Use the squared mass drop, $(U_i U_j)^\rho\lesssim1+(S_i+S_j)/T^4$, and the unweighted fourth-power estimate. These arguments include the local event $H_I\le\gamma$ by positivity of the majorants.

For fixed $l$ one can further multiply each retained field by a smooth cutoff $\beta_i$ in $H_i$, vanishing for $H_i\le\xi$ and one for $H_i\ge2\xi$, with arbitrarily small additional error as $\xi\downarrow0$. Indeed

$$
\int|\theta_i g_i|^2 dh\lesssim_l X_i,\qquad
  \int|\theta_i g_i|^2 dh\lesssim_l \sqrt{X_i S_i}.
$$

The support has measure at most $C_l X_i$, which proves the second inequality by Cauchy; the first uses $|g_i|\lesssim G_i$. The squared norm after summing with $\mathcal A m_i(1-p_i)1_{H_i\le2\xi}$ therefore tends to zero by Cauchy and (C4) in [ap-child.md](ap-child.md). The error in the mixed expression follows by Cauchy in the ordered pairs, then in all other variables. No external $r_I$ is needed for this second removal.

The remaining case of bounded $M\le M_0$ follows directly from the pair overlap estimate with a constant depending on $M_0$. In detail, with $W_I=(1+H_I/\delta)^{-a}$,

$$
\mathcal A m_I p_i p_j W_I
       \left|\int_{|h|>H}f_i\bar f_j\,dh\right|^2
       \lesssim_{M_0}\mathcal A m_I p_i p_j W_I\sqrt{S_i S_j}.
$$

On the frame lines of label $i$, localize on intervals of length $1/(MG)$ with the same time cutoff as in the source estimate. The time spectrum of $c_i\bar c_j$ is centered at $2(j-i)Gh$ with error $O(MG+b^2)=O(MG)$, so unit intervals of $h$ have overlap $O(M_0)$. Freeze the full scalar weight with the denominators removed from the correlations, and apply Plancherel and Cauchy on each unit interval, summing translated cutoff tails by moderation. This gives the displayed bound. On $p_i\ge p_j$, use
$p_i p_j\lesssim p_i^\nu(1-p_i)(1-p_j)$, and reverse the indices otherwise. Cauchy and bounded multiplicity then pay one side with (D5) and (L4), the other with (D2). Taking $\delta=\gamma$ after choosing $a$ small gives vanishing of the squared estimates on the local event. Passing to the first power with the factor $r_I$ uses the squared mass drop.

## Filtering the active fields

At the large parents let $u_i(h)=\beta_i\theta_i(h) g_i(h)$ on $|h|>H$. This notation is local to this proof and denotes a normalized angular correlation. Filter the scalar $\beta_i\theta_i(h)/T$ in the label frame at frequency radii $b^2 |h|^{1/2}$ in time and $|h|^{1/2}$ in space, using a smooth compactly supported multiplier equal to one near zero. Multiply back by $f_i(h)$ to obtain $\widetilde u_i(h)$. Write $e_i'=\widetilde u_i-u_i$. The first derivatives of the scalar are bounded by $C_{l,\xi}/T$ in space and $C_{l,\xi} b^2/T$ in the label-frame time, by (M6), (L1) and the fixed cutoffs. Subtract the scalar before convolution. The polynomial moderation of $1/T$ gives

$$
|e_i'(h)|\le C_{l,\xi}|h|^{-1/2}|g_i(h)|.
$$

Consequently, using (Q3) with $\beta=2/3$,

$$
\begin{split}
  &\sum_{I,i}\mathcal A m_i(1-p_i)\int_{|h|>H}|e_i'|^2
                                               \lesssim_{l,\xi} H^{-1/3},\\
  &\sum_{I,i}\mathcal A m_i(1-p_i)\int_{|h|>H}|\widetilde u_i|^2
                                               \lesssim_l 1+O_{l,\xi}(H^{-1/3}).
                                                                    \tag{A5}
 \end{split}
$$

Cauchy therefore allows replacement of the active fields in the off-diagonal sum by the filtered fields at vanishing cost as $H\to\infty$. Note that this estimate directly uses $1-p_i$; no comparison of this possibly rapidly varying weight at displaced frame times is needed.

For a grid group $J$ now use $Y_J=\sum_{i\in J}m_i\widetilde u_i/m_J$, $C_J=m_J Y_J$ at each $h$, and use the quadratic $N_J,\Delta_J,Z_J$. The following consequences of (Q4) hold for these fields:

$$
\sum_I\int_{|h|>H}\mathcal S N_J\,dh\lesssim_l 1+O_{l,\xi}(H^{-1/3}),
 \qquad
 \sum_I\int_{|h|>H}|\mathcal S (V_J Z_J)|\,dh=o_{H\to\infty}(1).
                                                                    \tag{A6}
$$

Here $V_J\in[0,1]$ may be any weight with frame derivatives bounded in absolute value by $C_V sG$ whenever the split of $J$ is nontrivial, and the little-oh is uniform for fixed $l,\xi,C_V$. The time spectrum of $m_i\widetilde u_i$ in a frame of any representative of $J$ is centered at $-2(i-i_0)Gh$ with error $O(sG |h|^{1/2})$. This uses $|h|\lesssim b$ where the raw factor is nonzero, and the filter bandwidths after changing frame, as in the proof of (10) of [ap-source.md](ap-source.md). Take dyadic central half-width $\alpha\asymp |h|^{-1/4}$ in the proof of (Q4); the far gap remains $\gtrsim\alpha sG|h|$. Take just the first derivative in the convolution subtraction of $\mu V_J/m_J$, so the far relative cost against $\mu/m_J$ is $C(1+C_V)/(\alpha|h|)$, using the absolute bound on $V_J$. The central pair still costs at most $2\alpha\mathcal S N_J$. First take $V_J=1$, absorb as in the proof of (12) of [ap-source.md](ap-source.md) and use the quadratic Jensen estimate

$$
\mathcal S\Delta_J\le2\mathcal A\sum_i m_i(1-p_i)|\widetilde u_i|^2 .
$$

This bounds $\mathcal S N_J$ by a constant times the same right side. For general weights, use this bound in the signed estimate just obtained, whose coefficient is $O((1+C_V)|h|^{-1/4})$ after absorbing the logarithm from the number of grid generations. Integrate and use (A5). This proves (A6).

## An auxiliary weight on the active labels

Let $\rho_i$ be a smooth cutoff in $H_i$, equal to one where $H_i\ge\xi$, zero for $H_i\le\xi/2$, valued in $[0,1]$. For fixed $0<\tau<1$ set

$$
V_J=\left(1+\tau^{-1}\sum_{i\in J}\rho_i (m_i/m_J)^2\right)^{-1/4},
       \qquad c_\tau=(1+\tau^{-1})^{-1/4}.
$$

These weights lie between $c_\tau$ and one and their first derivatives in the frames of $J$ cost $O_{\tau,\xi}(sG)$ by (L1). Moreover at an edge $s'\subset J$ of share $r=m_{s'}/m_J$,

$$
V_{s'}\ge r^{1/2} V_J,\qquad
       V_{s'}-r V_J\ge(1-r^{1/2})V_{s'}\ge\tfrac12(1-r)V_{s'} .
$$

Each terminal has $V_i=c_\tau$ wherever $u_i$ can be nonzero. The filter may leak outside this set, so the next estimate keeps its actual error.

The quadratic grid telescope gives

$$
\mathcal S\sum_{s'=L,R}(V_{s'}-r V_J)m_{s'}|Y_{s'}|^2
       =\mathcal A\left(\sum_i m_iV_i|\widetilde u_i|^2-m V_I|Y_I|^2\right)
                 +\mathcal S(V_J Z_J).
                                                                    \tag{A7}
$$

To bound the first difference subtract the common constant $c_\tau$ from every weight. The constant part costs $c_\tau\mathcal S\Delta_J$. Write $b_i'=V_i-c_\tau$, $b_I'=V_I-c_\tau$. The remaining difference has integrated upper bound $o_{H\to\infty}(1)$ after summation over the true parents, at fixed $\tau,l,\xi$. Indeed for all labels with $p_i\le1/2$, their positive terms cost at most $2m_i(1-p_i)|e_i'|^2$, since $b_i' u_i=0$. If there is a dominant label $k$ with $b_k'>0$, write $Y_I=p_k e_k'+B$, $B=\sum_{i\ne k}p_i\widetilde u_i$. Then

$$
m_k b_k'|e_k'|^2-m b_I'|Y_I|^2
   \le C_\tau m_k(1-p_k)|e_k'|^2 +2m_k |e_k'||B| .
$$

Here $|V_I-V_k|\le C_\tau(1-p_k)$ follows directly from the defining purity sums. Also $|B|^2\le(1-p_k)\sum_{i\ne k}p_i|\widetilde u_i|^2$, giving the integrated claim by (A5) and Cauchy. If the dominant label instead has $b_k'=0$, it has no positive term and the negative term can be discarded. This completes the bound on the right of (A7) using (A6).

On each grid we have

$$
m_I V_I\left|\sum_{i\ne j}p_i p_j
                 \widetilde u_i\overline{\widetilde u_j}\right|
       \le \sum_J V_J |Z_J|,
$$

since $(m_J/m_I)V_I\le V_J$. At each split the heavier child has weight at least $2^{-1/2}V_J$, so the summand is bounded by a constant times the geometric mean of $N_J$ and the nonnegative summand on the left of (A7). Averaging the grids and applying Cauchy–Schwarz with (A6)–(A7), the integrated left side summed over all true parents of label length above $M_0$ and over $|h|>H$ is bounded by

$$
C_l\sqrt{c_\tau}+o_{H\to\infty}(1).
$$

For $H_I\le\gamma$, every label with $\rho_i>0$ satisfies $p_i^4\xi/2\le\gamma$. Hence $\sum \rho_i p_i^2\le(2\gamma/\xi)^{1/4}$, giving $V_I\ge 1/2$ once $\gamma$ is small at fixed $\xi,\tau$. This proves the desired high-frequency estimate for the retained amplitudes.

Choose $l$ small and $M_0$ large for the first removal, then $\xi$ small for the second removal, then $\tau$ small, then $H$ large, all before sending $\gamma\downarrow0$. The estimates for bounded $M$ and bounded angular frequencies vanish in the last limit. This proves (A1).
