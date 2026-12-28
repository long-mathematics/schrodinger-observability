# Choosing a detector weight with bounded spatial oscillation

Let $\psi$ be real Schwartz with smooth Fourier transform supported in a fixed compact annulus. Write $\psi_j(x)=2^j\psi(2^jx)$, $j\ge0$. Fix $K(x)=c(1+x^2)^{-10}$, $\int K=1$, $K_j(x)=2^jK(2^jx)$. For any measurable $E\subseteq J\times\mathbb R$ and fixed $\ell>0$, there is a jointly measurable $0\le g\le1_E$ with

$$
\begin{split}
 \int_Q g(t,x)\,dx&\ge c_\ell\, |E_t\cap Q|^2
                  \quad (Q\text{ any lattice }\ell\text{-cell}),\\
 \sum_{j\ge0} K_j*_x|\psi_j*_x g|^2(t,x)&\le C_\ell
                          \quad(x\in\mathbb R).
 \end{split}                                                       \tag{A}
$$

The assertions hold simultaneously at almost every time. One may impose them for a fixed finite list of such kernels with constants depending on the list. Thus also $\sum_j|\psi_j*_x g|^2\le C'_\ell$, by reproducing with a smooth cutoff on the annulus and applying Cauchy–Schwarz.

## Proof on one cell at one time

Put $(Th)(x)_{j,z}= K(z)^{1/2}(\psi_j*h)(x-2^{-j}z)$, taking values in $\mathcal H=\ell^2_j(L^2(dz))$, with finite direct sums for a list. The operator has bounded $L^2$ norm by Plancherel and finite annular overlap. Its convolution kernel $L(y)$ satisfies

$$
\|L(y)\|_{\mathcal H}\lesssim|y|^{-1},\qquad
       \|L'(y)\|_{\mathcal H}\lesssim|y|^{-2}\quad(y\ne0).
$$

Indeed the squares are bounded respectively by
$\sum_{j\ge0}2^{2j}\langle2^j y\rangle^{-12}$ and
$\sum_{j\ge0}2^{4j}\langle2^j y\rangle^{-12}$ times constants, by convolution in the auxiliary variable.

Thus for $v\in L^1(\mathcal H)\cap L^2(\mathcal H)$,

$$
|\{|T^*v|>s\}|\le C_0 \|v\|_1/s .                              \tag{B}
$$

Choose the maximal dyadic intervals where the average of $\|v\|_{\mathcal H}$ exceeds $s$. Their lengths sum to at most $\|v\|_1/s$. Replacing $v$ on each by its vector average produces a good part of squared norm at most $2s\|v\|_1$, to which the $L^2$ bound applies. Each mean-zero difference has $L^1$ cost under $T^*$ outside the tripled interval bounded by a constant times its $L^1$ norm, by subtracting the kernel at the center and integrating the derivative estimate. Sum and use Chebyshev. Infinite sums pass by $L^2$ convergence.

Write $F=E_t\cap Q$, $b=|F|>0$. For every real test $v$ as above

$$
\sup_{0\le h\le1_F}\left(\int h-\int\langle Th,v\rangle\right)
                   + B\|v\|_1
         =\int_F(1-T^*v)_+ + B\|v\|_1\ge b/4                          \tag{C}
$$

for $B\ge\max(1,C_0)$. If $\|v\|_1\ge b/(4B)$ the last term suffices. Otherwise (B) implies $|T^*v|\le1/2$ on at least half of $F$.

Work on the weakly compact convex set of these $h$ in $L^2(Q)$. For every finite list of tests the inequalities

$$
\int h-\int\langle Th,v\rangle +B\|v\|_1\ge b/4
$$

hold together for some $h$. Otherwise separation in the finite-dimensional image from the closed upper orthant gives a convex combination contradicting (C) for the combined test, by the triangle inequality. Use compactness for all tests. Take $v=0$ and arbitrary multiples of both signs. Then $g_Q=h$ has mass at least $b/4$, $0\le g_Q\le1_F$ and $\|Tg_Q\|_\infty\le B$. Use zero when $b=0$.

In fact the same argument gives the **linear** lower bound $\int_Q g\ge(1-\epsilon)|E_t\cap Q|$ for arbitrary fixed $0<\epsilon<1$. In (C) use $B\ge4C_0/\epsilon^2$, with $B\ge1$. If $B\|v\|_1<b$, at most $\epsilon b/2$ of the length has $|T^*v|>\epsilon/2$. This proves the assertion with $C_\ell$ depending also on $\epsilon$.

## Selection and summation

Here is an explicit measurability justification. Work in the weakly metrized compact ball of radius $\sqrt{\ell}$ of real $L^2(Q)$, using a countable dense family for the coordinates. Membership in the desired set of choices is given by countably many closed inequalities continuous in the ball variable and measurable in $t$. Indeed test positivity and the upper bound by nonnegative simple functions from a countable dense list, the mass by the constant one, and the $T$ bound by tests from a countable dense set in $L^1\cap L^2$ with the sum norm. On any fixed nonempty closed subset of the ball, feasibility of the first $n$ conditions means the minimum of the maximum positive violation is zero. The minimum is the infimum over a fixed countable dense list on this subset. Compactness gives the feasibility test for all conditions. Recursively cover the ball by finite closed sets of diameter tending to zero, at each step intersecting the previously chosen set with the first candidate preserving feasibility. The unique limit is measurable in $t$. A jointly measurable representative follows by taking dyadic spatial averages of this selection and passing to the almost everywhere limit.

For each cell the norm bound holds everywhere by continuity of the finite partial sums of squares. Sum the chosen weights over the lattice. At a fixed point, the finitely many neighboring cells at distance at most one cost a bounded amount by the triangle inequality. For the others $\|L(y)\|\lesssim |y|^{-6}$ when $|y|\ge1$, by the kernel estimate before simplifying its powers. Integrating this bound over the distant cells proves the uniform square bound by Minkowski. This also justifies passing from finite sums to the full function. The linear bound implies (A) since $b\le\ell$.

## Use in the observability problem

Fix $\ell=1$. With the transported density of [onelevel.tex](../levels/onelevel.tex), comparable on each unit cell, the stronger construction gives

$$
\int (1_E-g)D\le C\epsilon\int_E D .
$$

Thus if $\int_E W\ge c>0$ and $\int_E |u|^2\to0$ for unit line data, then for sufficiently small fixed $\epsilon$, $\int gW\ge c/2$ and $\int g|u|^2\to0$, since $W\le C D$ and $\int D\le C$. The large-height test of [tangent-synthesis.md](tangent-synthesis.md) can use $g$ in place of $\chi$. In its boundary formula $e^{R^2g}-1$ has modulus at most $(e^{R^2}-1)1_E$. The Poisson average and Gaussian marginal proof are unchanged. Thus one only needs the synthesis estimate for weights obeying the two spatial bounds, for each fixed bound constant. No uniformity in that constant is necessary.

## What is gained on all rays

Choose an even real $C^\infty$ cutoff $\theta$, equal to one near zero and compactly supported, and use $\widehat\psi(\xi)=\theta(\xi/2)-\theta(\xi)$ in (A). Extend $g$ by zero off the slab. Use $B_k$ for the Hilbert transform on rays of velocity $2k$ in [tangent-synthesis.md](tangent-synthesis.md), and put

$$
g^{[j]}=\theta(2^{-j}D_x)g,\qquad
 b_{k,j}=B_k(g^{[j+1]}-g^{[j]}).
$$

For each $k$ we have

$$
\mathop{\rm ess\,sup}_{y\in\mathbb R}
   \int_\mathbb R\sum_{j\ge0}
     (K_j*_x|b_{k,j}|^2)(t,y+2kt)\,dt\ \le C_\ell |J| .              \tag{D}
$$

Indeed spatial convolution commutes with the ray transform by translation invariance. In the coordinates $(t,y)$ apply the time Hilbert isometry at each fixed displaced $y$, then integrate with $K_j$. Positivity, Fubini and (A) give the claim, with no dependence on $k$. This argument also proves the corresponding unaveraged bound, using the last assertion following (A). All convolutions and transforms can be defined in $L^\infty_y(L^2_t)$ with the given ray coordinates, using the integrable spatial kernels. Finite principal-value regularizations and passage to limits also give joint measurability.

For $L>0$ put $A_{k,j}=\exp(-iL B_k g^{[j]})$. Lipschitz continuity of the complex exponential on imaginary arguments gives

$$
\mathop{\rm ess\,sup}_y\int_\mathbb R
           \sum_{j\ge0}|A_{k,j+1}-A_{k,j}|^2(t,y+2kt)\,dt
                                      \le C_\ell L^2 |J|.           \tag{E}
$$

At almost every ray, $g^{[j]}\to g$ in $L^2_t$ by spatial differentiation of the $L^2_t$-valued function of $y$, so $A_{k,j}\to\exp(-iL B_k g)$ in the sense of $L^2_t$ differences. For the unit inputs and the untruncated Gaussian tests of the synthesis note, multiply (E) by $a_R |f_k(y)|^2$ and integrate. The result is bounded by the same right side. The choice of a single $g$ suffices for all $k$ and $R$. The resulting bound controls the sum of squared changes for each packet. Squaring **after** summing in $k$ remains the missing operation. In particular (E) does not prove the required synthesis estimate (2).
