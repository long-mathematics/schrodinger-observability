# Coarse spatial square constraints for the tangent phase

The detector selection in [spatial-test.md](../progressions/spatial-test.md) works with averages on *any prescribed coarser scales*, including the wavelength. This includes the width $2^{-j/2}$ needed for the critical angular window. There is no loss in the aperture.

Specifically, fix an annular Schwartz multiplier $\psi_j$ and numbers $2^{-j}\le r_j\le1$. One can retain the same lower mass $(1-\epsilon)|E_t\cap Q|$ in each unit spatial cell with

$$
\sum_{j\ge0}\int K(z)|(\psi_j*g)(x-r_jz)|^2dz\le C_\epsilon,
 \qquad K(z)=c(1+z^2)^{-10},
$$

for every x, a.e. t. The uniform constant also holds for any fixed finite list (with the appropriate dependence on list size). All the selection and summation steps of the cited proof carry over. For summation across remote cells the annular Schwartz kernel applied to a function bounded by one has tail $C_A(1+2^j d)^{-A}$ at distance d from its support. When $r_j$ does not shrink, however, the displaced evaluation can visit remote cells at every j. In this case use the following direct estimate on a single chosen cell Q with distance d greater than two. For $|x-y|\ge d/2$, $K_{1/r_j}(x-y)\lesssim d^{-10}$ using $r_j\le1$, so the square sum over such y is bounded by $C d^{-10}\|g_Q\|_2^2$ by spatial Plancherel. For the other y the preceding Schwartz bound is summable. Minkowski then handles all distant Q. It remains to justify the adjoint weak (1,1) bound uniformly in the apertures.

Let $T_jg(y,z)=K(z)^{1/2}(\psi_j*g)(y-r_jz)$. For a real test $v_j$, use $V_j(y)=\|v_j(y,\cdot)\|_2$, $V=(\sum V_j^2)^{1/2}$. It suffices to prove

$$
\Big|\Big\{x:\big|\sum_j T_j^*v_j(x)\big|>s\Big\}\Big|
   \lesssim s^{-1}\|V\|_1 .
$$

Take finite sums first. First suppose the auxiliary kernel K is bounded by one and supported on $[-1,1]$, allowing any $r_j\ge 2^{-j}$. Let I be the maximal dyadic intervals where the average of V exceeds s. For each j let $v_j^b$ be the restriction to intervals with $|I|>2r_j$, and $v_j^a$ the remainder. For the bad part at each y in such an I,

$$
\int_{x\notin3I}\int K(z)^{1/2}|\psi_j(y-r_jz-x)v_j(y,z)|dz\,dx
 \lesssim V_j(y)(2^{-j}/|I|)^4
$$

by the Schwartz tail. This is summable over j at fixed y with cost $C V(y)$, so Chebyshev gives the required bound outside the tripled bad intervals, whose total length is already acceptable.

For the remainder, write $T_j^* v_j^a=\tilde\psi_j*w_j$, with $w_j(x)=\int K(z)^{1/2}v_j^a(x+r_jz,z)dz$. By annular overlap,

$$
\|\sum_jT_j^*v_j^a\|_2^2\lesssim\sum_j\|w_j\|_2^2.
$$

Cauchy with weight V gives

$$
|w_j(x)|^2\le
 \left(\int_{|z|\le1}V(x+r_jz)1_{\{x+r_jz\notin\bigcup_{|I|>2r_j}I\}}dz\right)
 \int_{|z|\le1}\frac{|v_j^a(x+r_jz,z)|^2}{V(x+r_jz)}dz .
$$

The first factor is at most $C s$. Indeed on the good set V is bounded by s almost everywhere, and the remaining maximal intervals meeting this integration range have length at most $2r_j$, total length at most $6r_j$, and averages at most $2s$. Integrating the second factor and summing j costs at most $\int V$. This proves weak type for the compact auxiliary kernel.

For K with the stated decay, split z into the unit interval and dyadic shells $2^{m-1}<|z|\le 2^m$, $m\ge1$. On the mth shell put $z=2^mz'$, use radii $2^mr_j$, and rescale v isometrically in its second variable. This costs $O(2^{-19m/2})$ in the compact-kernel estimate. Apply that weak bound at thresholds $s2^{-m-1}$ for each piece and sum. Passing to infinite j is legitimate by the original L² bound (unchanged by any aperture). This proves the selection.

[Detector guide](README.md)
