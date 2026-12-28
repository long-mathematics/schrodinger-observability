# A fixed bounded-depth separation condition

This strengthens [part2-switch.md](part2-switch.md). The minimum separation ratio can be fixed independently of the observation tolerance and coverage. The proof uses the estimates in [part2.md](part2.md) and the polynomial stopping rule in [part2-continuous.md](part2-continuous.md). The heavy-leaf argument below is independent of the hierarchy except for isolation of the individual bands. Write $D_x=-i\partial_x$, so the free wave has phase $ix\xi-it\xi^2$.

## Statement

Use a finite binary tree on the occupied integer sites in their natural order as in [part2.md](part2.md), with initial spectra in the unit bands $[k-1,k+1]$ and summed squared norms one. Fix $d\ge1$ and $K_0\ge1$. At a split $I=L\cup R$, put

$$
b_J=1+\operatorname{diam}(J),\qquad b=b_L+b_R,\qquad
 g=\operatorname{dist}(L,R),\qquad R_I=g/b.
$$

Require

$$
R_I\ge A,\qquad b_U\le K_0R_I\quad
       \text{for every descendant at depth }d\text{ below }I.     \tag{F}
$$

If the path terminates sooner, use the leaf. Here $A$ is a sufficiently large fixed absolute constant. In particular take it large enough for the cube separation, the low-correlation dephasing, and separation from the fixed low frequency cutoff in [part2.md](part2.md) and [part2-continuous.md](part2-continuous.md). As in those notes, define $w(x)=(1+x^2)^{-10}$ and

$$
u=\sum_k u_k,\qquad p_k=w*|u_k(0)|^2,\quad
 D_k(t,x)=p_k(x-2kt),\qquad D=\sum_k D_k,\qquad
 H=\sum_k(D_k/D)^2 .
$$

For every sequence satisfying (F) with the same parameters, and arbitrary measurable events on $J\times\mathbb R$, $J=[-1/2,1/2]$,

$$
\int_E |u|^2\to0
              \quad\Longrightarrow\quad \int_E D\to0.              \tag{1}
$$

This gives the full translation estimate (V) within the class since the unit average of the translated intensity is bounded by a constant times $D$ by local Bessel. Equivalently for each tolerance $\epsilon>0$ there is a finite cost depending only on $d,K_0,A,\epsilon$, by taking a contrary sequence and using the constant integral of $D$. It implies uniform moving observation in this class at each fixed coverage and mesh: enlarge the radius in the local Bessel bound to the mesh and integrate that average on the detector, obtaining a positive lower bound by Fubini and unitarity.

## A heavy-band lemma

Here we need only that the sites have pairwise gaps larger than a fixed constant, say ten. We prove for every fixed $\gamma>0$

$$
\int_E|u|^2\to0
      \quad\Longrightarrow\quad \int_{E\cap\{H\ge\gamma\}} D\to0.  \tag{2}
$$

We use the local estimates of [part2.md](part2.md). In particular on a unit cell centered at $x_0$, the squared integral of $u$ is bounded by $C D(t,x_0)$. On cells a distance $j$ away this incurs at most the factor $C(1+|j|)^{20}$. All packet densities are comparable within bounded spatial distances.

Fix $C_0$ large. In $E$ retain only the points with

$$
|u|\le \epsilon_n\sqrt D,\qquad
        M_{\rm loc}|u|\le C_0\sqrt D ,
$$

where $\epsilon_n\downarrow0$ sufficiently slowly and the spatial centered maximal function uses radii at most one. The discarded $D$-mass is $o(1)+O(C_0^{-2})$ by the observation hypothesis and the spatial $L^2$ maximal inequality with unitarity. Call the retained set $E'$. For each $k$, let $E'_k=E'\cap\{D_k\ge\gamma D\}$. We claim

$$
\sum_k\int_{E'_k}|u_k|^2=o(1).                \tag{3}
$$

Use Borel versions of the sets. On a line $x=y+2kt$, take $S$ to be the closure in $J$ of the times in $E'_k$. Omit empty lines. For

$$
F(t)=p_k(y)^{-1/2}e^{-itk^2}u(t,y+2kt)
$$

the lower half-plane extension is holomorphic, continuous to the real line, and $\sup_S |F|\le\gamma^{-1/2}\epsilon_n$. The compact frequency support of each individual instance suffices here. For fixed $B,L$, on the region

$$
0<r\le L,\qquad \operatorname{dist}(s,S)\le Br
$$

one has $|F(s-ir)|\le C_{B,L,C_0,\gamma}$. Indeed continuation from a base time $t$ within $Br$ inserts the complex heat multiplier $e^{-(r+i(s-t))(D_x-k)^2}$ at the real base point, up to a unit scalar in the moving frame. Its absolute convolution kernel is bounded by $C_B r^{-1/2}e^{-c_B h^2/r}$. Use the maximal function through spatial distance one and the local polynomial bounds beyond, with $D(t,y+2kt)\le p_k(y)/\gamma$. The bounds pass to the closure by continuity, or by increasing the aperture and using approximating times.

We need just

$$
\int_S |F(t-i)|^2\,dt=o(1)              \tag{4}
$$

uniformly on the lines. Here are details of the maximum-principle step. For $0<\nu<1/4$, let $\theta(s,r)=P_r*1_S(s)$ for the normalized Poisson kernel. Choose $B,L>2$ large enough in terms of $\nu$ that $\theta\le\nu$ on the sides and top of the preceding cone. This follows from the tail estimate for $P_r$ on the sides and $|S|\le1$ on the top. Take a holomorphic function $G$ on the lower half-plane with real part $\theta$ at $s-ir$. For fixed $M>0$, the function $F\exp(M(G-\nu))$ has modulus at most $C_{B,L,C_0,\gamma}+1$ throughout the cone for large enough $n$. Indeed this bound holds on the sides and top and the boundary upper limit at every point of $S$ is at most $e^M\sup_S|F|$. Apply the maximum principle in the bounded open cone. At height one the part of $S$ with $\theta\ge2\nu$ therefore has $|F|\le(C_{B,L,C_0,\gamma}+1)e^{-M\nu}$. If there exists a point of $S$ with $\theta<2\nu$ at height one, then $|S|\lesssim\nu$ because $P_1$ has a fixed lower bound on $[-1,1]$. On that part use the original heat bound at height one with fixed aperture and height, independently of $\nu$. First let $M\to\infty$, then $\nu\downarrow0$. This proves (4) without any area integral.

At height one the moving-frame expression is $p_k(y)^{-1/2}e^{-itk^2}\mathcal H_k(t,y+2kt)$, with $\mathcal H_k=e^{-(D_x-k)^2}u$. Integrate (4) on the original line sections against $p_k(y)dy$ and sum, using $\sum_k\int p_k=\|w\|_1$. This gives

$$
\sum_k\int_{E'_k}|\mathcal H_k|^2=o(1).
$$

To recover the isolated packet, at each fixed time use the unit spatial cells centered at $x_0$ of a common lattice. Only $O_\gamma(1)$ indices can have $E'_k$ meeting such a cell at that time, since each then has $D_k(t,x_0)\gtrsim\gamma D(t,x_0)$. On this cell demodulate $\mathcal H_k$ by $k$, divide by $\sqrt{D(t,x_0)}$ and recenter. The resulting functions form a normal family of entire functions with uniform polynomial bounds on the real axis, by Gaussian convolution of the demodulated input and the local polynomial $L^2$ bounds. A fixed smooth compactly supported multiplier $\psi(\xi)e^{\xi^2}$, with $\psi\equiv1$ on $[-1,1]$ and supported in $(-2,2)$, gives the demodulated normalized $u_k$. If the normalized observed integral on the cell tends to zero then so does that of the new output. On observed sets of length tending to zero use the uniform local bounds. Otherwise take a locally uniform subsequential limit. Analytic uniqueness makes it identically zero, and the Schwartz kernel of the multiplier with the uniform polynomial bound gives convergence of the outputs. In particular for every $\zeta>0$ the unnormalized observed packet integral on that cell is bounded by $\zeta D(t,x_0)$ plus a constant depending on $\zeta$ times the observed heat integral. Sum over the stated indices and cells, then integrate in time, using $\sum_{x_0}D(t,x_0)\lesssim1$. Letting $\zeta\downarrow0$ proves (3).

For completeness, (3) transfers to $\sum_k\int_{E'_k}D_k=o(1)$. For each packet separately use the same compactness implication on the unit cells with normalization $\sqrt{D_k(t,x_0)}$. Its demodulated field is now bandlimited to $[-1,1]$, and has the polynomial local bounds and entire compactness by reproduction. For any fixed radius $L_1$, the observed integral of $\int_{|h|\le L_1}w(h)|u_k(t,x-h)|^2 dh$ tends to zero after normalization whenever the observed packet integral does. As before the additive cost per cell is $\zeta D_k(t,x_0)$, summable in cells, time and packets. Truncate the remaining tail at total cost $O(L_1^{-19})$ by unitarity. Use $D_k\lesssim w*|u_k(t)|^2$, from the inverse time multiplier on the unit band and $w*w\lesssim w$. This proves the transfer. Since $H\le\max_k D_k/D$, the sets $E'_k$ cover the retained heavy event and there $D\le D_k/\gamma$ for each corresponding index. Restore the deleted set and let $C_0\to\infty$, proving (2).

## The quantitative estimates for a fixed ratio

Write $n_I=\#I$ for the number of occupied sites in a node. By (F), splitting to depth $d$ and counting integer sites in each final block gives

$$
n_I\le 2^d K_0 R_I .                       \tag{5}
$$

Along every path $n_I$ is strictly increasing toward the root. With $a\in\{0,1/8\}$ and $W_I=(1+H_I/\delta)^{-a}$ as in [part2.md](part2.md), the crucial summability therefore is

$$
\sum_I D_I W_I (b/g)^4
            \lesssim_{d,K_0} \delta^a D .                           \tag{6}
$$

In fact $W_I\le\delta^a n_I^a$, and after distributing $D_I$ over the leaves of $I$ every path sum is bounded by a constant times $\sum_{m\ge1} m^{a-4}$.

The cube estimate (8) of [part2.md](part2.md) only uses a sufficiently large fixed separation ratio. Its dephasing proof of (2) there uses the power separation in the summation of the cubic residual after (10). Use (6) at that point. This proves the same weighted and unweighted estimates with no error term depending on $A^{-1}$.

For clarity, the mixed estimate (16) of [part2-continuous.md](part2-continuous.md) follows by the bounded-depth argument in [part2-powers.md](part2-powers.md) as follows. At node $I$, divide the angular frequencies at $|h|=C_{K_0}R_I$. Below that threshold the line-frequency uncertainty in the product of correlations is $O_{K_0}(g)$ because $b(|h|+1)\lesssim_{K_0}g$. Hence the localized temporal overlap proof, including the Fourier series for polynomial weights, applies directly.

Above this threshold a primitive correlation $e_V$ on either side must come from a splitting node $V$ strictly above depth $d$ below $I$, since any later width is at most $K_0R_I$. Split both children of $V$ further to depth $d$ below $I$, stopping at leaves. This gives a bounded number depending on $d$ of correlations $C_{U,U'}$ between two blocks of width at most $K_0R_I$, in opposite children of $V$. Treat one such pair in $L$ and one in $R$ at a time. The time spectrum of their product with the right correlation conjugated lies within $O_{K_0}(g)$ of a linear function of $h$ whose slope is the sum of the two right representative sites minus the sum of the two left representative sites, of magnitude at least $2g$. Indeed $|h|\lesssim b$, so the variation from the narrowed widths is $O_{K_0}(g)$. After expansion of any polynomial weight into a local time Fourier series as in [part2-continuous.md](part2-continuous.md), the common phase drops out. Apply the temporal overlap bound, then Cauchy–Schwarz in $h$, to obtain the sum of the integrated geometric means of the normalized fourth powers of these correlations with weight $\mu D_I W_I pq$.

To pay the left fourth power at the stronger weight $\mu D_I W_I pq p^{2a}$, note for $V\subseteq L$ that

$$
D_I W_I pq p^{2a} D_L^{-4}\le
            D_V^{-3}W_V (D_V/D_L)^{3-2a}\le D_V^{-3}W_V .
$$

The restricted pair has the same estimate (8) of [part2.md](part2.md) at $V$ as the full pair of its children. In the proof, first bound the unnormalized nonnegative mixed cube count for the restricted pair by the count for the full children. The remaining estimates are then identical. Each node $V$ occurs for only boundedly many ancestors $I$ and boundedly many pairs, in terms of $d$. The same argument works on the right. This gives the summed weighted and unweighted bounds, and the geometric mean is paid by pairing the weighted heavier-child estimate with the unrestricted lighter-child estimate as in (3) of [part2.md](part2.md). We obtain the full (16), and hence (4) and (5) of [part2.md](part2.md).

## Omitting a path core of negligible mass

By (2) restrict the event to $H\le\gamma_n\to0$ sufficiently slowly, losing $o(1)$ in $D$-mass. At each time consider a unit cell centered at $x_0$ meeting the restricted event. Every leaf has share at the center at most $C\sqrt{\gamma_n}$. Fix a large $T>A$. On the path of any chosen leaf $k$, take as core the outermost ancestor for which $R_I\le T$, namely the largest by inclusion among those nodes. If none exists, take the leaf as core. By (5) this core has at most $1+2^d K_0T$ leaves, with no restriction needed on their diameter. Thus the field of the core divided by $\sqrt{D(t,x_0)}$, and the Euclidean norm of all the omitted normalized sibling amplitudes and the leaf, are $O_{d,K_0,T}(\gamma_n^{1/4})$ uniformly on the doubled cell and any fixed enlargement. Use the individual packet bounds and sum over the bounded number of sites. If there is no retained increment this already gives (14) of [part2-continuous.md](part2-continuous.md).

For the other increments use the spatial translation martingale of that note starting with initial value zero, omitting the entire core. Enumerate the retained splits outward from the core. Their signed displacements $d_j$ are measured from $k$ to a representative of the new sibling. Then

$$
|d_j|\asymp g_j,\qquad b_{\text{new sibling}}/|d_j|\lesssim T^{-1},
           \qquad |d_j|/|d_{j+1}|\lesssim T^{-1}.
$$

Let $a_j$ be the normalized envelope of the new sibling demodulated at its representative, in coordinates centered on the cell. For independent uniform $U_i\in[0,1]$, set

$$
s=\sum_i 2\pi U_i/d_i,\qquad s_{<j}=\sum_{i<j}2\pi U_i/d_i .
$$

All shifts are $O(T^{-1})$. At a base point $x$ of the doubled cell, the adapted increment approximating the one evaluated at $x+s$ is

$$
e^{i d_j(x+s_{<j})+2\pi i U_j}\,a_j(x+s_{<j}).
$$

This is a circular martingale difference when the initial information includes the base point.

Uniformly over the shift realizations, the approximation error in the whole field, in $L^2$ of the doubled cell, is $O(T^{-1})+O_{d,K_0,T}(\gamma_n^{1/4})$. To verify the first term put $m_j=D_{\text{new sibling}}(t,x_0)/D(t,x_0)$. The local $L^2$ norm of $a_j$ on a unit interval a distance $l$ from the center is at most $C(1+|l|)^{10}\sqrt{m_j}$, and that of its derivative has an additional factor $C b_{\text{new sibling}}$ by smooth reproduction. The argument error is $O(1/|d_j|)$, the phase error is $O(|d_j|/|d_{j+1}|)$ or zero at the final step. Hence the individual field errors on these intervals have the same bound times $C/T$. Multiplying by a fixed Schwartz bump of small bounded Fourier support majorizing the doubled cell preserves disjointness of the different sibling spectra. In fact for fixed shifts, the actual and adapted fields are both translates with constant phase factors, in the same demodulated sibling bands. Plancherel thus gives total squared error $O(T^{-2}\sum m_j)$. For the vector of amplitudes the summed squared-error bound follows directly.

The terminal second moment is bounded by local Bessel and this approximation. The first-exit and predictable-step argument in Section 2 of [part2-continuous.md](part2-continuous.md) now applies. Discard approximation errors larger than $T^{-1/2}$ by Chebyshev, with $n\to\infty$ first at fixed $T$. For a normalized endpoint threshold $\epsilon$ use the martingale threshold $\epsilon+T^{-1/2}$. Send $\epsilon\downarrow0$, then $T\to\infty$ at fixed exit radius $r$, and finally $r\downarrow0$. This proves (14) there. Its uniform integrability argument and (15) use the already verified fourth moment estimate and the disjoint cross bands along a path, both valid here.

With (15) and (16) established, the polynomial stopping rule and comparison (17)–(19) of [part2-continuous.md](part2-continuous.md) apply without further changes. They prove (1). The bounded-depth condition in (F) remains essential to this argument for its count in (5) and the high angular variance estimate.
