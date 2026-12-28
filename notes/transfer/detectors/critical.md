# Simultaneous critical angular bound via transport and mixed level summation

This resolves the critical sharp term of [slope.md](slope.md) by keeping the partial waves separate through the angular projection, so the estimate (C) with its larger maximal square is unnecessary. The same argument works for one arbitrary smooth angular annulus per N, even above the critical window. It leaves summation across many annuli and the nonlinear phase open.

## Restriction of E

Let $P(t,x)=\sup_I |1_I(D_x)u(t,x)|$, over intervals. The only classical maximal Fourier result used is the Carleson–Hunt theorem on $\mathbb R$, in its usual $L^2$ version $\|P(t)\|_2\lesssim\|f\|_2$. For compact spectrum one may also deduce this directly from the periodic theorem by sampling smooth compactly supported data on a frequency grid of spacing $1/L$, integrating on a fixed finite spatial interval inside a period $2\pi L$, and passing to the limit by Fatou over countably many rational endpoints. Approximation by smooth data passes to the compact-spectrum case. Define

$$
Z(t,x)=(K_1*_xP^2)(t,x)+\sup_{0<r\le 1}\frac1{2r}\int_{x-r}^{x+r}P(t,y)^2\,dy.
$$

Let D be an integrable spatially moderate envelope of W as in the spatial-test note, comparable throughout each unit cell at fixed t, with bounded integral on J. Alternatively take $D=(1+x^2)^{-10}*_x |u|^2$, which dominates W up to a constant. On J keep

$$
E'=E\cap\{Z\le B D\}.
$$

The integrated D-mass discarded is $O(B^{-1})$. For the convolution term use Chebyshev and Fubini directly. For the supremum restrict the one-dimensional weak maximal inequality on every unit cell to the union of this and the two neighboring cells. Use the lower and upper values of D on the cell, then sum and apply the Carleson–Hunt bound. Thus for any prescribed positive lower bound on $\int_E W$, take B fixed sufficiently large. The spatial detector may now be selected on $E'$ with the usual mass loss made small. We prove the critical estimate even for any $0\le g\le1_{E'}$.

## Angular products

For each dyadic $N\ge1$ let $1\le n\le N$ and $1\le d\le n$ depend on N. Let $n^2\le C_0 N d$. Space the angular labels c on $d\mathbb Z$. Use multipliers

$$
\widehat{G_{N,c}g}(\sigma,\omega)
       =m_{N,c}\left(\frac{\sigma+2c\omega}{Nd},\frac\omega N\right)
           \widehat g(\sigma,\omega),
$$

where the m have common compact support away from the second coordinate zero and uniform bounds on all derivatives. Suppose $F_{N,c}$ is a partial wave of u cut off to $|k-c|\le C_0 n$ with a frequency multiplier of uniformly bounded variation and modulus. One may replace each such wave by a bounded-total-mass integral of these waves times arbitrary scalar functions of t of modulus at most one. Then

$$
\sum_{N,c}\iint |F_{N,c}G_{N,c}g|^2\lesssim B\int_J\int D|g|^2.
 \tag{1}
$$

The constants need only the stated uniform bounds and $C_0$.

For the transport estimate take $s,z$ with $Nd|s|+N|z|\le L$, $L\ge1$. Then

$$
|F_{N,c}(t+s,x+2cs+z)|^2\lesssim
   L^{C_1}(K_n*_x P^2)(t,x)\lesssim L^{C_1} Z(t,x).
 \tag{2}
$$

Indeed first take an individual wave before the scalar factors. At time t it is pointwise bounded by a constant times P by bounded variation. To evolve to the indicated point, insert a smooth spectral cutoff to $|k-c|\lesssim n$ equal to one on its support. In frame c the resulting normalized multiplier has phase $n z v-n^2s v^2$ with $v=(k-c)/n$. Its smooth seminorms grow at most polynomially in L by $n^2\lesssim Nd$. The convolution estimate follows by Cauchy, and dyadic annuli in spatial displacement give the last inequality. Integrating over the allowed waves and taking absolute values of the scalars proves the general version.

Decompose each multiplier kernel in the normalized dual variables into compact pieces of radius $L=2^j$, $j\ge0$, with rapid decay **and one spatial vanishing moment per piece**. Specifically write the normalized kernel as $\partial_z H(r,z)$ for a uniformly Schwartz family H, possible since the symbols vanish near spatial frequency zero. Use a smooth dyadic partition $1=\sum_j \chi_j$ of the kernel variables $(r,z)$, with support $|r|+|z|\lesssim 2^j$ and with the usual lower bound for $j\ge1$. Take the pieces $\partial_z(\chi_j H)$. Their symbols obey

$$
|m^j_{N,c}(a,w)|\le C_A 2^{-jA}|w|\langle a,w\rangle^{-A}.
$$

Consequently

$$
\sum_{N,c}\|G^j_{N,c} h\|_2^2\le C_A 2^{-2jA}\|h\|_2^2.
 \tag{3}
$$

Indeed for each fixed N and $w=\omega/N\ne0$, the first symbol argument as c runs over $d\mathbb Z$ has spacing $2|w|$. The sum of squares thus costs at most
$C_A 2^{-2jA}|w|^2(1+|w|^{-1})\langle w\rangle^{-A}$
after increasing the decay order. This sums over dyadic N. At $\omega=0$ the integrand vanishes, and Plancherel proves (3). The vanishing moment matters because cutting the kernels directly could have left arbitrary angular overlap near $\omega=0$.

Write $g_\lambda=1_{\{\lambda\le D<2\lambda\}}g$ over dyadic positive levels. At any point in the essential nonzero set of $G^j_{N,c}g_\lambda$, the kernel footprint meets the support of $g_\lambda$ in the measure sense, so (2) gives

$$
|F_{N,c}|^2\le C B 2^{j C_1}\lambda .
$$

In particular the overlap for levels $\lambda,\mu$ gives the minimum of the two bounds. Cauchy and (3) then imply

$$
\sum_{N,c}\iint |F_{N,c}|^2
       |G^j_{N,c}g_\lambda|\,|G^j_{N,c}g_\mu|
 \lesssim_A B 2^{j(C_1-2A)}
    \min(\lambda,\mu)\|g_\lambda\|_2\|g_\mu\|_2 .
$$

Summing levels costs at most a constant times $\int D |g|^2$ in place of the last three factors, by convolution with $2^{-|q|/2}$ in the level index. Minkowski over j proves (1). For unbounded detector area first use finite level sums. Every individual angular convolution converges pointwise by dominated convergence against its integrable kernel, so Fatou gives the stated extension.

## Application to [slope.md](slope.md)

In the critical window put $n=\sqrt N,d=1$, and take

$$
m_{N,c}(a,w)=\rho(-a/(2w))\,\psi(w)
$$

with the positive annular cutoff $\psi$ defining $g_N$. The modified $i b(k-c)\theta((k-c)/n)$ term there has precisely the form $F_{N,c}G_{N,c}g$, since at each residual $\alpha$ its spatial frequency is $k+\alpha$ and the scalar phase is $e^{it\alpha^2}$. The integral in $\alpha$ has total weight bounded uniformly in R. Apply (1) and the bounded output overlap already proved in that note. The fixed-width correction uses the separately imposed wavelength-scale square constraint on g. Thus this sharp critical piece of the linearized synthesis costs

$$
O\big((B+\sqrt R C)\|f\|_2^2\big)
$$

in squared norm, for normalized data with $\int D\lesssim1$ and the spatial-test constant C. The proof of overlap uses $N$ sufficiently large to ensure $\omega\asymp N$ dominates $\sqrt N$ and the bounded residual. The finitely many smaller dyadic N use the fixed-width estimate directly.

The same estimate (1) can handle one linearized angular window $|k-c|\sim n_N$ at each N above the critical range by taking $d\asymp n_N^2/N$. Here the slope varies by $O(d)$ so on a well-separated window one can use a smooth cutoff of k and an angular partition of g. The output then has $|\tau+2c\xi-c^2|\lesssim Nd$ and $|\xi-c|\asymp N$ for small $n_N/N$, giving bounded c-overlap. Estimate (1) does **not** sum these bounds over every dyadic $n$ for a given N. At each input frequency the angular partition has a member at every such scale, causing the square bound (3) to increase proportionally to the number of scales.

[Detector guide](README.md)
