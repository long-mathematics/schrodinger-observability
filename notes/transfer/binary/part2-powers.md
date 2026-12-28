# Replacing the square of the child width by any fixed higher-than-linear power

Here is a strengthening of the two preceding notes. Write $\lambda>1$ for a fixed exponent and $\theta=1-1/\lambda$. Replace the hypothesis (1) by

$$
g\ge A(b_L+b_R)^\lambda .                \tag{20}
$$

All conclusions, including the full spatial transfer (11), remain valid for sufficiently large fixed $A$, with constants allowed to depend on $\lambda$. Use $a=\min(1/8,\theta)$, and also $a=0$ in the unrestricted estimates.

## The easy changes

The cube and high quartic arguments need only a large fixed separation ratio. In the dephasing of the low correlations, the residual from $(b_L/g)^4$ is now bounded by $C g^{-4\theta}$. The geometric sum of $g^{a-4\theta}$ is still bounded along each path.

The proof of (13) now costs $O(|d|^{-\theta}(1+\log(2+|d|)+|\log\epsilon|))$ per increment, again summable on every path, with a vanishing tail after dividing by $|\log\epsilon|$ and taking the limit. In (14), replace uniform approximation by approximation in $L^2$ of the doubled base cell, uniformly over all shifts. In this norm the derivative estimate is $O(b)$, not $O(b^{3/2})$, by smooth bandlimited reproduction, Young's inequality and the polynomial local $L^2$ bounds. Also the amplitude itself has bounded local $L^2$ norm. Thus both translation error and phase error have $L^2$ norm $O(|d_j|^{-\theta})$ per term, using $|d_{j+1}|\gtrsim |d_j|^\lambda$. Sum by Minkowski and discard errors larger than $K^{-\theta/2}$ by Chebyshev. This proves (14) with the same order of limits. No other change to the heavy-leaf or martingale argument is needed.

## The mixed variance

The essential change concerns (4) and its polynomial version (16). It suffices to prove the latter, including $m=n=0$. At a split $I$, consider the primitive decompositions of $T_{L,m},T_{R,n}$ into $e_A$ with $A$ running over splitting descendants of each child. An $e_A$ can contribute only for $|h|$ between $g_A/2$ and $2g_A$. Choose a fixed integer $d$ with $\lambda^{-d}<\theta/2$. Descendants at depth $d$ below $I$ have width at most $C_\lambda g_I^{\theta/2}$ by iteration of (20). Hence all nodes with $g_A>g_I^\theta/2$ lie within a bounded number of generations below $I$. This is uniform also for bounded $g_I$, by increasing $d$ if necessary.

On $|h|\le g_I^\theta$, the usual overlap proof works without change. Indeed $(b_L+b_R)(|h|+1)\lesssim g_I$ there. All integrations in $h$ may simply be restricted to this range. This pays the low part of (16).

For $|h|>g_I^\theta$ there are only boundedly many contributing primitive nodes on either side. For such a node $A\subseteq L$, further split its two children at depth $d$ below $I$, or stop earlier at a leaf, until the terminal blocks have width at most $C_\lambda g_I^{\theta/2}$. Choose $d$ large enough also to exceed the depths of all the contributing nodes. This decomposes $e_A$ into at most $C_\lambda$ correlations

$$
C_{U,V}(h)=\int\chi(y-x)u_U(t,y)\overline{u_V(t,y)}e^{-ih(y-x)}\,dy
$$

with $U,V$ in opposite children of $A$. Do the same for the right side. For a single left and right pair, their correlated time spectrum in the frame of a left site lies within $O_\lambda(g_I)$ of

$$
(v_{U'}+v_{V'}-v_U-v_V)h ,
$$

where the $v$'s are representative sites, and the primed pair belongs to the right child. In fact the spatial frequency difference has uncertainty at most one from $h$, each center has uncertainty at most $C_\lambda g_I^{\theta/2}$, and $|h|\lesssim g_I^{1/\lambda}$. The slope of this expression in $h$ has magnitude at least $2g_I$. As before, decompose any polynomial coefficients in Fourier series on the time interval of length $1/g_I$. The normalized frozen coefficients now cost only a bounded factor, since all actual coefficients have magnitude at most one. Thus the proof of (16) on this high range gives an upper bound

$$
C_{m,n,\lambda}\sum_I\iint \mu D_I W_I pq
                             \sqrt{B_{I,L}B_{I,R}}\,dx\,dt ,
$$

where $B_{I,L}$ is the sum of $D_L^{-4}\int|C_{U,V}|^4dh$ over the boundedly many contributing left pairs, and $B_{I,R}$ is defined similarly. To justify dropping the coefficients, apply the overlap proof to each product separately, retaining absolute values of the frozen coefficients before summing, and then use Cauchy–Schwarz and the bounded pair count.

It remains to pay the left side of the analogue of (2), with $S_L$ replaced by $B_{I,L}$. For $A\subseteq L$ the primitive node giving the pair,

$$
D_I W_I pq p^{2a} D_L^{-4}
    \le D_A^{-3} W_A (D_A/D_L)^{3-2a}\le D_A^{-3} W_A .
$$

Apply (8) at $A$ to the pair $U,V$. Its right side is bounded by the original right side of (8) for the full children of $A$: in the proof retain the unnormalized mixed cube count and use its monotonicity under adding sites, then the same Cauchy–Schwarz on the two full faces. Each $A$ can be counted only $O_\lambda(1)$ times, because the distance from $I$ to $A$ is bounded, and the number of descendant pairs per such ancestor is bounded. Therefore the total is $O_\lambda(\delta^a)$. The same argument works on the right, and with $a=0$. The Cauchy–Schwarz step of (3) proves the high part of (16).

These changes prove (11) for (20). They still rely on a bounded number of generations to reduce descendant widths to the range needed in the hardest mixed variance estimate. For separation by only a fixed multiple of the width, the required number of generations can grow without bound.
