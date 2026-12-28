# Full tangent synthesis for a detector with finitely many global spatial generators

**Working draft.** This argument has not undergone independent review.

This result imposes **no restriction on the spectrum of the data**. It controls the nonlinear exponential in the large-height proof. The detector is structured. Its coefficients may depend measurably on time and vary between cells.

## The synthesis estimate

Fix an integer $m\ge0$ and $s=m+3$. Let $\lambda=(\lambda_1,\ldots,\lambda_m)\in\mathbb R^m$ be arbitrary, with no size, spacing or independence requirement. Set $\mathbb T=\mathbb R/(2\pi\mathbb Z)$. Suppose

$$
g(t,x)=F(t,x,\lambda x),\qquad
 F:J\times\mathbb R\times\mathbb T^m\to\mathbb R,\qquad
 \|F(t,\cdot,\cdot)\|_{C^s}\le B.
 \tag{1}
$$

Here J is the unit time slab of [tangent-synthesis.md](../progressions/tangent-synthesis.md), $F$ is measurable, and we extend it by zero in time. Take $B\ge1$. The spatial and torus derivatives in (1) are separate, with no factor of $\lambda$. Let $R\ge1$, $a_R=\sqrt{2R/\pi}$, $f_k=e^{-R(D_x-k)^2}f$, $P_R(t)=R/(\pi(R^2+t^2))$. With $L\ge0$, use the synthesis

$$
T_{R,L}f(t,x)=a_R\int e^{ik^2t} f_k(x-2kt)
                       \exp(-i L B_k g(t,x))\,dk ,
$$

where $B_k$ is the ray Hilbert transform in [tangent-synthesis.md](../progressions/tangent-synthesis.md). Then

$$
\|T_{R,L} f\|_{L^2(P_R(t)dt\,dx)}
   \le C_m R^{1/4}(1+LB)^s\|f\|_2 .
 \tag{2}
$$

In particular $L$ can be a fixed multiple of $R^2$, with polynomial growth and all constants independent of the generators.

### Proof

In the coordinates $y=x-2kt$ define

$$
H_k(t,y,\theta)=\mathcal H_t[F(\cdot,y+2k\cdot,\theta+2k\lambda\cdot)](t),
 \qquad A_k=\exp(-i L H_k).
$$

The notation $2k\lambda\cdot$ means $r\mapsto 2kr\lambda$, and $\mathcal H$ has kernel $\pi^{-1}\operatorname{pv}\,dr/r$ acting by translation. Thus $H_k(t,y,\lambda y)=B_k g(t,y+2kt)$ in $L^2_t$ for each fixed $k,y$. For every multi-index $\alpha$ in $y,\theta$ with $|\alpha|\le s$ and any $p=2^j\ge2$,

$$
\sup_{k,y,\theta}
 \|\partial^\alpha H_k(\cdot,y,\theta)\|_{L^p_t}\le C_p B.
 \tag{3}
$$

Indeed these derivatives pass through the Hilbert transform by dominated convergence in the input $L^p_t$. These particular Hilbert bounds follow inductively from the isometry at $p=2$ and
$2\mathcal H(v\mathcal Hv)=(\mathcal Hv)^2-v^2$
for real smooth compactly supported v, by Hölder. The identity follows by squaring the one-sided Fourier function $v+i\mathcal Hv$, comparing real and imaginary parts, and using $\mathcal H^2=-1$. The inequality at p thus bounds $\|\mathcal Hv\|_{2p}^2$ by $\|v\|_{2p}^2+2C_p\|v\|_{2p}\|\mathcal Hv\|_{2p}$, and density completes the induction.

The map $(y,\theta)\mapsto A_k(\cdot,y,\theta)$ has derivatives through order s in $L^2(P_R dt)$ with

$$
\sup_{k,y,\theta}
 \|\partial^\alpha A_k(\cdot,y,\theta)\|_{L^2(P_R dt)}
       \le C_m(1+LB)^s .
 \tag{4}
$$

Use $|A_k|=1$, the ordinary product and chain rules and (3), taking p at least $2(s+1)$, since $P_R$ is a bounded probability density. One can justify the derivatives by difference quotients using the fundamental theorem on the input F, continuity in $L^p_t$ of its derivatives, and Hölder on the output products. At order zero include the constant unit modulus.

Use normalized torus Haar measure and write $A_{k,\nu}(t,y)$ for the angle Fourier coefficients. Integration by parts in a largest coordinate of $\nu\in\mathbb Z^m$ and (4) give

$$
\sup_{k,y}\sum_{j=0}^1
 \|\partial_y^j A_{k,\nu}(\cdot,y)\|_{L^2(P_R dt)}
    \le C_m(1+LB)^s\langle\nu\rangle^{1-s}.
 \tag{5}
$$

For $m=0$ take only the constant term. The angle series therefore converges absolutely and uniformly as a series with values in $L^2(P_R dt)$. Its value at $\theta=\lambda y$ is the intended phase by continuity into that Hilbert space and uniqueness of Fourier coefficients. This use of Banach-space evaluation avoids any exceptional-set issue along the graph of $\lambda y$.

For a fixed $\nu$ let $U_{k,\nu}$ be the corresponding summand of the k-integrand,

$$
U_{k,\nu}(t,x)= e^{ik^2t} f_k(y)e^{i(\nu\cdot\lambda)y} A_{k,\nu}(t,y),
 \qquad y=x-2kt .
$$

Cauchy in k with reciprocal weight $\langle\xi-k-\nu\cdot\lambda\rangle^{-2}$ after Fourier transformation in x gives

$$
\left\|\int U_{k,\nu}dk\right\|_{L^2(P_R dt\,dx)}^2
 \le \pi\int\left(\|U_{k,\nu}\|_2^2+
            \|(D_x-k-\nu\cdot\lambda)U_{k,\nu}\|_2^2\right)dk ,
$$

with the same weighted spacetime norms on the right. Change to y and use the product rule and (5). The right side is bounded by

$$
C_m (1+LB)^{2s}\langle\nu\rangle^{2-2s}
 \int \big(\|f_k\|_{L^2_y}^2+\|(D_y-k)f_k\|_{L^2_y}^2\big)dk .
$$

The last integral equals $a_R^{-1}(1+1/(4R))\|f\|_2^2$ by Plancherel and Gaussian integration. Multiply by $a_R^2$, take square roots, and sum $\nu$ by Minkowski to obtain (2). These manipulations can first be made for compact input spectrum and bounded ranges of k, then passed to the limit by the same estimates. With compact input spectrum the original k integral is absolutely convergent in the weighted Hilbert space. This proves (2).

## Consequences for moving detectors

For fixed $m,B$, unit-data sequences with structured weights as in (1), $0\le g\le1_E$, satisfy

$$
\iint_E |u|^2\to0\quad\Longrightarrow\quad\iint g W\to0.
$$

Indeed use the Poisson pairing of [tangent-synthesis.md](../progressions/tangent-synthesis.md) with $L=R^2/B$. The boundary factor is at most $1+e^L1_E$ and the interior imaginary exponent is at most $1/(4\pi)$ in modulus. The Gaussian identity there gives

$$
\tfrac12\exp\big(c B^{-1}\sqrt R\iint g W\big)
 \le C_m R^{1/4}(1+R^2)^s
      \left(1+e^L (\iint_E |u|^2/(\pi R))^{1/2}\right).
$$

Take the sequence limit at fixed R, then $R\to\infty$.

There is also a signed minorant sampling theorem. Suppose $g\le1_E$ a.e. with (1) and $\int_Q g(t,x)dx\ge\eta|Q|$ on every lattice interval of fixed length $\ell$ for almost every t in J. Then $\iint_E |u|^2\ge c(m,B,\eta,\ell)\|f\|_2^2$ for all free waves. Negative values of g are allowed. For $v\ge R$ and the centered Gaussian of variance v,

$$
G_v*_x g(t,x)\ge \eta-CB\ell/\sqrt R .
$$

Indeed replace the Gaussian by its average on each cell, with total $L^1$ error at most $\ell\|G_v'\|_1$. Thus for R sufficiently large, the exact interior exponent averaged over the packet probability of [tangent-synthesis.md](../progressions/tangent-synthesis.md) is

$$
L\int_J P_R(t)\int |u(t,x)|^2
   (G_{R+t^2/R}*_x g)(t,x)dxdt\ge c R\eta/B
$$

for unit inputs. The boundary bound and the imaginary exponent estimate are unchanged. Taking R large enough for this exponential lower bound to exceed twice the polynomial in (2) proves the assertion. Compact spectral approximation suffices throughout.

The common finite list of spatial generators for all times and cells is essential in this proof. Arbitrary measurable masks need not have this kind of minorant.

[Detector guide](README.md)
