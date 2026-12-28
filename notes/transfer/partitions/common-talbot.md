# A common detector defeats arbitrary dyadic stopping of an arithmetic progression

Working note. The proof below concerns the stopped positive sum itself. It rules out a way of assembling arithmetic refocusing events on one detector. It leaves the general equation with arbitrary coefficients open.

## Statement

Write $e(x)=\exp(2\pi i x)$, with normalized measure on $\mathbb T=\mathbb R/\mathbb Z$. For $I$ a consecutive interval of integers define

$$
P_I(\alpha,x)=|I|^{-1/2}\sum_{k\in I} e(kx-\alpha k^2/2).
$$

Fix $0<\eta\le1$. For all sufficiently large powers of two $N$, there is a measurable $G_N\subset[0,1]$ of absolute positive minimum measure such that for every $\alpha\in G_N$, every measurable $E\subset\mathbb T$ of measure at least $\eta$, and **every** partition $\mathcal P$ of $\{0,\ldots,N-1\}$ into aligned dyadic intervals,

$$
\sum_{I\in\mathcal P}\frac{|I|}{N}
       \int_E |P_I(\alpha,x)|^2\,dx\ \ge c(\eta)>0 .             \tag{1}
$$

The sizes in a single partition can differ arbitrarily. The partition and detector can be optimized jointly after the time is revealed. The conclusion also holds for convex combinations of these partitions, with weights depending on time. The common detector is essential. In the block-dependent Talbot example in [talbot_roots.tex](talbot_roots.tex) the cost goes to zero even for one size per time, selected from a short list of iterated roots of $N$.

The parameter $\alpha$ need only be taken modulo one, since an integer change in it translates all intensities by the same amount, using $k^2\equiv k\pmod2$.

## A local test using the projected mode centers

Take irrational $0<\alpha<1$. Use the convergents $p_j/q_j$ in increasing denominator order, keeping the last of the two occurrences of denominator one if there are two. The only properties needed are coprimality, $q_0=1$, strict increase, unboundedness, and

$$
|q_j\alpha-p_j|<1/q_{j+1}.
$$

Indeed in the continued fraction recurrence consecutive columns have determinant of modulus one, and writing the next complete quotient as $a_{j+1}+r$, $0<r<1$, gives absolute error $1/(q_{j+1}+r q_j)$.

For $m=|I|$ choose $j$ by $q_j\le m<q_{j+1}$ and set

$$
\delta_j=(p_j\bmod2)/2,\qquad x_k=k\alpha+\delta_j\pmod1.
$$

For every fixed $L\ge1$ the following implication holds uniformly in all these parameters and all measurable events:

$$
\int_E|P_I|^2\longrightarrow0
 \quad\Longrightarrow\quad
 \frac1m\sum_{k\in I}
       \frac{m}{2L}\int_{-L/m}^{L/m}1_E(x_k+y)\,dy
          \longrightarrow0 .                                   \tag{2}
$$

The shift is the same throughout the whole denominator group. This is important for the summation.

### The lattice computation

Put $a=p_j\bmod2$, and define a unimodular lattice and a multiplicity bound by

$$
\Lambda=\{(h/m,m(\alpha h-l)):h,l\in\mathbb Z\},\quad
 d=\min_{0\ne v\in\Lambda}|v|,\quad B=1+1/d .
$$

In a fixed ball the lattice has $O(B)$ points, and in a ball of radius $R\ge1$ it has $O(BR^2)$. In fact choose a shortest vector as one basis element, and by subtraction make the parallel component of the other at most $d/2$ in modulus. The perpendicular spacing is $1/d$. Thus $d$ is bounded above by comparison of lengths and the count follows by counting rows. The number of $x_k$ in any arc of length $1/m$ is $O(B)$ by subtracting one such center and using the count.

For $0<\beta<1/8$, let the relative position $t=(k-\min I)/m$ have distance at least $\beta$ from $0,1/2,1$. Along any sequence with $m\to\infty$, after passing to a subsequence $t\to t_0$, there is a fixed $g\in C_c^\infty((-t_0,1-t_0))$ for which

$$
A(g)=m^{-1/2}\sum_{n\in\mathbb Z}
              g(n/m)e(-\alpha n^2/2+an/2),
 \qquad \liminf\frac{|A(g)|^2}{B}>0 .                           \tag{3}
$$

This is a subsequential assertion, sufficient for compactness. In particular the center $x_k$ is chosen before any such extraction.

To prove it, expand the square, grouping terms by the difference $h$, and use Poisson summation in the midpoint coordinate $(n+h/2)/m$. This gives

$$
|A(g)|^2=\sum_{h,l\in\mathbb Z}(-1)^{h(l+a)}
        V_g(h/m,m(\alpha h-l)),\qquad
 V_g(x,y)=\int g(u+x/2)\overline{g(u-x/2)}e(-uy)\,du .          \tag{4}
$$

All tails after division by $B$ are uniformly small by the count and Schwartz decay.

We use one observation about signs. Whenever a sequence of lattice vectors has first coordinate tending to zero and second coordinate of limiting modulus strictly below one, eventually

$$
|hp_j-lq_j|\le |h|/q_{j+1}+q_j|\alpha h-l|<1.
$$

Thus $(h,l)$ is an integer multiple of $(q_j,p_j)$, and $(-1)^{h(l+a)}=1$, including for all further multiples.

Suppose first that $d\to0$. Pass to limiting direction $(v,w)$ of the shortest vector. All other rows leave every compact set. On the central row the signs are one, so the limit of (4) divided by $B$ is

$$
\int_\mathbb R V_g(sv,sw)\,ds .
$$

For $v=0$ this is $|g(0)|^2$. For $v\ne0$ it is
$|v|^{-1}|\int g(z)e(-w z^2/(2v))\,dz|^2$
by the change to the two endpoint variables. Either is positive for some allowed $g$.

Otherwise extract a convergent reduced basis with determinant of modulus one, and stabilize the parities of the integer coordinates $(h,l)$ of the basis elements and of $a$. Then the right side of (4) tends to the sum of $V_g$ on a fixed limiting lattice with inherited signs. Call this nonnegative functional $Q(g)$. It is invariant under replacing $g(z)$ by $e(yz)g(z-x)$ for $(x,y)$ in the limiting lattice, since each summand at $(s,r)$ is multiplied by $e(ys-xr)=1$. For arbitrary $(x,y)$ averaged on a fundamental parallelogram the same factor kills every nonzero summand, leaving $\|g\|_2^2$. If the first-coordinate projection is dense, start with any nonzero smooth function of support diameter less than $1/2$, use this averaging to find a displacement with $Q>0$, and then use a lattice displacement to place its support in $(-t_0,1-t_0)$.

If the projection is discrete, let $(0,b)$, $b>0$, be the primitive vertical vector. Then the projection is $b^{-1}\mathbb Z$. For $g$ supported in an interval of length less than $1/b$, only the vertical row contributes. Its signs are $(-1)^{k\epsilon}$ on multiples $k$, for $\epsilon\in\{0,1\}$, by the parity formula. Consequently

$$
Q(g)=\frac1b\sum_{l\in\mathbb Z}|g((l+\epsilon/2)/b)|^2 .
$$

For $b<1$ the sign observation gives $\epsilon=0$, so zero is available. For $b>1$ every open interval of length one contains a point of this grid. For $b=1$ the only possible endpoint alignments were excluded by the restrictions on $t_0$. Choosing a small bump at an interior point proves (3) in all cases.

### Passing to measurable sets

If $m$ is bounded, the implication (2) follows from compactness of the fixed finite coefficient vectors after removing the common carrier and nonvanishing almost everywhere of nonzero trigonometric polynomials. Assume $m\to\infty$ and the conclusion of (2) fails. A fixed positive fraction of the indices have a positive lower bound on the displayed local average. By choosing $\beta$ small, this remains so after the three exclusions in (3).

For $w(z)=(1+z^2)^{-10}$ write

$$
D_k=\int_\mathbb R w(z)|P_I(\alpha,x_k+z/m)|^2\,dz .
$$

The center count and periodicity yield $m^{-1}\sum_{k\in I}D_k\le C B$, by integrating first over a single period and summing the weights in unit intervals of $z$. The analogous average with $w$ replaced by $1_{[-L,L]}$ and the integrand restricted to $E$ is at most $C_L B\int_E |P_I|^2=o(B)$. We may therefore choose one retained $k$ per trial for which $D_k\lesssim B$ and the latter individual integral is $o(B)$.

Demodulate $P_I(\alpha,x_k+z/m)$ by the $k$-th term's phase and divide by $\sqrt B$. These functions have frequencies in $[-1,1]$ and bounded weighted $L^2(w)$ norm. Smooth reproduction gives a normal family on the complex plane with a common polynomial bound on the real axis. Indeed the inverse transform of a fixed smooth cutoff equal to one on that frequency interval has Schwartz bounds on each fixed horizontal strip, and one applies weighted Cauchy–Schwarz. On $[-L,L]$ the normalized functions have vanishing squared integral on sets of fixed positive minimum length. Any locally uniform subsequential limit must vanish identically by analytic uniqueness. Applying the fixed Fourier multiplier $g$ of (3) at zero now gives a value tending to zero by the Schwartz kernel and the polynomial bound. For large trials it equals $A(g)/\sqrt B$, since the support of $g$ lies strictly inside the range of offsets of $I$ and the demodulated phase is precisely the one in (3). This contradiction proves (2).

## Summing every allowed scale on the same detector

Here are details with absolute constants. For $n\ge1$ use the spatial dyadic level

$$
l(n)=\max(0,\lfloor\log_2(n/64)\rfloor).
$$

Let $F_l$ be the conditional average of $1_E$ on the half-open dyadic intervals at level $l$. For $n=m$, the cell containing $x_k$ lies in its periodic neighborhood of radius $128/m$. The corresponding average $F_{l(m)}(x_k)$ is bounded by 256 times the local average in (2) with $L=128$. This includes the case of the entire circle. Thus for each $\zeta>0$ there exists $b(\zeta)>0$, independent of $\alpha,m,I,E$, such that

$$
\int_E |P_I|^2\le b(\zeta)
 \quad\Longrightarrow\quad
     \frac1m\sum_{k\in I} F_{l(m)}(k\alpha+\delta_j)\le\zeta .   \tag{5}
$$

Call such a block bad, referring to the hypothesis of (5).

For any $q=q_j$ consecutive indices, the points $k\alpha$ are a translated $q$-grid to within $1/q$, by comparison with $p_j/q_j$ after removing the initial index. Thus on any interval of length at least $8/q$ the relative count is between half and twice the length. For any consecutive run of length at least $q$, use full groups of length $q$ and extend a remainder for the upper bound. The corresponding bounds are now one quarter and four times the length. In particular every $I$ in group $j$ satisfies

$$
\frac1m\sum_{k\in I} F_{l(q_j)}(k\alpha+\delta_j)
                              \ge \eta/4 .                       \tag{6}
$$

When the level equals zero the claim is immediate.

For the very top group take $G_N$ to be the irrationals in the union of intervals

$$
|\alpha-r/Q|<1/(16N^2),\qquad N/4\le Q\le N/2,
 \quad 1\le r<Q,\quad \gcd(r,Q)=1.
$$

These intervals are disjoint by rational separation, and their union has an absolute positive minimum measure for large $N$. Indeed there are $3N^2/32+O(N)$ pairs before the coprimality restriction, and the number with a common divisor is at most $(3N^2/32)\sum_{d\ge2}d^{-2}+O(N\log N)$ by the union bound. For $\alpha\in G_N$, the full $N$ points obey the preceding two-sided count on every spatial dyadic cell through level $l(N)$, by using $Q$ as the grid denominator. All counting statements allow any common translation.

Process the denominator groups $q_j\le m<q_{j+1}$ in **decreasing** order, starting with the largest $j$ such that $q_j\le N$. Put

$$
a_j=l(q_j),\qquad c_j=l(\min(q_{j+1},N)),\qquad
 O_j=\max_{a_j\le l\le c_j}|F_l-F_{a_j}|.
$$

Let $R_j$ be the set of indices still unassigned just before group $j$, and $p_j^*=|R_j|/N$. For the top group take all indices. Otherwise $R_j$ is a union of aligned dyadic intervals of a common size equal to the least power of two at least $q_{j+1}$, since all previously assigned blocks are aligned and at least that long. For every nonnegative function $H$ constant at level $c_j$, the two-sided counts thus imply

$$
\frac14 p_j^*\int H
 \le \frac1N\sum_{k\in R_j}H(k\alpha+\delta_j)
 \le 4 p_j^*\int H .                                             \tag{7}
$$

In the top group use the count on $G_N$.

Write $u_j$ and $v_j$ for the numbers of indices assigned at this step to bad and other blocks respectively, divided by $N$. Choose $\zeta=\eta^2/128$. By (5), (6) and Cauchy–Schwarz every bad block has average $O_j^2$ on its projected centers at least $\eta^2/64$. Thus by (7)

$$
u_j\le (256/\eta^2)p_j^*\int O_j^2 .                            \tag{8}
$$

The use of the same $E$ is crucial. The squared oscillations have a common budget

$$
\sum_j\int O_j^2\le4\sum_j\int |F_{c_j}-F_{a_j}|^2
                      \le4\int 1_E\le4 .                        \tag{9}
$$

For the first inequality apply the dyadic maximal bound to $F_{c_j}-F_{a_j}$. Indeed each difference in the maximum is the conditional average of this final difference. On the disjoint cells where the absolute average first exceeds $r$, integrating its absolute final value costs at least $r$ times their measure. Integrating the resulting distribution estimate in $2\,dr$ and using Cauchy–Schwarz proves the factor four. The second inequality is orthogonality of disjoint ranges of martingale differences.

We also need a strict one-step loss bound. The set

$$
H_j=\{x:F_l(x)\ge\eta/2\text{ for every }0\le l\le c_j\}
$$

has measure at least $\eta/2$. Indeed on its complement use the disjoint first-failure intervals to bound the integral of $1_E$ by $\eta/2$ in total. By (7) at least $(\eta/8)p_j^*$ of the normalized remaining count projects into $H_j$. The bad blocks can supply at most $(2\zeta/\eta)u_j$ of that count by (5). In particular

$$
u_j\le (1-\eta/16)p_j^* .                                      \tag{10}
$$

Set $r_j=u_j/p_j^*$, using zero when the denominator vanishes. Equations (8)–(10) give $\sum r_j\le 1024/\eta^2$ and

$$
\prod_j(1-r_j)\ge \exp(-16384/\eta^3).
$$

The next remaining mass equals $(1-r_j)p_j^*-v_j$. It starts at one and ends at zero, so iteration gives $\sum_j v_j\ge\prod_j(1-r_j)$. Each of the other blocks contributes more than $b(\zeta)$ times its mass. This proves (1) with $c(\eta)=b(\eta^2/128)\exp(-16384/\eta^3)$.

## Arbitrarily small time exceptions

The same proof gives a stronger temporal quantifier. For any $0<\gamma<1/4$, discard the rationals and the union of the sets

$$
\{\alpha\in[0,1]:\|h\alpha\|_{\mathbb R/\mathbb Z}<1/N\},
                  \qquad 1\le h\le\gamma N,
$$

of total measure at most $2\gamma$. At every remaining $\alpha$, the largest convergent denominator at most $N$ is larger than $\gamma N$, by its approximation bound. Use $l(n)=\max(0,\lfloor\log_2(\gamma n/64)\rfloor)$ throughout and $L=128/\gamma$ in (2). This ensures (7) on the top group by the largest convergent, and every other step is unchanged, with a possibly smaller $b$ depending on $\gamma$. Thus (1) holds outside a set of time measure at most $2\gamma$, with a constant $c(\eta,\gamma)>0$.

In particular on a full time period, for arbitrary measurable $E_\alpha$ and measurable choices of partitions $\mathcal P_\alpha$, vanishing integrated stopped measurement forces $\int |E_\alpha|\,d\alpha\to0$. Indeed for fixed $\eta,\gamma$, the set with $|E_\alpha|\ge\eta$ has limiting upper measure at most $2\gamma$. Send $\gamma$ to zero and then $\eta$ to zero. This argument works equally for any fixed positive fraction of the period.

## Realization on the line

Take $K\ge1$, the unit time slab, and a unit Schwartz envelope $g$ on $\mathbb R$ of angular Fourier radius $1/10$. Start with

$$
f(y)=B^{-1/2}g(y/B)\,N^{-1/2}\sum_{k=0}^{N-1} e^{iKky},
 \qquad B/(KN)\longrightarrow\infty .
$$

The frequencies are orthogonal and give unit norm. For the partial input indexed by $I$, the evolved field has the approximation

$$
u_I(t,y)=\sqrt{|I|/(BN)}g(y/B)
          P_I(K^2t/\pi,Ky/(2\pi))+\mathcal E_I(t,y).
$$

The sum of squared errors over any partition is $O_g((KN/B)^2)$ uniformly in time. On each shifted frequency band the neglected phase is $O(KN/B+B^{-2})$ and Plancherel applies. The conclusion holds with arbitrary common linear and quadratic phases on the coefficients after shifting the two arguments of $P_I$.

For a given event $A_t$, define $e_t(x)\in[0,1]$ on the spatial period by periodizing $B^{-1}|g(y/B)|^2 1_{A_t}(y)\,dy$ in the coordinate $x=Ky/(2\pi)$. The bound by one follows because the same periodization of the weight without the indicator is identically one by Fourier support. Measurement of each displayed model field equals the corresponding term in (1) with the indicator replaced by $e_t$. If $\int e_t\ge\eta$, the set $e_t\ge\eta/2$ has length at least $\eta/2$, and (1) applies there with a factor $\eta/2$. The time exception in a unit slab is $O(\gamma)$ uniformly in $K\ge1$, by covering its image with periods. Thus for any sequence of measurable time-dependent partitions, vanishing summed measurement forces

$$
\int dt\int_{A_t} B^{-1}|g(y/B)|^2\,dy\longrightarrow0 .
$$

Any detector with fixed positive coverage in every spatial unit interval contradicts this by replacing the weight by its interval means, at integrated error $O_g(1/B)$. The same implication controls the averaged spatial translates of the original full intensity on the event for $K\ge1$, since averaging a unit-mean nonnegative periodic factor over a spatial interval of length two costs at most $1+\pi/K$, and moving the envelope through bounded shifts costs $o(1)$ by the derivative bound or Plancherel.

### Spatially varying choices on the line

The line conclusion further allows the partition to vary measurably with space as well as time, with at most a fixed $J$ distinct choices on each interval $[2\pi l/K,2\pi(l+1)/K)$ for almost every time. In particular this allows an independent choice on each moving unit cell, for which $J=9$ suffices. No regularity of the choice sets inside a period is needed.

Here are details to avoid summing the model approximation separately over a growing list of partitions. Write $y_l=2\pi l/K$, $y=y_l+2\pi z/K$, $0\le z<1$. For each $k$ replace the exact envelope

$$
(e^{i(t/B^2)\partial^2}g)((y-2Kkt)/B)
$$

by $g(y_l/B)$. On $-1\le z\le2$ the error and its first two $z$-derivatives are bounded by

$$
C_g(KN/B)(1+|y_l|/B)^{-10}.
$$

This follows by smooth dependence on time in Schwartz seminorms and the mean value theorem. Multiply by a fixed cutoff supported in $(-1,2)$ and equal to one on $[0,1]$. The resulting Fourier coefficients on a period of length three indexed by $r\in\mathbb Z$ are bounded by the last display times $C(1+|r|)^{-2}$. At each fixed $r$ the carriers $e(kz)$ are orthogonal on $[0,1]$, also after multiplication by their common factor $e(rz/3)$. The triangle inequality over $r$ therefore gives squared error for a block $I$, integrated over this physical period, at most

$$
C_g\,\frac{2\pi}{KB}\frac{|I|}{N}
          (KN/B)^2(1+|y_l|/B)^{-20}.
$$

One can bound the errors on each measurable piece by the whole-period bound, sum first over the blocks of its partition and then over the $J$ choices. The sum over $l$ is $O_g(J(KN/B)^2)=o(1)$, uniformly in time.

On a period where the event occupies fraction at least $\eta$, one of its choice pieces has relative length at least $\eta/J$. At every nonexceptional time (1) bounds the measured model cost on that period below by $c(\eta/J,\gamma)(2\pi/(KB))|g(y_l/B)|^2$. These weights sum to $1+O_g(1/(KB))$, and replacing the true envelope density by the constant period averages or sampled values costs $O_g(1/(KB))$ in total by the derivative bound. On all remaining periods the event gets at most $\eta$ of these weights. Sending the sequence index to infinity, then $\gamma,\eta$ to zero, proves the same conclusion with this spatial adaptation.

The proof uses flat coefficients to obtain the subinterval chirp test (2), and a common detector and spatially constant choice of partition in the density argument. Variable spatial choices at a scale much finer than the period need a different argument. Consequently this obstruction to a candidate counterexample leaves the unrestricted problem open.
