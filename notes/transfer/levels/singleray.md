# A free Schrödinger wave with a weighted cone obstruction on one ray

This is a realization of the lacunary product in the last section of [phase.md](phase.md). It concerns one ray, not an integral over spatial base points or a positive packet-mass set of rays.

Fix a smooth partition $\sum_{k\in\mathbb Z}\psi(\xi-k)=1$ with $\operatorname{supp}\psi\subset(-1,1)$, so $\psi=1$ near zero. For a compact-spectrum wave $u(z,x)=e^{-izD_x^2}f(x)$, $D_x=-i\partial_x$, use $u_k=\psi(D_x-k)u$ and

$$
D(t,x)=\sum_k\int (1+h^2)^{-10}|u_k(0,x-2kt-h)|^2dh.
$$

There are unit data, sets $E_n\subset[0,1]$ of measure bounded below, and weights $b(t)=\sqrt{D(t,0)}$ such that for $F(z)=u(z,0)$

$$
\sup_{t\in E_n} |F(t)|/b(t)\to0,\qquad
 \sup_{t\in E_n,\ 0<r\le H,\ |s|\le A r}|F(t+s-ir)|/b(t)
           \le C_{A,H}
$$

for every fixed $A,H>0$, yet

$$
\liminf_n\int_{E_n}\int_0^4 r|F'(t-ir)|^2/b(t)^2\,dr\,dt>0.
$$

## Selecting times

Take $a=1/2$ and $n$ factors, now $\nu_j=N_j^2$ with $N_1=2^{n^2}$, $N_{j+1}=N_j^4$. The product estimates still apply, using the minimum ratio of adjacent frequencies. For uniform time in $[0,2\pi\lfloor \nu_1/(2\pi)\rfloor/\nu_1]\subset[0,1]$, the fractional part of $t\nu_1/(2\pi)$ is uniform. Hence the independent-digit coupling of [phase.md](phase.md) holds with mixed radices $\nu_{j+1}/\nu_j$, by using a further arbitrarily large radix after the last factor.

Let $P_j(z)=\prod_{l\le j}(1+a e^{-iz\nu_l})$ and $M(t)=\max_{0\le j\le n}|P_j(t)|$, with empty product one. On a set $E_n$ of times of uniformly positive measure,

$$
|P_n(t)|\le e^{-\sqrt n},\qquad
       \sum_{j=0}^n|P_j(t)|^2\le C M(t)^2 .
$$

For the first condition use the central limit theorem as in [phase.md](phase.md). For the second, consider the centered independent walk $S_j=\sum_{l\le j}X_l$ coupled to $\log|P_j|$, with $X_l$ distributed as $\log|1+a e^{2\pi iU}|$ for uniform $U\in[0,1]$. The absolute errors of all log prefixes are $o(1)$, by the Lipschitz bound and the sum of the reciprocal radices. The increments and their negatives obey

$$
\Pr(\max_{0\le j\le l} S_j\le h)\lesssim (1+h)/\sqrt{1+l}
       \qquad (h\ge0).
$$

To see this take $l\ge1$, $h\le\sqrt l$, and stop at the first exit below $-\sqrt l$ or above $h$. The overshoot is bounded. Optional stopping for the walk and the squared walk minus variance times time gives probability $O((1+h)/\sqrt l)$ for the lower exit and expected exit time $O((1+h)\sqrt l)$. These identities follow first by stopping also at $m$ and letting $m\to\infty$, since the stopped positions are bounded and the squared identity first implies finite mean exit time. Markov proves the claim. The backward and forward excursions from index $j$ are independent, so

$$
\Pr(\max_{0\le i\le n}S_i-S_j\le h)
   \lesssim (1+h)^2/\sqrt{(1+j)(1+n-j)}.
$$

Integrating against $2e^{-2h}$ and summing in $j$ bounds the expected squared-prefix ratio by an absolute constant. The coupling changes all log prefixes by $o(1)$. Markov with a sufficiently large constant retains a positive part of the central-limit event.

## The packets and their density

Fix Schwartz $g$ of compact Fourier support with $g(0)=1$, and put

$$
f(x)=g(x/B)\sum_{I\subset\{1,\ldots,n\}}a^{|I|}
           e^{ix\xi_I},\qquad \xi_I=\sqrt{\sum_{j\in I}\nu_j}.
$$

Normalize only at the end, since the conclusion is homogeneous. Take $B$ arbitrarily large after $n$. The subset sums are distinct by superincreasing growth, so we can arrange disjoint Fourier bumps and
$\|f\|_2^2=B\|g\|_2^2(1+a^2)^n$. Fourier inversion gives $u(z,0)$ and its first derivative within $o(1)$ in absolute value of $P_n(z)$ and its derivative on $|\Re z|\le n^2+2$, $0\le-\Im z\le n$. Indeed for fixed $n$ the $\xi_I$ bump amounts to integrating the continuous multiplier $e^{-iz(\xi_I+\eta/B)^2}$ or its derivative against $(2\pi)^{-1/2}\widehat g(\eta)d\eta$, uniformly on this compact rectangle.

All terms with $\max I=j$ lie in the unit packet at $N_j$, and the empty term at zero. Uniformly on $0\le t\le1$,

$$
D(t,0)=\left(\int(1+h^2)^{-10}dh\right)
          \left(1+a^2\sum_{j=0}^{n-1}|P_j(t)|^2\right)+o(1).
$$

Indeed for $s=\sum_{l\in I,l<j}\nu_l$, $j\ge2$,

$$
\xi_I-N_j=O(N_{j-1}^2/N_j),\qquad
 2N_j(\xi_I-N_j)=s+O(N_{j-1}^4/N_j^2).
$$

The first estimate ensures that the entire group lies on the plateau of $\psi$ for large $n,B$. At the point $-2N_jt-h$ in the definition of $D(t,0)$, remove the common carrier to get $aP_{j-1}(t)$ up to an error $O((1+a)^n(1+|h|)2^{-n^2})$ before the envelope. The formula is exact at $j=1$. The polynomial weight absorbs this bound even after squaring and summing, and the envelope tends to one by dominated convergence for fixed $n$, uniformly in $t$. All requirements on $B$ are simultaneous by choosing it after $n$.

## Cone bounds and the area lower bound

On $E_n$ the maximizing prefix has length $k<n$, so $\sqrt D\asymp M$, with both comparisons uniform by the density formula and prefix estimate. To check the cone estimate, for each factor with $\nu_jr\le1$ its modulus at $t+s-ir$, $|s|\le Ar$, is bounded by its boundary modulus at $t$ times $\exp(C_A\nu_jr)$, since the latter modulus is at least $1-a$. The remaining factors contribute at most $\exp(a\sum_{\nu_jr>1}e^{-\nu_jr})$. Both exponential losses are uniformly bounded by lacunarity. Thus $|P_n(t+s-ir)|\le C_A M(t)$, and the absolute approximation error for $F$ is $o(1)$ at any fixed aperture and height for large $n$. The desired boundary smallness follows from $M\ge1$.

For each $t\in E_n$ put $d=\nu_{k+1}$. On $1/d\le r\le2/d$, the product of the other factors has modulus comparable to $M(t)$, since earlier logarithms change by $O(\sum_{j\le k}\nu_j/d)=o(1)$ and later logarithms cost $O(\sum_{j>k+1} e^{-\nu_j/d})=o(1)$. The logarithmic derivative term of index $k+1$ has modulus at least $a e^{-2}d/(1+a)$, and the remaining terms cost $O(\sum_{j\le k}\nu_j+\sum_{j>k+1}\nu_j e^{-\nu_j/d})=o(d)$. Because the active factor is bounded below by $1-a$, $|P_n'(t-ir)|\gtrsim d M(t)$, and the same bound holds for $F'$. Integration over this height interval gives a uniform positive lower bound for the normalized area at every such time.

Dividing the input by its norm divides both $F$ and $b$ by exactly that norm, leaving all conclusions unchanged. This example does not produce a failure of spatial translation or of observability. Indeed the velocity-zero packet has squared mass $(1+a^2)^{-n}$ after normalization, and the calculation is on its single central ray.

## A version with asymptotically full time measure

One may take $E_n=\{t:\log M(t)-\log|P_n(t)|\ge n^{1/4}\}$. Its complement has length $O(n^{-1/4})+o(1)$, by the upper bound for the maximum of the reversed negated walk and the same coupling. The density lower bound $D(t,0)\gtrsim M(t)^2$ holds on all times in the original unnormalized formulation. Even a terminal maximum has a predecessor within factor $1+a$. Thus the cone upper bounds hold on all times, and the normalized boundary values tend to zero uniformly on this larger $E_n$. For the integrated lower bound restrict to the original positive-measure subset, retained by the new threshold. Only the time coverage has been increased. There is still no positive spatial measure conclusion.
