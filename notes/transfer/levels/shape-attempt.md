# Extension of the chirp calculation

The fixed Schwartz hypothesis in [chirp.tex](chirp.tex) can be replaced by precompactness in the ordinary line $L^2$ norm of the rescaled coefficient profiles with chirp removed.

Precisely, let $c_{n,j}$ have squared sum one over $n$ for each trial $j$. Suppose $N_j\to\infty$, and there are real $\alpha_j$ such that

$$
F_j(s)=\sqrt{N_j}\, c_{n,j}e^{-\pi i\alpha_j n^2}
 \quad(n/N_j\le s<(n+1)/N_j)
$$

form a precompact set in $L^2(\mathbb R)$. Then the global translation estimate holds for arbitrary periods $L_j>0$, including the broad-envelope line realizations in [chirp.tex](chirp.tex). Frequency shifts and common linear phases of the coefficients may first be removed, by the travelling-frame identity and translation. This includes fixed intervals, fixed finite unions of intervals, and piecewise continuous shapes with bounded support and one-sided limits, after normalization of their nonzero profiles.

To prove this, suppose the positive-part assertion fails, and pass to a subsequence with $F_j\to F$ strongly. First fix a small tolerance $\delta>0$ and approximate $F$ by a unit Schwartz function $g$ in $L^2$ with error below $\delta$. The normalized step functions sampled from $g$ converge in $L^2$ to $g$ by dominated convergence, so the corresponding coefficient lists differ in $\ell^2$ norm by at most $2\delta$ eventually. Every shift and time preserve this norm in spatial mean square. For the line the same holds by orthogonality of the disjoint packet spectra and unitarity.

A direct comparison at a fixed large penalty $K$ would cost $K\delta$. Instead use uniform transfer for the limiting profile itself. For inputs with one fixed dechirped limit $F$, Schwartz approximation alone would require a uniform cost for the approximating profiles. The order of these limits needs justification.
