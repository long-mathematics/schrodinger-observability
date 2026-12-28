# A scalar Hardy obstruction on a strip of base points

Working note. The example concerns an attempted direct use of the area estimate in [recombine.md](recombine.md) in the time variable on individual moving rays. It strengthens the single central-ray test in [singleray.md](../levels/singleray.md) to a fixed positive fraction of the mass of one whole packet, with uniform cone bounds. It also explains a limitation of restricting a potential counterexample to one frame.

## Statement

Use the smooth unit-frequency partition and transported densities of [onelevel.tex](../levels/onelevel.tex), the time slab $[0,1]$, and $D_x=-i\partial_x$. Take packet zero as the frame. There are unit compact-spectrum line data with free waves $u_n$, measurable $E_n\subset[0,1]\times[0,1]$, and a constant $c>0$ such that

$$
\begin{aligned}
 |E_n|&\ge c, &
 \iint_{E_n}D_0&\ge c\int_{\mathbb R}D_0(0,y)\,dy ,\\
 \sup_{(t,y)\in E_n}\frac{|u_n(t,y)|}{\sqrt{D(t,y)}}&\longrightarrow0, &
 \inf_{(t,y)\in E_n}\frac{1}{D(t,y)}
        \int_0^4 r\,|\partial_t u_n(t-ir,y)|^2\,dr&\ge c .
 \end{aligned}                                                     \tag{1}
$$

The cone bound

$$
\sup_{(t,y)\in E_n,\ 0<r\le H,\ |s|\le Br}
       \frac{|u_n(t+s-ir,y)|}{\sqrt{D(t,y)}}\le C_{B,H}             \tag{2}
$$

holds for every fixed $B,H$. Even the near part where the Poisson extension of the indicator of $E_n$ along the ray is bounded below gives a lower bound in the **integrated** area test below.

In particular spatial averaging over the base coordinate $y$ of an individual frame, even with its own packet probability measure, is insufficient for this varying-amplitude extension of the holomorphic lemma. In this construction the packet-zero mass and total density mass of the event both tend to zero. Thus (1) gives no counterexample to (V).

## Clock choices

Write $A_j=n^{2j}$, $j=1,\ldots,n^2$, for $n\ge2$. Fix a smooth nonzero $2\pi$-periodic function $P$ supported inside an arc of length less than $\pi/2$, of mean zero and normalized squared mean one. For instance take a normalized derivative of a smooth bump. Write its Fourier coefficients as $b_\ell$. Take $1\le|\ell|\le n$ in the sums below. The truncated series $P_n$ and all their derivatives converge uniformly to those of $P$. The function

$$
V(\theta)=\sum_{\ell\ne0} b_\ell
      (e^{-\ell^2}-e^{-4\ell^2}) e^{i\ell\theta}
$$

is nonzero and real analytic as a complex-valued function of the real argument. Choose a fixed open arc $U$ outside the support of $P$ with $|V|\ge c_0>0$ throughout $U$.

Choose dyadic integers $s_j$ successively, each arbitrarily large after the previous choices. At level $j$ the success times satisfy

$$
s_j^2 t\bmod 2\pi\in (0,1/n).
$$

Let $T_j$ denote the first successes at this level. To arrange $\sum_j |T_j|\ge1-o(1)$, before choosing $s_j$ let $S_j$ be the still unsuccessful set. It is a finite union of intervals up to endpoints. By counting full cycles in each, for sufficiently large $s_j$ one gets $|T_j|\ge |S_j|/(4\pi n)$ whenever $S_j$ has positive length. This gives exponentially small remaining measure in $n$.

Also before choosing $s_j$, take $g_j\in C_c^\infty((-1,2))$ between zero and one such that $g_j=1_{S_j}$ on $[0,1]$ outside a set $Z_j$ of length at most $n^{-4}$. This is possible by smoothing near finitely many endpoints. At each successful time outside $\bigcup_jZ_j$, if $i$ is the first success, then

$$
g_j(t)=1_{\{j\le i\}}\quad\text{for all }j.
                                                                    \tag{3}
$$

No gate depends on the clock being chosen at its own stage. The rapidly increasing carrier scales allow the earlier clocks to be encoded by the spatial initial envelopes.

## Free realization

Take a fixed nonzero Schwartz function $f_0$ with Fourier support in a small interval centered at zero, inside the plateau of the packet partition. Choose a smooth multiplier $\chi$ supported in that same plateau and identically one near zero. Before the final common normalization take initial datum

$$
f_0(x)+\sum_{j=1}^{n^2}\sum_{1\le|\ell|\le n}
        A_j b_\ell\, e^{ikx}\chi(D_x)
                    [g_j(-\,\cdot\,/(2k))](x),
                        \qquad k=\ell s_j .                        \tag{4}
$$

Insist on $s_1\ge n^4$ and $s_j>10n s_{j-1}$, so all packets are distinct and orthogonal. Each is exactly in the named unit band. All assertions about ratios are invariant under the common normalization.

At $|y|\le3,\ 0\le t\le1$, the evolved $(j,\ell)$ term can be replaced by

$$
A_j b_\ell\, e^{iky-ik^2t} g_j(t).                         \tag{5}
$$

For a multiplier $m_d(D_x)$ with

$$
m_d(\xi)=e^{-\xi^2/d^2}-e^{-4\xi^2/d^2},
                   \qquad d\ge1,
$$

the analogous replacement inserts $m_d(k)$ in (5), simultaneously in all $d$. Indeed before the cutoff the demodulated wave is

$$
(e^{it\partial_z^2/(4k^2)}g_j)(t-y/(2k)),
$$

up to the scalar coefficient. In Fourier inversion in $z$, the cutoff and extra multiplier have arguments $-\xi/(2k)$ and $k-\xi/(2k)$ respectively. The uniform derivative bound on the multipliers and finite Schwartz moments prove uniform convergence of the envelope to the desired expression as $|k|\to\infty$ with $g_j,n$ fixed.

Similarly the transported density of this term obeys

$$
D_k(t,y)=\kappa A_j^2 |b_\ell|^2 |g_j(t)|^2+o(1),
          \qquad \kappa=\int_{\mathbb R}(1+z^2)^{-10}\,dz .           \tag{6}
$$

Indeed the initial envelope evaluated at $y-2kt-z$ tends to $g_j(t)$ uniformly for bounded $z$, with a bound for all $z$ from Fourier inversion. Integrate the square against the weight. At each step choose $s_j$ large enough that the sum over its modes of the absolute uniform errors in each of (5), its multiplier version, and (6) is at most $n^{-4}$. The requirements are compatible with the clock count. The total errors are then $O(n^{-2})$.

## The event and the area bound

For successes outside the discarded time sets, denote the first successful index by $i=i(t)$. Keep the points $y\in[0,1]$ for which $s_i y\bmod2\pi\in U$. This defines $E_n$. Its measure stays bounded below by counting periods, and $D_0$ before normalization is fixed and bounded below on $[0,1]$ by the strictly positive weight convolved with $|f_0|^2$.

On every retained time, throughout $|y|\le3$, equations (3), (5) and (6) give before normalization

$$
\frac{D(t,y)}{A_i^2}=\kappa+o(1),\qquad
 \frac{u(t,y)}{A_i}=P(s_i y)+o(1),\qquad
 \frac{m_{s_i}(D_x)u(t,y)}{A_i}=V(s_i y)+o(1).                    \tag{7}
$$

All estimates are uniform. The earlier amplitudes sum to $O(n^{-2})A_i$, and the fixed initial packet has uniformly bounded contributions. The successful clock allows removal of $e^{-i\ell^2s_i^2t}$ at cost at most $n^{-1}\sum_\ell \ell^2|b_\ell|$. The remaining Fourier tails tend to zero by smoothness. Thus the measured wave on the event is $o(\sqrt D)$, while the indicated heat difference has modulus at least a fixed multiple of $\sqrt D$. Vertical Cauchy–Schwarz gives

$$
|m_{s_i}(D_x)u(t,y)|^2
     \le (\log4)\int_{1/s_i^2}^{4/s_i^2}
                       r|\partial_t u(t-ir,y)|^2\,dr .
$$

This proves (1). For (2) the complex propagator from the same real time has absolute kernel at most $C_B r^{-1/2}e^{-c_B z^2/r}$ at displacement $z$. Use the uniform local bound (7) through displacement one. Beyond one use the unit-cell Bessel bound
$\int_{b}^{b+1}|u(t,y+z)|^2\,dz\le C(1+|b|)^{20}D(t,y)$,
obtained by a translated bandlimited Schwartz majorant and the weighted unit packet estimates. Gaussian decay absorbs these powers uniformly for $0<r\le H$.

For any fixed sufficiently small $\tau>0$, remove from $E_n$, at each $y$, the times in first dyadic subintervals of $[0,1]$ where the density of the time section of $E_n$ falls below $\tau$. The total area removed is at most $\tau$. For any remaining point and $0<r\le1$, the Poisson average $\rho(t,r,y)$ along that ray of the original indicator is at least $c_1\tau$, using a dyadic interval through the point of length between $r$ and $2r$. Consequently even

$$
\frac{1}{\int_{\mathbb R}D_0(0,y)\,dy}
 \iint_{E_n}\frac{D_0(t,y)}{D(t,y)}
    \int_0^4 1_{\{\rho(t,r,y)\ge c_1\tau\}}\,r
                        |\partial_t u(t-ir,y)|^2\,dr\,dt\,dy
$$

has a positive lower limit. Thus the obstruction persists in the high Poisson-density part of the direct area approach.

## Why the normalization prevents a global counterexample

In the recursive choice of $s_j$ we may insist that each smooth cutoff retains at least half the squared norm of the corresponding envelope. This follows by Plancherel and dilation with $g_j$ fixed, including the vacuous case of a zero envelope. The squared norm of (4) is therefore at least

$$
c\sum_j A_j^2 s_j\int |g_j|^2
 \ \ge\ c\sum_j A_j^2 s_j |T_j\setminus\textstyle\bigcup_l Z_l| ,
$$

using $\sum_{1\le|\ell|\le n}|b_\ell|^2\ge1/2$ eventually. The first level alone makes this lower bound diverge. On the other hand the unnormalized event density integral is at most $C\sum_j A_j^2 |T_j\setminus\bigcup_l Z_l|$ by (7). After normalization it is $O(1/s_1)$, and the packet-zero proportion tends to zero as well. The test therefore excludes a uniform implication on each individual packet probability space. It does not exclude a bound after summing over the entire transported ensemble, which is the missing distinction.
