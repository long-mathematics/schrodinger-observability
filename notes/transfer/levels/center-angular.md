# An angular estimate with a varying denominator in the center frame

Working note. Use the notation of the two-copy oscillator comparison in [oscillator.md](oscillator.md). I prove an estimate with no dependence on the number of angular blocks. It allows angle-dependent normalization in a fixed center frame. Transporting this argument to the physical position variable remains an open step.

## The inequality

Let $P$ be any fixed bounded positive operator on the center space. With normalized angular measure put

$$
F(\theta)=P^{1/2} Z_{\theta,0},\qquad
 S(\theta)=\left(\int G_1(Y)\|P^{1/2}Z_{\theta,Y}\|^2\,dY\right)^{1/2}.
$$

There is an explicit nonnegative scalar function $D$, independent of the detector, with

$$
S\lesssim D,\qquad \int D\lesssim \int S,\qquad
 \int \frac{\|F\|^2}{D}\lesssim \int S. \tag{1}
$$

Take the integrand to be zero when both quantities vanish. In particular

$$
\int_E \|F\|\lesssim\left(\int_E D\right)^{1/2}\left(\int S\right)^{1/2}
$$

for every measurable set of angles. The explicit denominator below uses local angular averages of separate blocks, not the unsmoothed value of $F$. All constants are absolute for a fixed choice of cutoffs.

Write $b_m=h_{2m}(0)P^{1/2} F_{2m}$, so $F(\theta)=\sum_{m\ge0} b_m e^{-2im\theta}$. The following proof works for arbitrary Hilbert-valued coefficients. Begin with finite sequences.

## The denominator and the sum over all angular orders

Take a fixed nonnegative smooth partition $\sum_{j\ge1}\varphi(\sqrt m-j+1)=1$ on $m\ge0$, with $\varphi$ supported in $(-1,1)$. It is obtained by normalizing the translates of a bump positive on $[-1/2,1/2]$. Put $f_j=\sum_m\varphi(\sqrt m-j+1)b_m e^{-2im\theta}$. Its demodulation $a_j=e^{2i(j-1)^2\theta} f_j$ has frequencies $O(j)$. On the angular circle write $|h|_*=\operatorname{dist}(h,2\pi\mathbb Z)$. Set

$$
M_j(\theta)=\left[\int W_j(h)\|a_j(\theta+h)\|^2dh\right]^{1/2},
 \qquad D_j^2=\sum_{i\le j}M_i^2,\qquad D=\sup_jD_j,
$$

where $W_j$ is the periodization of $cj(1+j^2 h^2)^{-6}$, normalized to integrate to one. Its derivatives of order $r$ are bounded in absolute value by $C_r j^r W_j$. Thus

$$
|\partial_\theta^r D_j^{-1}|\lesssim_r j^r/D_j,\qquad
 \|\partial_\theta^r a_j\|\lesssim_r j^r M_j .\tag{2}
$$

The first follows by the chain rule wherever the prefix list is nontrivial. For the second reproduce with the periodization of a Schwartz kernel of bandwidth $Cj$ and use weighted Cauchy–Schwarz. Omit trivial prefixes. The same proof and the kernel ratio give $\|a_j(\theta+h)\|\lesssim (1+j|h|_*)^6 M_j(\theta)$.

Writing $F_j=\sum_{i\le j} f_i$, monotonicity of the denominators yields the pointwise telescope

$$
\|F_j\|^2/D_j-\|F_{j-1}\|^2/D_{j-1}
 \le (\|f_j\|^2+2\operatorname{Re}(f_j,F_{j-1}))/D_j .
$$

For $k<j$, integrate the individual cross term by parts on the circle using (2). The modulation gap $2(j-k)(j+k-2)\gtrsim j(j-k)$ gives

$$
\left|\int (f_j,f_k)/D_j\right|
 \lesssim (1+j-k)^{-2}\int M_j M_k/D_j.
$$

Use $M_j M_k/D_j\le (M_j^2/D_j+M_k^2/D_k)/2$. Diagonal terms obey the same single-block bound. Summing all indices therefore costs at most

$$
C\int\sum_j M_j^2/D_j\le 2C\int D,
$$

where the last estimate follows by subtracting successive square roots.

## Comparison with the Gaussian square function

Fourier transformation in $Y$ of $G_1^{1/2} h_{2m}(Y)/h_{2m}(0)$ gives the positive kernels

$$
k_m(t)=c_*e^{-t^2/4}\frac{m!}{(2m)!}t^{2m}
$$

with $c_*>0$ independent of $m$, by the Rodrigues formula. Hence

$$
S^2(\theta)=\int\|g(\theta,t)\|^2dt,\qquad
 g(\theta,t)=\sum_{m\ge0} k_m(t)b_m e^{-2im\theta}.
$$

Also $\int k_m(t)^2dt=B_{mm}=c_{2m}/(\sqrt2 c_m)\ge1/2$ in the Gram calculation of [oscillator.md](oscillator.md). For $l\ge1$ let $T_l=\{2(l-1)\le |t|<2l\}$ and $H_l(\theta)=\|g(\theta,\cdot)\|_{L^2(T_l)}$. Thus $\sum H_l^2=S^2$.

Here are two kernel estimates used below. Denote the angular maximal average by $\mathcal M$, and define

$$
L_l(\theta)=\sup_h\frac{H_l(\theta+h)}{(1+l|h|_*)^3}.
$$

For each integer $N\ge1$,

$$
M_j\lesssim_N\sum_l(1+|j-l|)^{-N}L_l,\tag{3}
$$

$$
H_l(\theta) + l^{-1}\|\partial_\theta[e^{2i(l-1)^2\theta}g(\theta,\cdot)]\|_{L^2(T_l)}
 \lesssim_N\sum_j(1+|j-l|)^{-N}M_j(\theta).\tag{4}
$$

To verify them, a smooth symbol supported on $|m-(j-1)^2|\le Cj$ with derivatives of order $r$ bounded by $C_{r,N}j^{-r}(1+|j-l|)^{-N}$ has a circle convolution kernel bounded by

$$
C_{A,N} j(1+j|h|_*)^{-A}(1+|j-l|)^{-N}
$$

for arbitrary $A$. Use ordinary Fourier frequencies $n=-2m$ with the same smooth extension evaluated at $-n/2$, and integrate by parts in the inverse Fourier transform before periodization.

Both $k_m(t)$ and $k_m(t)/B_{mm}$ obey these bounds after insertion of a smooth block cutoff for $t\in T_l$. In fact extend factorials by Gamma functions. For $m\asymp j^2\ge1$, writing $x=|t|/(2\sqrt m)$, Stirling gives

$$
k_m(t)\lesssim\exp[-m(x^2-1-2\log x)]\le e^{-m(x-1)^2}.
$$

The first logarithmic derivative in $m$ is $2\log x+O(1/m)$; all logarithmic derivatives of order $r\ge2$ are $O_r(m^{1-r})$. The corresponding logarithmic derivatives of $B_{mm}$ of positive order $r$ are $O_r(m^{-r})$. These bounds follow from differentiated Stirling on the positive axis or the Gamma logarithmic derivative series. On $1/2\le x\le 2$, absorb powers of $\sqrt m|x-1|$ by Gaussian decay. Outside that range the full exponent absorbs powers of $\log x$ and $m$ while retaining arbitrarily rapid decay in $|j-l|$. At $t=0,m>0$ use zero. The finitely many small $j$ may instead use finite sums directly. This proves the kernel assertion.

For (3), recover $f_j$ by applying to $g(\cdot,t)$ the angular multiplier $\varphi(\sqrt m-j+1) k_m(t)/B_{mm}$ and integrating in $t$. On $T_l$ use Cauchy–Schwarz in $t$ and the kernel estimate. Since $H_l(\theta+h)\le (1+l|h|_*)^3 L_l(\theta)$, the value at $\theta+h$ is bounded by

$$
C_N (1+j|h|_*)^3\sum_l (1+|j-l|)^{-N} L_l(\theta).
$$

Here and below ratios of $l,j$ cost only fixed powers of $1+|j-l|$. Square and integrate against $W_j(h)$ to prove (3). For (4) apply the multiplier $k_m(t)$ to each $f_j$, inserting an enlarged cutoff equal to one on its band. The displayed demodulated derivative divided by $l$ introduces $2i((l-1)^2-m)/l$, which satisfies the same scaled symbol bounds up to fixed powers of $1+|j-l|$. Use the growth estimate following (2) in the convolution. This proves (4).

To finish, average $H_l$ near $\theta+h$ on an interval of radius $\delta/l$, $0<\delta<1$. At some point there its value is no greater than the square of the average of $H_l^{1/2}$ on this interval. After dividing by $(1+l|h|_*)^3$ this costs at most $C\delta^{-2}(\mathcal M H_l^{1/2})(\theta)^2$. The change back to $\theta+h$ costs, by (4) and (3) applied at intermediate points,

$$
C\delta\sum_k(1+|k-l|)^{-2} L_k(\theta).
$$

Indeed $L_k(\theta+u)\le(1+k|u|_*)^3L_k(\theta)$, so the growth is absorbed by the cubic denominator and the rapid off-diagonal decay. Take the supremum in $h$, then the sequence $\ell^2$ norm, and absorb this last term by choosing $\delta$ small. All sums are finite or rapidly decaying for finite input coefficients. By (3),

$$
D\lesssim \left(\sum_l (\mathcal M H_l^{1/2})^4\right)^{1/2}.
$$

The integral of the right hand side is at most $C\int S$ by the scalar maximal theorem. In detail, set $A=\sqrt S$, $A_l=H_l/A$ (zero for $A=0$). Then $\sum A_l^2=A^2$, and $(\mathcal M H_l^{1/2})^2\le(\mathcal M A)(\mathcal M A_l)$ by Cauchy–Schwarz. Integrate using the $L^2$ maximal bound on both factors. The remaining bound $S\lesssim D$ follows immediately from (4) by discrete convolution.

General square-summable sequences follow by finite truncation. The functions $F,g$ converge in their respective $L^2$ spaces by Parseval. Also $D$ converges in $L^2$ by the reverse triangle inequality in the defining square sum and bounded overlap of the cutoffs. Pass to a pointwise subsequence and use Fatou. This proves (1).

## Scope

The estimate is stable for arbitrarily many levels in the relative oscillator order. The left hand denominator is explicitly constructed from slow envelopes. It is not the raw value of $S$. In the physical frame a moving spatial cutoff at angle $\theta$ transforms into $V_\theta^* M_{w_\theta} V_\theta$ on the center variable. Its angular oscillations need not have frequency bounded by the block scale $j$. In particular the integrations by parts in (2) do not justify replacing the denominator by a physical marginal such as $m_\theta(x)$. This is the missing step in using this estimate for arbitrary moving detectors.
