# The tangent multiplier, its smooth angular pieces and the critical edge

This note concerns linearized synthesis. The letter g denotes a selected detector supported in the time slab J, $0\le g\le1_E$. Write $g_N$ for its spatial LP projections to $N\le|\omega|\le2N$, for dyadic $N\ge 1$. Harmless finite families or enlarged supports work after adjusting constants. Write $e_k(t,x)=e^{ikx-ik^2t}$. Use the full line transform normalized unitarily, suppressing fixed constants. The linearized signed operator on exact plane waves is

$$
S(g)f=\int \widehat f(k)e_k\, B_k g\,dk,\qquad
 \widehat{B_k g}(\sigma,\omega)
 =i\operatorname{sgn}(\sigma+2k\omega)\widehat g(\sigma,\omega).
$$

The multiplier admits two useful descriptions. At output $(\tau,\xi)$, the input g has frequency $(\sigma,\omega)=(\tau+k^2,\xi-k)$, so

$$
\sigma+2k\omega=\tau+\xi^2-\omega^2.
$$

Thus the positive triangular part is multiplication $u g$ truncated by the radial order $|\omega|<\sqrt{\tau+\xi^2}$, with zero output if $\tau+\xi^2\le0$. Equivalently, for the roots $a=\xi-\sqrt{\tau+\xi^2}$, $b=\xi+\sqrt{\tau+\xi^2}$, the positive integral is restricted to $a<k<b$. In particular if $\omega>0$ and $k$ is close to a, the input slope $c=-\sigma/(2\omega)$ obeys the exact identity

$$
c-a=-\frac{(k-a)^2}{2\omega}.
$$

The slope error is quadratic. The other edge has the same formula with b in place of a.

## Uniform estimates on individual angular windows across all spatial scales

For each N choose *one* number $1\le n=n_N\le N$. Choose g by [aperture.md](aperture.md) with averaging scale $1/n_N$ for each $g_N$. Thus

$$
\sup_{t,x}\sum_N K_{n_N}*_x|g_N|^2(t,x)\le C,
 \qquad K_n(x)=c_0 n(1+n^2x^2)^{-10}.
 \tag{A}
$$

Use essential suprema throughout. First take the smooth angular multiplier

$$
H_{N,k}g_N=\Phi\big((D_t+2kD_x)/(Nn),D_x/N\big)g_N
$$

with fixed smooth compactly supported $\Phi$. Put

$$
S_N f=\int e_k\widehat f(k)H_{N,k}g_N\,dk .
$$

Then

$$
\sum_N\|S_N f\|_{L^2_{t,x}}^2\lesssim C\|f\|_2^2.\tag{B}
$$

When $n_N\le c N$ for a sufficiently small fixed c depending on support, the same estimate holds for the squared norm of the sum. The constants depend on finitely many Schwartz seminorms of the defining kernels.

To prove this use a smooth bounded-overlap partition $\theta((k-p)/n)$ with $p\in n\mathbb Z$ and $|k-p|\le 2n$. For each block the output has

$$
|\xi-p|\lesssim N,\qquad
 |\tau+2p\xi-p^2|\lesssim Nn.
$$

Indeed the second expression before absolute values equals $\sigma+2k\omega+2(p-k)\omega-(k-p)^2$. If n is small compared with N, $|\xi-p|\asymp N$, and at each output only a bounded number of p occur, by the derivative in p. If n is comparable to N the same conclusion follows from the first bound. Also $\tau+\xi^2=\omega^2+O(Nn)$, proving finite overlap over N in the small case. It therefore suffices to sum the block norms squared.

In the variable $v=(k-p)/n$, expand $\Phi(r+2v w,w)$ in a Fourier series on $[-4,4]$ after multiplying by a cutoff equal to one on $[-2,2]$. Here $r=(\sigma+2p\omega)/(Nn)$, $w=\omega/N$. The coefficients $\Phi_m(r,w)$ have common compact support and all smooth seminorms decay faster than any power of $\langle m\rangle$. A block becomes a sum of products $F_{p,m}G_{p,m}$ with

$$
F_{p,m}=\int e_k\widehat f(k)\theta((k-p)/n)e^{i\pi m(k-p)/(4n)}\,dk,
 \qquad G_{p,m}=\Phi_m\big((D_t+2pD_x)/(Nn),D_x/N\big)g_N .
$$

By the smooth convolution formula and Cauchy, the squared product norm is bounded by

$$
C_A\langle m\rangle^{-A}\iint |g_N(t,x)|^2
     \int_{\mathbb R^2}\langle r,w\rangle^{-A}
    |F_{p,m}(t+s,x+2ps+z)|^2 dr\,dw\,dt\,dx,
 \quad s=\frac r{Nn},\ z=\frac wN.
$$

For fixed t,x,r,w,m the sum of these last squares over p is at most

$$
C\langle r,w,m\rangle^{C_1}(K_n*_x|u(t)|^2)(x),
 \qquad u(t)=e^{-itD_x^2}f.
$$

Indeed, up to scalars of modulus one, each is a squared smooth projection of $u(t)$ at x with the same multiplier in $(k-p)/n$, namely $\theta(v)e^{i\pi m v/4+i n z v-i n^2s v^2}$. Its inverse kernel has Schwartz bounds with polynomial dependence on the displayed parameters since $n\le N$. Modulate this spatial kernel by $p\in n\mathbb Z$, periodize the product with $u(t,x-\cdot)$ at period $2\pi/n$, and apply Fourier-series Plancherel and Cauchy with summable polynomial weights on the translates. This gives exactly the asserted bound. Integrate, sum m by Minkowski with A sufficiently large, sum N and use (A) against $|u|^2$ on J. This proves (B).

## Smooth windows on the actual packets, and an unsmoothed fixed-width window

With $v_k=m(D_x-k)e^{-R(D_x-k)^2}f$ as in the tangent note, $V_k=e^{ik^2t}v_k(x-2kt)$, $a_R=\sqrt{2R/\pi}$, set

$$
\mathcal S_N=a_R\int V_k H_{N,k}g_N\, dk.
$$

Then (B) holds for $\mathcal S_N$ uniformly in $R\ge1$. Indeed change frequency to $q=k+\alpha$ for each fixed residual $|\alpha|\le2$. The plane wave becomes $e_q e^{it\alpha^2}$, and the multiplier becomes $\Phi(r-2\alpha w/n,w)$ in the frame q. This has uniform support and seminorm bounds. Use Minkowski against $a_R |m(\alpha)|e^{-R\alpha^2}d\alpha$ of bounded total mass. The overlap assertion for summation before squaring remains valid for small $n/N$ and N sufficiently large.

For these actual packets one can include the sharp sign of $\sigma+2k\omega$ in $H_{N,k}$ when $n\le n_0$ for **any fixed** $n_0$. Assume (A) also with radius $1/N$. At fixed output the possible k lie in intervals of total length $O_\Phi(1+n_0)$. This follows from the same support calculation with residual error $O(N)$, using $|\xi-k|\asymp N$ for large N. Hence by Cauchy in k and Plancherel

$$
\sum_N\|\mathcal S_N\|_2^2
   \lesssim (1+n_0)a_R^2\int dk\sum_N \|V_k H_{N,k} g_N\|_2^2 .
$$

In the frame $y=x-2kt$, the smooth factor is spatial convolution at scale $1/N$ and temporal convolution at scale $1/(Nn)$. Apply the signed time multiplier *after* this convolution. For each y it is an isometry and $|V_k|=|v_k(y)|$. Thus the sum over N of its squared output integrated in time is at most

$$
C_\Phi\sum_N\int_J(K_N*_x |g_N|^2)(t,y+2kt)\,dt\le C_\Phi C.
$$

Here one imposes (A) at radius $1/N$ as well, which already implies the unaveraged bound. This yields $O((1+n_0)\sqrt R C\|f\|_2^2)$ for the squared norms, acceptable as a polynomial in R. This Cauchy bound for the sharp sign does require the spatial packet envelopes. Applying it directly to single continuous-frequency plane waves would lose localization on events of infinite area.

## A sharper estimate on the critical window, and the residual maximal quantity

Take $n=\sqrt N$, $N$ large, and consider the critical signed part with the multiplier

$$
i\operatorname{sgn}(\sigma+2k\omega)
      \sum_{c\in\mathbb Z}\rho(-\sigma/(2\omega)-c)\,
                              \theta((k-c)/n).
$$

Here $\rho$ is a smooth unit-scale partition supported on $[-1,1]$ and $\theta$ a compact cutoff equal to one on $[-1,1]$. Restrict $\omega>0$, the other sign being identical with the other root. The dependence of the cutoff on the rounded slope is harmless for the estimate below. For each c put $G_c=\rho(-D_t/(2D_x)-c)g_N$ in Fourier multiplier notation. The outputs for individual c have bounded overlap. In fact $|k-c|=O(n)$, $\sigma+2c\omega=O(N)$, and the residual of $V_k$ has modulus at most two. Thus

$$
|\tau+2c\xi-c^2|\lesssim N+n^2=O(N),\quad \xi-c\asymp N .
$$

The possible integers c at each output lie within bounded distance of $\xi-\sqrt{\tau+\xi^2}$.

Choose a smooth odd function b agreeing with the sign outside $[-2,2]$. Replace the multiplier on each c by $i b(k-c)\theta((k-c)/n)$. The correction is supported on $|k-c|\le 2$ and costs $O(\sqrt R C\|f\|_2^2)$ in summed squared norm. To see this, use the output overlap in c and Cauchy in k over this short interval. At each fixed k there are at most five c and $G_c$ is produced in frame k by a smooth multiplier in $((\sigma+2k\omega)/N,\omega/N)$ with uniform seminorms. Apply the fixed-width ray estimate above to both terms of the correction.

Group c in blocks $|c-p|\le n$ with $p\in n\mathbb Z$, breaking overlaps arbitrarily. Fix a smooth cutoff $\Theta$ supported on a large constant enlargement of $[-1,1]$, equal to one throughout the possible $(k+\alpha-p)/n$. Write

$$
A_{n,p}(t,x)=\sup_{I\subset\mathbb R\ \mathrm{interval}}
       |1_I(D_x)\Theta((D_x-p)/n) u(t,x)| .
$$

For each fixed residual $\alpha$, the modified k-integral is bounded by a constant times $A_{n,p}$, by the uniformly bounded variation of $b(k-c)\theta((k-c)/n)$ and the residual-frequency change of variables. Thus the squared block cost is bounded by

$$
C\int A_{n,p}^2\sum_{c\text{ in block}}|G_c|^2.
$$

For each t,x this maximal function obeys

$$
A_{n,p}^2(t+s,x+2ps+z)\lesssim
 \langle n^2s,nz\rangle^{C_1}
      (K_n*_x A_{n,p}^2)(t,x).
$$

Indeed on the support of the smooth projection a further normalized frequency cutoff is identically one, and evolution in frame p across s is convolution with this smooth cutoff times $e^{-is(\xi-p)^2}$. Its Schwartz bounds in scaled variables give the assertion separately for every partial interval by Cauchy.

Partition spacetime into boxes of temporal width $1/N$ and spatial width $1/n$ in coordinates $(t,x-2pt)$. For each such box Q, the localized energy satisfies

$$
\sum_{c\text{ in block}}\int_Q |G_c|^2
 \lesssim_A\int |g_N(t,x)|^2
   \langle N(t-t_Q),n(x-x_Q-2p(t-t_Q))\rangle^{-A}dt\,dx.
$$

To prove this, insert a smooth spatial multiplier equal to one on the spatial band and supported in a fixed enlarged positive annulus. In the scaled dual variables $((\sigma+2p\omega)/N,\omega/n)$, all derivatives of the c-multipliers are uniformly bounded. Indeed $|c-p|n/N\le1$. The supports of these derivatives have bounded overlap in c. For input supported in an arbitrary box $Q'$ of the same grid, Plancherel and the product rule give

$$
\sum_{c\text{ in block}}
 \|\langle N(t-t_{Q'}),n(x-x_{Q'}-2p(t-t_{Q'}))\rangle^m
          G_c[1_{Q'}g_N]\|_2^2
 \lesssim_m \|1_{Q'}g_N\|_2^2.
$$

Here $G_c[\cdot]$ denotes the angular multiplier with the additional cutoff. Restrict to Q, sum in $Q'$ by Minkowski and polynomially weighted Cauchy, and take m sufficiently large. This proves the localized estimate.

Apply the preceding pointwise maximal bound to transfer $\sup_Q A_{n,p}^2$ to each $(t,x)$ on the right of that estimate at polynomial cost in the scaled distance. Sum Q with A sufficiently large. This proves that the sharp critical-window squared norm is bounded by

$$
C_1\sqrt R C\|f\|_2^2+
 C_2\int_J\int\sum_N |g_N|^2
        K_{\sqrt N}*_x\Big(\sum_{p\in\sqrt N\mathbb Z} A_{\sqrt N,p}^2\Big).
 \tag{C}
$$

Here the left side may use summation in N before squaring, since the outputs have modulation comparable to N squared.

For any single N the integral without the sum over N is bounded by $O(\|f\|_2^2)$ by the classical $L^2$ Carleson–Hunt theorem on the line, applied to each smoothly projected band and using bounded overlap of the bands. No estimate uniform over the number of N follows from that theorem by this argument. If the partial sums inside $A_{n,p}$ were replaced by smooth whole projections, (A) would suffice directly by the periodized Bessel estimate above. The maximal quantity in (C) has moving endpoints in each band. The detector lemma in [aperture.md](aperture.md) does not on its own provide a uniform bound for (C). Nor have I controlled the sharp region $\sqrt N\ll |k-c|\ll N$ simultaneously across all angular windows, or the exponential phases. The conclusion (B) is for a single prescribed smooth angular window per spatial scale, and the fixed-width version is for an actual sharp window of bounded width.

[Detector guide](README.md)
