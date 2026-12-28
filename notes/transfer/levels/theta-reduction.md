# Choosing lattice coordinates during free propagation

28 December 2026. AI-generated working proof for [fixed-dimensional packet sums](theta-rank.md). The general thickness problem remains open. No external audit or priority claim is implied.

We need an estimate uniform in the complex quadratic form of a packet sum. Uniformity includes degenerate limits, where some directions of the theta series contribute only a few terms while others still require summation on a compact family of tori. We prove that outside a small set of times there are integral coordinates adapted to this distinction. The main tool is the nondivergence theorem of [Kleinbock and Margulis](https://arxiv.org/pdf/math/9810036v1#page=14).

## Quadratic forms

Use one real coordinate $x$ and $g$ theta coordinates. Let

$$
 Z=\begin{pmatrix}A&C^T\\ C&\tau\end{pmatrix}=Z^T,
 \qquad \Im Z>0,\qquad \tau=X+iY.
$$

The entries may be complex. Put $e_0=(1,0,\ldots,0)^T$. Time evolution is

$$
 Z_t=Z(I+t e_0e_0^T Z)^{-1}
      =Z-\frac{t}{1+tA}Ze_0 e_0^T Z.                               \tag{1}
$$

We also allow the following changes of theta coordinates at any time.

* Apply an integral unimodular basis change to the theta variables in the quadratic form.
* Add a real symmetric integral matrix to $\tau$.
* Invert any one theta coordinate. With this coordinate listed last, the operation is

$$
 \begin{pmatrix}L&w\\w^T&z\end{pmatrix}
 \ \longmapsto\
 \begin{pmatrix}L-ww^T/z&w/z\\ w^T/z&-1/z\end{pmatrix}.               \tag{2}
$$

These are the transformations of the quadratic data under reindexing, a change of linear phase and Gaussian Poisson summation in one variable. See [the application](theta-rank.md) for polynomial factors. They commute with (1) on quadratic data. For example view the graph $(Zq,q)$ as pairs of momentum and position columns. The time operation changes just the position in coordinate zero by adding $t$ times its momentum. The last operation replaces the last momentum and position $(p,y)$ by $(-y,p)$. The three theta operations act only on the theta pairs.

Write a theta operation in these pairs as
$M=\left(\begin{smallmatrix}a&b\\c&d\end{smallmatrix}\right)$,
so $\tau'=(a\tau+b)(c\tau+d)^{-1}$. Each generator is integral symplectic, preserving the form $c_1 d_2^T-d_1 c_2^T$ on rows $(c_i,d_i)$. For the full graph add the identity in the remaining pair. For a real symplectic transformation with blocks $a,b,c,d$ the imaginary part obeys

$$
 \Im \tau'=(c\bar\tau+d)^{-T}Y(c\tau+d)^{-1}.                       \tag{3}
$$

Indeed the form $\bar q^T p-\bar p^T q$ is unchanged, and on the graph it equals $2i\bar q^TYq$. This also proves invertibility and positivity. Symmetry follows by the same argument using the bilinear symplectic pairing on two graph elements. Formula (3) holds as well with the two outer matrices conjugated, since the left side is real. These observations apply to (1) and the full matrix too.

Equip the row lattice $\mathcal L=\mathbb Z^{2g}$ with squared length

$$
 \|(h,l)\|_{\tau}^2=(h\tau+l)Y^{-1}(h\bar\tau+l)^T
        = hYh^T+(hX+l)Y^{-1}(hX+l)^T.                               \tag{4}
$$

By (3) lengths at $\tau'$ agree with those of the rows multiplied on the right by $M$ at $\tau$. The absolute symplectic pairing is bounded by the product of lengths. Indeed it is the absolute imaginary part of the corresponding Hermitian product. The metric of (4) at $\tau_t$ has Gram matrix $G(t)$.

A subgroup of an integer lattice is **primitive** if it contains all lattice elements in its real span. A primitive isotropic subgroup $P$ of rank $r$ can be put in the first $r$ pure $l$ coordinates by the allowed operations. For a primitive vector use integral translations of a diagonal entry and inversion in that pair to run the Euclidean algorithm in each pair. Then an integral basis change reduces the resulting single primitive row of $l$ coordinates to the first coordinate vector. For a subgroup choose a primitive vector in its basis. Isotropy makes all other first $h$ entries zero after this reduction, and the corresponding $l$ entries can be subtracted off. The remaining group is primitive in the tail, so repeat.

### The scalar functions controlling time

Use

$$
 E(t)=e_0^T(\Im Z_t)^{-1}e_0=\frac{\det Y_t}{\det\Im Z_t}.
$$

This quantity is invariant under all theta operations. The two determinants transform by the same factor in (3), since the denominator for the full graph is triangular in the splitting into zero and theta coordinates with diagonal blocks $1,c\tau_t+d$. Also,

$$
 E(t)=(e_0^T+t e_0^TZ)(\Im Z)^{-1}(e_0+t\bar Z e_0).                 \tag{5}
$$

As a form on $(1,t)$ it has determinant at least one. Indeed, with $R=\Im Z$, it is the squared $R^{-1}$ length of $e_0+t\Re Z\,e_0$ plus $t^2 R_{00}$. Its determinant is at least $(R^{-1})_{00}R_{00}\ge1$. In particular it is a positive quadratic.

For primitive isotropic $P$ choose a fixed transformation reducing it as above. In the transformed coordinates split the theta indices into the first $r$ and the rest, indicated by $1,2$. Use $Z_{[02]}$ for the principal submatrix keeping zero and the second block only. Put $U=Y_{22}$, $v=\Im C$, $S=Y_{11}-Y_{12}U^{-1}Y_{21}$ in those coordinates. The following quantities on the right are evaluated at time $t$.

$$
 Q_P(t)=\frac{1}{\Im A-v_2^TU^{-1}v_2}
           =\frac{\det U}{\det\Im Z_{[02]}},\qquad
 \psi_P(t)^2=\frac{1}{\det S}=\frac{\det U}{\det Y}.                  \tag{6}
$$

Here $\psi_P$ is the covolume in the subgroup span for (4). In fact the restricted Gram matrix is $S^{-1}$. The submatrix $Z_{[02]}$ follows the same law (1), so $Q_P$ too is a positive quadratic of determinant at least one. The determinants of $\Im Z$ and $\Im Z_{[02]}$ in these coordinates acquire the same time factor $|1+tA(0)|^{-2}$. Thus

$$
                  E(t)\psi_P(t)^2=b_P Q_P(t),\qquad b_P>0             \tag{7}
$$

with constant $b_P$. We use the empty determinant one. The choices in (6) may be kept fixed for now. The further operations used below preserve $Q_P$.

For a rank-one primitive subgroup (7) says that $E$ times the squared length of its generator is quadratic in time. Applying this also to sums of two distinct coordinate vectors and polarizing shows that **every entry of $E(t)G(t)$ is polynomial of degree at most two**. No isotropy condition on a higher-rank minor will be needed in using this fact.

## A selection lemma for polynomial metrics

Here and below constants may depend on the fixed dimension. Let $J$ be a bounded interval of positive length. Let $B(t)$ be an $n$-dimensional real positive definite Gram matrix on the whole real axis with polynomial entries of degree at most two. On $\mathbb Z^n$ use this metric. For every $\epsilon>0$ there is one primitive subgroup $P$, possibly zero, such that off a subset of $J$ of measure at most $\epsilon|J|$ both of the following lattices have shortest length at least $c(n,\epsilon)>0$.

1. The quotient $\mathbb Z^n/P$ with the orthogonal projection metric.
2. The dual $P^*$ in the dual of the subgroup span.

An empty condition is ignored. These conclusions apply to a single subgroup throughout the interval even though its basis may be reduced differently at different times.

**Proof.** For each primitive subgroup $R$ let $p_R$ be its covolume for $B(t)$, with $p_0=1$. The squares are positive polynomials of degree at most $2n$ by taking Gram determinants. Choose $P$ minimizing $m_R=\sup_J p_R$ over all $R$, and put $m=m_P$. A minimum exists since at any fixed time there are only finitely many primitive subgroups of bounded covolume. Indeed their exterior products in an integral basis are bounded integer vectors, and the real spans recover the primitive subgroups.

In each of the two listed lattices multiply **all lengths** by $p_P(t)/m$. Every rank $k\ge1$ primitive subgroup of the resulting lattice has squared covolume of the form

$$
              \frac{p_R(t)^2\,p_P(t)^{2k-2}}{m^{2k}}.                \tag{8}
$$

In the quotient take for $R$ the preimage containing $P$ and use the projected volume formula. In $P^*$ take the annihilator inside $P$ of the primitive subgroup. It is primitive also in the full lattice. Extend a basis of that annihilator to one of $P$. The matching complementary dual vectors give the subgroup in $P^*$, so the inverse Gram minor gives the same ratio $p_R/p_P$ before scaling.

Formula (8) is a polynomial of bounded degree and has supremum on $J$ bounded below by a positive constant depending only on $n$. To see the latter, normalize the squared factors by their suprema, using $m_R\ge m$. Polynomials of bounded degree of supremum norm one on a fixed interval form a compact family and no product of two of them vanishes identically. Use affine rescaling for other intervals. In particular the possibly small denominator $p_P$ in each of the original two lattices has been cleared without any loss in the lower bound.

For clarity, the square root of a nonnegative polynomial $p$ of degree at most $D\ge1$ obeys

$$
  |\{t\in I:\sqrt p(t)<s\sup_I\sqrt p\}|
       \le C_D s^{2/D}|I|,\qquad 0<s\le1,
$$

on every bounded interval $I$. From a set of positive measure $a$ on the left take $D+1$ points separated by $a/(3D+3)$ by successive deletions. Interpolation bounds $\sup_I p$ by $C_D(|I|/a)^D s^2\sup_I p$, proving the assertion. The exponent and constant can therefore be made uniform in (8) on all intervals.

We now invoke [Kleinbock and Margulis, Theorem 5.2, arXiv:math/9810036v1, p. 14](https://arxiv.org/pdf/math/9810036v1#page=14) on each nonzero lattice of dimension $b\le n$. Use $J$ as the ball in dimension one, ignoring endpoints. In a fixed integral basis the positive square root of the scaled Gram matrix realizes a continuous map to $\mathrm{GL}_b(\mathbb R)$, defined on the full concentric interval of $3^b$ times the length. The exterior max norm there is comparable in fixed dimension with Euclidean covolume. The sublevel property just verified transfers by norm equivalence on all subintervals of the enlargement. All nonzero primitive subgroup norms have supremum on $J$ at least one common $\rho>0$, which we decrease if needed to at most $1/b$. Thus the theorem bounds the fraction of times with a vector of length below $s$ by $C_n(s/\rho)^{\alpha_n}$ for $0<s\le\rho$ and some $\alpha_n>0$. Take $s$ sufficiently small in the two applications. The scaling multiplier for lengths is at most one on $J$, so removing it preserves both lower bounds. This proves the lemma.

## Reduction at the remaining times

We spell out the elementary basis estimates used next. For a Euclidean lattice take a shortest nonzero vector, then a shortest vector in the orthogonal projection modulo it, and repeat. A shortest vector is primitive, so each projection is a lattice and this produces a basis by lifting. Adjust lifts successively in reverse order by integral multiples of previous basis elements to make the coefficients on the previous Gram–Schmidt vectors at most $1/2$ in absolute value. With $M_i$ the squared orthogonalized lengths one has $M_{i+1}\ge3M_i/4$. Indeed, in the projection just before choosing vector $i$, a lift of the next projected vector has squared length at most $M_{i+1}+M_i/4$ and at least $M_i$.

The basis Gram matrix $H$ is triangular times $\operatorname{diag}(M_i)$ times the transpose, with unit triangular factor of bounded entries and bounded inverse. The same bounds hold after conjugating that factor by $\operatorname{diag}(M_i^{-1/2})$ on the left and $\operatorname{diag}(M_i^{1/2})$ on the right, by the successive inequalities. Consequently

$$
 c\operatorname{diag}(M_i)\le H\le C\operatorname{diag}(M_i),
       \qquad |H_{ij}|\le C\min(M_i,M_j).                            \tag{9}
$$

The entry estimate follows from summing only through the earlier index in the triangular product. One may reorder afterward so the $M_i$ are nondecreasing. In particular if the shortest length in a dual lattice is at least $L$, the primal lattice has a basis of lengths at most $C/L$, by reducing the dual and taking the dual basis.

**Time reduction.** Fix a nonnegative integer $g$, an interval $J$ as above and $\epsilon>0$. Outside a measurable subset of $J$ of measure less than $\epsilon$, the coordinates of $Z_t$ can be changed by allowed theta operations, and the indices split into blocks of sizes $r,g-r$ as in (6), so that

$$
 \begin{gathered}
  cI\le U\le CI,\qquad |Y_{12}|+|X|\le C,\\
  S\ \text{satisfies (9) with}\quad c\le M_1\le\cdots\le M_r,\\
             0<\Im A-v_2^TU^{-1}v_2\le C .                           \tag{10}
 \end{gathered}
$$

All bounds depend only on $g,J,\epsilon$, and empty blocks are allowed. We use the usual interpretation for $g=0$, where (5) already gives the assertion by integration of its reciprocal.

**Proof.** Apply the selection lemma with $n=2g$ and
$$
             B(t)=\delta^{-2}\frac{E(t)}{\sup_J E}\,G(t),
$$
using polynomiality from (7). Take the exceptional fraction sufficiently small in terms of $|J|,\epsilon$. Discard also a small set of times where $E(t)/\sup_J E$ is below a sufficiently small fixed number, using the polynomial sublevel bound. Arrange that more than half of $J$ remains and the cost so far is less than $\epsilon/2$. In the original metric the quotient shortest length is at least $c\delta$ and the subgroup dual shortest length is at least $c/\delta$, with $c$ independent of $\delta$. This follows by undoing the scalar change of length, which acts reciprocally on the dual.

Fix $\delta>0$ so small that the resulting basis of $P$ has lengths strictly below one, using (9) on its dual. At any one remaining time the integer symplectic pairings within this basis are then zero by (4). Hence the single selected $P$ is isotropic. Reduce it to the first $r$ pure $l$ coordinates. By (6) and determinant at least one,

$$
          \int_{\mathbb R} \frac{dt}{Q_P(t)}\le\pi .
$$

This follows by completing the square. Discarding less than another $\epsilon/2$ in length gives the last line of (10). All further reductions below keep $Q_P(t)$ unchanged.

In these coordinates the quotient of the symplectic orthogonal of $P$ by $P$ has metric (4) for $\tau_{22}$. Indeed set $h_1=0$ and minimize (4) over the real first block $l_1$. The term with $Y$ is then $h_2Uh_2^T$ and the term with $Y^{-1}$ minimizes to $(h_2 X_{22}+l_2)U^{-1}(h_2 X_{22}+l_2)^T$ by the block inverse formula. Its integer lattice has shortest length at least $c\delta$ by the quotient bound.

If the second block is nonempty, take a primitive maximal isotropic subgroup of rank $g-r$ of this last lattice of smallest covolume. It exists by the same exterior discreteness used above. Put it in the pure $l_2$ coordinates using operations on the tail alone. These preserve the determinant ratio defining $Q_P$ by (3) on $Z_{[02]}$. This choice maximizes $\det U$ among all tail changes, since its reciprocal is the squared covolume. Reduce the basis of $U$ as in (9) and translate the real part of the tail to have entries bounded by $1/2$. Inverting the first tail coordinate would multiply $\det U$ by the inverse squared modulus of that diagonal entry of $\tau_{22}$. Maximality gives $U_{11}\ge\sqrt3/2$, using here the indices within the tail and the unreordered basis. This bounds all the $M_i$ for $U$ below. For the upper bound, each coordinate vector of the pure $l_2$ lattice has squared length $(U^{-1})_{ii}\ge c^2\delta^2$. By (9) this is at most $C/M_i$. Thus $U$ stays in a compact positive range.

Finally $S$ is the Gram matrix of the dual of $P$ in the dual basis. Apply (9) to it by a unimodular change among the first $r$ theta variables. Its least squared basis scale is bounded below by the dual shortest length estimate. Order the scales. Replace the tail variable by itself plus an integral matrix times the first variable. This changes $Y_{12}$ by an integral matrix times $U$, so reduce $Y_{12}U^{-1}$ entrywise to $[-1/2,1/2]$. The Schur complement $S$ is unchanged. These two basis changes leave $Z_{[02]}$ fixed. Integral symmetric translation of the real part gives $|X_{ij}|\le1/2$ throughout, preserving the imaginary parts. This proves (10). All time exclusions were measurable, and the later choices could also be made measurably by enumeration if needed.

The [continuation](theta-rank.md) handles the spatial estimate and arbitrary cancellation. The [finite checks](../../../checks/plane-line/check_theta_rank.py) test matrix identities and volume formulas. The dimension dependence of the selection lemma is essential to the argument as given.
