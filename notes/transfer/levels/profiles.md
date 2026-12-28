# Quadratic chirps with arbitrary precompact coefficient profiles

The fixed Schwartz condition in [chirp.tex](chirp.tex) can be replaced by precompactness in the line $L^2$ norm of rescaled coefficient profiles after removing the chirp. This includes flat intervals, fixed finite unions of intervals, and arbitrary fixed $L^2$ profiles sampled by normalized cell averages.

Let $c_{n,j}$ have squared sum one over $n$ for each trial $j$. Suppose $N_j\to\infty$ and for some real $\alpha_j$ the functions

$$
F_j(s)=\sqrt{N_j}\, c_{n,j}e^{-\pi i\alpha_j n^2}
 \quad(n/N_j\le s<(n+1)/N_j)
$$

form a precompact set in $L^2(\mathbb R)$. Then the integrated positive-part estimate of [chirp.tex](chirp.tex) holds with these coefficients for arbitrary periods $L_j>0$, including the broad-envelope line realizations there. Common frequency shifts and linear phases may first be removed by the travelling-frame identity and translation.

## The order of approximation

Suppose the conclusion fails, and pass to a subsequence with $F_j\to F$ strongly, $\|F\|_2=1$, with penalties tending to infinity. For each fixed $\delta>0$ choose a unit Schwartz profile $g$ within $\delta$ of $F$. Its normalized step samples converge in $L^2$ to $g$ by dominated convergence. Hence the coefficient lists differ in $\ell^2$ by at most $2\delta$ eventually. This is also the distance between the two fields in spatial mean square norm, at any time or translation. On the line it holds in spatial $L^2$ by packet orthogonality and unitarity.

At each fixed penalty $K_0$, the error in any time and shift average of the positive part is bounded by $4(1+K_0)\delta$, by the squared difference inequality. It is essential to take $\delta$ down at this fixed $K_0$, after selecting a limiting lattice geometry for the actual coefficients. Simply invoking the Schwartz conclusion with a penalty depending on $g$ would not suffice.

If $b=N/L$ tends to zero, the original and shifted fields have distance tending to zero by approximation at $K_0=1$. Otherwise the time shear, removal of exceptional times and choice of a base time in [chirp.tex](chirp.tex) apply unchanged using only unit mean intensity. The time shift in the proof applies to the **actual** positive part at the original growing penalty. Pass to limiting geometries exactly as there. At any fixed $K_0$ the limiting model for $g$ must still give at least the selected positive lower bound up to $4(1+K_0)\delta$. The limiting expressions continue in $L^2$ from $g$ to $F$, as shown below. Thus at $F$ they retain a common positive lower bound for all fixed $K_0$, and it suffices to prove that bound impossible.

## Compact lattice limits

For an oriented basis $D$ of determinant one let ${\cal Z}g(z)=T_z(g)$ with the notation of [chirp.tex](chirp.tex). It extends from Schwartz functions to a unitary $L^2(\mathbb R)\to L^2(\mathbb T^2)$ by applying $U_D^{-1}$, splitting into unit intervals and using the ordinary Fourier-series map in the integer variable. The Zak transformation laws persist by continuity. For reflection use a symmetric fundamental square so that the relation to $-z$ has no extra factor, ignoring the null boundary. The limiting fields are

$$
H_\sigma(z)={\cal Z}\big(e^{-\pi i\sigma s^2}F(s)\big)(z),
                    \qquad H_\sigma(z+v).
$$

For the latter use translated representatives modulo the lattice, where only intensities are relevant. The spatial norm of either field with Haar measure in $z$ is one. Unitarity gives the required continuity at fixed penalty, including after integration against any limit law of $v$. The desired vanishing as $K_0\to\infty$ follows by dominated convergence if for almost all $(z,v,\sigma)$ a zero of the first field implies a zero of the second.

For almost every $z$, $H_\sigma(z)/(1+i\sigma)$ is the boundary of a lower half-plane Hardy function. In fact it belongs to $L^2(d\sigma\,dz)$ by unitarity, and in the $\sigma$ variable has only nonpositive frequencies. Verify the support before applying the unitary, by the modulated one-sided Fourier transform of $1/(1+i\sigma)$. Thus the assertion follows by partial Plancherel and Fubini. Such a function either vanishes almost nowhere or vanishes identically, by Hardy uniqueness. The same argument works for any unitary in place of ${\cal Z}$.

### Dense first-coordinate projection

Let $E$ be the measurable set of $z$ where $H_\sigma(z)=0$ for almost every $\sigma$. In $L^2(E)$ we obtain for every smooth compact test $\chi$ away from zero

$$
{\cal Z}(F\chi)(z)=-{\cal Z}(F(-\cdot)\chi)(-z).
$$

Indeed the even test $\chi(s)+\chi(-s)$ is a smooth compactly supported function of $s^2$, so Fourier inversion as an $L^2$-valued integral and the reflection law give the identity.

Choose $n\in\mathbb Z^2$ along a sequence with $|n|\to\infty$ and $(p_n,q_n)=Dn$ satisfying $p_n\to0$. Replace $\chi$ by $W(p_n,q_n)\chi$, still supported away from zero eventually. The error on commuting $F$ past this displacement in the product is bounded by
$\|\chi\|_\infty\|F-F(\cdot-p_n)\|_2=o(1)$, also for the reflection. The Zak transformation law therefore gives the same identity up to $o(1)$ in $L^2(E)$, but with factors $e^{2\pi i n\cdot z}$ on the left and $e^{-2\pi i n\cdot z}$ on the right. The common parity sign cancels.

Subtract the original identity after multiplication by the right phase. The Riemann--Lebesgue lemma applied to $1_E|{\cal Z}(F\chi)|^2$ now gives ${\cal Z}(F\chi)=0$ on $E$.

The closed space of inputs with Zak transform zero on $E$ contains $L^2(\{F\ne0\})$, by density of smooth compact tests away from zero for the finite measure $|F|^2ds$. It is invariant under all $W(Dn)$ by the transformation law. Therefore it contains the full $L^2$ spaces on translates of this support by the dense first-coordinate subgroup. Their countable union is conull, since an indicator invariant under a dense subgroup of translations is constant almost everywhere by continuity of translations in local $L^1$. Thus the closed space is all of $L^2$, and $E$ is null by unitarity. Hardy uniqueness proves the desired assertion.

### Vertical vector present

Reduce to a triangular basis as in [chirp.tex](chirp.tex). For almost every $z_2$ the coefficients of the series in $z_1$ are square summable and their magnitudes are $|a|^{1/2}|F(a(z_2+j))|$. The frequencies in $\sigma$ are pairwise distinct except on $2z_2\in\mathbb Z$. For these generic $z_2$, evaluation on real $\sigma$ defines a tempered distribution for each $z_1$, by square summability and quadratic growth of the frequencies. For almost every $z_1$ it agrees with the $L^2$ boundary field as a distribution, by Fourier truncation in $z_1$ and subsequence convergence in $L^2(d\sigma/(1+\sigma^2))$. If it vanishes identically, testing near each isolated frequency forces every coefficient to vanish. This condition is independent of $z_1$. By the arithmetic exclusion, the limiting displacement preserves $z_2$ modulo one. Haar invariance and Hardy uniqueness give the assertion.

## Degenerating lattices

For limit direction $e=(a,c)$, $G_{\sigma,e}$ from [chirp.tex](chirp.tex) is the squared modulus of a unitary transform of the profile. This follows from its explicit formula when $a\ne0$. At $a=0$ the ambiguity integral on the vertical line gives the reflected or unreflected density $|F|^2$, since $c=\pm1$. The upper bound for the limiting positive part via unfolding thus passes by continuity to $F$ at each fixed penalty. When the limiting displacement vanishes there is nothing to prove. Otherwise $a\ne0$. The field is now a Fourier transform of a fixed chirped $F$ multiplied by $e^{-\pi i\sigma s^2}$, with output dilation. Use the same Hardy argument and even tests as before. A positive-measure set of identically-zero output coordinates would imply, for almost every such coordinate, that the ordinary Fourier transform there of the chirped $F$ times every even test away from zero vanishes. This follows simultaneously by a countable dense family on compact sets, as $F$ is locally integrable. Reflection then forces

$$
F(r)e^{-2\pi i r x/a}+F(-r)e^{2\pi i r x/a}=0
$$

for almost every $r$ and almost every such $x$. Fubini permits fixing $r\ne0$ with $F(r)\ne0$, an impossibility since this equality holds for at most countably many $x$. This finishes the proof on spatial periods.

For line realizations one can compare directly with the periodically integrated positive part at fixed penalty by first approximating by $g$, applying the broad-envelope estimate in [chirp.tex](chirp.tex), then taking $\delta\downarrow0$. Finally let $K_0\to\infty$.

Precompactness remains a real restriction. This argument does not give a uniform limit over arbitrary sequences of coefficient shapes.
