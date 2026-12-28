# Why a cone bound with arbitrary varying amplitudes fails

One might try to sum the propagation in [onelevel.tex](onelevel.tex) before treating the stopped sum. If the amplitudes at different times could be chosen independently, the input from the free equation would already give the needed propagation. Here is a negative result for this proposed holomorphic lemma.

There are entire functions $F_m$, continuous positive weights $b_m$ on $[0,1]$, and compact $E_m\subset[0,1]$ of measure tending to one with

$$
\sup_{t\in E_m}|F_m(t)|/b_m(t)\le e^{-m^{1/4}},
 \qquad |F_m(t+s-ir)|\le C_B b_m(t)
 \quad (0<r,\ |s|\le Br,\ 0\le t\le1),
$$

yet for all $t\in[0,1]$,

$$
\int_0^4 r |F'_m(t-ir)|^2\,dr\ \ge c b_m(t)^2 .
$$

All constants are independent of $m$. One may additionally have $b_m\le1$ and $|F_m|\le1$ throughout the lower half-plane.

## Construction

Let $M=M_m$ be a large integer and $n_j=2\pi M^j$ for $1\le j\le m$. Set

$$
F_m(z)=\exp\!\left(-m+\sum_{j=1}^m e^{-in_j z}\right),\quad
 S_j(t)=\sum_{i=1}^j\cos(n_i t),\quad
 b_m(t)=\exp\!\left(-m+\max_{0\le j\le m} S_j(t)\right),
$$

including $S_0=0$. At height $r$, compare the exponent with the prefix through the last index satisfying $r n_j\le1$. On this prefix the individual differences from the boundary contributions have modulus at most $(1+B)r n_j$, summing to at most $2(1+B)$. The later contributions have sum in modulus at most $\sum_{i\ge0}e^{-2^i}$ when $M\ge2$. This proves the cone estimate.

At a given $t$, choose a maximizing prefix of length $j$. If it is empty use $j=1$, so the prefix is within one of the maximum. On $1/n_j\le r\le2/n_j$, the same comparison (with threshold two) gives $|F_m(t-ir)|\ge c_1 b_m(t)$. The logarithmic derivative has modulus at least

$$
n_j\left(e^{-2}-\frac1{M-1}-\sum_{h\ge1}M^h e^{-M^h}\right)\ge c_2 n_j
$$

for $M$ large. The integral over this single interval gives the asserted lower bound.

## Size of the retained set

Take $E_m=\{t:\max_j S_j(t)-S_m(t)\ge m^{1/4}\}$. The first inequality is immediate. For fixed $m$, as $M\to\infty$ the phases $M t,\ldots,M^m t$ modulo one become jointly Haar in distribution, by integrating each nonconstant character and using eventual nonvanishing of its integer polynomial frequency. The boundary of the displayed event in the phase torus has measure zero since a nonempty sum of independent cosines has a continuous distribution.

For the independent phases the drawdown has the distribution of the maximum of the partial sums of independent cosines, by reversing and negating the increments. For completeness, for a symmetric random walk with increments bounded by one and maximum $R_m$, reflection after first reaching $a>0$ sends paths ending above $a+2$ to distinct paths reaching $a$ and ending below $a$, preserving their probabilities. Therefore $\Pr(R_m\ge a)\ge \Pr(S_m\ge a)+\Pr(S_m>a+2)$. Both terms tend to $1/2$ for $a=m^{1/4}$ by the central limit theorem. Choose $M_m$ large after $m$ so the torus approximation costs at most $1/m$. This proves the assertion.

At each ray the actual free solution additionally has a relation between distinct spatial frequencies and their squared temporal frequencies. The constructed product has no such compatibility with a common family of neighboring rays. The example rules out a purely scalar extension of the cone lemma. It does not give an invisible Schrödinger wave.
