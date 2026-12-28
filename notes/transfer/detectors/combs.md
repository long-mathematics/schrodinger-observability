# Adaptive combs at arbitrary arithmetic splits

This note gives a restriction on a proposed negative construction. On any of the arithmetic trees of [ap-low.md](../partitions/ap-low.md), with **no hypothesis on multiplicities of differences of labels**, a detector formed adaptively from a bounded number of periodic arc tests per spatial cell cannot have vanishing cost. The periodicities, phases, and choices of accepted patterns may depend on the wave, time and cell. There is no requirement that masks for different cells agree. All branches in one cell at the same time must see the same detector. The result uses the weighted fourth-power source estimate (L4) from [ap-low.md](../partitions/ap-low.md).

This leaves open the unrestricted problem. In particular, even at a single moving arithmetic split the optimal mask for an arbitrary collection of coefficients may have much more complicated shape.

## 1. Statement

Use the time slab $J=[-1/2,1/2]$. Let finitely many integer sites be organized as in [part2.md](../binary/part2.md), now allowing each splitting node $I$ two or more children. The sites of child $j$ are within $b\ge1$ of $v+jG$, where the distinct labels are in $\{0,\ldots,M-1\}$ and

$$
G\ge A M b^2.                         \tag{1}
$$

The absolute constant $A$ is sufficiently large as in (L4). Parameters are local to the node. Vacant labels are allowed. There are no bounds on depth, arity or the number of nodes of any given spacing. Let $u_k=e^{it\partial_x^2}f_k$ have initial Fourier support in $[k-1,k+1]$, $u_I=\sum_{k\in I}u_k$, $u=u_{\rm root}$, $\sum\|f_k\|_2^2=1$. Zero sites may be discarded.

Fix a lattice partition into intervals of length one. In each interval centered at $a$, for almost every time, allow a detector containing the support up to null sets of a weight

$$
0\le g(t,a,y)=\phi(y)\sum_{\nu\in\mathbb Z^d}
                        c_\nu e^{i(\nu\cdot\lambda)y}\le1,
         \qquad \int g(t,a,y)\,dy\ge\eta>0.                       \tag{2}
$$

Here $y$ is the coordinate relative to $a$, the smooth factor $\phi$ is supported in the closed unit cell and ranges over a family bounded in every smooth norm. The fixed data are $d$, the smooth bounds, $\eta$, and

$$
\sum |c_\nu|\le B,\qquad
       \sum_{|\nu|>N}|c_\nu|\le\omega(N)\longrightarrow0.
$$

All other parameters, in particular $\lambda\in\mathbb R^d$, can be chosen freely per time and interval, with measurable weights. We prove

$$
\int_J\sum_a\int g(t,a,y)|u(t,a+y)|^2\,dy\,dt\ge c>0          \tag{3}
$$

uniformly for the fixed data. The proof works for any other fixed cell length with changed constants.

For example take any Boolean function of at most $d$ tests for membership of $\lambda_j y+\theta_j$ modulo $2\pi$ in an arc, covering at least a fixed positive fraction of each cell. One accepted truth pattern has coverage at least that fraction divided by $2^d$. Complements of arcs are also arcs, up to endpoints. For $|\lambda_j|\ge1$ smooth the accepted arc down from inside, keeping one except within angular distance $\rho$ of its ends. This loses $O(\rho)$ of length, by counting the periods, and gives uniform smooth norms at fixed $\rho$ by convolution of a trimmed arc with a bump. For $|\lambda_j|<1$ use the same trimming in physical space since there are boundedly many ends in the cell, treating constant tests directly. Trim the cell ends too. The product of the physical cutoffs gives $\phi$ and the product of the periodic cutoffs has the required Fourier tails. Take $\rho$ small depending only on the coverage and $d$. Measurable choices follow for measurable parameters by breaking ties in a fixed order. Thus (3) bounds below the cost even after taking the best such tests at each time and cell. To interpret this as a pointwise infimum, one may approximate every admissible nonconstant test by rational parameters with convergence of indicators in measure, allowing half the prescribed coverage. Constant outcomes are included separately. Use the first nearly minimizing rational choice with this relaxed coverage, with a summable tolerance over the cells, and let the tolerance decrease to zero.

## 2. Transfer for one moving progression with temporal sidebands

Here is a useful auxiliary fact, with no detector restrictions. Write $z$ for Haar angle and $t$ for real time. Let $a_j$ be a finite list of $L^2(\mathbb R)$ functions with time Fourier support in $[-B_0,B_0]$, indexed by distinct integers. Set

$$
P(t,z)=\sum_j a_j(t)e^{ijz-ij^2t},\quad
 X(t)=\sum_j|a_j(t)|^2,\quad \mu_j=\|a_j\|_2^2.
$$

For every $\alpha>0$, uniformly for any measurable $0\le q\le1$ supported in $|t|\le1$,

$$
\int qX\le\alpha\sum\mu_j+C_{\alpha,B_0}\int q|P|^2.  \tag{4}
$$

We give the proof because an argument freezing the envelopes in time would require $Mb/G=o(1)$, which does not follow from (1). Normalize $\sum\mu_j=1$. It suffices to prove vanishing transfer on arbitrary events $E$ when $\int_E |P|^2\to0$. For weights restrict successively to $q\ge\delta$, losing at most $\delta$ in the output, then use homogeneity and the unit bound on total output.

For clarity, a scalar lower half-plane Hardy estimate we use is the following. For a boundary $H^2$ function $F$, its holomorphic extension, and an event $S\subset[-1,1]$,

$$
\int_S\Big(|F(t-i)|^2+\int_0^4 r|F'(t-ir)|^2\,dr\Big)dt
 \le\epsilon\|F\|_2^2+C_\epsilon\int_S|F|^2.                     \tag{5}
$$

Indeed put $\theta=P_r*1_S$, with holomorphic completion $g$ of real part $\theta$, and $V=F e^{Lg}$. The boundary norm of $V$ squared is at most $\|F\|_2^2+e^{2L}\int_S|F|^2$. The full area integral of $r|V'|^2$ is bounded by this norm squared by Plancherel. So is that of $r|g'|^2|V|^2$. In fact the Laplacian of $|V|^2e^{\theta^2}$ dominates $2|V|^2|g'|^2$, by completion of a square. The horizontal integral of this function is bounded by $e\|V\|_2^2$ and convex as a function of height. Its integrated curvature against height is therefore at most $e\|V\|_2^2$, by integration by parts on compact height intervals and passage to the limit. Horizontal differentiation integrates to zero by smooth cutoff and the uniform integral bound. Consequently on $\theta\ge\delta$ the left side of (5) is bounded by
$C(1+L^2)e^{-2L\delta}\|V\|_2^2$.
For the remaining part apply the disk submean inequality to $|F'|^2$ on radius $r/4$, and to $|F|^2$ at height one. In reversing the integral, the allowed base points in $S$ have length $O(\delta r)$ in each interval of length $r$ containing such a point, by the Poisson lower bound there. This gives $C\delta\|F\|_2^2$ by Plancherel and horizontal $H^2$ contraction. Choose $\delta$ small then $L$ large.

Take $F(t)=e^{-i(k^2+B_0)t}P(t,z+2kt)$ at each fixed $z,k$. Its time exponents are nonpositive, as needed. Use (5) on the translated event, average over $z$ and sum with weights $\mu_k$. The total full boundary norm squared in this average is one. Changing back to the original spatial coordinate and removing unimodular factors, put

$$
U_{k,r}=\sum_j e^{-r(j-k)^2} e^{ijz-ij^2t}
                      e^{-B_0r}a_j(t-ir).
$$

Vertical Cauchy–Schwarz on disjoint adjacent height intervals gives

$$
\sum_k\mu_k\int_E\left(|U_{k,1}|^2+
      \sum_{s=1,2,4,\ldots}|U_{k,1/s^2}-U_{k,4/s^2}|^2\right)\to0. \tag{6}
$$

For each fixed integer $l$, this implies

$$
\sum_k\mu_k\int_E |a_{k+l}(t)|^2\to0.           \tag{7}
$$

To see this, demodulate $U_{k,1}$ by $e^{-ikz}$. For each real $t$ the resulting functions of $z$ are a bounded normal family on every compact complex set, by Gaussian decay and $|a_j(t-i)|\le C_{B_0}\sqrt{\mu_j}$. Small integral on the section $E_t$ forces small integral there of the squared modulus of each fixed Fourier coefficient by compactness and analytic uniqueness. This is uniform, including sections of vanishing measure by boundedness. Thus (7) holds first with $t-i$. For each $k$ apply the identical compactness argument in the time variable to the bounded normal family $a_{k+l}$, with weights $|E_t|\le1$, passing from the line $t-i$ to $t$. More explicitly, any failure of uniform transfer with section weights of mass bounded below yields a nonzero limit vanishing on positive measure, by weak compactness of the weights. Both uniform implications can be summed or integrated since the output per section is bounded and the averaging measures have bounded mass.

We record the spatial multiplier detail for the difference terms in (6). Put $V_{ks}$ equal to the spatial multiplier on $P$ with symbol $b((j-k)/s)$, $b(w)=e^{-w^2}-e^{-4w^2}$. For $s>S$, replacing the difference by $V_{ks}$ costs $O_{B_0}(S^{-4})$ in total squared norm, by spatial orthogonality and the temporal Fourier multiplier error $O_{B_0}(s^{-2})$. For bounded $s$ the corresponding integrals over $E$ with $V_{ks}$ tend to zero by (7) and Gaussian truncation. Thus
$\sum_{k,s}\mu_k\int_E|V_{ks}|^2\to0$.
The same assertion holds for symbols in a bounded smooth family supported on a fixed compact annulus in $(j-k)/s$. Here and below the family can depend on the grid, $k,s$. Divide the desired symbol by $b$ on the annulus. To justify this additional spatial multiplier, define $Z_{ks}$ by the symbol $e^{w^2/2}b(w)$; the squared norms over $\mathbb R\times\mathbb T$ sum with weights $\mu_k$ to at most a constant since the dyadic sum of squared symbols is bounded. Fix $t$, partition the circle into cells of length comparable to $1/s$, and on a cell of center $z_0$ use as normalization square

$$
N^2=\int_{\mathbb R}\langle y\rangle^{-10}
                         |Z_{ks}(t,z_0+y/s)|^2dy .
$$

Here $\langle y\rangle=(1+y^2)^{1/2}$. The sum of $N^2/s$ over cells is bounded by a fixed multiple of the spatial squared norm. After demodulation and rescaling, $V_{ks}/N$ is the Gaussian smoothing of a function of unit weighted norm on the line using the periodic lift. It is a bounded normal family on compact subsets of the complex plane, with uniform polynomial bounds on the real line. Hence small squared integral on the section of the rescaled cell forces the same after the additional multiplier. For sections of positive limiting size the limit vanishes everywhere and convolution with a uniformly Schwartz kernel preserves convergence on compact sets. For small sections use uniform bounds. Restoring normalization, the error on each cell is at most $\epsilon N^2/s$ plus $C_\epsilon$ times the original measured cost. Summing proves the assertion.

Use a uniformly translated nested dyadic grid of integer cells up to a top size greater than twice the span of all labels. Join the at most two occupied top cells under a common root if needed. Write $J_s(k)$ for the sibling of the size-$s$ interval containing $k$. With $P_C$ the partial sum on $C$, we have

$$
\mathbb E\sum_{k,s}\mu_k\int_E|P_{J_s(k)}|^2\to0.        \tag{8}
$$

For the top join, if present, the two occupied top cells are adjacent and are treated as siblings at that scale. For any fixed $0<\gamma<1/20$, sizes $s<100/\gamma$ follow from (7). At larger sizes smooth the sibling indicator in scaled coordinates at radius $\gamma$ and cut off within $\gamma$ of zero. This is an allowed annulus multiplier. For offset $l=j-k\ne0$ the squared symbol error is bounded and vanishes except within $2\gamma s+2$ of a boundary or at $|l|\le2\gamma s$ when there is a separation. In the latter range one may cut off the smoothed indicator to zero through $2\gamma$ to avoid spurious values, taking the transition through $3\gamma$. The error probability is $O(\gamma)$ by uniform residues for comparable sizes through $s\le4|l|/\gamma$, zero for $s<|l|/4$, and $O(|l|/s)$ for larger sizes. At the top the same separation estimate holds for the join. The offset zero has no error. By spatial orthogonality the total expected integrated squared error is $O(\gamma\log(2/\gamma))$. Let $\gamma\downarrow0$.

For $0<q_0<1$ cut the tree at the first interval on each path with $\mu(C)=\sum_{j\in C}\mu_j\le q_0$, keeping heavy singletons as well. To use (8), take a smooth nonincreasing $h_C=h(\mu(C)/q_0)$ with $h=1$ through one and zero beyond two, $q_0<1/2$. Equivalently use the following smoothed cut sum, making the root's predecessor weight zero,

$$
Y=\sum_C (h_C-h_{\rm parent})|P_C|^2+
                  \sum_j(1-h_{\{j\}})|a_j|^2 .
$$

Each nonroot first coefficient is bounded by $C/q_0$ times the mass of the sibling and each last coefficient by $\mu_j/q_0$. Thus $\mathbb E\int_E Y\to0$ for fixed $q_0$, by (7)–(8). Its diagonal is exactly $X$ and each other coefficient is the common-ancestor weight, bounded by one and zero unless $\mu([i,j])\le2q_0$, using the interval between the labels. Products of distinct labels have spatial frequency $i-j$ and temporal frequency within $2B_0$ of $-(i^2-j^2)$. Their overlap is at most $C_{B_0}$, since fixing a nonzero difference fixes the sum up to bounded ambiguity. Each product has squared norm at most $C_{B_0}\mu_i\mu_j$ by band limitation. Hence uniformly in the grid,

$$
\|Y-X\|_2^2\le C_{B_0}\sum_{i\ne j:\ \mu([i,j])\le2q_0}
                               \mu_i\mu_j\le C'_{B_0}q_0 .
$$

The event has bounded measure, so letting $q_0$ decrease to zero proves (4).

## 3. The common mask at all parents

Use the masses

$$
w(y)=\langle y\rangle^{-20},\quad
 D_k(t,x)=(w*|f_k|^2)(x-2kt),\quad
 m_I=\sum_{k\in I}D_k,\quad D=m_{\rm root},\quad p_j=m_j/m_I .
$$

For $(t,x)$ and the lattice cell containing $x$, transfer its weight to coordinates relative to $x$, writing $g_{t,x}(y)=g(t,a,y+x-a)$. This still has the form (2), supported in $[-1,1]$ with changed phases and a translated smooth factor. Write

$$
L_I(t,x)=\int g_{t,x}(y)|u_I(t,x+y)|^2dy,\qquad N_I=\sum_{j} L_j
$$

where $j$ runs over immediate children. Integrating $L_{\rm root}$ in $x,t$ over the slab gives exactly the left side of (3). On the slab, $0\le L_I,N_I\le C m_I$. Indeed

$$
|u_k(t,x+y)|^2\le C\langle t\rangle^C\langle y\rangle^{20}D_k(t,x),
 \qquad
 \int_{r}^{r+1}|u_I(t,x+y)|^2dy\le
       C\langle t\rangle^C\langle r\rangle^{20}m_I(t,x).            \tag{9}
$$

For the first inequality use smooth reproduction on a site after translation by its velocity and demodulation. Weighted Cauchy–Schwarz suffices since the kernel of the unit-band free multiplier after a smooth cutoff is Schwartz with seminorms growing at most polynomially in time. For the second inequality multiply by a translated bandlimited bump and use bounded overlap. This works for any subset of sites. It also works with individual multipliers having uniformly bounded derivatives to a sufficiently large fixed order on each unit band.

We will prove the simultaneous estimate, for each fixed $c>0$,

$$
\lim_{\epsilon\downarrow0}\sup
      \sum_I\int_{J\times\mathbb R}
       m_I\,1_{\{L_I\le\epsilon m_I,\ N_I\ge c m_I\}}\,dt\,dx=0 .   \tag{10}
$$

The sum runs over all splitting nodes, without exclusions for spatial or temporal overlap. We call the indicated event $A_I$, taking $\epsilon<c/2$, and extend it by the empty event off the slab.

### The source and the mass budget

We recall exactly the two earlier estimates used here. Use the symbolic cubes of [ap-low.md](../partitions/ap-low.md),

$$
H_k=1,\qquad H_I=\sum_{\gamma}\prod_{\sigma\in\{0,1\}^3}
             p_{\gamma(\sigma)}^{1/2}H_{\gamma(\sigma)}^{1/8}
$$

with the sum over all integer affine cubes taking values in the occupied labels. Then $0\le H_I\le1$ and

$$
\sum_I m_I(1-\max p_j)H_I\le C D .                   \tag{11}
$$

Indeed the four even and four odd vertices determine each other, so Cauchy–Schwarz gives $H_I\le(\sum p_j H_j^{1/4})^4\le\sum p_jH_j$. Apply (L2) of that note with exponent one. Also $m_I^4H_I$ is nondecreasing and homogeneous of degree four in all site masses, by the recursive formula.

Use the positive bandlimited polynomial-tail bump $\chi$ in [ap-select.md](../progressions/ap-select.md). Set

$$
e_I(h)=\int\chi(y)e^{-ihy}
           \left(|u_I(t,x+y)|^2-\sum_j|u_j(t,x+y)|^2\right)dy.
$$

From (L4) of [ap-low.md](../partitions/ap-low.md), restricting the time weight to the slab,

$$
\lim_{\delta\downarrow0}\sup
 \sum_I\int_{J\times\mathbb R}1_{\{H_I\le\delta\}}
       m_I^{-3}\|e_I\|_{L^4_h}^4\,dt\,dx=0 .                      \tag{12}
$$

In fact the weight in (L4) is bounded below on this event. These inputs allow all progressions (1), with identical spacings in unrelated parts of the tree if desired.

On $A_I$, $|L_I-N_I|\ge c m_I/2$. By (9) the absolute difference is bounded by $C\sqrt{1-\max p_j}\,m_I$, separating the largest child and all the others. It is also bounded by $C\|e_I\|_{L^4_h}$ by duality, since $\widehat{g_{t,x}/\chi}$ is a sum of translates of a uniformly Schwartz function with coefficient absolute sum bounded by $B$. Thus the part with $H_I\le\delta$ costs $o_{\delta\downarrow0}(1)$ by (12). For the other part we have

$$
H_I>\delta,\qquad 1-\max p_j\ge c_1(c)>0 .         \tag{13}
$$

### Local averaging including the time rotation

Fix a node and a base $(t,x)$, $|t|\le2$, with $m=m_I(t,x)>0$. Use primes for the shifted base

$$
t'=t+\tau/G^2,\qquad x'=x+2v\tau/G^2+z/G,
             \qquad |\tau|\le1,\quad 0\le z\le2\pi .
$$

Each descendant mass is comparable at the two bases with absolute constants, because the argument of its transported weight has changed by $O(1/G+MG/G^2)=O(1)$. Thus if (13) holds at the shifted base, at the original base we have $H_I\ge c_2\delta$ and $1-\max p_j\ge c_2 c_1$ with an absolute $c_2>0$, using homogeneity and the sum of all masses except any one child. Denote this enlarged event at the base by $B_I$.

We claim, uniformly as $G\to\infty$, that a weight $0\le Q(\tau,z,y)\le1$ supported on the indicated rectangle, $|y|\le1$, satisfies, for each $\alpha>0$,

$$
\int Q\sum_j |u_j(t',x'+y)|^2
 \le C\alpha m+C_{\alpha}\int Q|u_I(t',x'+y)|^2+
                            o_{G\to\infty;\alpha}(1)m,            \tag{14}
$$

with integration in $\tau,z,y$. In the frame of $v$, the multiplier taking the wave at $(t,x+y)$ to the shifted point, up to a unimodular factor common to all children, equals

$$
e^{ijz-ij^2\tau}
 e^{-i\tau(2j r/G+r^2/G^2)} e^{izr/G},\qquad
 r=\xi-v-jG,\quad |r|\le b+1.
$$

Omit the last factor and denote the remaining coefficient before the carrier $e^{ijz-ij^2\tau}$ by $A_j(\tau,y)$. The squared error on the rectangle is $O((b/G)^2 m)$ both for the sum and for the sum of individual squared errors. Indeed the error multiplier, after dropping the unit scalar phase, has every required site derivative $O(b/G)$ on the unit bands, by (1), and one uses (9) for each fixed $\tau,z$. The coefficient $A_j$ has temporal Fourier radius bounded absolutely by (1), and

$$
\int_{-1}^1 \sum_j|A_j(\tau,y)|^2dy
                     \le C\langle\tau\rangle^C m
$$

for all real $\tau$, by the same multiplier argument, now allowing polynomial growth of the derivatives. Multiply each $A_j$ by a fixed bandlimited Schwartz function of $\tau$ with modulus at least one on $[-1,1]$. The resulting coefficients have total squared time norm integrated in $y$ bounded by $C m$. Apply (4) at each $y$ with the weight $Q$ divided by the squared modulus of this function on the rectangle. Integration and reinstatement of the omitted phase prove (14), since $b/G\to0$. This proof permits a different weight at every shifted base.

Apply (14) to $Q=1_{A_I\cap\{H_I>\delta\}}(t',x')g_{t',x'}(y)$, extending the weight by zero off the slab. On this event $N_I(t',x')\ge c m_I(t',x')$ and $L_I(t',x')\le\epsilon m_I(t',x')$. Consequently

$$
\int 1_{A_I\cap\{H_I>\delta\}}(t',x')m_I(t',x')\,d\tau\,dz
 \ \le C_c(\alpha+C_\alpha\epsilon+o_{G\to\infty;\alpha}(1))
                        m_I(t,x)1_{B_I}(t,x).                      \tag{15}
$$

The additional indicator on the right is valid since the left vanishes off that event. Each individual base translation preserves Lebesgue measure on spacetime and shifted events are covered from $|t|\le2$. Integrate (15), divide by the fixed rectangle measure, and sum. By (11) the sum of the right-hand masses is bounded by $C_{c,\delta}$ after integration. This deduction does not use independence, disjointness or a common grid for the shifts of different nodes.

For any fixed bound on $G$, the events $A_I$ are empty for $\epsilon$ sufficiently small. Indeed by (1) the whole node has bounded span and finitely many possible integer supports relative to an occupied site. After a common modulation and normalization by $\sqrt m$, each child has a fixed compact spectral bound, and (9) supplies a polynomial growth bound. Smooth reproduction makes these normal families on compact complex sets. Any failure gives a limit sum vanishing on a set of positive measure by $L_I/m\to0$ and (2), hence identically zero. The disjoint spectral supports of children imply each is zero, contradicting $N_I/m\ge c$. With fixed $\delta,\alpha$, take the lower threshold on $G$ large, then take $\epsilon$ small enough to handle the remaining bounded values and the term in (15). Let $\alpha\downarrow0$, then $\delta\downarrow0$. This proves (10).

## 4. Separating the relevant scales

Suppose (3) fails on a sequence. Use probability measure $D(t,x)\,dt\,dx/\int w$ on the slab. In this measure $L_{\rm root}/D\to0$ in probability. Also

$$
Z=\frac{1}{D}\sum_k\int_{-1}^1 |u_k(t,x+y)|^2dy
$$

has mean $2/\int w$ and is uniformly bounded by (9). Thus $Z\ge c_3>0$ on an event of probability at least $c_4>0$. For each integer $r\ge1$ use (10) with $c=1/r$ to fix $\epsilon_r>0$ so that

$$
\Pr\left\{\sum_I (m_I/D)\,1_{\{L_I\le\epsilon_r m_I,\ N_I\ge m_I/r\}}>1/r\right\}
                              \le c_4\,2^{-r-2}.
$$

Choose a sequence of points with $Z\ge c_3$, $L_{\rm root}/D\to0$ and none of these bad events for any $r$. At each such point normalize all fields by $\sqrt D$ and all masses by $D$, reusing notation so that $m_{\rm root}=1$. Now for **every** sequence $\mathcal P$ of disjoint parent selections,

$$
\sum_{I\in\mathcal P}L_I\to0
         \quad\Longrightarrow\quad \sum_{I\in\mathcal P}N_I\to0.  \tag{16}
$$

Indeed for fixed $r$ the last sum is at most
$(C/\epsilon_r)\sum_{\mathcal P} L_I+(1+C)/r$
by (9), the choice of points and disjointness of the site sets. Let $r$ increase after taking the sequence limit. This simultaneous property is needed because the selected parents can depend on the common mask.

Retain the coordinate $y$ at the chosen points and write $g_n$ for the resulting weights, with parameters as in (2) after recentering. Extract a subsequence on which the smooth factors converge smoothly, each coefficient converges and each frequency $\xi_{\nu,n}=\nu\cdot\lambda_n$ has a finite limit or diverges in absolute value. For all pairs of diverging sequences make their absolute ratios converge in $[0,\infty]$. The equivalence relation of finite nonzero limiting ratio among divergent frequencies has at most $d$ classes. Indeed representatives in strictly increasing order of magnitude are linearly independent as vectors $\nu$ over the reals, since the largest nonzero term in a putative relation dominates. The series of the finite-limit terms of $g_n$ converges uniformly to a continuous function $g^0$, by the common coefficient tails. The divergent terms vanish weakly against every integrable test. In particular $g^0\ge0$ and $\int g^0\ge\eta$.

Trim the label range at every split to its extreme occupied labels, adjusting $v$. Then ${\rm diam}(I)\asymp M_I G_I$ and, for any strictly higher splitting ancestor $P$,

$$
G_P\ge c A\,{\rm diam}(I)^2.                          \tag{17}
$$

In particular the $G_I$'s grow at least geometrically moving up a path. The spatial Fourier support of the cross term $e_I$ is contained in

$$
G_I/2\le |h|\le 2M_I G_I ,
$$

by (1) and the support of $\widehat\chi$. Also $\|e_I\|_\infty\le C m_I$ by (9). Hence if $|\xi|\notin[G_I/4,4M_I G_I]$, testing the new cross term in physical space against $\phi_n(y)e^{i\xi y}$ costs

$$
C_N m_I(1+G_I+|\xi|)^{-N}                      \tag{18}
$$

for any fixed $N$, by the uniform Schwartz decay of $\widehat{\phi_n/\chi}$ and integration over the support. The corresponding single-site estimate is $C_N m_k(1+|\xi|)^{-N}$.

For a fixed finite cutoff in $|\nu|$, mark a splitting node if one of the retained divergent frequencies falls in its enlarged band $[G_I/4,4M_I G_I]$ in absolute value. The minimum marked $G_I$ tends to infinity since $M_I\le G_I$. On any path two distinct marked nodes cannot be witnessed by members of the same class for all sufficiently large $n$, uniformly on the tree. Indeed by (17) the ratio between any frequency in the higher band and any in the lower band tends uniformly to infinity as the smaller $G_I$ grows. Within the fixed finite list every ratio for a common class is bounded. Thus at most $d$ marked nodes occur on each path. By a slow diagonal choice of cutoffs tending to infinity we retain both conclusions, the minimum over an empty collection taken as infinity.

Start with the root cut. Within each subtree containing a marked node, split unmarked nodes until reaching the first marked ones, leaving intact every branch with no marked descendant. A cut here is a partition of the leaves into disjoint tree nodes. The aggregate measured energy of the cut changes by $o(1)$ in this operation. In fact for each fixed harmonic the absolute costs in (18) apply at all the processed nodes for large $n$, since their spacings tend uniformly to infinity and every fixed divergent harmonic is eventually retained. Summation is bounded by the maximum of the sum of inverse powers of the spacings along one path, using $m_I=\sum_{k\in I}m_k$ and $\sum m_k=1$. By (17) this tends to zero. For the harmonic tail compare the two endpoint cuts directly. By (9) their total tested masses are bounded, so the tail costs $O(\omega(N))$ for a fixed cutoff $N$, with no factor counting nodes. Let $N\to\infty$.

The measured sum on the new cut therefore tends to zero. Split all first marked nodes simultaneously. Their aggregate children still have vanishing measurement by (16) and positivity. Continue alternating the two operations. After at most $d$ such rounds all marked nodes have been split, and the resulting terminal cut $\mathcal C$ has $\sum_{\mathcal C}L_I\to0$. The argument did not count distinct spacings over different paths.

In the tested sum on $\mathcal C$ the divergent harmonics may now be discarded. For any fixed divergent harmonic, expand all the way to the leaves. The costs in (18) apply at every remaining split, and their sum tends to zero since

$$
\sup_{\rm paths}\sum_{I\ {\rm on\ path}}
                    (1+G_I+|\xi_{\nu,n}|)^{-2}
       \le C(1+|\xi_{\nu,n}|)^{-1}
$$

by geometric growth. The sum of single-site costs also tends to zero. Again discard the tail by testing only the endpoint cut. The bounded-frequency part converges uniformly to $g^0$; by (9) we conclude

$$
\int_{K}\sum_{I\in\mathcal C}|u_I(t,x+y)|^2dy\to0    \tag{19}
$$

on some fixed nonempty open subinterval $K\subset(-1,1)$ on which $g^0$ is bounded below by a positive constant.

## 5. A spatial uniqueness argument for the terminal cut

We prove that (19) contradicts $Z\ge c_3$ even if the cut and all the sites vary. Put $U_k(y)=u_k(t,x+y)$ in the normalized coordinates, and similarly for the other nodes. Choose a random site $k$ with probabilities $m_k$. With probability bounded below we have
$\int_{-1}^1 |U_k|^2/m_k\ge c_5>0$
by (9) and $Z\ge c_3$. Also

$$
\mathbb E\sum_j \langle j-k\rangle^{-2}m_j/m_k
                       \le\sum_{l\in\mathbb Z}\langle l\rangle^{-2}.
$$

Thus we can simultaneously bound this sum by a fixed constant with probability still bounded below. Denote the cut member containing $k$ by $C(k)$. For any $\psi\in C_c^\infty(K)$, Fourier series Bessel gives

$$
\mathbb E\left|\int \psi(y)e^{-iky}
                           U_{C(k)}(y)/\sqrt{m_k}\,dy\right|^2
    \le C_\psi\sum_{\mathcal C}\int_K|U_I|^2\longrightarrow0 .
$$

Indeed the probabilities cancel the denominators and one applies Bessel separately to each member. Selecting sites by a slow diagonal argument on a countable dense test family gives the preceding two mass bounds and vanishing of these pairings for every test in the family.

Translate the modes by $-k$. At offset $l=j-k$ in the selected cut member the normalized individual summand after common modulation is $e^{ily}v_{n,l}(y)$, where

$$
{\rm supp}\,\widehat v_{n,l}\subset[-1,1],\qquad
         |v_{n,l}(y)|\le C\langle l\rangle\langle y\rangle^{10}.
$$

The latter bound follows from the selected mass sum and (9). Pass to a subsequence on which the set of offsets stabilizes in each fixed integer window, with limiting set $\Lambda$ containing zero. By compact spectral support and smooth reproduction pass to locally uniform limits $v_l$ for every fixed offset. The central limit $v_0$ is nonzero. The bounds also imply

$$
V=\sum_{l\in\Lambda}e^{ily}v_l(y)=0\quad\text{on }K
                                                                  \tag{20}
$$

as distributions. Indeed $\widehat v_{n,l}$ on $[-1,1]$ has a fixed distribution seminorm bound $C\langle l\rangle$, by integrating against inverse Fourier transforms, with a fixed cutoff supported in $[-2,2]$ and finitely many derivatives. The modulated terms therefore pair summably with Schwartz tests, uniformly in $n$, and the dense family suffices. The central Fourier band remains disjoint from every other band.

A finite $\Lambda$ is impossible by entire uniqueness. An infinite $\Lambda$ has radii $R\to\infty$ with

$$
\Lambda\cap\{l:R<|l|<c_6 R^2\}=\varnothing .      \tag{21}
$$

To see this, fix $l\ne0$ in the limit. Take the least common ancestor of $0,l$ in the approximating cut members. Its spacing is at most $2|l|$; since $M\le G$ its diameter is bounded in terms of $l$. Pass to an infinite subsequence with this integer diameter equal to $R\ge |l|$. Every offset within that ancestor has modulus at most $R$, and every offset outside it has modulus at least $c_6 R^2$ by (17) and separation across children. This passes to the stabilized limit. Take arbitrarily large $l$.

Here are details proving uniqueness from (21). Choose a smooth compactly supported bump $\varphi$ in $K$, positive on some closed subinterval of positive length, with

$$
|\partial_\xi^a\widehat\varphi(\xi)|
                              \le C_a e^{-c_a|\xi|^{2/3}}
$$

for every fixed $a$. One may use a product of two translates and reflections of $e^{-1/y^2}1_{\{y>0\}}$. Cauchy's estimate on complex circles of radius a small constant times the distance to the endpoint bounds its derivatives on a bounded interval by $C^{p+1}(p!)^{3/2}$, optimizing $r^{-p}e^{-c/r^2}$. This bound persists for the product and polynomial factors, giving the displayed decay by repeated integration by parts with $p$ a small constant times $|\xi|^{2/3}$.

Let $V_R$ be the sum through $|l|\le R$. Each term in $\widehat{\varphi V}$ is bounded by $C\langle l\rangle e^{-c|\xi-l|^{2/3}}$ by the distribution seminorm above. For $|\xi|\le c_6R^2/2$ use (20) and sum the opposite tail starting at $c_6R^2$. Beyond this frequency use the central terms themselves. Thus

$$
\|\widehat{\varphi V_R}\|_1
                                      \le C e^{-c'R^{4/3}} .
$$

Fourier inversion gives the same bound for $V_R$ on the closed subinterval after changing constants. On any fixed real compact interval its $p$-th derivative is bounded by
$C R^2(1+p)^C(R+2)^p$
by the same distribution seminorm applied to $(i(l+\xi))^p e^{i(l+\xi)y}$ with fixed cutoff. Interpolate at $N=\lceil R^{7/6}\rceil$ equally spaced nodes of the closed subinterval. The Lagrange coefficient absolute sum on any fixed larger interval is at most $(C N)^N$, while the remainder is bounded by
$C R^2(1+N)^C(C(R+2))^N/N!$
by the real interpolation estimate applied to real and imaginary parts. Both errors tend to zero. Thus $V_R\to0$ on every compact set, whereas $V_R\to V$ distributionally and its central band is nonzero. This contradiction proves (3).

The argument bounds the same measured quantity throughout. Exceptional time choices at different nodes enter the summed bad events in (10); the subsequent reduction uses the bounded number of divergent frequency scales of the one mask at the selected point. Neither part supplies such a bound for unrestricted rearrangement of each spatial cell.

[Detector guide](README.md)
