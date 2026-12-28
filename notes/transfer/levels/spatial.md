# Spatial averaging rules out the single-ray construction

The conclusion applies to the exact free waves of [singleray.md](singleray.md). It gives the full spatial translation property (V) for that example despite the failure of its scalar cone estimate.

## A criterion by moment matching

For each $n$ suppose the spatial wave of norm one is

$$
u(x)=\sum_{j\in J_n}e^{i\xi_j x}g_j(x),\qquad
 \operatorname{supp}\widehat g_j\subset[-b,b],
$$

where $b$ is fixed, $J_n$ is finite with arbitrary size and the carriers may vary. Assume for each fixed integer $p\ge1$ that

$$
d_n(p)=\inf\left\{\left|\sum_j c_j\xi_j\right|:
 c_j\in\mathbb Z,\quad \sum_j c_j=0,\quad 0<\sum_j|c_j|\le2p\right\}
 \longrightarrow\infty ,\tag{1}
$$

with empty infimum infinite. Then for any sets $E_n$,

$$
\int_{E_n}|u|^2\longrightarrow0
 \quad\Longrightarrow\quad
 \int_{E_n}D\longrightarrow0,\qquad
 X=\sum_j |g_j|^2,\quad D=w*X,\quad w(x)=(1+x^2)^{-10}. \tag{2}
$$

The statement is uniform in the envelopes. Since $D$ dominates up to constants the average of $|u|^2$ over shifts of magnitude at most one, this proves (V) after integrating the uniform bound in time. Here $D$ is an instantaneous density defined by these bands.

Indeed (1) gives separated supports eventually and $\int X=1$. The bound for the shift average follows by multiplying the sum by a bandlimited Schwartz bump majorizing the interval in modulus and using orthogonality. Smooth reproduction and Cauchy–Schwarz on each band give

$$
X(x+h)+\sum_j |g_j'(x+h)|^2\le C_b(1+|h|)^{20}D(x).
$$

Also $D(x+h)/D(x)$ is bounded above and below by positive constants for bounded $h$.

We will use

$$
\lim_{\delta\downarrow0}\limsup_n\int_{\{X<\delta D\}} D=0 . \tag{3}
$$

On any unit interval centered at $a$, $X(a+\cdot)/D(a)$ has spectrum in $[-2b,2b]$, and weighted $L^1$ norm one for the weight $w$. Hence these functions are a normal family by convolution with a smooth reproducing kernel. On intervals with the selected proportion at least $\gamma>0$, the normalized functions must tend uniformly to zero on every fixed compact as $\delta\to0$, by analytic uniqueness and moderation of $D$. The normalization might be carried by distant tails. Truncate the convolution at a fixed radius $R$. The sum of $\int_{|x-a|>R}w(x-a)X(x)\,dx$ over the unit lattice is $O(R^{-19})$ by $\int X=1$. On the indicated intervals the inside part is $o_{\delta\to0}(1)D(a)$ at fixed $R,\gamma$. On the remaining intervals the selected mass costs $O(\gamma)$ by moderation and the bounded sum of $D(a)$. This proves (3).

## A shrinking average that keeps all fixed moments

Choose a nonnegative Schwartz probability kernel $K$ positive near zero whose Fourier transform has support in $[-1,1]$. Choose $s_n\downarrow0$ so slowly that $s_n d_n(p)\to\infty$ for every fixed $p$. For a random variable $Z$ of density $K$, and independent uniform circle variables $\omega_j$ independent of $Z$, one has for each fixed integer $p\ge1$, eventually for every $x$,

$$
\mathbb E_Z |u(x+s_n Z)|^{2p}
 =\mathbb E_{Z,\omega}\left|\sum_j\omega_j g_j(x+s_n Z)\right|^{2p}. \tag{4}
$$

Expand the finite product. Each unbalanced term has carrier of magnitude at least $d_n(p)$ and modulation bandwidth at most $2pb$, so its convolution with the averaging kernel is exactly zero. Balanced terms are precisely the ones surviving the phase average.

For any sequence of base points $x=x_n$ with $X(x)\ge\delta D(x)$ for fixed $\delta>0$, the variables

$$
R_n=|u(x+s_n Z)|^2/D(x),\qquad
 T_n=\left|\sum_j\omega_j g_j(x)\right|^2/D(x)
$$

have asymptotically equal moments of each fixed order. Indeed the $\ell^2$ norm of the change in coefficients divided by $\sqrt{D(x)}$ is at most $C_b |s_n Z|(1+|s_n Z|)^{10}$ by the derivative estimate. Use the elementary multinomial expansion bound

$$
\mathbb E_\omega|\sum_j\omega_j a_j|^{2p}\le p!(\sum_j|a_j|^2)^p
$$

and Minkowski in $L^{2p}$, then the finite moments of $K$ and (4). The moments of $T_n$ are bounded by $p! C_b^p$.

Consequently any subsequence admits a further one on which the laws of $R_n,T_n$ converge to the same probability law. Tightness follows from the first moment. Uniform integrability at every order follows from the next moment, and the limiting moment bound implies a finite exponential moment near zero, hence determinacy. This law has no atom at zero. For $T_n$, if any normalized coefficient stays bounded away from zero, condition on all other phases and bound the length of the arc inside a disk of radius $\epsilon$ by $O(\epsilon)$ with constant depending on that lower bound. If all normalized coefficients tend uniformly to zero, pass to a limit of their total squared norm in $[\delta,C_b]$ and use the two-dimensional triangular-array central limit theorem, giving a nondegenerate circular Gaussian before squaring. These cases suffice after passage to subsequences.

By contradiction, taking base points approaching any allegedly larger supremum, we get

$$
\lim_{\epsilon\downarrow0}\limsup_n
 \sup_{x:X(x)\ge\delta D(x)}\Pr(R_n\le\epsilon)=0.
$$

To remove the auxiliary shift, integrate in $x$ with density $D(x)$ and restrict to $|Z|\le1$, an event with fixed positive probability. There $D(x+s_n Z)\asymp D(x)$. Changing variables yields

$$
\int_{\{|u|^2\le\epsilon D\}}D
 \lesssim \int_{\{X<\delta D\}}D+
 \|w\|_1\sup_{x:X(x)\ge\delta D(x)}\Pr(R_n\le C\epsilon).
$$

Send $n$ to infinity, then $\epsilon\downarrow0$, then $\delta\downarrow0$. This proves (2) by splitting $E_n$ at that threshold. The same vanishing holds on a time slab since the small-value estimate is uniform in all unit inputs for the given carriers and hence in time.

## Applying the criterion

For [singleray.md](singleray.md) the carriers are zero and $N_j$, with $N_1\to\infty$ and $N_{j+1}=N_j^4$. All the actual bumps lie within a fixed width of these carriers. A nonzero balanced integer combination must have a largest participating nonzero carrier $N_k$. Its magnitude is at least $N_k-2p N_{k-1}$ if $k>1$, or $N_1$ otherwise. This tends to infinity uniformly for every fixed $p$. Thus (V) holds for the same data that defeat propagation along the central ray, with no restriction on how large the broad envelope is taken once the band conditions hold.

The criterion does not treat long dense runs of occupied bands. They have small balanced combinations already at order two. In particular, controlling low moments alone by the pair geometry cannot justify moment determinacy for them.

## Stronger criterion using the equation

For the free evolution on a unit time slab it suffices that for each fixed positive integer $p$,

$$
\inf_c\max\left\{\left|\sum c_j \xi_j\right|,\,
                   H^{-1}\left|\sum c_j \xi_j^2\right|\right\}\ \longrightarrow\infty , \tag{5}
$$

where $c$ ranges over the same nonzero balanced vectors from (1) and $|\xi_j|\le H$, $H\ge1$. A common carrier can be removed first by a Galilean transformation. This is enough for (2) with all integrals over the unit slab, including arbitrary time-dependent events. It leaves many approximate relations for dense spectra.

For $p=1$ the second term is at most twice the first, so the bands are again separated. Demodulate each band by its full phase $e^{i\xi_j x-it\xi_j^2}$ and write $g_j(t,x)$ for the envelope. Its frequencies in $(Ht,x)$ are $(-(2\xi_j\eta+\eta^2)/H,\eta)$, $|\eta|\le b$, uniformly bounded. Take independent variables $Z_0,Z_1$ with density $K$ and evaluate at

$$
(t+s_n Z_0/H,\ x+s_n Z_1).
$$

Choose $s_n\downarrow0$ using (5). The balance expansion giving (4) works in the two coordinates since each unbalanced product is killed by one of the two cutoffs. These products have compactly supported Fourier measures because one band has integrable Fourier amplitude by Cauchy–Schwarz.

At an offset $(a/H,h)$ the envelope and its derivatives $H^{-1}\partial_t,\partial_x$ are given from the original time by smooth bounded-band multipliers with the factor $e^{-ia(2\xi_j\eta+\eta^2)/H}$. Every fixed number of derivatives in $\eta$ costs at most a fixed polynomial in $1+|a|$. Integration by parts twenty times gives kernels bounded by $C_b(1+|a|)^{20}\langle z\rangle^{-20}$. Weighted Cauchy–Schwarz and summation show that the sum of squared outputs is bounded by

$$
C_b(1+|a|)^{40}(1+|h|)^{20}D(t,x).
$$

For the smoothed density itself convolve the kernel Cauchy–Schwarz estimate with $w$ before taking the sum. Use $w*w\lesssim w$, which follows by splitting at half the separation. Thus $D$ is comparable in both directions on bounded offsets in these coordinates. This proves the needed coefficient approximation in every fixed moment and justifies the shift removal. Restrict the two variables to $[-1,1]$ in that last step and integrate the base points over a time interval enlarged by one at both ends, so the change of variables covers the entire original slab. Estimate (3) holds on this enlarged interval by the uniform spatial argument and unitarity. The rest of the small-value proof is unchanged.

For instance $\xi_j=jA$, $1\le j\le3$, $A\to\infty$, violates (1) because of the arithmetic progression. It satisfies (5) at $H=3A$ since the rows of orders zero, one and two on three distinct indices are independent.
