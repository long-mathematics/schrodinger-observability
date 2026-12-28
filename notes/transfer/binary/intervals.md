# Transfer to disjoint martingale intervals using the event probability

This auxiliary estimate addresses the case of infinitely many scales contributing successively smaller fractions near the terminal time. It requires no rotational invariance. The clock scales in this statement are deterministic after conditioning on the initial data.

Let $M_j$ be a square integrable vector martingale with terminal time $m$, let $E$ be a terminal event, and set $p_i=\mathbb E_i1_E$. For $0\le i<j\le m$, let $s>0$, $\|M_j-M_i\|_2\le C\sqrt s$, $\|M_m-M_j\|_2\le \tau\sqrt s$. Put $e=\mathbb E[1_E|M_m|]$. Then

$$
\mathbb E[1_E |M_j-M_i|]\le
       2 e+ (C\|p_j-p_i\|_2+2\tau)\sqrt s .                 \tag{1}
$$

Indeed, $\mathbb E[1_E|M_i|]=\mathbb E|p_i M_i|$. Decompose

$$
p_i M_i=\mathbb E_i[1_E M_m]
             -\mathbb E_i[(p_j-p_i)(M_j-M_i)]
             -\mathbb E_i[1_E(M_m-M_j)].
$$

The middle equality for the block term uses the tower property and the zero conditional mean of the increment. Taking norms, then expectations, gives the desired estimate at $i$ by Cauchy–Schwarz. The simpler version at $j$ gives $e+\tau\sqrt s$. Add the two bounds.

For $J$ disjoint successive blocks with scales $s_b>0$, the mean of $\|p_{j_b}-p_{i_b}\|_2$ is at most $J^{-1/2}$ by orthogonality. Hence

$$
\mathbb E\left[1_E \frac1J\sum_b |M_{j_b}-M_{i_b}|/\sqrt{s_b}\right]
 \le 2 e/\sqrt{\min_b s_b}+ C/\sqrt J+2\tau .
$$

Use first $e\to0$ at fixed positive scales, then increase $J$ and decrease the relative tail bound. This transfers small first moments on the original event to the selected blocks on average. If the average fourth moment of the normalized increments is bounded, interpolation on the product with a uniform block label transfers the second moments too. Bounds on the mean need not hold for the supremum over the blocks.

For example, if $Q_b=|M_{j_b}-M_{i_b}|^2/s_b$ have mean one, uniformly bounded second moments and pairwise vanishing centered correlations at each fixed $J$ in the sequence limit, then $\mathbb E|J^{-1}\sum Q_b-1|^2\lesssim1/J+o(1)$. Thus the probability of the event tends to zero in the above limits. One can replace one by a common positive lower bound for the means. To apply this with spatially varying conditional means, the scales, moment bounds, tail bounds and conditional correlation errors must all be established with the required uniformity. This lemma alone proves no such assertion for the full wave problem.
