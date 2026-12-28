# An extension allowing arbitrarily many repetitions

We give an alternative local hypothesis for the result of [transfer.md](transfer.md). This is a separate extension of the progression result. The AP step condition is unchanged. The conclusions below require both a fourth norm bound and a uniform small-value estimate.

## Local criteria

For every allowed set $S$ of occupied labels write $P_z(x)=\sum_{i\in S}z_i e^{\mathrm i i x}$, where the first $i$ in the exponential denotes the imaginary unit. Use normalized Lebesgue measure on the circle. Assume

$$
\|P_z\|_4\le L\|z\|_2,\qquad
 \sup_{S,\,\|z\|_2=1}|\{x:|P_z(x)|\le h\}|\longrightarrow0
 \quad(h\downarrow0).                                            \tag{U}
$$

Translation of all labels by the same integer and passage to any subset preserve these assertions. At each split the class must contain the full occupied set, including the chosen path label. Thus when that label is demodulated to zero, the disk bound for the remaining terms around an arbitrary center follows by assigning the negative center to that label. No extension beyond the original set is necessary.

### The cube

Use the notation $F_t$ of [stopped.md](stopped.md). Slicing an affine cube by its third step $d$ gives exactly

$$
F_t=\sum_d\left\|\sum_i(p_i p_{i-d})^t e^{\mathrm i i x}\right\|_4^4
 \le L^4\sum_d\left(\sum_i p_i^{2t}p_{i-d}^{2t}\right)^2
 \le L^4\|p^{2t}\|_{4/3}^4 .
$$

In particular $F_{3/8}\le L^4$ by discrete Young. Suppose $p_{i_0}=1-q$ with $0<q<1/2$. Each nonconstant cube contains at least four other vertices, by pairing along any nonzero step. Put $v_{i_0}=1$ and $v_i=p_i/q$ elsewhere. The nonconstant contribution is bounded by $q^{4t} F_t(v)\le q^{4t} F_{3/8}(v)\le 8 L^4 q^{4t}$ for $3/8\le t\le1/2$, because $0\le v_i\le1$ and $\sum_i v_i=2$. Including the constants gives $F_t(p)\le1$ uniformly in this interval for sufficiently small $q$ depending only on $L$. The case $q=0$ is immediate. Elsewhere the uniform strict gap at $1/2$ in [cube.md](../partitions/cube.md) and Hölder interpolation with $3/8$ give $F_{1/2-\theta/8}(p)\le1$ for some fixed $0<\theta<1$. Thus the same recursion as in (T) gives $H_I\le(\max_{k\in I} D_k/m_I)^\theta$.

### The new part of a correlation

For every coefficient vector $z$, Parseval and the fourth norm in (U) give

$$
\sum_{d\ne0}\left|\sum_{i-j=d}z_i\bar z_j\right|^2
 =\||P_z|^2-\|z\|_2^2\|_2^2
 \le C_L\sum_{i\ne j}|z_i|^2|z_j|^2 .
$$

To see the mass loss on the right normalize the vector and keep its largest entry $z_a$. With $q=1-|z_a|^2$ the other terms have norm $\sqrt q$. The mixed terms with $z_a$ have combined second norm at most $2\sqrt q$. The centered residual square has second norm at most $L^2q$ by orthogonal projection off constants. The sum on the right is $1-\sum_i|z_i|^4\ge q$. This proves the bound.

Now use $z_i=u_i(t,y)$ at each point. For different nonzero differences $d$, the spatial Fourier supports of $\psi(y-x)\sum_{i-j=d}u_i\bar u_j$ are disjoint by the AP spacing, with the same spacing cut as in [transfer.md](transfer.md) for enlarged tests. Thus the last bound, integrated against $\psi^2$, gives precisely the new part estimate in (T) with $K$ replaced by $C_L$. The common coefficient keeps the full ordered mixed sum intact before splitting into high and low offsets. The local fourth bound and the entire proof using it follow without change. The martingale fourth moment bound follows directly from (U), as does the zero-target estimate for the last split. These are all uses of bounded multiplicity. In particular the transfer theorem holds uniformly for every family satisfying (U), with constants depending on the fixed $L$ and the small-value modulus.

## An example with two independent label indices

Fix $K$. Let $A,B$ be any two nonempty finite sets of integers, each with at most $K$ representations per nonzero ordered difference. Up to translation take their minima zero. Put

$$
S=A+N B,\qquad N\in\mathbb N,\qquad
                 N\ge(1+\max A+\max B)^2 .
$$

Include all subsets and translates. Even for $K=1$, the multiplicities of nonzero differences in $S$ are unbounded. For example choose both $A,B$ to be initial segments of the powers of two shifted to minimum zero. Each fixed nonzero difference in $A$ recurs for each index in $B$.

The map $(a,b)\mapsto a+Nb$ is one-to-one and preserves the fourth moment of

$$
F(x,y)=\sum_{a,b}z_{ab} e^{\mathrm i(ax+by)}
$$

under restriction to $(x,Nx)$, since $N>2\max A$ forces each of the two additive relations separately. The fourth norm on the two-torus is bounded by $(1+K)^{1/2}\|z\|_2$, applying the one-variable bound first in $y$ and then Minkowski on the sum of the squared row polynomials in $x$, followed by the bound in $x$.

For the small-value bound on the two-torus take $\|z\|_2=1$ and write $f_b(x)=\sum_a z_{ab}e^{\mathrm i ax}$, $w_b=\sum_a |z_{ab}|^2$. If $\sum_b|f_b(x)|^2\le r^2$, the indices with $|f_b(x)|\le 2r\sqrt{w_b}$ have weight at least $3/4$ between them. Hence the measure of such $x$ is at most $4\omega_K(2r)/3$ by [ap-sidon.md](ap-sidon.md), where $\omega_K$ is the one-variable modulus in that result. For other $x$, the conditional measure of $|F|\le h$ is at most $\omega_K(h/r)$. Choosing $r=\sqrt h$ gives a uniform vanishing bound.

Finally choose independent uniform $X,Z$ on $[0,2\pi]$. The pair $(X,NX+Z)$ modulo $2\pi$ is uniform. The variable $X+Z/N$ is uniform modulo $2\pi$, and by orthogonality in $X$ at fixed $Z$

$$
\mathbb E|F(X+Z/N,NX+Z)-F(X,NX+Z)|^2
 \le(2\pi\max A/N)^2.
$$

This tends to zero as $N\to\infty$. Along any sequence with $h\downarrow0$ and $N\to\infty$ apply the two-torus bound at a fixed larger threshold, then decrease that threshold. Bounded $N$ leaves bounded cardinality and is covered directly by [ap-sidon.md](ap-sidon.md) with a fixed enlarged difference bound. The subsequence criterion proves (U) for the whole family. This example still excludes full intervals of unbounded length, which violate both parts of (U).
