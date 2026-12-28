# Mixed variances at an AP split

This follows [ap-source.md](ap-source.md), [ap-select.md](ap-select.md) and [ap-low.md](../partitions/ap-low.md). It uses the same hypotheses, notation and fixed positive polynomial-tail spatial test. Use $M$ for the AP length at the true parent under consideration and $\mathcal A$ for integration against the polynomial time weight $\mu(t)\,dx\,dt$. All arrays in the proof are finite. Constants are independent of their depth and branching.

For immediate children let $f_i(h)=c_i(h)/m_i$ and

$$
       Z_{ij}=\int_{|h|\ge h_0} f_i(h)\overline{f_j(h)}\,dh.
$$

Set $\epsilon=1/4096$, $q=4-\epsilon$, $r_I=m_I/D_{\rm root}$. I claim

$$
   \mathcal X=\sum_{I,i}\mathcal A m_i(1-p_i)
                         \int_{|h|\ge h_0}|f_i|^q\lesssim1,
   \qquad
   \sum_I\mathcal A\,r_I T^{-3}
           \sum_{i\ne j}\frac{m_i m_j}{m}|Z_{ij}|^{3/2}\lesssim1.
                                                                    \tag{M1}
$$

Here $T(t)=C_0\langle t\rangle^{C_0}$ with $C_0$ large absolute. The argument first proves an auxiliary weighted second moment at the cost of $\mathcal X$, then estimates $\mathcal X$ sublinearly in that cost.

Write $g_i=f_i/T$. For high frequency integrals define

$$
   G_i(h)^2=\int w_0(y)|g_i(t,x-y,h)|^2\,dy,\quad
   X_i=\int_{|h|\ge h_0}G_i(h)^q\,dh ,
$$

where $w_0(y)=\langle y\rangle^{-L}$ with $L$ sufficiently large and fixed. Normalize $T$ so $G_i\le1$. For the weights used below put

$$
 U_i=1+\int_{\mathbb R}|g_i(h)|^4dh,\qquad a_i=U_i^{-\rho},\qquad \rho=1/16 .
$$

Here $U_i$ differs from the symbol of [ap-select.md](ap-select.md) by the normalization and added one. All $h$-integrals from now on are high unless expressly indicated otherwise.

The desired auxiliary estimate is

$$
 \mathcal E=\sum_I\mathcal A\sum_{i\ne j}
      \frac{m_i m_j}{m} a_i a_j |Z_{ij}/T^2|^2
                  \lesssim \mathcal X.                             \tag{M2}
$$

## A source with a small negative power

For $B_i$ as in [ap-source.md](ap-source.md) and $\sigma=1/1024$ the pair source satisfies

$$
     \sum_I\mathcal A\sum_{i\ne j}
       \frac{m_i m_j}{m}(B_iB_j)^{-\sigma}
           \int_{\mathbb R}\frac{|c_{ij}|^4}{(m_i m_j)^2}\,dh
                    \lesssim1.                                    \tag{M3}
$$

In [ap-source.md](ap-source.md) run the proof from (3) onward multiplying label tensors by $B_i^{-\sigma}$. The following checks give the changes. The low error and the filter error in (6), (9) are bounded by a fixed polynomial in $\langle t\rangle$ times $B_i^{1/2-1/16-\sigma}$, for either index, since both $B$'s are at most one. Take the lower cutoff $R$ large but fixed. All relative weight derivatives and moderation for $B_i^{-\sigma}$ follow from its positive monomial formula before the fixed negative power. The negative part of $Q_L$ is again paid by the heavy labels using (1) of [ap-source.md](ap-source.md) absorbing the logarithm. The light diagonal cost uses $B_i^{1/2-2\sigma}$ and the already proved unweighted bound $\mathcal T\lesssim1$.

For the signed cross terms, (12) of that proof holds with $\|\widetilde T_i(\lambda)\|^2$ in place of $\|K_i(\lambda)\|^2$ on the right. On a dyadic range $|\lambda|\asymp u$, the unfiltered term vanishes unless $u\gtrsim B_i^{-1/16}$, hence its squared multiplier is $O(u^{32\sigma})$. The sum over $u$ still converges since $1/3+32\sigma<2/5$. For the filter error the extra $B_i^{-2\sigma}$ in its square is harmless using the per-frequency estimate (5) and arbitrarily rapid inverse powers of $u$. All polynomial time factors are paid by the original time weight chosen with sufficiently large exponent. This proves (M3).

## Bootstrap

Put $\alpha=\epsilon/2$. By the inherited $q$-inequality of [ap-q.md](ap-q.md) and disjointness of the new and inherited frequency supports, $\mathcal X$ is at most a constant times $\sum_I\mathcal A m^{1-q}\int |e_I(h)|^qdh$. Fix $h_0$ and the gap constant sufficiently large. Top time localization at scale $1/(MG)$ as in [ap-source.md](ap-source.md) allows interpolation even though $q$ is not even. In fact

$$
 \mathcal X\lesssim\sum_I\mathcal A
                  \sum_{i\ne j}\frac{m_i m_j}m
                         \int_{\mathbb R}\frac{|c_{ij}|^q}{(m_i m_j)^{q/2}}dh .
                                                                    \tag{M4}
$$

At fixed $h$ and AP difference $d\ne0$, the summands $c_{i,i-d}(t)$ in a parent frame have disjoint time Fourier intervals centered at frequencies differing by $2|d|G^2$ per label. The widths are $O(MGb)$, also after multiplication by the bandlimited time cutoff $\zeta$ as in [ap-source.md](ap-source.md) on one time interval. Let $b_i=\sqrt{m_i m_{i-d}}$ frozen at its center. For each label use a smooth projection $P_i^{\rm time}$ equal to one on this support, of width a small fraction of $2|d|G^2$. These modulated rescalings have uniformly bounded convolution $L^1$ norms. Thus $\{v_i\}\mapsto\sum_i b_i P_i^{\rm time} v_i$ has $L^2$ norm at most $C$ from measure $\sum_i b_i^2 dt$ to $dt$, by disjoint supports, and $L^\infty$ norm at most $C\sum b_i\le C m_{\rm center}$. By interpolation its $q$th power integral is at most $C m_{\rm center}^{q-2}\sum_i b_i^2\int |v_i|^q$. Apply with $v_i=\zeta c_{i,i-d}/b_i$, majorize the original time interval and sum with the frozen weights. Moderation absorbs the translated cutoff tails as before. This proves (M4).

By Hölder the right side of (M4) is bounded by (M3) to the power $1-\alpha$ times

$$
     \left[\sum_I\mathcal A\sum_{i\ne j}\frac{m_i m_j}{m}
       (B_iB_j)^\kappa\int_{\mathbb R}\frac{|c_{ij}|^2}{m_i m_j}\,dh
     \right]^\alpha,\qquad
     \kappa=\sigma(1-\alpha)/\alpha>1 .
$$

The integral is at most $C(T^2+|Z_{ij}|)$ by spatial Plancherel and the low-frequency bound. The term involving $T^2$ costs a constant inside the brackets by (1) of [ap-source.md](ap-source.md). Cauchy–Schwarz bounds the term with $|Z_{ij}|$ by $C\mathcal E^{1/2}$, since

$$
       \sum_I\mathcal A\sum_{i\ne j}\frac{m_i m_j}{m}
                   (B_i B_j)^{2\kappa}T^4 (U_i U_j)^\rho\lesssim1 .
$$

Indeed $U_i\le C+S_i/T^4$. Bound $(U_i U_j)^\rho$ by a constant plus $(S_i/T^4)^{2\rho}+(S_j/T^4)^{2\rho}$. For the constant use (1), and for the powers use Young with exponent $1/(2\rho)$, the unweighted $\mathcal T$ estimate, and (1) with a polynomial time factor on the residual terms. Consequently (M2) implies $\mathcal X\lesssim(1+\mathcal X^{1/2})^\alpha$ and gives a uniform bound.

For the second part of (M1) use Hölder, (M2), and $\sum_{I,i} r_I m_i(1-p_i)\le D_{\rm root}$ by the sum of squared mass drops. The other Hölder factor uses $(U_i U_j)^{3\rho}\lesssim 1+(S_i+S_j)/T^4$. The factor $r_I$ cannot simply be omitted from this deduction, since $\sum_{I,i}m_i(1-p_i)$ need not be bounded.

## Local regularity for (M2)

By spatial moderation of $m_i$ and $1-p_i$, Jensen gives

$$
                \sum_{I,i}\mathcal A m_i(1-p_i)X_i\lesssim\mathcal X.
                                                                    \tag{M5}
$$

One has $|g_i(h)|\le C G_i(h)$ by smooth spatial reproduction of $c_i$ after demodulating by $h$, and moderation of $m_i$. Also $\int G_i^4\lesssim U_i$ by Jensen. For the latter use polynomial moderation of $U_i$ on unit spatial scales. In fact it is moderate, along with $a_i$, on space-time scales $(1,1/G)$ in the label frame $v_i=v+iG$. For space use the positive polynomial-tail test on the tensor norm as in [ap-select.md](ap-select.md). For time in that frame apply the same argument there with the truncated free propagator at residual bandwidth $b+1$ in place of the derivative. Its convolution kernel is bounded by

$$
             C_N b\langle b^2 t'\rangle^{C_N}\langle by\rangle^{-N}
$$

at time displacement $t'$, by scaling and integration by parts. The four translates bound on the tensor in [ap-select.md](ap-select.md) proves moderation including polynomial tails on normalized scales. Relative derivatives in that frame of $a_i,U_i$ of orders $(d,e)$ in time and space cost $O_{d,e}(b^{2d})$ by (S1) there.

The envelope $G_i^2$ has spatial derivatives bounded by constants times itself. For time derivatives along the label frame, first note that $g_i$ at fixed $h$ has absolute bounds $C_d b^{2d}$ for derivatives of order $d$. Indeed the time derivatives on the demodulated waves have local weighted $L^2$ bounds by the residual kernel estimates and the packet bounds, without any loss in the polynomial power of $t$ as the derivative order increases. The scalar factors in $g_i$ have the same relative estimates. Consequently for $\partial_i=\partial_t+2v_i\partial_x$,

$$
 |\partial_i^d\partial_x^e G_i^2|
        \le C_{d,e}b^{2d} G_i^{\max(2-d,0)}.                        \tag{M6}
$$

This follows by differentiating under the convolution, putting spatial derivatives on $w_0$, and using Cauchy–Schwarz for $d=1$.

Partition $g_i$ smoothly according to dyadic sizes of $G_i$ from 1 down to $A_0\asymp M^{-1/4}$, plus a bottom piece at $G_i\le2A_0$. Write $g_i^A$ for an ordinary piece where $G_i\asymp A$ and $g_i^*$ for the bottom piece, all on the high $h$ set. Use smooth cutoffs in $G_i^2/A^2$ bounded by one. Write $\theta_i^A(h)$ for the multiplier, including the analogous bottom cutoff if applicable. By (M6) its absolute derivatives of orders $(d,e)$ are bounded by $C_{d,e}(b^2/A_0)^d\lesssim C_{d,e}G^d$, uniformly in the amplitudes, with no extra cost for space.

## Removing the bottom amplitude

For any disjoint indices $i,j$, a contribution to $Z_{ij}/T^2$ is $\int g_i^A(h)\overline{g_j^B(h)}dh$, with either label allowed also to stand for the full or the nonbottom factor. Upon taking its absolute square use $\lambda=h-h'$. Cauchy–Schwarz gives

$$
 \int |g_i^A(h)g_i^A(h-\lambda)|^2dh\lesssim A^\epsilon X_i          \tag{M7}
$$

for an ordinary amplitude, also with $A=A_0$ on the bottom, and with $A=1$ on a full factor or the nonbottom part. This uses $|g_i|\le C G_i$ and the triangle bound $G_i\le1$.

For pairs having at least one bottom factor we only need the two terms bottom times full and nonbottom times bottom. Group ordered pairs by dyadic label distance $d\le |i-j|<2d$. Cover by assigning each first label to its interval of length $d$, and enlarge that interval by $2d$ on each side to obtain $J$. The enlarged intervals at each scale have bounded overlap. Since the absolute square is nonnegative, use $m_J$ in place of $m$ in the denominator. At $|\lambda|\le R_0=C_* A_0^{-\epsilon/4}$, the integral of the absolute value at the pair costs at most

$$
     C R_0 A_0^{\epsilon/2}\mathcal A \frac{m_i m_j}{m_J}\sqrt{X_iX_j}
$$

by (M7), with $C_*$ fixed large. For higher $|\lambda|$, work in the frame of label $i$. The four raw factors
$c_i(h)\overline{c_i(h-\lambda)}\overline{c_j(h)}c_j(h-\lambda)$
have combined time spectrum centered at $2(j-i)G\lambda$ with error $O(dG+b^2)$ by the spatial test, since the residual squares cost $O(b^2)$. This misses an interval at zero of radius $c dG|\lambda|$. The scalar coefficient outside these factors is

$$
         \frac{\mu a_i a_j}{m_i m_j m_J T^4}
$$

times the four amplitude multipliers (or their complements as required). Its $k$th frame derivative is bounded by $C_k(dG)^k$ times the displayed positive coefficient, by (M6) and the frame changes. The latter coefficient is polynomially moderate at time scale $1/(dG)$. Subtracting its product with the multipliers convolved to the gap, with a kernel whose Fourier transform is one near zero, leaves absolute error at most $C_N|\lambda|^{-N}$ times the displayed positive coefficient. The argument is the vanishing-moment Taylor estimate of (9) of [ap-source.md](ap-source.md) in one variable. Thus this part costs $O(R_0^{-2})$ times the same weighted integral of $\sqrt{X_i X_j}$, using (M7) on both full factors.

At each distance scale the sum over distinct labels of these latter integrals costs at most $C\mathcal A\sum_i m_i(1-p_i)X_i$. In fact $2\sqrt{X_iX_j}\le X_i+X_j$, the interval overlap is bounded, and $1-m_i/m_J\le1-p_i$. The number of scales is $O(\log(2M))$. The product of that factor with $R_0 A_0^{\epsilon/2}+R_0^{-2}$ is bounded uniformly in $M$. By (M5) the bottom terms cost at most $C\mathcal X$ in (M2).

## Ordinary amplitudes

Fix dyadic $A\le B\le1$. At parents where either amplitude is absent omit that trial. Define the tensor of an ordinary amplitude by

$$
        K_i^A(\lambda;h)=g_i^A(h)\overline{g_i^A(h-\lambda)} ,
 \qquad K_i=a_i(A^{-\epsilon/4}K_i^A+A^{\epsilon/4}K_i^B).
$$

Use $L^2(dh)$ at fixed $\lambda$, and the full inner product in $dh\,d\lambda$ otherwise. All full Gram entries of the $K_i$ are nonnegative, and

$$
        \langle K_i,K_j\rangle\ge
              a_i a_j\left|\int g_i^A(h)\overline{g_j^B(h)}dh\right|^2.
$$

Indeed each integrated inner product between two rank-one tensors is the squared modulus of the scalar inner product. The reverse ordering is also covered. From (M7) and the ordinary lower amplitude cutoff,

$$
  \|K_i(\lambda)\|^2\lesssim A^{\epsilon/2}a_i^2 X_i,\qquad
  \|K_i\|^2\lesssim A^{-6}a_i^2 U_i X_i.                          \tag{M8}
$$

For the second bound the squared norm for one unweighted tensor is $(\int |g_i^A|^2)^2$. One integral is at most $C A^{-2}U_i$ and the other at most $C A^{-2}X_i$ by the support and the bounds on $G_i$. The corresponding bounds for $B$ are no worse.

Cut to $|\lambda|\ge R=C_* A^{-\epsilon/8}$ with a fixed sufficiently large $C_*$, then filter in the label frames. More precisely put $\eta=\epsilon/1000$. Each of the two raw products is $c_i(h)\overline{c_i(h-\lambda)}$ times the scalar multiplier in $m_i K_i$, i.e.

$$
     \frac{a_i A^{\pm\epsilon/4}}{m_i T^2}
          \theta_i^D(h)\theta_i^D(h-\lambda),\qquad D=A\text{ or }B .
$$

Filter these multipliers in the frame $v_i$ with frequency radii $G|\lambda|^{\eta/4}$ in time and $|\lambda|^{\eta/4}$ in space, with smooth multiplier equal to one on the concentric half box. The result after multiplying by raw factors and dividing back by $m_i$ is denoted $\widetilde K_i(\lambda)$, set to zero below $R$. By (M6) and moderation, all orders of the Taylor estimate in (9) of [ap-source.md](ap-source.md) apply with $G$ in place of $b$. Thus at $|\lambda|\ge R$,

$$
   \|\widetilde K_i(\lambda)-K_i(\lambda)\|
       \le C_N A^{-\epsilon/4} a_i |\lambda|^{-N}\sqrt{X_i},           \tag{M9}
$$

using (M7) on the full factors. In particular the error of replacing the full Gram entry by the filtered one is bounded by

$$
        C A^{\epsilon/4} a_i a_j\sqrt{X_i X_j}.                    \tag{M10}
$$

Indeed the low part costs $C R A^{\epsilon/2}$ times the indicated weight by (M8), while (M9) above $R$ gives any sufficiently small power of $A$ by increasing $N$. Also $\|\widetilde K_i\|^2\lesssim A^{-6} a_i^2 U_i X_i$.

Use the same $Q_J$ recursion as (7) in [ap-source.md](ap-source.md), now on $\widetilde K_i$, and its shifted-grid averaging $\mathcal S$. The initial replacement (M10) at the true parent costs at most $C A^{\epsilon/4}\mathcal A\sum_i m_i(1-p_i)X_i$. To estimate negative parts at internal nodes $L$ of this artificial grid, call $i$ locally heavy when

$$
                    m_i/m_L > \tfrac14 A^{8} U_i^{-2}.
$$

For the remaining light indices the negative off-diagonal sum is bounded by the diagonal as before. The path telescope multiplied by the squared norm bound therefore gives at most $C A^2\sum_i m_i(1-p_i)X_i$ since a light label has $p_i\le1/2$.

Pairs touching locally heavy labels are controlled using (M10) and positivity of the full entries. At each fixed point and on each grid their total cost, with the multipliers $1-m_L/m_J$ of (7), is bounded by

$$
 C A^{\epsilon/4}(1+|\log A|)\sum_i m_i\sqrt{X_i}
          \sup_{L\ni i}\frac{1}{m_L}
                           \sum_{j\in L,\ j\ne i}m_j\sqrt{X_j}.       \tag{M11}
$$

Indeed the sum of these multipliers along the locally heavy path costs at most $1+\log(4A^{-8}U_i^2)$, and $a_i$ absorbs the logarithm in $U_i$. The supremum may run over the entire dyadic interval tree. The sum in (M11) is bounded by $C\sum_i m_i(1-p_i)X_i$. If all $p_i\le1/2$, use Cauchy–Schwarz and the dyadic maximal inequality in $L^2(m_i)$ with constant two. Otherwise first apply that proof to terms with both labels different from the unique dominant label $k$, setting its entry equal to zero. The other terms together cost at most $2\sqrt{X_k}\sum_{j\ne k}m_j\sqrt{X_j}$, since a denominator containing $k$ is at least $m_k$. Young and $m-m_k\le2m_k(1-p_k)$ give the desired estimate. This proves the requisite bound on all negative parts in the recursion.

## Signed terms and conclusion

It remains to estimate the signed cross terms at fixed $|\lambda|\ge R$. For a block $J$ of labels of size $s$ in the grid, the temporal spectrum of $m_i\widetilde K_i(\lambda)$ in a frame $v_{i_0}$ in $J$ is centered at $-2(i-i_0)G\lambda$ with error $O(sG|\lambda|^{\eta/4})$. This follows from the same computation as in the bottom case and the scalar spectral support after changing frames. In the argument for (12) of [ap-source.md](ap-source.md) take the central relative half-width $\omega=2^{-d}\asymp |\lambda|^{-1+\eta}$. All the other cell pairs have a time gap of radius $c\omega sG|\lambda|$ for $C_*$ sufficiently large. Subtract the low-pass convolution of $\mu/m_J$ using the same kernel as in the bottom case. Relative derivatives of every fixed order $k$ cost $C_k(sG)^k$, so one gets $C_N(\omega|\lambda|)^{-N}$ instead of $C/(\omega|\lambda|)$ in the signed estimate there. The central cost is unchanged at $2\omega\mathcal S N_J$. For fixed $N>3/\eta$, the dyadic generation factor $d$ is absorbed. Equations (11) and (12) of that proof now bound the absolute value of the integrated signed sum at fixed $\lambda$ by

$$
     C |\lambda|^{-1+\eta}\mathcal A\sum_i
                  m_i(1-p_i)\|\widetilde K_i(\lambda)\|^2.           \tag{M12}
$$

Constants can depend on $\epsilon$ but are independent of amplitudes and arity.

Integrate (M12). The contribution of (M9) in square is bounded by $C A^{\epsilon/4}\mathcal A\sum_i m_i(1-p_i)X_i$, choosing $N$ large. For the original $K_i$ use both bounds of (M8) on each dyadic range $u\le |\lambda|<2u$, $u\gtrsim R$. Its coefficient on $a_i^2 X_i$ is

$$
     C u^{-1+\eta}\min\{u A^{\epsilon/2}, A^{-6}U_i\}
     \le C u^{-\eta} A^{(1-2\eta)\epsilon/2-12\eta} U_i^{2\eta}.
$$

Since $a_i^2 U_i^{2\eta}\le1$ and the exponent of $A$ exceeds $\epsilon/4$, summing $u$ gives the same bound.

Combining (M10)–(M12), the light diagonal estimate and (M5), the total ordinary-pair contribution for each fixed $A\le B$ is at most

$$
                C A^{\epsilon/4}(1+|\log A|)\mathcal X .
$$

Take square roots and sum by the triangle inequality in the measure defining (M2). There are $O(1+|\log A|)$ choices of $B\ge A$ at each scale and the dyadic series converges. The same inequality on the two bottom contributions completes (M2). The bootstrap then proves (M1).

This estimate does not show that the individual mixed quantities vanish for $H_I\to0$. For example lower doublets may have comparable phases for many pairs even when the label set has small cube count. Further cancellation may be needed in sums over many labels.
