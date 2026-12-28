# Uniform removal of exceptional AP pairs

This continues [ap-source.md](ap-source.md). I keep the notation $B_i=P_i/C_*$ of that proof, where $P_i$ is the actual normalized positive cube. The constants may be taken so that $B_i\le H_i$ for the symbolic angular cubes $H_i$ from [ap-low.md](../partitions/ap-low.md), since the separation forces immediate cubes to be exactly affine in the AP labels and reflection bounds the remainder at each child. Only $B_i$ enters the estimates below.

## Positive spatial test

Choose the bump $\psi$ of [ap-source.md](ap-source.md) positive with polynomial tails and fixed large decay order. For instance take a positive multiple of

$$
   \operatorname{sinc}(x/L)^{2n}
              +\operatorname{sinc}(x/L-\pi/2)^{2n},
      \qquad \operatorname{sinc}(t)=\sin(t)/t ,
$$

with fixed $n$ large and $L\ge4n$. Choose the multiple so that $\psi\ge1$ over the unit interval about zero. Then $\psi\asymp\langle x\rangle^{-2n}$, all derivatives are bounded by constants times $\psi$, and it has Fourier support of radius $1/2$. The comparison follows by the quadrature of the sines outside a fixed compact interval and the absence of simultaneous zeros inside. Put $\chi=\psi^2$. This test is admissible throughout the unweighted proof. The only spatial decay bounds used for it are the unit-interval packet sum and Fourier majorization in (5), both requiring a fixed finite order. All transmission and dephasing identities use the fixed Fourier supports. In particular D2 in [ap-dyadic.md](ap-dyadic.md) uses precisely these properties. The time convolutions there and in [ap-source.md](ap-source.md) still use Schwartz kernels.

Let

$$
 U_i=\|K_i\|^2\asymp m_i^{-4}\int |c_i(h)|^4dh,qquad
 V_i=U_i/\langle t\rangle^C,
$$

for a fixed sufficiently large $C$. By taking the time decay exponent of $\mu$ large enough at the start, all fixed polynomial factors below are integrable. In particular

$$
           U_i\le C_0 (S_i+\langle t\rangle^C).
$$

The unweighted argument already proved $\mathcal T=\sum_{I,i}\mathcal A m_i(1-p_i)S_i\lesssim1$ for this test.

For clarity, any original Schwartz spatial test $\chi_0$ can be used in the conclusion on weighted sources. Indeed $\chi_0/\chi$ is Schwartz by the polynomial lower bound and derivative bounds. The new terms with $\chi_0$ in place of $\chi$ are obtained by convolution in $h$ with an integrable fixed kernel, so their fourth-power integrals are bounded by a fixed multiple of those with $\chi$. The same observation applies to any individual pair integral.

## Derivatives in the label frame

For the selector construction we need

$$
 \left| (\partial_t+2v_i\partial_x)^d\partial_x^e U_i\right|
                  \lesssim_{d,e} b^{2d} U_i .                      \tag{S1}
$$

Here $v_i=v+iG$. In the moving frame demodulate $u_i$ by this carrier. The carrier cancels in the tensor. Each time derivative on the remaining wave acts as a constant times the second spatial derivative. In the integral for the squared norm replace the base integration variable by the physical spatial coordinate in this frame. Differentiation in $x$ then affects only the translated bump factors and $m_i^{-1}$. All derivatives of the latter obey the claimed bounds relative to size by the packet estimates.

For the time derivatives, denote by $F$ the demodulated wave at the frame time in question. Its bandwidth is at most $b+1$. Its derivative of order $2j$ is a convolution with kernel bounded by $C_{j,N} b^{2j+1}\langle by\rangle^{-N}$, by smooth reproduction. A translated factor $\psi(z)F(z+x'-y)$ is bounded in modulus by $C\langle y\rangle^{2n}$ times the modulus of the translate of $f(z)=\psi(z) F(z+x')$. The norm of the parallelogram tensor formed with four possibly different translates of $f$ is at most the norm for four copies of $f$. Indeed its squared norm is the parallelogram integral of four translates of $|f|^2$. Fourier transform in the base variable reduces it to a product of four Fourier transforms, and Hölder gives the fourth-power integral of $|\widehat{|f|^2}|$. Minkowski and the kernel bounds therefore bound the norm of any differentiated tensor by $C_{d,e} b^{2d}$ times its undifferentiated norm. Derivatives of bump factors, if present, satisfy the same translate estimates. Leibniz and Cauchy–Schwarz on the squared norm yield (S1). The frame-coordinate replacements are legitimate since the four shifts are integrated over the full line and a common spatial translation of the base variable preserves the norm.

In particular any smooth selector $0\le a_i\le1$ which is a fixed cutoff on a multiplicative scale of $V_i$ or $B_i$ satisfies

$$
   |(\partial_t+2v_i\partial_x)^d\partial_x^e a_i|\lesssim_{d,e} b^{2d}.
                                                                    \tag{S2}
$$

This holds uniformly in the positive cutoff threshold. Take, for example, $\theta(V_i/M)$ with $\theta=0$ below $1/2$ and one above $1$, or $\vartheta(B_i/\eta)$ with $\vartheta=1$ below $1$ and zero above $2$. For $V_i$ use (S1) and the time factor, and for $B_i$ the finite positive sum of monomials in packet masses. The derivatives fall only in a transition range where the threshold is comparable to the quantity being tested.

## The smooth-selector estimate

Set

$$
            A_{ij}=\langle K_i,K_j\rangle
                     =c\int |c_{ij}(h)|^4/(m_i m_j)^2\,dh\ge0.
$$

For the selectors in (S2), every $\epsilon>0$ admits $C_\epsilon$ independent of the thresholds such that

$$
 \sum_I\mathcal A\frac1m\sum_{i\ne j}
      m_i m_j a_i a_j A_{ij}
 \le \epsilon + C_\epsilon
     \sum_{I,i}\mathcal A\,
        m_i(1-p_i) B_i^{1/3}a_i\langle t\rangle^C .              \tag{S3}
$$

Increase $C$ above initially if needed for all polynomial factors in (4)–(6) of [ap-source.md](ap-source.md).

Here are details of the modifications to that proof. Start **after** Young's reduction, with the positive full Gram matrix $a_i a_j A_{ij}$. For the high tensor frequencies use $T_i=a_i\phi(\lambda/L_i)K_i(\lambda)$ with $L_i=R B_i^{-1/16}$ as there. Before scalar filtering, the low-frequency removal error in (6) gains the factor $a_i a_j$. Filter the scalar $a_i\phi(\lambda/L_i)/m_i$ in the $v_i$ frame as in that proof, now using temporal radius $b^2|\lambda|^{1/10}$ and spatial radius $|\lambda|^{1/10}$. This still gives the spectral support (10), since $b^2\le G$. The absolute derivative estimates (S2) and polynomial moderation of $1/m_i$ suffice for the Taylor remainder with arbitrary inverse powers of $|\lambda|$, without a relative estimate at zeros of the selector. By (5), for any fixed $J_0>0$ the new integrated error between the full and filtered Gram matrices is at most

$$
 C_{J_0}\langle t\rangle^C
       \left(R a_i a_j B_i^{7/16}
                   +R^{-J_0}\sqrt{B_i B_j}\right).                \tag{S4}
$$

Either index may be used in the first term. The second term follows by integrating (9) starting at $R$ and increasing the Taylor order.

Use precisely the same shifted-grid recursion as in (7) of [ap-source.md](ap-source.md). For a negative $Q_L$ the full Gram entries are still nonnegative. Pairs touching a local heavy label $i$ cost (S4) with this label as first index. The path count multiplies the bound by at most

$$
  C(1-p_i)(1+|\log\delta|+|\log B_i|).
$$

In the first part use $a_j\le1$ and $B_i^{7/16}(1+|\log B_i|)\lesssim B_i^{1/3}$, obtaining the rightmost sum in (S3) with coefficient $C R(1+|\log\delta|)$. The second part costs $C R^{-J_0}(1+|\log\delta|)$ in total by the cube deficit (1). The same bounds cover the initial replacement outside the dyadic recursion. The remaining light diagonal part costs $C\delta(1+\mathcal T)$ by the actual light-label estimate of [ap-source.md](ap-source.md), retaining its factor $\delta$ also on the polynomial term. No derivative of the local heavy-label indicator is taken.

The signed cross terms at fixed $\lambda$ obey (12) unchanged, since all time cancellations use the filtered variables and the bounds are uniform in the selectors. Summing at dyadic $u\gtrsim R$ now retain the decay in the convergent sum

$$
      \sum_u u^{-2/5+1/3}\lesssim R^{-1/15}.
$$

The cost from (12) is thus $O(R^{-2/5}\mathcal T+R^{-1/15})$. Choose $\delta$ small then $R$ large, using $\mathcal T\lesssim1$. This proves (S3).

## Removing pairs

Declare a pair exceptional if

$$
      \max(V_i,V_j)> M^2
             \quad\text{or}\quad
      \max(B_i,B_j)\le\eta.
$$

For these pairs the total (3) goes uniformly to zero as $M\to\infty$ and $\eta\downarrow0$. For the second class use the small-$B$ selector in (S3). On its support $B_i^{1/3}\le(2\eta)^{1/24}B_i^{7/24}$, so (1) applies. For the first class first take pairs with both $V_i,V_j>M$, using the large-$V$ selector. On the support of this selector $S_i\gtrsim M\langle t\rangle^C$ for large $M$ by the bound for $U_i$. Thus the sum on the right of (S3) is at most $C\mathcal T/M$. Let the thresholds tend to their limits for fixed $\epsilon$ before taking $\epsilon$ small.

There remain pairs, in either order, with $V_i>M^2$ and $V_j\le M$. Cauchy–Schwarz in the tensor representation gives

$$
       A_{ij}\le\sqrt{U_i U_j}\le M^{-1/2} U_i
                                \lesssim M^{-1/2}S_i .
$$

Summing these terms costs $O(M^{-1/2}\mathcal T)$. This proves the asserted removal.

In the temporal expansion of [ap-source.md](ap-source.md) one may include any positive weight $W_I\le1$ which is uniformly moderate in the parent frame at scale $1/(MG)$, e.g. the weight from the symbolic parent cube. For clarity, $M$ in this time scale denotes the AP length, independently of the truncation threshold just used. Make the split into good and exceptional pairs **after** top time resonance and taking pointwise absolute values of the surviving summands. At each $d,h,t,x$ the nonnegative resonant sum is the fourth power of the $L^4$ norm on the circle of the polynomial with coefficients $|c_{i,i-d}(h)|$. Splitting the coefficient vector into the two classes costs at most eight times the sum of their two fourth powers. For exceptional pairs, Young's reduction again applies with only the selected coefficients and we may discard $W_I$. The preceding bounds then permit their removal. Every remaining pair has

$$
         \max(H_i,H_j)\ge\max(B_i,B_j)>\eta,\qquad
         \int |c_{ij}(h)|^4/(m_i m_j)^2\,dh
                    \lesssim M^2\langle t\rangle^C.
$$

The selection on these remaining pairs depends on the base point but is independent of $h$, as needed in the final angular cube estimate.
