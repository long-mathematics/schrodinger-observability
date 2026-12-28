# What moving detectors see near persistent zeros

28 December 2026. Working proof and exact finite certificates generated with AI. The general thickness question remains open.

## Three continuous observation bounds

For **any prescribed duration** $T>0$ and length $\ell>0$ there are a unit free line wave and a moving detector covering the indicated fraction of **every translated interval** of length $\ell$ at every time with the following upper bounds on time-averaged measured energy.

| Coverage | Measured fraction strictly below | Positive sine frequencies in one spatial period |
| --- | ---: | --- |
| $1/8$ | $0.002592$ | $1,2$ |
| $1/4$ | $0.020284$ | $1,2$ |
| $1/2$ | $0.125139$ | $1,2,4,5,7,8,11,13,14,16,17$ |

See [the exact certificate](sine_certificate.py) and [its reference output](sine_certificate.txt). The proof of the bounds is below. The examples have positive cost at fixed coverage. They give no negative answer to the thickness problem.

A search over complex coefficients and moving masks repeatedly returned waves close, after shifts, to sine sums. This suggests asking what permanent zeros can achieve. For a fixed finite periodic wave there is a complete answer for the leading power of small coverage.

## A dichotomy at small coverage

Use probability measure on $\mathbb T=\mathbb R/\mathbb Z$, put $e(s)=\exp(2\pi i s)$, and fix

$$
 U(t,x)=\sum_{k\in S}c_k e(kx-k^2t),\qquad
 S\subset\mathbb Z\text{ finite},\qquad c_k\ne0,\qquad\sum_k|c_k|^2=1.
$$

Write $I_\eta(U)$ for the integral in $t\in\mathbb T$ of the least spatial integral of $|U(t,\cdot)|^2$ on a set of measure $\eta$. A minimizing measurable moving mask is obtained by taking the lowest values at each time, with ties cut in spatial order.

* If there is no straight line of zeros $x=\beta+v t$, then $I_\eta(U)/\eta$ tends to the strictly positive integral of the spatial minimum of $|U|^2$.
* Otherwise every such line has the same integer velocity $v=\min S+\max S$. There are finitely many parallel lines, and at all but finitely many times they give all zeros and are simple. In this case

$$
 \lim_{\eta\downarrow0}\eta^{-3} I_\eta(U)
   =\frac{\pi^2}{6}\int_{\mathbb T}
       \left(\frac{2|V_+(s)||V_-(s)|}{|V_+(s)|+|V_-(s)|}\right)^2 ds
   \ \ge\ \frac{\pi^2}{6}\,\frac{8\sqrt{34}-40}{9}. \tag{1}
$$

Here the functions $V_\pm$ are the two possible normalized slopes given below. Use zero when both vanish. The constant in the inequality is uniform over all the finite polynomials. The passage to the limit fixes the polynomial first. In particular (1) does not provide a common scale of validity in $\eta$.

### Classifying the zero set

A single frequency gives constant intensity. Otherwise let $a=\min S$, $b=\max S$, $v=a+b$, and use two Laurent polynomials

$$
 P(X,Y)=\sum_k c_k X^kY^{k^2},\qquad
 P^*(X,Y)=\sum_k\overline{c_k} X^{-k}Y^{-k^2}.
$$

They vanish together at every torus zero, where $X=e(x)$ and $Y=e(-t)$. Apart from the common factors there are only finitely many simultaneous zeros in $(\mathbb C^\times)^2$. Indeed after division by the gcd, the two residual polynomials are coprime also in $\mathbb C(Y)[X,X^{-1}]$ by clearing denominators and taking primitive parts. The Euclidean identity, after clearing denominators, restricts $Y$ to the roots of a nonzero Laurent polynomial. At each such $Y$ at least one residual polynomial is nonzero as a polynomial in $X$, since otherwise both still have that vertical factor.

The convex hull of the exponent pairs of a product is the Minkowski sum of the individual hulls. In every direction the exposed terms of the product are the product of the respective exposed parts, which is nonzero, proving the support-function identity. Hence if a direction exposes a segment of a common factor, it must expose segments of both $P$ and $P^*$. This requires parallel segments on opposite faces of the hull of $P$. Its lower chain has distinct slopes $k_i+k_{i+1}$ in increasing frequency order, and the upper chord has slope $v$. The only possible common direction of segments is therefore slope $v$. The same conclusion holds directly when there are just two terms.

A nontrivial common factor consequently has a segment hull, since a polygon of positive area cannot have only one edge direction. Up to a monomial it is a polynomial in $XY^v$. Its roots of unit modulus give precisely straight zero lines. This proves the structural claim up to simplicity. In the absence of lines, the spatial minimum is positive except at finitely many times. Divide the optimal integral by $\eta$ and apply continuity and dominated convergence to prove the first alternative.

### Slopes and the optimal allocation

Fix a zero line with intercept $\beta$ and write $x=\beta+vt+y$. The time frequency of a mode in this frame is $k(v-k)$, equal only for the two indices $k,v-k$. Vanishing along the line pairs their shifted coefficients with opposite signs and excludes a middle term. After removing a common phase the wave becomes

$$
 \sqrt2\sum_{d>0} b_d \sin(\pi d y)\,e(-d^2t/4),\qquad
 d=2k-v,\qquad \sum_d|b_d|^2=1.
$$

Let $h$ be the gcd of the occupied positive $d$. The permanent zeros are exactly $y=j/h$ modulo one, by independence of the distinct time frequencies. Put

$$
 V_+(s)=\sum_{m\ge1}m b_{hm}e(-m^2s),\qquad
 V_-(s)=\sum_{m\ge1}(-1)^m m b_{hm}e(-m^2s).
$$

The absolute slopes at the zeros are $\sqrt2\pi h$ times the moduli of $V_+$ at even $j$ and of $V_-$ at odd $j$, at $s=h^2t/4$. Each is nonzero except at finitely many times since the corresponding trigonometric polynomial is nonzero. For even $h$ both types occur equally and $s$ runs through an integer number of periods. For odd $h$ all $m$ are odd since all $d$ have the same parity. The two moduli then agree and have period $1/8$ by odd squares modulo eight. Again the integral in $t$ is the full-period mean in $s$.

At a time with just simple zeros of absolute slopes $s_j>0$, the sublevel length of $|U|$ through $r$ is $2r\sum_j s_j^{-1}+o(r)$ as $r\downarrow0$. Inverting this relation and integrating the squared quantile from zero to $\eta$ gives the cost

$$
 \frac{\eta^3}{12(\sum_j s_j^{-1})^2}+o(\eta^3).
$$

Using a fixed interval of length $\eta$ around one permanent zero gives a bound $C_U\eta^3$ at every time by the bounded spatial derivative. Dominated convergence proves the equality in (1).

### A uniform bound from a quarter-period shift

Write $V_\pm=E\pm O$ for the even and odd terms. Put $p=|O|^2$, $q=|E|^2$, $A=p+q$ and $B=2\Re(E\overline O)$. The squared harmonic mean in (1) equals

$$
 \frac{2(A^2-B^2)}{A+\sqrt{A^2-B^2}}\ \ge\ A-B^2/A,
$$

with the zero convention. At $s+1/4$ the even part is fixed and the odd part is multiplied by $-i$. The two values of $B^2$ therefore add to $4pq$. Averaging over this shift gives a lower bound $(p^2+q^2)/(p+q)$. By Cauchy–Schwarz its integral is at least

$$
 \frac{P^2+Q^2}{P+Q},\qquad P=\int p,\quad Q=\int q.
$$

Parseval gives $P+Q/4\ge1$ since the first even index is two. The quadratic inequality

$$
 P^2+Q^2\ge\frac{8\sqrt{34}-40}{9}(P+Q)(P+Q/4)
$$

follows by completing the square, proving (1). No uniform small-value theorem for sums supported on the squares is needed.

### A two-harmonic upper estimate

For comparison, the infimum of the limit in (1) is at most $(\pi^2/6)(20347/25039)$, about $1.337$. Use the normalized wave proportional to $\sin(2\pi x)e(-t)+(r/2)\sin(4\pi x)e(-4t)$ with $r=3/4$. Put $c=\cos(6\pi t)$ and $v_0=(3c+2c^3)/7$. Allocate interval lengths $\eta(1-v_0)/2$ and $\eta(1+v_0)/2$ centered at $0$ and $1/2$, respectively. At the two zeros the squared slopes are $8\pi^2(1+r^2\pm2rc)/(1+r^2/4)$. Integrating their local linear approximations gives the limiting cubic coefficient divided by $\pi^2/6$ as

$$
 \frac{(1+r^2)(1+3\mathbb E v_0^2)-2r\mathbb E[c(3v_0+v_0^3)]}{1+r^2/4}
 =\frac{20347}{25039},
$$

using $\mathbb E c^{2j}=4^{-j}\binom{2j}j$. This explicit allocation need not minimize the cost.

## Certifying the three finite examples

Use positive indices and real integer amplitudes $a_m$ as listed in the script. All indices avoid multiples of three. With $c_m=a_m$, $c_{-m}=-a_m$, $A=\sum_{m\ne0}c_m^2$, the polynomial tested is

$$
 P(s,x)=A^{-1/2}\sum_m c_m e(mx-q_m s),
 \qquad q_m=(m^2-1)/3 .
$$

Thus $e(-t)P(3t,x)$ is the normalized periodic free wave in the time convention above. Divide the torus into $X$ equal columns and $T_0$ equal rows. At each row select the lowest fraction $\eta$ of the integer midpoint scores in the first half spatial period. Break ties from the left. Reflect in space to use the other half. It suffices to compute the first quarter of the time period, since the intensity is even in $s$ and a shift by $1/2$ in $s$ translates it by $1/2$ in $x$ by the parity of $q_m$. Extend the selections by those symmetries. At time endpoints choose either adjacent row. This gives exact coverage at every time.

The routine builds the cosine table at all required roots of unity, using the half-angle formula with integer square roots rounded outwards, at scale $2^{96}$. For each entry it verifies an error at most one unit at the output scale $R=2^{32}$. Sines are obtained by a quarter turn. After summation, the real and imaginary parts are rounded to multiples of $1/G$ with $G=2^{12}$ before normalizing by $\sqrt A$. The complex midpoint error is at most

$$
 \delta=\sqrt{2/A}\left(\sum_m |c_m|/R+1/(2G)\right).
$$

The selected integer sum, divided by $A G^2$ and the number of tested grid points, gives the raw cost. A bound $2\delta+\delta^2$ covers the arithmetic error by Cauchy–Schwarz, since the true midpoint mean square is one by spatial orthogonality. The script checks the signed integer range for every array operation and accumulates the row sums in Python integers.

To pass to continuous measurement, the average of each intensity term on a rectangle differs from its midpoint value by multiplying that term by

$$
 \operatorname{sinc}(\pi(m-n)/X)\operatorname{sinc}(\pi(q_m-q_n)/T_0)-1 ,
 \qquad \operatorname{sinc}(u)=\sin(u)/u .
$$

Its absolute multiplier is at most

$$
 d_{mn}=\frac{(22/7)^2}{6}
 \left(\frac{(m-n)^2}{X^2}+\frac{(q_m-q_n)^2}{T_0^2}\right)
$$

by averaging the cosine and using $\pi<22/7$. Distinct ordered pairs with $m\ne n$ give distinct frequency differences since the first difference and the difference of squares determine both endpoints. They remain distinct on the grid by $X>4\max |m|$ and $T_0>2\max q_m$. The diagonal error is zero. Thus the error has mean zero, and applying grid Parseval and testing against the mask minus its coverage bounds the additional cost by

$$
 \left(\eta(1-\eta) A^{-2}\sum_{m,n}c_m^2c_n^2 d_{mn}^2\right)^{1/2}.
$$

The output columns are coverage, $X,T_0$, the integer score sum, and four upward-rounded quantities in units of $10^{-10}$ giving raw cost, arithmetic error, grid error and total. The bounds at the top follow with strict slack.

## Passing to the line

Use spatial period $\ell$ and physical time $\tau$, so the polynomials above have $x=X_{\rm phys}/\ell$ and $s=s_0+6\pi\tau/\ell^2$, up to a common phase. Translate the masks by the same time offset. Averaging over $s_0$ gives the full-period cost for any prescribed duration. Hence some $s_0$ achieves at most that cost. Every interval of length $\ell$ sees exactly the spatial fraction by periodicity.

Multiply the initial periodic field by $R_0^{-1/2}h_0(X_{\rm phys}/R_0)$ where $h_0$ is a unit Schwartz function and let $R_0\to\infty$. The input norm tends to one by periodic averaging. The exact free wave differs in spatial $L^2$ from that same envelope times the periodic evolution by $o(1)$ uniformly over the fixed duration. For each of the finitely many modes this follows by translating the envelope at fixed velocity and using envelope time $\tau/R_0^2$. Periodic averaging of the measured density and dominated convergence give the periodic cost in the limit. Renormalize and take $R_0$ large enough for the strict bounds.

## Limits of the search

The optimization was exploratory. It used alternating lower-quantile masks and minimization in normalized complex Fourier coefficients, followed by searches restricted to real sine amplitudes. Different time offsets and finer grids were used for resampling. The certificate uses only the listed integer coefficients and the stated mask rule. It is independent of how they were found. It supplies no claim of optimality, and the fixed-input limit in (1) cannot be exchanged with a search over increasing bandwidth without an additional argument.
