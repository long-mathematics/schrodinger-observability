# Coherent packet sums with a fixed number of lattice directions

28 December 2026. AI-generated working proof. The general thickness problem remains open. No external audit or claim of priority is implied.

This extends [the one-index result](theta-sums.md) to arbitrary fixed lattice dimension. The packets can have incommensurable steps in position and frequency and a coupled quadratic phase in the indices. A bound on the number of terms retained in a Fourier or packet truncation is unnecessary.

## Statement

Use $U(t)=e^{it\partial_x^2/(4\pi)}$, $e(y)=\exp(2\pi i y)$. One component is

$$
 f(x)=\sum_{n\in\mathbb Z^g} P(x,n)
  \exp\!\left(\pi i(Ax^2+2x C^T n+n^T\tau n)+2\pi i(Bx+D^T n)\right),
 \qquad
 \Im\begin{pmatrix}A&C^T\\C&\tau\end{pmatrix}>0, \quad \tau=\tau^T.   \tag{1}
$$

The coefficients are complex. Bound the total degree of the polynomial $P$ by $d$. Take any sum of at most $k$ such components with $g\le G$, and denote the sum by $f$ with $\|f\|_2=1$. Only the combined norm is prescribed. For every fixed bounded time interval $J$, along any sequence of such sums and measurable events $E\subset J\times\mathbb R$, with $G,k,d$ fixed,

$$
 \boxed{\displaystyle
 \int_E |U(t)f(x)|^2\,dx\,dt\to0
 \quad\Longrightarrow\quad
 \int_J \sup_{|h|\le1}\int_{E_t}|U(t)f(x+h)|^2\,dx\,dt\to0.}           \tag{2}
$$

Translation continuity permits a countable dense supremum here. In particular [the sufficient condition (V)](README.md) and observation from arbitrary moving thick detectors hold for these data. For coverage at length two average the shifted measurement in $h$. At each time it is at least the coverage fraction, by Fubini and unitarity. Other fixed lengths and time conventions follow by scaling.

We give the proof in three steps. The [time reduction](theta-reduction.md) bounds the rate of variation of the real Gaussian factors in the appropriate coordinates. A finite decomposition of integer moves then gives compact analytic parameter sets even when some theta parameters diverge. Finally the [analytic curve argument](analytic-curves.md) handles cancellations without individual norm controls. The two external inputs used in those notes are the nondivergence estimate of [Kleinbock and Margulis](https://arxiv.org/pdf/math/9810036v1#page=14) and the one-parameter equidistribution theorem of [Green and Tao](https://arxiv.org/pdf/0709.3562v6#page=13).

## Spatial form at the selected times

The quadratic data propagate by (1) of the [time reduction](theta-reduction.md) by integrating the Gaussian in $x$ for each $n$, as in [the scalar formula](theta-line.md). The changes of theta coordinates there preserve the class (1) at a fixed time. For real integral symmetric additions to $\tau$ compensate half the diagonal in the linear phase, using parity. For an inversion apply Gaussian Poisson summation in that coordinate, changing $z$ to $-1/z$ and a linear argument $\xi$ to $\xi/z$ with factor $(-iz)^{-1/2}\exp(-\pi i\xi^2/z)$. The other variables enter $\xi$ affinely. This gives (2) of the time reduction. Generate the polynomial weights by differentiating in $B,D$. The new linear data are affine in the old, the scalar is a constant times an exponential quadratic in them, and the quadratic data are independent of them. Thus each derivative costs at most one degree. The formulas apply with arbitrary linear data by Gaussian convergence, including differentiation on compact neighborhoods and summation in $L^2$. Translation in $x$ preserves the class with unchanged quadratic data.

Fix a positive time loss $\sigma$. Apply (10) of the time reduction separately to each component with loss below $\sigma/k$. At every remaining time use the resulting coordinates. We prove a uniform spatial inequality for sums $F$ satisfying those bounds, with any allowed choice of blocks and with arbitrary linear terms. For every measurable $A_0\subset[-1,1]$ and $\epsilon>0$ the claim is

$$
 \sup_{|h|\le1}\int_{A_0}|F(x+h)|^2\,dx
       \le\epsilon\int_{-4}^4 |F(x)|^2\,dx+
                    K_\epsilon\int_{A_0}|F(x)|^2\,dx,                \tag{3}
$$

where $K_\epsilon$ may also depend on $G,k,d,J,\sigma$.

Write $n=(m,l)$ in the two blocks with $m\in\mathbb Z^r$. Put $Y=\Im\tau$, $U=Y_{22}$, $S=Y_{11}-Y_{12}U^{-1}Y_{21}$ and $v=\Im C$. In this subsection $U$ without a time argument is a matrix. Define real affine $u_0,b_0$ and real matrices $L,N$ by

$$
 C_2 x+D_2=b_0(x)+\tau_{22}u_0(x),\qquad \tau_{21}=N+\tau_{22}L .
$$

Thus $L=U^{-1}Y_{21}$, and both $L,N$ are bounded by the coordinate estimates. Neither $u_0$ nor $b_0$ needs bounded coefficients. Set $u=u_0(x)+Lm$, $b=b_0(x)+Nm$. For a multi-index $\alpha$ let

$$
 H_\alpha(u,b,w;\tau_{22})=
 e(w)\sum_{l\in\mathbb Z^{g-r}}(l+u)^\alpha
         \exp\!\left(\pi i(l+u)^T\tau_{22}(l+u)+2\pi i l^T b\right).
$$

This is real analytic on a compact Heisenberg quotient with the right integer lattice and law
$(u,b,w)(u',b',w')=(u+u',b+b',w+w'+b^T u')$.
Indeed an integral shift $u'$ contributes $e(-b^Tu')$ in the sum and this cancels the change of the last coordinate. For an empty tail take $H_0=1$.

Expand $P$ in $x,m,l+u$ and complete the tail square. The factor outside the tail sum is the original exponential at $l=0$ times $\exp(-\pi i u^T\tau_{22}u)$. To make the tail evaluation a left translate on the quotient, write

$$
       (u,b,(Nm)^T u_0(x))=(Lm,Nm,0)\,(u_0(x),b_0(x),0).
$$

Subtract $(Nm)^Tu_0(x)$ in the remaining phase in cycles. This is linear in $m$ with affine dependence on $x$. We obtain a bounded number of terms of the form

$$
\begin{aligned}
 c_* x^j\sum_{m\in\mathbb Z^r} m^\gamma\,
 &\exp\!\left[-\pi(m-\beta)^T S(m-\beta)+(\lambda+m^T\mu)x-a x^2\right]\\
 {}\cdot &e\!\left(V(x)+m^T W(x)+m^T T m\right)
 H_\alpha\!\left((Lm,Nm,0)\,p(x)\,;\tau_{22}\right),                 \tag{4}
\end{aligned}
$$

where $p(x)=(u_0(x),b_0(x),0)$ in the quotient. Here $V,W$ are real polynomials of degrees at most two and one, respectively. Reduce the entries of the real matrix $T$ modulo integers. The complex $c_*$ and real $\lambda$ are unrestricted. Comparing real parts gives

$$
 \begin{aligned}
 a&=\pi(\Im A-v_2^TU^{-1}v_2),&
 \mu&=-2\pi(v_1-Y_{12}U^{-1}v_2),\\
 \beta&=-S^{-1}(\Im D_1-Y_{12}U^{-1}\Im D_2),&
 0<a&\le C,\qquad \mu^TS^{-1}\mu\le 4\pi a.
 \end{aligned}                                                       \tag{5}
$$

The last inequality is the positive Schur complement after eliminating the tail. In particular it bounds the motion of the center in the metric $S$. We may reindex the first block **before** this expansion by an integer nearest to $\beta$ in that metric, making zero a nearest point. This shifts the linear data and polynomial only. The powers in (4) always have fixed degree bounds.

In the estimates below take $M_1\le\cdots\le M_r$ from (9)–(10) of the time reduction, $D_M=\operatorname{diag}(M_i)$. The nearest-point condition gives $|(S\beta)_i|\le S_{ii}/2$ by comparison with $\pm e_i$. Since $D_M^{-1}S$ has bounded entries and determinant bounded below, its inverse is bounded. Thus $|\beta|\le C$, uniformly even for widely differing scales. The same argument bounds the displacement from any real center to any nearest lattice point.

## Compact parameters for a diverging quadratic form

We give the details for $r>0$. Work along any sequence of matrices $S$ as above, allowing subsequences. Put $R=\pi S$. We first claim there are a fixed finite list of nonzero integral vectors $v_i$ including all coordinate vectors and a representation

$$
                    R=\sum_i a_i v_i v_i^T,\qquad a_i\ge0,            \tag{6}
$$

with the coefficients on the coordinate vectors bounded below by a fixed positive number.

Reserve a sufficiently small fixed positive multiple of the identity. The remainder is still bounded above and below by positive multiples of $D_M$ and satisfies the entry estimates of (9) there. Pass to a subsequence on which every ratio of successive scales has a limit in $[1,\infty]$. Partition the coordinates into consecutive groups of comparable scales, separated by ratios tending to infinity. We decompose the remainder into matrices supported on successive tails of these groups.

For the first group, divide by its least scale. Its diagonal block $B$ stays in a compact positive range and the cross block $D$ is bounded by the entry estimates. Take as the first summand, in these rescaled coordinates,

$$
                 \begin{pmatrix}B&D\\D^T&K I\end{pmatrix}
$$

with sufficiently large fixed $K$. These matrices range over a compact subset of the positive definite cone by the Schur complement. Undo the scale and subtract. The remaining tail has changed by a diagonal correction negligible compared to its least scale, and retains the estimates with modified constants. Iterate with each tail, using the full final block at the last step. Discarding finitely many indices is harmless.

Any compact subset in the open positive definite cone in fixed dimension lies in the convex hull of finitely many rational positive definite matrices. Cover it by interiors of small coordinate boxes with rational vertices inside the cone. Each vertex has a decomposition into rational rank-one terms with positive coefficients by triangular elimination with diagonal pivots. Clear vector denominators into the coefficients, embed the tails by zero extension and restore the reserved identity. This proves (6).

Now let $Q(n)=n^T R n+\xi^T n$ have $Q(n)\ge0$ for all $n\in\mathbb Z^r$. The real linear coefficient $\xi$ can be arbitrary subject to this condition. There is a fixed finite set $\mathcal D$ of nonzero integer moves such that every $n$ has a decomposition $n=\sum_{s=1}^q d_s$ into these moves, with no cancellation in any of the scalar sums $v_i^T n=\sum_s v_i^T d_s$. Indeed embed the integer lattice by the list of $v_i^T$. In each closed sign orthant take the coordinatewise minimal nonzero absolute images. There are finitely many, since any infinite sequence of distinct nonnegative integer vectors has a nondecreasing subsequence in all coordinates by successive extractions. Subtract a dominated minimal image and repeat. Coordinates themselves occur in the list, so $q\le |n|_1$. Fix a decomposition once for each $n$, with the empty one for zero.

For each index define
$$
  \Delta_i(n)=(v_i^Tn)^2-\sum_s(v_i^T d_s)^2\in\mathbb Z_{\ge0}.
$$

They are nonnegative by the sign rule. Consequently

$$
   \exp(-Q(n))=\prod_s b_{d_s}\prod_i z_i^{\Delta_i(n)},\qquad
    b_d=\exp(-Q(d)),\quad z_i=\exp(-a_i).                            \tag{7}
$$

This representation by monomials allows coordinates on the closed parameter intervals $[0,1]$, with the $z_i$ for coordinate vectors restricted to $[0,\theta]$ for one $\theta<1$. On a fixed small complex neighborhood of this box the monomials obey a bound

$$
                         C\exp(-c|n|^2+C|n|).                         \tag{8}
$$

Indeed the sum of the coordinate exponents is $|n|^2-\sum_s|d_s|^2\ge |n|^2-C|n|$, while the sum of all exponents is $O(|n|^2+|n|)$. Choose the neighborhood small compared with $1-\theta$ and the constants of this finite list. This proves (8) with the variables independent, including near vanishing parameters. It is important to keep the exact identities (7) even when two different packet components nearly cancel.

## The analytic test

If (3) fails, take a sequence normalized by $\int_I |F|^2=1$ on $I=[-4,4]$ with the rightmost measurement tending to zero and the left side bounded below. A zero outer norm already gives zero on the left. Pass to a subsequence fixing all dimensions and term counts and use the preceding decompositions.

Combine the Heisenberg curves $p(x)$ in (4) with torus curves for the phases $V,W$. The [curve lemma](analytic-curves.md) applies since their logarithms have degree at most two with central quadratic term. Thus on a further subsequence indexed by $j'$ the curves are $b_{j'}(x)z_{j'}(x)$ in the product quotient, with bounded polynomial coefficients in $b_{j'}$ and joint convergence of $(x,z_{j'}(x))$ to the product of normalized length with Haar measure on a fixed compact connected quotient $K$. Use an independent $z\in K$ in place of $z_{j'}(x)$.

Use the slope encoding at the end of [the analytic test](analytic-curves.md) on the finite list of all $\lambda$ and the coordinates of all $\mu$. Write any such slope $s$ as $s^{\mathrm f}+s^{\mathrm b}$, with $s^{\mathrm f}=h_s\cdot\Lambda_{j'}$ for a fixed integer vector $h_s$ and $s^{\mathrm b}$ bounded. Every nonzero fixed integer combination of the entries of $\Lambda_{j'}$ diverges in absolute value. For a pivot $y\in I$ replace each $\exp(s x)$ in (4) by

$$
                  \exp(s^{\mathrm f}y+s^{\mathrm b}x)\,
                                      e(h_s\cdot\omega),
$$

using the corresponding integer powers for the $\mu$ factors. As in [the one-index proof](theta-sums.md), grouping terms by their Fourier indices in $\omega$ gives exactly (3) of the analytic test. The remaining task is to verify compact analyticity in its independent variables $(x,z,\omega)$ up to a scalar uniformly over the pivots.

For each term the positive weights indexed by $m$ at a pivot are
$$
 w_m=\exp\!\left[-\pi(m-\beta)^TS(m-\beta)+m^T\mu^{\mathrm f}y\right].
$$
Choose a maximizer $m_0$. This is an $S$-nearest integer to $\beta+S^{-1}\mu^{\mathrm f} y/(2\pi)$. Since $S$ is bounded below, (5) and boundedness of the remainder $\mu^{\mathrm b}$ give $|S^{-1}\mu^{\mathrm f}|\le C$. The nearest-point bound above gives only finitely many choices of $m_0$. With $m=m_0+n$, the ratios $w_{m_0+n}/w_{m_0}$ have form $\exp(-Q(n))$ in (7), by maximality. When $r=0$ use a single weight one.

All parameters remaining after extracting $c_* w_{m_0}\exp(\lambda^{\mathrm f}y)$ are bounded in fixed finite-dimensional spaces, using (7) for the ratios. Divide all extracted scalars by their largest modulus, setting aside any identically zero list. The resulting sum is a compact analytic family. We detail the convergence in complex neighborhoods since the translations by $m$ in (4) may be large.

Use finitely many bounded real analytic coordinate lifts of $z$ on $K$. For real variables and parameters, the arguments of the translated $H_\alpha$ in those lifts have size $O(1+|m|)$. At complex distance $\eta$ from the real parameter sets and real charts, their imaginary parts are $O(\eta(1+|m|))$ by the group law. Write $u=u_R+i u_I$ and likewise for $b,w$ at these complex values. The real part of the Gaussian exponent including the character is bounded above by

$$
             -c|l+u_R|^2+C\eta(1+|m|^2).
$$

Indeed $\Im\tau_{22}$ stays uniformly positive, and the errors are bounded by constants times $|u_I|^2+|l+u_R||u_I|+|l||\Im b|+|\Im w|$, absorbed by the negative quadratic and the stated error. One may use complex entries of $\tau_{22}$ close to its real-parameter range, which is a compact subset of Siegel space. The centered Gaussian sums times the polynomial factors thus cost at most a fixed polynomial in $1+|m|$ times $\exp(C\eta(1+|m|^2))$. The $T$ phase costs at most another $\exp(C\eta|m|^2)$, and all other factors at most a fixed polynomial times $\exp(C(1+|m|))$. Taking $\eta$ small, (8) gives normal convergence on common neighborhoods. The descent identities hold first on real charts and then by analytic continuation. Only finitely many index shifts and parameter families are involved. This proves compact analyticity, with no lower bound assumed for the norm of the sum in these parameters.

The [local test, (4)–(5)](analytic-curves.md) now contradicts the assumed sequence violating (3). Tile by translates of $[-1,1)$, apply (3) at each retained time and sum the outer intervals with bounded overlap. With the global norm one, the limit superior of the right-hand quantity in (2) is at most $\sigma+C\epsilon$. First send $\epsilon$ to zero at fixed $\sigma$, then $\sigma$ to zero. This proves (2).

## What varying the dimension would imply

Even a single component with $P$ constant can approximate arbitrary finite sums of equal-width Gaussians with arbitrary modulation and complex amplitudes if $g$ is allowed to grow. To see this take a common factor $\exp(-\pi x^2)$, real $C_i$ the desired frequencies, and for nonzero amplitudes $b_i$ use weights

$$
       \exp\!\left[-H\left(\sum_i n_i(n_i-1)
                           +(\sum_i n_i-1)^2\right)
                       +\sum_i n_i\log b_i\right],\qquad H>0.
$$

Choose any logarithms. These are linear and quadratic data of (1) times a scalar, with positive definite imaginary quadratic part. The integer penalty in parentheses is nonnegative and vanishes precisely on the coordinate vectors. Dominated convergence in $L^2$ as $H\to\infty$ follows by absolute summation at $H=1$ and gives the desired modulated sum. Those sums are dense since orthogonality to every modulation forces the Fourier transform of the product with the Gaussian to vanish.

Thus a version of (2) uniform over all dimensions even for one unweighted component would give that same conclusion for arbitrary line data by approximation and unitarity. The proof here depends on the dimension in the time estimate, the finite lists in (6)–(7) and the analytic test. Density alone gives no such uniformity.

[Finite checks](../../../checks/plane-line/check_theta_rank.py) cover several identities and estimates in the proof. They do not establish the uniform implications.
