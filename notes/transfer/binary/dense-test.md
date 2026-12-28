# A direct obstruction on a long arithmetic progression

This test concerns (4) of [part2.md](part2.md), including its use at polynomial degrees zero in (16). The frequency support has arbitrarily large minimum gap, with no hierarchy condition. Even the unweighted sum in (4) has an elementary linear lower bound in the depth. The sharp estimate at the end is quadratic in depth. Yet the final estimate for the polynomially stopped positive form holds on the same examples. The distinction matters when testing attempts to extend the proof.

## A periodic computation

Let $N=2^d$, and take the normalized sum of the modes $j=0,\ldots,N-1$ with equal positive coefficients and evolution $e^{ijz-ij^2s}$. Use normalized spatial and temporal periods and the balanced tree of aligned consecutive intervals of indices. For two children of size $m$ in the same split, define $P_L,P_R$ using coefficients $m^{-1/2}$ in each, and put

$$
Z(s)=\int_{\mathbb T} (|P_L(s,z)|^2-1)(|P_R(s,z)|^2-1)\,dz_* .
$$

Expanding in spatial differences, reindexing within each child and using both signs gives

$$
Z(s)=2\Re \sum_{h=1}^{m-1}m^{-2}e^{2imh s}
                     \sum_{a,b=0}^{m-h-1}e^{2i(b-a)hs}.
$$

All the displayed frequencies are strictly positive. Every coefficient is nonnegative, so collisions between different $h$'s can only increase the temporal squared norm. Therefore

$$
\int |Z|^2\,ds_*\ge
 \frac{2}{m^4}\sum_{h=1}^{m-1}
       \frac{2(m-h)^3+(m-h)}3
 =\frac{(m-1)^2}{3m^2}+\frac{m-1}{3m^3}\ge\frac1{12}
 \quad(m\ge2).
$$

The cubic numerator counts the pairs of differences of two indices in a block of length $m-h$ which agree. At each such level the sum of parent masses is one and $pq=1/4$. Thus the total weighted integral with $W_I=1$ is at least $(d-1)/48$. Moreover at the root alone $H_I=1/N$, and the choice $\delta=1/N$ gives $W_I=2^{-a}$. Hence no estimate by a positive power of $\delta$ holds there, even without summing in the tree.

## The stopped comparison on the same array

Let $Y_M$ be the expected separate square sum after sampling $M\ge1$ independent uniform leaves as in [part2-continuous.md](part2-continuous.md), and let $X=1$. For general constant coefficients $a_i$ with $\sum|a_i|^2=1$, sample with probabilities $|a_i|^2$. Use any binary tree with shares $r_I$ and conditional proportions $p,q$. Each ordered pair $i\ne j$ has a different space-time frequency $(i-j,i^2-j^2)$ since the nonzero difference and the corresponding sum determine the pair. Consequently

$$
\iint |Y_M-1|^2\,ds_*\,dz_*=
  2\sum_I r_I^2pq(1-r_I)^{2M}\le \frac1{2M+1}.
$$

Indeed put probability $r_i=|a_i|^2$ on a leaf. The expectation of the sum along its path of $(r_I-r_{\rm child})(1-r_I)^{2M}$ is exactly the displayed sum. Compare with the integral of the decreasing function $(1-r)^{2M}$ on $[0,1]$. Thus the mixed term obstruction does not force failure of the final variance. It is important here to retain the temporal signs until the spatial and temporal integrations have both been made.

## Genuine unit inputs on the line

Fix integer $K>2h_0+20$, so at least one complete temporal period fits inside the unit slab. It may increase with $d$. For fixed $N,K$ take $G$ unit Schwartz of Fourier radius $1/10$ and

$$
f_B(x)=B^{-1/2}G(x/B)N^{-1/2}\sum_{j=0}^{N-1}e^{iKjx},\qquad B\to\infty .
$$

The norm is one by disjoint support. Write $x=BX_0$, $s=K^2t$, $z=Kx$. At $y=x+v$ the contribution at site $k=Kj$, multiplied by $\sqrt{BN}$, is

$$
e^{iKjy-it(Kj)^2}
       (e^{i(t/B^2)\partial^2}G)(X_0+(v-2Kjt)/B).
$$

The envelope tends to $G(X_0)$ uniformly on compact ranges of $X_0,v,t$, while $BN D_k(t,x)\to\kappa |G(X_0)|^2$, $\kappa=\int w$. In the correlations $c_L,c_R$ the envelope replacement, after multiplication by $B$, costs $o(1)$ in $L^2(dh)$ uniformly on compact ranges of $X_0,t$, by Plancherel in $v$ and the Schwartz tail of $\chi$. The remaining factor $e^{iK(i-j)x}$ on the $h$-packet about $K(i-j)$ cancels in $c_L\overline{c_R}$. The packets for distinct differences are disjoint and only the zero difference lies below the cutoff.

Thus on a fixed compact interval where $|G(X_0)|$ is bounded below, $Z_I$ from [part2.md](part2.md) differs by $o(1)$ from $\kappa^{-2}\|\widehat\chi\|_2^2 Z(K^2t)$, with $\widehat\chi(h)=\int\chi(v)e^{-ihv}dv$. The weight $\mu$ is bounded below on the slab, and complete periods cover a fixed positive portion. Since $B D_I\to (2m/N)\kappa |G(X_0)|^2$, the lower bounds carry over up to fixed positive factors. Choose $B$ separately at each $N,K$ after the estimates on the finite tree. This proves failure of both proposed extensions of (4) for exact waves.

In (18) omit the restriction to $\Omega_n$, keeping $M$ fixed. The same replacements give a limsup as $B\to\infty$ bounded by $C/(2M+1)$ with constants depending only on the fixed kernels. Indeed the weight $1/(BD)$ in $X_0$ cancels one of the two factors $|G(X_0)|^2$. The integration of $\chi(v)^2$ eliminates unequal spatial differences, since its Fourier support lies in $[-2,2]$. Cover the slab by complete periods for the remaining nonnegative temporal integrand. For dominated convergence, the leaf bounds at $x+v$ and spatial moderation give $\int\chi(v)^2|Y_M-X|^2\,dv\lesssim_N D^2$. Also $BD(t,BX_0)\lesssim_{N,K,G}\langle X_0\rangle^{-20}$ by splitting the convolution at distance $B|X_0|/2$, absorbing bounded displacements into the constant. At zeros of $G$ the integrand tends to zero. A diagonal choice of $B$ covers every fixed $M$. This test gives no counterexample to observation.

## Sharp growth of the mixed term

Counting collisions between different harmonics gives the stronger asymptotic

$$
\int |Z|^2 ds_* = C_*\log m+O(1),\qquad
 C_*=\frac{24}{\pi^2}\left(\frac83\log 2-\frac{11}9-\frac\pi6\right)
       =0.2494239392\ldots .                                    \tag{A}
$$

Consequently the sum over all internal nodes of the periodic model with the parent masses and $pq$ included is $C_*(\log 2)d^2/8+O(d)$. The basic linear lower bound was enough to disprove uniform summability. The stronger estimate shows that even a single node can violate a uniform unweighted bound.

Write $F(x,y)=(1-x-|y-1|)_+$ on the positive quadrant. The multiplicity at given $h>0,\ l=m+b-a$ in the expansion above is $m F(h/m,l/m)$. Thus

$$
\int |Z|^2ds_*=\frac{2}{m^2}
 \sum_{\substack{h,l,h',l'>0\\hl=h'l'}}
    F(h/m,l/m)F(h'/m,l'/m).
$$

The diagonal costs $O(1)$. For $h>h'$ put $h=qn,\ h'=pn,\ l=pj,\ l'=qj$, uniquely with $p<q$ coprime. Set

$$
I(r)=\int_0^1\int_0^2 F(x,ry)F(rx,y)\,dy\,dx .
$$

At $r=p/q$, the sum over $n,j$ equals $(m/q)^2 I(r)+O(m/q)$ for $q\le m$, by the uniform Lipschitz bound on the fixed rectangle with grid size $q/m$. Larger $q$ give zero. The total error after summation and normalization is $O(1)$. Accounting for the other order of $h,h'$ gives

$$
4\sum_{q\le m}q^{-2}
          \sum_{\substack{1\le p<q\\\gcd(p,q)=1}} I(p/q)+O(1).
$$

By Möbius inversion and the Lipschitz bound for $I$, the inner sum is
$\varphi(q)\int_0^1 I(r)\,dr+O(\sum_{l\mid q}1)$.
The error sums absolutely after division by $q^2$. Expanding
$\varphi(q)/q=\sum_{l\mid q}\mu_{\rm Mob}(l)/l$
and summing reciprocals gives
$\sum_{q\le m}\varphi(q)/q^2=(6/\pi^2)\log m+O(1)$.

For the remaining integral put $A=\min(ry,2-ry),\ B=\min(y,2-y)$ and $y_0=2/(1+r^2)$. For $0<r\le1$, integrate $(A-x)(B-rx)$ in $x$ from zero to $\min(A,B/r)$. The minimum is $A$ through $y_0$, and $B/r$ subsequently. The two integrals are $A^2B/2-r A^3/6$ and $AB^2/(2r)-B^3/(6r^2)$, respectively. Integrating in $y$ with $A=ry$ at first and splitting at 1 and $y_0$ gives $r^2(7-r^2)/(12(1+r^2))$. When $r>1/2$, add the correction $\int_{1/r}^2 (1-ry)(2-y)^2/r\,dy$. Therefore

$$
I(r)=\frac{r^2(7-r^2)}{12(1+r^2)}
         -\frac{(2r-1)_+^4}{12r^4}.
$$

Its integral is $8\log(2)/3-11/9-\pi/6$, proving (A). The constant is positive also from the integral definition. This asymptotic concerns the auxiliary mixed term and gives no upper bound on the detector cost.
