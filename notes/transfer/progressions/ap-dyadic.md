# Dyadic inherited contractions independent of the number of children

The following estimates apply to the angular correlations of [part2.md](../binary/part2.md) for an arbitrarily deep tree of AP splits. The constants are independent of all AP lengths. The new cross term at each split is treated as a source. No bound on those sources is asserted here.

Each true splitting node $I$ has children $i$ with frequencies within distance $b\ge1$ of $v+iG$, $i$ an integer label. Assume $G\ge A b$ for sufficiently large fixed $A$. Gaps in the label set are allowed. Put $m_i=D_i$, $f_i=c_i/D_i$, using the notation of [part2.md](../binary/part2.md) at a fixed $|h|\ge h_0$. For any group $J$ of immediate children use

$$
m_J=\sum_{i\in J}m_i,\qquad C_J=\sum_{i\in J} c_i,\qquad Y_J=C_J/m_J.
$$

In particular $Y_I$ here uses the inherited sum only. At an artificial split $J=L\cup R$ of these children define

$$
p=m_L/m_J,\quad q=m_R/m_J,\quad
 \Delta_J=m_L|Y_L|^4+m_R|Y_R|^4-m_J|Y_J|^4,\qquad
 N_J=m_Jpq(|Y_J|^4+|Y_L|^4+|Y_R|^4).
$$

Terms at zero mass are omitted. Use $\mathcal A$ for integration against $\mu(t)\,dx\,dt$ as in [part2.md](../binary/part2.md). Let $\mathcal S$ act on any quantity attached to an artificial split by summing its integral over dyadic sizes $s\in2^{\mathbb Z}$, averaging its midpoint $z$ by $dz/s$, with $J=[z-s/2,z+s/2)$ and $L,R$ the halves. This is the expectation of a sum over a randomly shifted dyadic grid. Thus taking additional descendants of each $J$ at depth $k$ and summing their contributions before applying $\mathcal S$ has exactly the effect of applying $\mathcal S$ directly to them. For nonnegative costs this follows by change of variables. In particular

$$
\mathcal S\Delta_J=\mathcal A\left(\sum_i m_i|f_i|^4-m_I|Y_I|^4\right).
$$

This follows by telescoping between scales and taking the largest size to infinity. Indeed for a size $s$ larger than the label diameter the chance of more than one occupied interval is at most that diameter divided by $s$. The total expected number of splits with both halves occupied is finite because the labels form a finite set.

## Unweighted bound at every scale

We claim

$$
\mathcal S N_J\le C\mathcal S\Delta_J .             \tag{D1}
$$

By quartic uniform convexity,

$$
m_L|Y_L-Y_J|^4+m_R|Y_R-Y_J|^4\le 3\Delta_J.
$$

Indeed the Bregman remainder of $|z|^4$ is at least a third of the fourth power of the increment, by completing the square. The same inequality holds for averages of any finite number of entries. It suffices to prove the claim for $N_J^0=m_Jpq|Y_J|^4$, since the two other terms are bounded by a constant times $N_J^0+\Delta_J$.

Fix $\alpha=2^{-8}$ and divide each $J$ into cells of width $2^{-d}s$ with $2^{-d}\le\alpha/200$, for fixed $d$. Use the pairs of cells $U\subseteq L,V\subseteq R$ except for pairs with both cells contained in the central interval $K=[z-\alpha s,z+\alpha s)$. All retained pairs are separated by at least $\alpha s-2^{-d+1}s$. For such a pair consider the expression

$$
\frac{m_Um_V}{m_J}|Y_U|^2Y_U\overline{Y_V}.
$$

Its scalar weight after removal of the four correlation factors, including the time weight, is $\mu/(m_U^2m_J)$. Along a line of velocity twice any representative frequency of the node the weight is moderate with polynomial bounds on scale $1/(sG)$ and has relative derivative at most $CsG$. Both nonempty halves require $s\ge1$. Choose the frame of a label in $U$. The time spectrum of $|C_U|^2 C_U\overline{C_V}$ misses an interval of radius $c\alpha sG|h|$ about zero. Indeed in this frame the time frequency of an individual correlation at label $i$ equals

$$
-2(i-i_0)Gh+O(b(|h|+1)+|i-i_0|G),
$$

by the spatial test of Fourier radius one, where $i_0\in U$ is the frame label. The internal label uncertainty is at most $2^{-d}s$. The frame error from $b$ is small by choosing $A$ large. Subtracting the convolution with a Schwartz kernel of mass one and Fourier support in the missing interval bounds the absolute integrated expression by

$$
C_\alpha |h|^{-1}\mathcal A
                       \left(\frac{m_Um_V}{m_J}|Y_U|^3|Y_V|\right).
$$

The same conclusion follows with an additional positive scalar multiplier of moderate size and derivative bounded by $CsG$ times its size on this scale, multiplying both sides. All frame choices, cells and pairs here are fixed geometrically, before integration. For justification on unbounded lines use the finite temporal spectral measures and decay of $\mu$ as in [part2.md](../binary/part2.md) (9).

Let $B_J$ be the sum of $\Delta$'s in the first $d$ levels starting at $J$, including the root of this small tree. The sum of $m_U|Y_U-Y_J|^4$ over all depth-$d$ cells is at most $3B_J$. Hence summing the displayed expressions over retained pairs and replacing $Y_U,Y_V$ by $Y_J$ costs

$$
\epsilon N_J^0+C_\epsilon B_J.
$$

This is the expansion of the quartic with each nonconstant term bounded by Young's inequality, using that the marginal coefficients are bounded by $m_U,m_V$. The same bound with an additional $N_J^0$ controls the absolute sum on the right of the dephasing estimate.

Write $K=U_0\cup V_0$ for its halves. The omitted weight times $|Y_J|^4$ is

$$
\frac{m_{U_0}m_{V_0}}{m_J}|Y_J|^4
               \le 8N_K^0 + C B_J.
$$

In fact $m_K|Y_K-Y_J|^4\le3 B_J$ by averaging. Since $\mathcal S B_J=d\mathcal S\Delta_J$ and $\mathcal S N_K^0=2\alpha\mathcal S N_J^0$ by the change of size with unchanged midpoint, the omitted contribution costs at most $16\alpha\mathcal S N_J^0+C d\mathcal S\Delta_J$. Summing the other estimates, choosing $\epsilon$ small then $h_0$ large, proves (D1).

This gives a shorter proof of the original immediate-child contraction (A1). On any finite grid tree with full root,

$$
\sum_i m_i(1-m_i/m_I)=2\sum_J m_J(m_J/m_I)pq.
$$

Multiply by $|Y_I|^4$, then replace $|Y_I|^4\le8(|Y_J|^4+|Y_J-Y_I|^4)$ on the right. The error is bounded by $16\sum_i m_i|f_i-Y_I|^4$, since Jensen permits summation at the terminals and along each path $\sum (m_J/m_I)pq\le1$ by telescoping the decrease to the child. The same terminal error controls replacing $|Y_I|^4$ by $|f_i|^4$ on the left up to a constant. It is bounded by three times the full quartic Jensen deficit. Averaging grids, taking the largest size to infinity and applying (D1) proves

$$
\mathcal A\sum_i m_i(1-m_i/m_I)|f_i|^4\lesssim
                       \mathcal S\Delta_J.                          \tag{D2}
$$

Thus summing over the true splitting nodes and integrating over high $h$, the whole cost in (D1) and (D2) is bounded by the unweighted source sum. This is simply the telescope of $\mathcal S\Delta_J$, since new and inherited frequencies at each true split are disjoint and the individual leaves have zero high integral.

## Weights and the qualitative estimate

Assume now $G\ge A b^2$ and use

$$
W_J=(1+P_J/\delta)^{-a},\qquad \nu=4a\le 1/4,
$$

where $P_J$ is the full normalized nonnegative cube on all sites in $J$ in [cube.md](../partitions/cube.md). This includes artificial groups. The proof also works with $P_J^\theta$, $0<\theta\le1$, in the formula for $W_J$, keeping $\nu=4a$. For any group $U\subseteq J$,

$$
W_U\ge (m_U/m_J)^\nu W_J.                                        \tag{D3}
$$

Indeed the unnormalized cube can only decrease on restriction. In any frame in $J$ the relative derivatives of $W_U$ are at most $C\nu sG$, and the moderation constants on the scale $1/(sG)$ are uniform. Both assertions follow by expressing the cube as a positive sum of monomials in square roots of masses. Also, the diagonal cube gives $P_J\gtrsim \sum_{k\in J}(D_k/m_J)^4\gtrsim n_J^{-3}$ with $n_J$ the number of integer sites. At nontrivial splits $n_J\lesssim sG$, whence

$$
W_J\frac{b}{sG}\lesssim \delta^a(sG)^{3a-1/2}\lesssim\delta^a.     \tag{D4}
$$

For $0<\nu\le1/4$, put

$$
T_W=\mathcal A\left(\sum_i m_i W_i|f_i|^4-m_I W_I|Y_I|^4\right),\qquad
 T=\mathcal S\Delta_J.
$$

The weighted conclusion is as follows. For each $\epsilon>0$ there is $C_\epsilon$ such that, for all sufficiently small fixed $\nu>0$ and then all sufficiently small $\delta>0$ depending on $\nu$,

$$
\mathcal A\sum_i m_i W_I(m_i/m_I)^\nu(1-m_i/m_I)|f_i|^4
                     \le C_\epsilon T_W +\epsilon T.                 \tag{D5}
$$

Here $A,h_0$ are fixed independently of these choices. Integrating and summing over true nodes bounds the left side of the weighted (B2) by $C_\epsilon$ times the weighted source sum plus $\epsilon$ times the unweighted one. In particular if unweighted sources are uniformly bounded and the weighted source sum vanishes as $\delta\to0$ for all sufficiently small fixed $a$, then the corresponding diffuse tail vanishes for any fixed positive exponent on the factor $(m_i/m_I)$. For later applications write $o(T)$ for a quantity whose absolute value is at most $\omega(\nu,\delta)T$, where $\lim_{\nu\downarrow0}\limsup_{\delta\downarrow0}\omega(\nu,\delta)=0$, uniformly in all data, AP lengths and $|h|\ge h_0$.

## The weight drift at a small child

Write

$$
w_J=\min(W_J,W_L,W_R),\qquad d_R=(W_J-W_R)_+,\qquad d_L=(W_J-W_L)_+ .
$$

The functions involving minima are locally Lipschitz on each frame line. The coefficients $d_R,d_L$ have absolute derivative at most $C\nu sG$, and $w_J$ has relative derivative at most $C\nu sG$. In particular

$$
d_R\le 1-q^\nu,\qquad d_R\le C_\eta\nu p \quad(q\ge\eta).
                                                                    \tag{D6}
$$

We first prove the signed estimate

$$
\left|\mathcal S\left(d_R m_Jp^3q|Y_L|^2Y_L\overline{Y_R}\right)\right|
                             =o(T).                                \tag{D7}
$$

Even though (D6) localizes the difficulty to small $q$, no restriction in the integration domain will be made before the time cancellation.

For any fixed depth $d\ge2$, subdivide into cells $U\subseteq L,V\subseteq R$ at that depth below $J$. Put $r_U=m_U/m_L,t_V=m_V/m_R$. Denote the Jensen cost within $L$ by

$$
B_L=\sum_U m_U|Y_U|^4-m_L|Y_L|^4,
$$

and use $B_R$ similarly. In particular $\mathcal S(B_L+B_R)\le dT$. Write $N_J^*=N_J+\Delta_J+B_L+B_R$. The total fourth powers of $Y_U,Y_V,Y_L,Y_R,Y_J$ against the coefficients $m_Jpq\,r_Ut_V$ are bounded pointwise by $C N_J^*$. Here and below constants for a fixed depth are allowed to depend on it.

The elementary estimate

$$
\mathcal S\left(d_R q B_L\right)=o(T)
$$

follows by splitting at $q=\eta$ in (D6), taking limits first in $\nu$, then in $\eta$. Thus replacing the cubic of $Y_L$ in (D7) by the $r_U$-average of the cubics of $Y_U$ costs $o(T)$. Indeed the weighted fourth power of $Y_U-Y_L$ costs at most $3\mathcal S(d_R qB_L)$, and all other factors have fourth powers bounded using (D1) and $N_J^*$. Use Hölder on the difference of the cubics. The linear factor $\overline{Y_R}$ is exactly its $t_V$-average.

We shall use also

$$
\mathcal S\left(d_R m_Jpq \sum_U r_U(1-m_U/m_J)|Y_U|^4\right)=o(T). \tag{D8}
$$

To verify this, replace $|Y_U|^4$ by $8|Y_L|^4+8|Y_U-Y_L|^4$. The difference part was just controlled. In the main term split $1-m_U/m_J\le q+1-r_U$. The first part costs $o(T)$ by $\sup_q d_R q\to0$. For the other use

$$
m_L(1-\sum r_U^2)|Y_L|^4
        \lesssim \sum_{Z\text{ split below or at }L\text{ down to the cells}}N_Z+B_L.
$$

This is the path estimate in the proof of (D2), before averaging. Its $\mathcal S$-cost is bounded by $C d T$ by (D1), and it is multiplied by $d_R q$. This proves (D8).

Now choose an arbitrarily small fixed dyadic $\alpha>0$ and then $d$ large with $2^{-d}\le\alpha/200$. The near pairs in the approximation to (D7), defined by $U\subseteq U_0,V\subseteq V_0$ as in (D1), contribute at most

$$
C\alpha T+o(T).
$$

Indeed we may replace the cubics of $Y_U$ by the cubic of $Y_{U_0}$ for these pairs with error $o(T)$, since the total fourth power of their difference of arguments is controlled by $3\mathcal S(d_R q B_L)$. Sum the linear factor exactly. The resulting absolute integrand is at most

$$
\frac{m_{U_0}m_{V_0}}{m_J}|Y_{U_0}|^3|Y_{V_0}|\lesssim N_K.
$$

The same midpoint change as in (D1) gives the stated cost.

For the remaining pairs the scalar multiplier, including time weight, after removing the correlations, is

$$
\mu d_R\frac{m_L^2}{m_J^3m_U^2}.
$$

In the frame of a label in $U$ its derivative is bounded by

$$
CsG\,\mu\frac{m_L^2}{m_J^3m_U^2}
               \left[\nu+d_R\left(2^{-d}+\frac b{sG}+1-\frac{m_U}{m_J}\right)\right].
$$

Indeed the velocities in $U$ differ from the frame by $O(2^{-d}sG+b)$. For $m_L,m_J$ use also the proportions outside $U$. Although $d_R$ need not itself be moderate, along a displacement $y/(sG)$ its variation is at most $C\nu |y|$, so the full derivative bound is moderate with fixed polynomial growth. The frequency gap on this frame is $\gtrsim \alpha sG |h|$ with $A,h_0$ fixed independently of $\alpha$: the label distance $l$ between the chosen label in $U$ and any one label of $V$ is at least one and at least $\alpha s/2$. The center gap is $2lG|h|$, and the error is bounded by $C[b(|h|+1)+lG]+8\cdot 2^{-d}sG|h|$. The convolution subtraction of (D1) therefore bounds the remaining absolute signed integral by

$$
C_\alpha\mathcal S\left[
    m_Jpq\sum_{U,V}r_U t_V |Y_U|^3 |Y_V|
    \left(\nu+d_R(2^{-d}+b/(sG)+1-m_U/m_J)\right)\right].
$$

By (D8) and Hölder the last proportion costs $o(T)$ for fixed $d,\alpha$. By (D4) and the bound on $N_J^*$ the others cost $C_\alpha (d+1)(\nu+2^{-d}+C\delta^a)T$. Taking limits successively in $\delta,\nu,d,\alpha$, with $d\to\infty$ before $\alpha\downarrow0$, proves (D7). Reflection gives the other order.

## Weighted Jensen costs

The weighted difference telescopes as

$$
T_W=\mathcal S\left(W_J\Delta_J+
              (W_L-W_J)m_L|Y_L|^4+(W_R-W_J)m_R|Y_R|^4\right).
$$

We show

$$
\mathcal S\big(w_J\Delta_J+(W_J-w_J)N_J^0\big)
                                      \le T_W+o(T).               \tag{D9}
$$

For $p,q\ge\eta>0$ all downward changes in weight cost at most $C_\eta\nu N_J$ by (D6), so the claim there holds with that error, even if we include the two signed cubic-linear terms of (D7) times $-4$ on the lower-bound side. On $q<\eta<1/4$, the loss at $L$ costs $C\nu N_J$, and $d_R\le W_J-w_J\le d_R+C\nu q$. Here

$$
\begin{split}
 \Delta_J-m_R|Y_R|^4
    &=m_J(p-p^4)|Y_L|^4-4m_Jp^3q\Re(|Y_L|^2Y_L\overline{Y_R})
                                         +O(\eta N_J),\\
 m_J(p-p^4)|Y_L|^4&\ge N_J^0-O(\eta N_J).
 \end{split}
$$

The second inequality follows from $|Y_J|^4\le p|Y_L|^4+q|Y_R|^4$ and $p-p^4\ge pq$. Thus retain $w_J\Delta_J$, pay the loss at $R$ from $d_R\Delta_J$, and include both signed terms times $-4$, the one with $d_L$ here costing at most $C\nu N_J$. For $p<\eta$ use reflection. This is a pointwise lower bound with both signed terms present over the whole space. Applying (D7) and its reflection and sending $\eta\downarrow0$ after $\nu$ proves (D9).

## Weighted dephasing on the fixed grid scales

We next prove

$$
\mathcal S(W_J N_J^0)\le C T_W+o(T).              \tag{D10}
$$

Use the tests from (D1) with the additional multiplier $w_J$, again fixing $\alpha=2^{-8}$ and $d$ as there. The convolution bound for each far pair applies by the moderation and relative derivative of the minimum.

Here are the needed replacement errors. In either half, say $L$, use the probability law $r_U$ on its cells. Along each path down to the cell telescope $Y_U-Y_J$ into increments at the successive edges. Mark the increments after the first edge $J\to L$ as follows, for a fixed small $0<\tau<1/4$.

* Mark the increment and all later ones when the chosen child has proportion below $\tau$.
* Mark only that increment when the sibling has proportion below $\tau$, unless the path was already marked by the first rule.

The first increment $Y_L-Y_J$ is left unmarked. Write $Y_U-Y_J=G_U+B_U$ as the unmarked and marked sums, and write $\mathbf E_L$ for the expectation over $r_U$. With $B_J$ as in (D1), and $B_J^w$ the same sum with each $\Delta_Z$ replaced by $w_Z\Delta_Z$, we have

$$
\begin{split}
 w_J m_Jpq\,\mathbf E_L |G_U|^4&\le C_d\tau^{-d\nu} B_J^w,\\
 m_Jpq\left(\mathbf E_L|B_U|^3\right)^{4/3}
                  &\le C_d\tau^{1/3} B_J.                            \tag{D11}
 \end{split}
$$

For the first bound, $w_J\le W_L$, and along any unmarked edge $Z\to Z'$ after the first, $w_J\le\tau^{-d\nu}w_Z$ by (D3), since the previous chosen proportions and both proportions at that edge are at least $\tau$. The fourth powers of the increments, with their actual masses, are bounded by $3\Delta_Z$. For the second bound, the probability of ever encountering the first marking rule is at most $d\tau$, by conditional probabilities. Bound the fourth moments of the corresponding sums by $C_d B_J/(m_Jpq)$ and pass to the third using Hölder on this event. For the second marking rule alone, if $Z'$ has share $r>1-\tau$ then

$$
m_{Z'}|Y_{Z'}-Y_Z|^4\le C(1-r)^3\Delta_Z ,
$$

since the two child deviations are in ratio $(1-r)/r$. This proves (D11). The identical statements hold for the other half.

For any subset of the cell pairs the absolute cost of replacing

$$
w_J m_Jpq\sum_{U,V} r_U t_V |Y_U|^2Y_U\overline{Y_V}
$$

by the same sum with both fields replaced by $Y_J$ is bounded by

$$
\epsilon w_J N_J^0 + C_{d,\epsilon}\tau^{-d\nu} B_J^w
                         +C_d\tau^{1/12}(N_J^0+B_J).                \tag{D12}
$$

In this formula the same subset is used in the comparison. Indeed expand the difference using (D11). Terms involving only unmarked increments and $Y_J$ have the claimed bounds by Young. If there is a marked factor, take absolute values and extend the pair sum to the product probability law, using Hölder of order three on the $U$ side, where the degree is at most three, and likewise on the $V$ side. The third norms after multiplying by $(m_Jpq)^{1/4}$ are at most $C_d B_J^{1/4}$ for all increments, with a gain $\tau^{1/12}$ for a marked factor. This proves (D12), also for the absolute dephasing majorant with an extra $w_JN_J^0$.

For the omitted central pairs the cost is at most

$$
w_J\frac{m_{U_0}m_{V_0}}{m_J}|Y_J|^4
      \le W_K N_K^0+\text{the error from (D12)}.
$$

Indeed use $|Y_J|^4\le |Y_K|^4+4|Y_J|^3|Y_K-Y_J|$. The first term is paid by (D3) since $(m_K/m_J)w_J\le W_K$. In the second, write $Y_K-Y_J$ as the average of the increments in the two central half cells weighted by their masses. The factor $m_{U_0}m_{V_0}/m_J$ times this average of absolute differences is at most

$$
m_Jpq\left(\mathbf E_L|Y_U-Y_J|+\mathbf E_R|Y_V-Y_J|\right),
$$

by enlarging the sums to all cells. This gives the asserted error by (D11).

Apply $\mathcal S$ and use $\mathcal S B_J^w=d\mathcal S(w_J\Delta_J)$. Fix $\epsilon$ small and choose $h_0$ large, independently of $\tau$. For each fixed $\tau$ the factor $\tau^{-d\nu}\le2$ for sufficiently small $\nu$. Thus the argument of (D1) proves

$$
\mathcal S(w_JN_J^0)\le 2\alpha\mathcal S(W_JN_J^0)
              +\tfrac14\mathcal S(w_JN_J^0)+C\mathcal S(w_J\Delta_J)+o(T),
$$

where $\tau$ is sent to zero last. Use (D9) and absorb to obtain (D10).

## Immediate child damping

First we obtain

$$
\mathcal S\left(m_J pq W_J
                  (p^\nu |Y_L|^4+q^\nu|Y_R|^4)\right)\le C T_W+o(T).    \tag{D13}
$$

For the left term, if $p\le q$, then $p^\nu W_J\le w_J$ by (D3), so (D9) and (D10) suffice by comparison to $Y_J$. If both shares exceed fixed $\tau$, the same inequality holds with a factor at most two when $\nu$ is sufficiently small. If $q<\tau$, use $|Y_L|^4\lesssim |Y_J|^4+q^4|Y_R|^4$, with the second cost bounded by $C\tau^4\mathcal S N_J$. Reflect to obtain the other term, then send $\tau\downarrow0$. This proves (D13).

Finally in a finite grid with full root fix $0<\sigma<1/4$. Starting at any terminal $i$, ascend over all edges $s\subset J$ for which $m_s\le(1+\sigma)m_i$, including the last such edge. Put $r=m_s/m_J$ at each. Then

$$
\sum_{\rm considered}(1-r)\ge
                    \frac{\sigma}{1+\sigma}(1-m_i/m_I),
$$

by comparing to one minus the product. This sum is also at most $1+\log(1+\sigma)$, by leaving out the last edge before using $1-r\le-\log r$. On every such edge,

$$
m_i |f_i|^4\lesssim m_s|Y_s|^4+
                     \sigma^3\sum_O m_O|Y_O|^4 ,
$$

where $O$ are the siblings along the path from $i$ up to $s$, excluding the sibling of $s$. Indeed their total mass is at most $\sigma m_i$, and the inequality follows from the identity of the unnormalized sums and Hölder. Multiply by $(1-r)W_I(m_i/m_I)^\nu$, sum over such edges and terminals, and use $W_I(m_i/m_I)^\nu\le W_J r^\nu$. Each $s$ has at most one possible such $i$ by its mass ratio. Each $O$ can likewise be charged for at most one $i$, because its parent must still have mass at most $(1+\sigma)m_i$. For that $i$ the total edge loss used is at most two. Also $O$ has share at most $\sigma$ in its parent, so $m_O|Y_O|^4\lesssim N_{\mathrm{parent}(O)}$. Averaging the grids and sending their top size to infinity yields the left side of (D5) bounded by

$$
C\sigma^{-1}(C T_W+o(T))+C\sigma^2 T,
$$

by (D13) and (D1). Choosing $\sigma$ first in terms of $\epsilon$ and then the parameters of the little-oh errors proves (D5).
