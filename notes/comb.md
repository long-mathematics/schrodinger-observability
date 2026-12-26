# Cycling arrays with arbitrarily many tones per leaf

26 December 2026 · AI-generated research note · [Band reduction](bands.md) · [Audit](../audits/bands.md)

Use the time schedule, thinned tree and separated realization from [the cycling construction](multiscale.md). Take $m\to\infty$ through powers of two, so $M=mP$ is dyadic. The statements below are uniform in all phases. They give an obstruction to the adaptive resolution and gap criteria even with mixed markings, followed by a proof of observation via the band reduction. They do not give an invisible sequence.

## Rescaled packets

Set $R=m^4$, round $(RX_p,RV_p)$ to $(x_p,2a_p)$ with integer $x_p,a_p$, and let $g_R(x)=R^{-1/2}g(x/R)$ for a unit Schwartz function $g$ with smooth Fourier transform supported in $(-1/4,1/4)$ and $g(0)\ne0$. Use the surviving leaves $p$ and carriers $b_{pj}=a_p+jm$ for $0\le j<m$. Normalize

$$
 f_0(x)=(mN)^{-1/2}\sum_{p,j} z_{pj} e^{i b_{pj}x}g_R(x-x_p),\qquad |z_{pj}|=1 .
$$

Distinct carriers have disjoint Fourier supports. Contributions at the same carrier come from different leaves, so their positions are separated by at least $RM^2/2$ for large $m$. Indeed the original velocity difference before rescaling is at most $(2m^2+2)/R$, whereas the phase-space separation is greater than $M^2$. The off-diagonal Gram row sum is $o(1)$ by rapid decay of the autocorrelation of $g$ and separation in units of $R$. Since $(1-o(1))N$ leaves survive, $\|f_0\|_2^2=1+o(1)$.

With $w(s)=(1+s^2)^{-10}$,

$$
 D_k(t,x)\lesssim (mNR)^{-1}
 \sum_{p,j:\,|b_{pj}-k|\le1}w((x-x_p-2kt)/R),\qquad
 D_k\lesssim (mNR)^{-1},\qquad
 D(t,x)\lesssim R^{-1}W(t,x/R).
$$

To check this, in the scaled demodulated variable each band filter acts on $\widehat g(\xi)$ by the smooth multiplier $\psi(b_{pj}-k+\xi/R)$. The filtered shapes are uniformly Schwartz. At fixed $k$ at most one tone of each leaf contributes, and their centers are separated in units of $R$. Cauchy–Schwarz against summable translate weights controls their squared sum by a sum of rapidly decreasing envelopes. Convolution with $Rw(Rs)$ takes a uniformly rapidly decreasing envelope to at most $Cw(s)$, by splitting at $|s|/2$ when $|s|>1$. Finally the displacement of each center relative to $P_p(t)$ in scaled position is $O(m^2/R)$.

For small enough fixed $c>0$ and $|x-x_p-2a_pt|\le cR$, all $m$ densities $D_{b_{pj}}$ are comparable to $(mNR)^{-1}$. Indeed the centered rescaled band shape converges uniformly to $g$ since $\psi(0)=1$, with a displacement at most $2m^2/R=o(1)$. The contributions of other leaves in that band are $o(1)$ in the same normalization by separation. Integrating the positive convolution over offsets of modulus at most one gives the lower bound. The displayed regions with indices $b_{pj}$ carry at least a constant amount of $\mu$-mass since they are disjoint for any one index.

## Tight labels and failure of the two tests

Apply the cycling construction's upper and lower tail bounds in the rescaled coordinate $s=x/R$ to $R D(t,Rs)$, majorized by $C W(t,s)$. In particular, the same phase-independent choice of tree gives

$$
 \iint_{\text{retained times},\ RSD/F(t)\notin[1/r,r]}D\,dx\,dt\lesssim r^{-1/2}\qquad(r\ge1).
$$

The upper tail uses $\int W^2$ and the lower tail uses the raw projected union of radius $r^{1/8}$ and the integrated $w$-tail outside it. The common block labels $F_h/(RS)$ are therefore tight. Outside $o(1)$ mass, $F/(mRS)\le D\le mF/(RS)$ and $D_k\ge1/(m^2NR)$. For the last bound integrate the threshold on intervals of radius $R\sqrt m$ around the centers in the $D_k$ majorant. There are $O(mN)$ intervals summed over $k$, so the cost is $O(m^{-1/2})$ plus the vanishing tails. Hence

$$
 v_k\lesssim n/F=o(1),\qquad 1/v_k\lesssim m^3F/n=o(\sqrt P)
$$

on that range.

Every tight interval assignment along rays has $H=1/|J|>\sqrt P$ outside $o(1)$ mass, by the same counting of types. At fixed comparability factor a label fits only $O(1+\log m)$ types, and intervals of length at least $1/\sqrt P$ lose at most $2/\sqrt P$ total time to partial cycles on a ray. Thus $H v_k\to\infty$ in $\mu$-measure. A portion marked with the requirement $H v_k\to0$ there can carry only $o(1)$ mass. On the remaining portion of the central regions each index has at least $m-1$ partners at distinct offsets of magnitudes between $m$ and $m^2$, with comparable densities. Consequently the one-sided gap integral with summands $\sqrt{D_kD_l}$ over $10<|k-l|\le H_k(t,x-2kt)$ on that remaining portion grows at least as a constant times $m$. This persists after discarding any bounded number of offsets per index. A weight $\min(1,(H/|k-l|)^d)$ for fixed $d>0$ is identically one on these pairs. This excludes the mixed resolution and gap criterion.

## Observation by the band reduction

Suppose invisibility along a subsequence. By the [band reduction](bands.md) with the common tight labels above, the observed integral of $\sum_I|u_I|^2$ tends to zero in expectation over partitions of the band indices into intervals of width $M$ with uniform random integer shift. Here $u_I=\sum_{k\in I}u_k$. Use the uniformly thick filled detector supplied by the reduction. Filling costs $o(1)$ by spatial Bessel on the disjoint intervals and the vanishing integrated density of the filled cells.

Write $u_{I,p}$ for the contribution to $u_I$ of one leaf, and $u_p$ for its full contribution. Uniformly in the shift,

$$
 \sum_I\int_0^1\int_{\mathbb R}
 \left||u_I|^2-\sum_p |u_{I,p}|^2\right|\,dx\,dt=o(1).
$$

Indeed each filtered tone in band $k$ has modulus bounded by

$$
 C(mNR)^{-1/2}\big(1+|(x-x_p-2b_{pj}t)/R|\big)^{-10}.
$$

After demodulation and translation the Fourier integrand in the scaled coordinate acquires only the additional smooth phase $\exp(-it\xi^2/R^2)$. Each tone occupies at most three band indices. Tones of different leaves contributing to one interval have velocity difference $O(M)$, hence centers separated by at least $M^2/2$ in scaled coordinates throughout $[0,1]$. For a fixed first tone and fixed opposite carrier, these opposite centers are also mutually separated. Integration of two translated envelopes costs $O((mN)^{-1}(1+|\text{scaled separation}|)^{-10})$, by splitting at half the separation. Summing over opposite centers for that carrier costs $O((mN)^{-1}M^{-18})$. There are $O(M)$ possible opposite carriers and $O(mN)$ first tones, giving the claimed error.

The band indices touched by one leaf span at most $m^2+3$ consecutive integers. With probability at least $1-(m^2+3)/M=1-o(1)$ they all lie in a single interval, where $u_{I,p}=u_p$. Positivity on every other shift and linearity of expectation therefore force the observed integral of $\sum_p|u_p|^2$ to tend to zero.

For the opposite bound use $y=x-x_p-2a_pt$. After absorbing $e^{ijm x_p}$ into $z_{pj}$ and suppressing a common unimodular factor and the global normalization, the leaf wave equals

$$
 N^{-1/2}g_R(y)T_p(t,y)+e_p(t,y),\qquad
 T_p=m^{-1/2}\sum_{j=0}^{m-1} z_{pj}\exp(i j m y-i j^2m^2t),
 \qquad \sum_p\int_0^1\|e_p(t)\|_2^2dt=o(1).
$$

Indeed each actual envelope is $(e^{it\Delta}g_R)(y-2jmt)$, within $O(R^{-2}+m^2/R)$ in $L^2$ of $g_R$, by Plancherel. The errors for distinct tones of a given leaf are orthogonal in space by their disjoint spectral supports.

On $|y|\le cR$ we have $|g_R|^2\gtrsim R^{-1}$. Each transported filled detector occupies a fixed positive fraction of $[0,1]\times[-cR,cR]$ by slice thickness. Tiling this rectangle by periods of lengths $2\pi/m^2$ in time and $2\pi/m$ in space loses a vanishing fraction at the boundaries. A fixed positive fraction of the complete period rectangles must have coverage bounded below. On each of those rectangles the [convex spectra theorem](../papers/convex-spectra.tex) gives a uniform positive lower bound for the observed integral of $|T_p|^2$ divided by rectangle area, since the torus frequencies $(j,-j^2)$ are in convex position and the coefficients have squared sum one. Thus the approximate leaf contributes at least a constant times $1/N$ to observed energy. Summing and applying the triangle inequality in the direct sum over leaves contradicts invisibility of the leaf square sum. This proves uniform observation for arbitrarily many tones.
