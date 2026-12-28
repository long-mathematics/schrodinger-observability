# A square-root iteration for the near-tangent linear synthesis

Use the hypotheses, event restriction, and notation of [critical.md](critical.md). Impose the wavelength aperture of [aperture.md](aperture.md). Write $q=-\sigma/(2\omega)$, $\omega\asymp N>0$. Fix $0<c_0<10^{-3}$ and choose a compact smooth cutoff $\chi$ supported in $[-2,2]$ and equal to one on $[-1,1]$. Consider the linearized operator

$$
\mathcal L_N=a_R\int V_k\,
  \left[i\operatorname{sgn}(k-q)
   \chi((k-q)/M_N)\widehat g_N(\sigma,\omega)\right]^\vee dk,
 \qquad 1\le M_N\le c_0 N.
$$

Take a finite union of large dyadic spatial scales. There is a sharp-window bound with a double-logarithmic loss in the largest spatial frequency H,

$$
\left\|\sum_{N\le H}\mathcal L_N\right\|_2
 \lesssim (1+\log\log(10+H))(\sqrt B+R^{1/4}\sqrt C).
 \tag{1}
$$

For $M_N\le N^{1-\epsilon}$ the factor can instead be $O(1+|\log\epsilon|)$ independently of H. In this estimate a single smooth spatial cutoff is used at each N, with normalized multiplier supported in $[1,2]$ and all normalized seminorms bounded uniformly. Negative frequencies use the opposite sign. Here C is the detector square bound. The statement is solely about the linearized norm on the near-tangent cone. A loss unbounded with H is still a genuine obstruction to the unrestricted application.

## One stage

For each N take any $1\le d\le n\le c_0 N$ with $n^2\le Nd$. The angular increment

$$
i\operatorname{sgn}(k-q)
   \left[\chi((k-q)/n)-\chi((k-q)/d)\right]
 \tag{2}
$$

has summed norm bounded by $O(\sqrt B)$ by itself.

To see this, partition q into intervals of radius d around $c\in d\mathbb Z$ with smooth partition $\rho((q-c)/d)$. On each such piece expand (2) in a Fourier series in $v=(q-c)/d$ on $[-4,4]$ after smooth truncation equal to one on $[-1,1]$. The coefficients as functions of k are supported in $|k-c|\le 6n$ and have variation and supremum bounded by $O_A(\langle m\rangle^{-A})$ for Fourier index m. Indeed (2) vanishes on $|k-q|\le d$, and all v derivatives of (2) have uniformly bounded variation in k by the chain rule and $d\le n$. Integration by parts gives the indicated decay. Each Fourier term gives $F_{N,c}G_{N,c}g$ in (1) of [critical.md](critical.md), with normalized angular multiplier

$$
\rho(-a/(2w)) e^{-i\pi m a/(8 w)}\psi(w)
$$

for $a=(\sigma+2c\omega)/(Nd),\ w=\omega/N$. Its seminorms grow at most polynomially in m. The residual plane-wave decomposition of $V_k$ is as in that note. Thus the sum over N,c of squared norms is rapidly decreasing in m and bounded, before this decay, by a constant multiple of B.

At output $(\tau,\xi)$ one has $\xi-c\asymp N$ and $|\tau+2c\xi-c^2|\lesssim Nd+n^2\lesssim Nd$. Consequently c lies within $O(d)$ of $\xi-\sqrt{\tau+\xi^2}$, using $N$ sufficiently large and the small fixed $c_0$. More explicitly, throughout each Fourier term the angular and packet support gives

$$
\tau+\xi^2=\omega^2+2\omega(k-q+\alpha)+\alpha^2
$$

where $|\alpha|\le2$ is the residual packet frequency and $|k-q|\le 7n$. Thus $\tau+\xi^2\asymp N^2$, so the N overlap is bounded too. Plancherel and summation over m prove the one-stage assertion.

## Iteration

The initial window at radius one is the sharp fixed-width bound of [slope.md](slope.md), with multiplier $i\operatorname{sgn}(\sigma+2k\omega)\chi((\sigma+2k\omega)/(2\omega))$. Starting at $d=1$, increase d to $n=\min(M_N,\sqrt{Nd})$ and repeat, keeping the completed N inactive. At stage j the attained width is $\min(M_N,N^{1-2^{-j}})$. Thus the two asserted counts of stages follow by logarithms. Use (2) and the triangle inequality over stages. This proves (1).

The angular output overlap within a stage uses separation d in input slopes, and the allowed frequency width is exactly its geometric mean with N. A direct sum of angular Plancherel bounds over stages fails because every input slope lies in an angular window at every stage. The stage count can diverge even for one N. The argument does not by itself estimate the full exponential phase cost.

[Detector guide](README.md)
