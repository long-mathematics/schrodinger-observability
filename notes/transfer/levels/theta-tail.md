# The logarithmic tail of a refocusing Gaussian

28 December 2026. AI-generated working proof. This disproves the uniform **untruncated** reverse-entropy estimate suggested in [the translation notes](translation.md). It leaves the translation and observation questions open. It also shows the order of the [line estimate for Gaussian packet sums](theta-line.md) is sharp. No independent audit or claim of priority is implied.

Use $e(x)=e^{2\pi ix}$. On the circle of length one, with $x$ uniform modulo one and $t$ uniform on $[-1,1]$, set

$$
 \begin{aligned}
 S_N&=\sum_{n\in\mathbb Z}e^{-2\pi n^2/N^2},\qquad N\in\mathbb N,\quad N\ge1,\\
 U_N(t,x)&=S_N^{-1/2}\sum_{n\in\mathbb Z}
     e^{-\pi n^2/N^2}e(nx-n^2t/2),\qquad
 L_N=-\log |U_N|^2 .
 \end{aligned}
$$

This uses the evolution $e^{it\partial_x^2/(4\pi)}$. All logarithms are natural. We have

$$
 \begin{aligned}
 \mathbb E_t L_N(t,x)&=\log S_N
                 =\log N-\tfrac12\log2+o(1)
                    &&\text{for every }x,\\
 \Pr\{L_N>s\}&\sim\frac1{2s}
                    &&\text{as }s\to\infty,\quad s/N^2\to0,\\
 \mathbb E\min(s,(L_N)_+)&=
       \tfrac12\log(1+\min(s,N^2))+O(1)
                    &&\text{uniformly for }s\ge0,\ N\ge1 .            \tag{1}
 \end{aligned}
$$

The second line still holds with the probability replaced by $\mathbb E(1-e^s|U_N|^2)_+$. The first line alone already shows where an argument by uniform entropy would break. The second and third distinguish the size of the exceptional set from the depth of the intensity loss there.

## A mean at each point

For $0<|w|<1$, $F_w(z)=\sum_n w^{n^2}z^n$ is holomorphic on $\mathbb C\setminus\{0\}$. Its only zeros are $-w^{2j+1}$, $j\in\mathbb Z$. To check this directly, pairing $-m$ with $m+1$ shows $F_w(-1/w)=0$ and the shift of index gives $F_w(w^2z)=F_w(z)/(wz)$. Thus all indicated points are zeros. Choose a circle of radius $r$ free of zeros, with $|w|<r<1/|w|$, which is possible since the Laurent coefficient at zero order is one. The winding number of $F_w$ around the image of $|z|=|w|^2 r$ is one less than on $|z|=r$ by the functional equation. The argument principle gives just one zero in the intervening annulus counted with multiplicity. It contains $-w$. Scaling covers the punctured plane with the boundary circles still free of zeros.

At fixed real $x$, $F_w(e(x))$ therefore has no zeros in the open $w$ disk and equals one at $w=0$. The harmonic mean formula for its log modulus at radius $e^{-\pi/N^2}$ proves the first line of (1), including finiteness at every point. The asymptotic for $S_N$ is a Gaussian Riemann sum.

## A variable measuring refocusing

Write $\tau=-t$. Over all reduced $a/q$ with $q\ge1$ choose one maximizing

$$
 H=\frac{N}{\sqrt{q^2+N^4(q\tau-a)^2}} .
$$

We use $H$ for the maximum. It is periodic of period one in $\tau$ and lies between $1/\sqrt2$ and $N$. For the lower bound use the pigeonhole principle on the multiples of $\tau$ through $N$ and reduce the resulting fraction. The choices can be made measurably. Put $\gamma=0$ if $aq$ is even and $1/2$ otherwise. Define
$D=\operatorname{dist}(qx-\gamma,\mathbb Z)$. Conditionally on $\tau$, $D$ is uniform on $[0,1/2]$ with density two.

We claim, except on the null set $D=1/2$,

$$
 \big|L_N-2\pi H^2D^2\big|
      \le K+\log^+H+2\log\frac1{1-2D} .                              \tag{2}
$$

This uses the rational-time Gaussian decomposition as in [the moving-line paper](../../../papers/moving-line.tex), now keeping the possible cancellation between consecutive centers. Write

$$
 e(an^2/(2q))=\sum_{m=0}^{q-1} c_m e(-(m+\gamma)n/q)
$$

with $c_m$ extended periodically. Indeed the left side changes by $(-1)^{aq}$ under $n\mapsto n+q$. Choose $b$ with $ab\equiv1\bmod q$. Comparing the shift $n\mapsto n+b$ gives

$$
 c_m e(-(m+\gamma)b/q)=e(ab^2/(2q))c_{m+1}.
$$

Hence the $c_m$ have constant modulus $q^{-1/2}$ by Parseval, and their phases are quadratic in $m$ modulo one, by multiplying the successive ratios.

Set $z_0=N^{-2}-i(\tau-a/q)$, so $\Re(1/z_0)=q^2H^2$. Poisson summation gives

$$
 U_N=(S_N z_0)^{-1/2}\sum_{m\in\mathbb Z} c_m
          \exp\!\left(-\frac{\pi}{z_0}
                       (x-(m+\gamma)/q)^2\right).
$$

The squared prefactor after the common coefficient modulus is $NH/S_N\asymp H$. Divide by the nearest summand and reflect if necessary. By the quadratic phases the ratio sum has the form
$\sum_j w^{j^2}z^j$ with $|w|=e^{-\pi H^2}$ and $|z|=e^{2\pi H^2D}$. The factorization in [the proof of (11)](theta-line.md) applies since $H^2\ge1/2$. Its modulus is at most a constant and is bounded below by a positive constant times
$1-e^{-\pi H^2(1-2D)}\gtrsim 1-2D$. The nearest summand supplies $e^{-2\pi H^2D^2}$ in the intensity. This proves (2).

## Counting the rational arcs

For $h>1$ the arcs where a particular fraction gives height greater than $h$ are disjoint modulo one, taking distinct fractions modulo one. Indeed the determinant of $(q,N^2(q\tau-a))$ and the corresponding vector for another fraction has magnitude at least $N^2$ for two distinct reduced rationals. Both vectors cannot have length below $N/h$. With $\varphi$ Euler's totient and $B=N/h$, this gives

$$
 \Pr\{H>h\}=\frac2{N^2}\sum_{q\le B}\frac{\varphi(q)}q
                                            \sqrt{B^2-q^2}
       =\frac{3}{\pi h^2}
          +O\left(\frac{\log(2+N/h)}{Nh}\right).                     \tag{3}
$$

The $q=1$ arc is counted once across the boundary. For the estimate, expand $\varphi(q)/q=\sum_{d\mid q}\mu(d)/d$ with the Möbius function. For $B\ge1$, the decreasing semicircle gives
$\sum_{k\le B/d}\sqrt{B^2-d^2 k^2}=\pi B^2/(4d)+O(B)$ by integral comparison. Sum over $d\le B$ and use $\sum_{d\ge1}\mu(d)/d^2=1/\zeta(2)=6/\pi^2$. When $B<1$ the empty sum also satisfies the estimate. Directly the first expression is $O(h^{-2})$ uniformly.

For $Y=2\pi H^2D^2$ and $s\ge2$, condition on $D$ in (3). Since $\mathbb E D^2=1/12$, this yields

$$
 \Pr\{Y>s\}=\frac1{2s}
        +O\left(\frac{\log(2+N/\sqrt s)}{N\sqrt s}\right).
$$

The error in (2) has exponentially decreasing tail by the uniform $O(h^{-2})$ bound and the uniform law of $D$. Thus for large $s$ we can compare at $s\pm K'\log s$, losing probability at most $O(s^{-2})$ for a fixed sufficiently large $K'$. It follows that

$$
 \Pr\{L_N>s\}=\frac1{2s}+
 O\left(\frac{\log s}{s^2}+\frac{\log(2+N/\sqrt s)}{N\sqrt s}\right).   \tag{4}
$$

This proves the second line of (1). Also $\Pr\{L_N>s\}\lesssim1/s$ uniformly, by splitting (2) at $s/2$. Since $Y\le\pi N^2/2$, the tail is exponentially small for $s\ge4N^2$. Both errors in (4) have bounded integral from a fixed large threshold to $4N^2$, using $v=\sqrt s/N$ in the second one. Integration proves the last line of (1). Finally
$\mathbb E(1-e^{s-L_N})_+=\int_0^\infty e^{-v}\Pr\{L_N>s+v\}\,dv$. Apply dominated convergence after multiplication by $s$.

## Transfer to unit line waves

For the line, let $M$ be the intensity averaged over spatial shifts in $[-1,1]$ with the uniform probability. Take $g$ a unit Gaussian on the line, $g_R(x)=R^{-1/2}g(x/R)$, and normalize $g_R(x)U_N(0,x)$ in $L^2(\mathbb R)$. These are among the exact waves of [the line theorem](theta-line.md). For each fixed $N$, as $R\to\infty$ their evolved intensities $\rho_{N,R}$ and their averages $M_{N,R}$ satisfy, uniformly on $[-1,1]$,

$$
 \|\rho_{N,R}-|g_R|^2 |U_N|^2\|_1=o(1),
 \qquad \|M_{N,R}-|g_R|^2\|_1=o(1).
$$

Indeed the initial squared norm tends to one by replacing the envelope density by its means on period cells, with $O(1/R)$ error in $L^1$ times a constant for fixed $N$. Each mode propagates with the translated envelope
$(e^{it\partial_x^2/(4\pi)}g_R)(x-nt)$. This differs from $g_R$ by $o(1)$ in $L^2$ uniformly in time for each $n$. Sum by absolute summability at fixed $N$. For the second claim move the slowly varying envelope outside the average, using its translation continuity after scaling. The periodic average is exactly one.

Using normalized time measure $dt/2$, write $d\lambda=dt\,dx/2$ on the slab. For any fixed positive integer $N$ and $s\ge0$, the envelope replacement therefore gives

$$
 \lim_{R\to\infty}\int (M_{N,R}-e^s\rho_{N,R})_+\,d\lambda
      =\mathbb E(1-e^{s-L_N})_+ .                                    \tag{5}
$$

The same passage works after integrating $s$ up to any fixed cutoff, by bounded convergence. The order of the limits matters. Take the envelope large only after fixing the bandwidth and all required penalties.

This gives the following consequences.

* In the class (1) of [the line theorem](theta-line.md), the supremum of the left integral of (5) is of order $1/s$ as $s\to\infty$, with lower limit after multiplication by $s$ at least $1/2$. Use any $N$ with $s/N^2\to0$ and then (5). These waves satisfy (V).
* The supremum of $\int M\min(B,\log^+(M/\rho))\,d\lambda$ over that class grows at least as $\tfrac12\log(1+B)-O(1)$ and at most as $O(\log(2+B))$. For the lower bound, the truncated integral differs from $\int_0^B\int(M-e^s\rho)_+\,d\lambda\,ds$ by a number between zero and one, by scalar integration. The same holds on the circle. Apply (1) and (5) with $N^2\ge B$. The upper bound follows from the weak estimate.
* In particular the untruncated relative entropy $\int M\log(M/\rho)\,d\lambda$ is unbounded, since the negative part has integral at most one. In the same way no bound is possible for the moment of $\log^+(M/\rho)/\log(2+\log^+(M/\rho))$ under $M$. For this last statement use the lower tail $c/s$ simultaneously through $s\le N$ in (4) on the circle, or (5) integrated against the derivative of $s/\log(2+s)$ up to $N$. This derivative is positive and comparable to $1/\log s$ for large $s$. The weighted scalar integration still costs at most a constant since the derivative is bounded.

## Consequences for the proposed entropy and Fisher tests

The time rescaling $t=4\pi t_{\rm free}$ places this example inside the usual free slab $[-1/2,1/2]$. The divergence persists for a fixed Gaussian average in space, and for the full-angle oscillator with its ground-state Gaussian average. For the free estimate, any new convolution kernel dominating a constant $c>0$ times the interval kernel gives
$(M_{\rm new}-e^s\rho)_+\ge c(M-e^{s-\log c}\rho)_+$. For the oscillator use the [lens relation](oscillator.md) on the same time subinterval. In free coordinates the Gaussian kernels have that same domination uniformly, and the angular Jacobian is bounded above and below there. These arguments preserve the logarithmically growing lower bound for the integrated penalties up to positive constants. The penalties at any fixed finite cutoff can also be tested on finite Hermite sums because the $L^1$ changes in either density on a normalized time interval are at most twice the norm error for unit inputs. Thus the uniform relative entropy bound discussed with the [Jensen zero formula](translation.md) is false even on that dense test class. The [regularized criterion](green.md) requires only sublinear growth in the cutoff. Logarithmic growth is compatible with that criterion.

The proposed uniform weighted Fisher integral in [the same notes](translation.md) would imply the false free Gaussian entropy bound. For clarity, write $D_v=G_{\sqrt v}*\rho$ with $G_r$ of variance $r^2$. For $0<v<1$,

$$
 \int D_1\log(D_1/D_v)\,dx=
 \tfrac12\int_v^1\int D_1\big( |\partial_x\log D_w|^2
              -\partial_x\log D_1\,\partial_x\log D_w\big)\,dx\,dw .
$$

Differentiate by the heat equation and integrate by parts, as in the linked notes. On finite Hermite inputs all positive-variance averages are positive Gaussian times polynomial, so these operations hold on compact positive variance intervals. The integral of $D_1|\partial_x\log D_1|^2$ is at most one by Gaussian Cauchy–Schwarz. A uniform bound of the other square integrated down to zero would thus bound the left side uniformly after time integration. Let $v\downarrow0$ by Fatou applied to the nonnegative integrand $D_1\log(D_1/D_v)-D_1+D_v$. This contradicts the Gaussian lower bound just proved.

The entropy obstruction concerns a sufficient estimate. It is not a counterexample to observability. In particular (1) measures an exceptional set that shrinks as the intensity threshold decreases.

[Checks](../../../checks/plane-line/check_theta_line.py) include the rational-time coefficient phases and exact rational-arc counts.
