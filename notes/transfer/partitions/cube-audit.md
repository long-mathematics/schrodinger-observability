# Audit of the uniform cube deficit

The argument in [cube.md](cube.md) passes this audit for arbitrary finite branching, arbitrary weights and fixed sufficiently large relative gaps. The constants in the displayed interval $1/2\le\alpha\le1$ can be chosen independent of $\alpha$. In fact the estimate holds for every fixed $\alpha>1/4$, with a deficit that deteriorates as $\alpha\downarrow1/4$.

## Checks of uniformity

The geometric constants involve only the affine bases of the eight cube vertices. Each predicted representative is within a fixed multiple of the thickened child diameter bound $b$. With $g/b$ sufficiently large the two ordered quadruples used in the proof determine one another on the matching. The same argument forces all vertices to have the same label when five do, since a plane contains at most four vertices. These assertions concern every cube through the thickened supports, including ones with degenerate steps. There is no counting factor involving the alphabet.

Write $q=1-\max p_i$. On the event of one nondominant coordinate in the first quadruple, the second product law contributes at most $4q^3(1-q)+q^4\le4q^3$. Thus

$$
2(1-F(p))\ge
      \left(2\sqrt q\,(1-q)^{3/2}-2q^{3/2}\right)^2
               \gtrsim q\qquad(0\le q\le1/10).
$$

For larger $q$, each normalized off-diagonal integral in the characteristic-function mean has absolute value at most $1/100$; the sum of its weights is at most one. Therefore the mean square is at most $0.91<0.97^2$. At a frequency of modulus $0.97$ in the sense $|m(\theta)|=0.97$, the two expectations differ by $0.97(1-0.97^2)=0.057327$. On matched assignments the error is at most $400b/g\le0.004$. Extending the two test functions to agree on unmatched positions makes their difference on the common space bounded by that same error, with each function bounded by one. The total variation estimate costs at most $\sqrt{8(1-F(p))}$. This yields $1-F(p)\ge0.053327^2/8>0.00035$ in this case, an absolute lower bound. Zero weights do not affect either comparison.

The cube Cauchy–Schwarz step has constant one. When splitting opposite faces, the map from the base and one step to two base points has unit absolute Jacobian. The three successive reflections give the geometric mean of the eight pure integrals. With a single site the cube integral equals $D_k^4$ times a fixed finite positive quantity depending on the thickening radius. The telescope therefore has no hidden dependence on the tree depth or number of children.

## Sharp range of powers

Set $A=\sum p_iP_i^\alpha>0$, $r_i=p_iP_i^\alpha/A$, and $s=1/(4\alpha)\in(0,1)$. Before raising to the power $\alpha$, the normalized product contains $p_i^{(1-s)/2}r_i^{s/2}$ per vertex, as required. Thus the two bounds are

$$
\frac{P_I^\alpha}{A}\le F(p)^{\alpha-1/4},
 \qquad
 \frac{P_I^\alpha}{A}\le
                 \left(\sum_i p_i^{1-s}r_i^s\right)^{1/s}.
$$

The second follows by normalizing the positive vector $p^{1-s}r^s$, then applying the affinity bound one to its own labeling sum, which retains the matching. The case $A=0$ follows directly from the mixed cube inequality.

For $s\le1/2$, interpolation between exponents $0,1/2$ gives the bound $(\sum\sqrt{p_i r_i})^2$. For $s>1/2$, interpolation between $1/2,1$ gives the bound $(\sum\sqrt{p_i r_i})^{2(1-s)/s}$. Writing $\Delta=\sum_i(\sqrt{p_i}-\sqrt{r_i})^2$, these give deficit at least

$$
\tfrac12\min(1,2(1-s)/s)\Delta .
$$

The first bound independently supplies at least $c_0\min(1,\alpha-1/4)q$, using $1-(1-t)^b\ge\min(1,b)t$ for $b>0$. For an index $k$ maximizing $p_k$, the inequality $\sum_{i\ne k}r_i\le2q+2\Delta$ gives $\sum_i r_i(1-p_i)\le3q+2\Delta$. Combining proves (1) with $c\gtrsim\min(1,\alpha-1/4)$ for all $\alpha>1/4$.

At $\alpha=1/4$, an equally weighted pair of children with one singleton and the other tending to zero in normalized cube count forces the right side with any positive deficit below the contribution of the singleton alone. The latter child can indeed be a balanced binary spectrum: at every binary merge the already proved $\alpha=1$ inequality contracts by a factor $1-c/2$, and the integer gaps can be chosen successively after fixing the child widths. The same example rules out even a non-strict inequality for $0<\alpha<1/4$.

This count does not on its own prove uniform bounds for wave quartets in varying high-branching nodes. The counting argument has no oscillatory resolution parameter and so cannot by itself remove the loss at short pair differences in those nodes.
