# A fixed number of coherent Gaussian packet sums

28 December 2026. AI-generated working proof. The full thickness problem remains open. No external audit or claim of priority is implied.

In [the single-series proof](theta-line.md) the squared modulus is comparable to a positive Gaussian sum times a distance factor. Taking several waves with unrelated parameters and **adding before squaring** can invalidate such a comparison through cancellation. Here we give a qualitative result allowing arbitrarily severe cancellation. The number of components and a polynomial degree are fixed. There is no bound on the number of packets within a component.

## Statement

Use $U(t)=e^{it\partial_x^2/(4\pi)}$, $e(y)=\exp(2\pi i y)$. One component is

$$
 f(x)=\sum_{n\in\mathbb Z} P(x,n)
  \exp\!\left(\pi i(Ax^2+2Cxn+\tau n^2)+2\pi i(Bx+Dn)\right) ,          \tag{1}
$$

with arbitrary complex coefficients, $\Im A>0$, $(\Im A)(\Im\tau)>(\Im C)^2$, and $P$ a complex polynomial of total degree at most $d$. Let $f$ now be any sum of at most $k$ such components with $\|f\|_2=1$. Only the total norm is prescribed. On any fixed bounded time interval $J$, for arbitrary measurable events $E\subset J\times\mathbb R$ and sequences with $k,d$ fixed,

$$
 \int_E |U(t)f(x)|^2\,dx\,dt\to0
 \quad\Longrightarrow\quad
 \int_J \sup_{|h|\le1}\int_{E_t}|U(t)f(x+h)|^2\,dx\,dt\to0.           \tag{2}
$$

The supremum is measurable by spatial translation continuity. Thus [the estimate (V)](README.md) holds in this class, and so does observation from moving thick detectors at every fixed duration and coverage. Other shift radii and the usual time convention follow by scaling. The conclusion is uniform even when the sum of the norms of the components is unbounded. The argument does not supply the $1/s$ rate of the single-series result.

### Reductions at good times

The laws (3) and (4) of [the single-series proof](theta-line.md) apply to (1) with the same quadratic data and with another polynomial of total degree at most $d$. For example generate $x^a n^b$ by taking $a,b$ derivatives in $B,D$ before applying the formulas. The new linear terms are affine in these two variables, the scalar factor is an exponential of a polynomial of degree at most two times a constant, and the quadratic data are independent of them. Induction gives the degree bound. Differentiation on compact parameter neighborhoods is justified by the positive imaginary part. This works for both the free evolution and modular transformations. At a fixed time translating the spatial variable also preserves the class.

Fix $s\ge1$. Discard the union of the time sets in (7) of the single-series proof for the at most $k$ components. The union costs $O(k(1+|J|)/s)$ in length. For each remaining time choose the representation (6) there separately for each component. In the new quadratic parameters, putting $Y=\Im\tau$, we have

$$
 Y\ge\sqrt3/2,\qquad
 0<\Im A-\frac{(\Im C)^2}{Y}\le s,\qquad
                 Y\le s\quad\text{or}\quad \Im A\le s.                \tag{3}
$$

These bounds are independent of the linear phases and polynomial factors, also after any spatial translation. In the rest of the proof $F$ denotes a spatial sum at one time satisfying (3).

## Local estimate

For every $\epsilon>0$ there is a finite $C_{\epsilon,k,d,s}$ such that for all measurable $A_0\subset[-1,1]$,

$$
 \sup_{|h|\le1}\int_{A_0}|F(x+h)|^2dx
 \le \epsilon\int_{-4}^4|F(x)|^2dx+
               C_{\epsilon,k,d,s}\int_{A_0}|F(x)|^2dx .               \tag{4}
$$

If it failed, take a sequence normalized to have squared integral one on $I=[-4,4]$ with the last measurement tending to zero and the left side bounded below. The zero-norm case is immediate. We verify the [local test for analytic curves](analytic-curves.md), whose proof uses the one-parameter quantitative Leibman theorem of [Green and Tao](https://arxiv.org/pdf/0709.3562v6#page=13). Pass to a subsequence so that each component has either bounded $Y$ or $Y\to\infty$.

### Bounded $Y$

Write $Cx+D=b(x)+\tau u(x)$ with $u,b$ real affine. For each integer $j$ from zero through $d$ define

$$
 H_j(u,b,v;\tau)= e(v)
   \sum_{n\in\mathbb Z} (n+u)^j
              \exp\!\left(\pi i\tau(n+u)^2+2\pi i n b\right).
$$

This is a real analytic function on the compact Heisenberg quotient of [the curve lemma](analytic-curves.md) with scalar $u,b,v$. Indeed replacing $u$ by $u+1$ in the series alone multiplies it by $e(-b)$, compensated by $v\mapsto v+b$ under right multiplication by the corresponding lattice element. The other two lattice generators are immediate. Translating $\tau$ by an integer if needed as in the modular formula, take $|\Re\tau|\le1/2$. The $H_j$ therefore form a compact analytic family for the bounded range of $Y$. In local charts this follows by normal convergence in a complex neighborhood.

Expand $P(x,n)$ in powers of $n+u(x)$. Its coefficients are polynomials in $x$ of bounded degree. Completing the complex square gives a finite sum of terms of the form

$$
              c\,\exp(\lambda x-a x^2)x^l
                         H_j(u(x),b(x),v(x);\tau),                     \tag{5}
$$

where $c$ is complex, $\lambda$ real, $0<a\le\pi s$ and $v$ a real polynomial of degree at most two. Indeed the exponential outside the series comes from
$\pi i(Ax^2+2Bx-\tau u(x)^2)$. Its quadratic real coefficient is $-\pi(\Im A-(\Im C)^2/Y)$. All polynomial coefficients produced in this expansion, however large, may be absorbed in separate $c$'s. No bound is needed on the coefficients of the polynomial curve in the quotient.

### Divergent $Y$

Here $\Im A\le s$ eventually by (3). Reindex about the nearest integer to $-\Im D/Y$ at $x=0$. Expand the new polynomial in monomials. Up to scalar multiples each resulting term has the form

$$
 x^l \sum_{m\in\mathbb Z} m^j\,
 \exp\!\left[-\pi Y(m-\beta)^2+(\lambda+m\mu)x-a x^2\right]
 e\!\left(V(x)+m W(x)+\alpha m^2\right),                              \tag{6}
$$

where $|\beta|\le1/2$, $0<a\le\pi s$, $\lambda$ is real,
$|\mu|=2\pi|\Im C|\le2\pi\sqrt{sY}$, $V$ is real quadratic or of lower degree, $W$ real affine, and $\alpha$ can be taken in $[0,1]$ by periodicity. Use $m^0=1$ also for $m=0$. The two phases $V,W$ are evaluated on two ordinary circle factors. In particular the real oscillatory frequency of a term is allowed to grow without reference to $Y$.

### The auxiliary Fourier series

Combine the curves in (5) and (6) into a single product as in the curve lemma. Along a subsequence their values have the form $b_j(x)z_j(x)$ in the ambient quotient, where the $b_j$ have bounded polynomial coefficients and $z_j$ satisfy joint convergence on a connected compact quotient $K$. Here $j$ is a sequence index. All coefficient bounds in this paragraph may depend on the subsequence. In the formulas for the terms use the independent variable $z\in K$ in place of $z_j(x)$ and evaluate the quotient functions at $b_j(x)z$. These expressions are jointly analytic in $x,z$ and in the bounded coefficients of $b_j$. The quotient $K$ embeds in the ambient quotient by the subgroup inclusion.

Use the finite list of real slopes $\lambda,\mu$ from all terms in (5) and (6). Apply the last paragraph of [the local test](analytic-curves.md), writing every such slope as $h_\lambda\cdot\Lambda_j+\lambda_0$ or $h_\mu\cdot\Lambda_j+\mu_0$ with fixed integer vectors, bounded remainders and $|h\cdot\Lambda_j|\to\infty$ for each nonzero fixed integer $h$. To form the auxiliary function at a pivot $t\in I$, replace each real exponential $\exp(\lambda x)$ by

$$
             \exp\!\left((h_\lambda\cdot\Lambda_j)t+\lambda_0 x\right)
                         e(h_\lambda\cdot\omega)
$$

and use the corresponding $m$-th power for the $\mu$ factor. This is exactly (3) of the local test when the terms are grouped by their integer vectors. In particular $t$ occurs only in the indicated weights. Setting $t=x$, $z=z_j(x)$ and $\omega=0$ restores the original sum.

We check compact analyticity up to a scalar **uniformly in the pivot**. For (5) the new positive weight at the pivot is a scalar. In (6) the weights depending on the index are

$$
       w_m=\exp\!\left(-\pi Y(m-\beta)^2+m(h_\mu\cdot\Lambda_j)t\right).
$$

Take the maximum at a nearest integer $m_0$ to
$\beta+(h_\mu\cdot\Lambda_j)t/(2\pi Y)$. There are only boundedly many choices since $|h_\mu\cdot\Lambda_j|\le 2\pi\sqrt{sY}+O(1)$. Put $A_+=w_{m_0+1}/w_{m_0}$ and $A_-=w_{m_0-1}/w_{m_0}$. Then

$$
 \frac{w_{m_0+r}}{w_{m_0}}
       = A_+^{r(r+1)/2}A_-^{r(r-1)/2},
 \qquad 0<A_\pm\le1,\qquad A_+A_-=e^{-2\pi Y}.                       \tag{7}
$$

After taking $w_{m_0}$ out of the sum, the new series is jointly analytic even at limit parameters where $A_+$ or $A_-$ vanishes. Indeed on a small complex neighborhood of the compact parameter set the absolute product remains less than a fixed number below one. The common quadratic exponents in (7) give Gaussian decay in $r$ with at most a fixed exponential loss in $|r|$. The phase $e(\alpha m^2)$ can consume an arbitrarily small part of this Gaussian decay by taking the imaginary neighborhood of $\alpha$ small. The other factors, including the polynomial in $m$ and the powers of the circle phases on complexified charts, cost at most an exponential in $|r|$ times a fixed polynomial. Thus the series converges normally on a common neighborhood. The location of $m_0$ need not vary continuously with the pivot, since only a finite union of parameter families is needed.

Finally take all scalar factors, including the original coefficients, the pivot weights of the $\lambda$ factors and the maxima just extracted. Divide them by their largest absolute value, omitting a zero sum if all scalars are zero. This gives bounded complex parameters in a compact analytic family. No lower bound on the resulting function was used. The normalization lemma in the local test is what handles cancellations among these terms. This proves the hypothesis on the auxiliary series and hence (4) by (5) of that test.

## Summation and scope

Tile the line by translates of $[-1,1)$ and apply (4) at each good time to the translated field with the corresponding piece of $E_t$. Summing the enlarged intervals costs a fixed overlap. The supremum in (2) at a good time is therefore at most $K\epsilon+C_{\epsilon,k,d,s}\int_{E_t}|U(t)f|^2$, using the norm of the combined wave. At a discarded time it is at most one. After taking the sequence limit superior, let $\epsilon$ tend to zero at fixed $s$, then let $s$ tend to infinity. This proves (2).

The class includes a fixed number of unrelated lattices with polynomially weighted Gaussian packet profiles, their near cancellations and finite polynomial times Gaussian waves. In particular the rate proof for a single theta series need not remain valid after adding a second one. The fixed bounds on the number of series and degree enter the dimension of the compact analytic family and the polynomial curve. Letting those bounds vary with the trial would require another argument.

[Finite checks](../../../checks/plane-line/check_theta_sums.py) cover the coordinate signs, reindexing, the pivot ratios and a cancellation limit. The compactness argument and the external equidistribution theorem do not depend on the tests.
