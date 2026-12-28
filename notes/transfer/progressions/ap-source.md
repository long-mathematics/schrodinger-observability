# New AP source via the parallelogram tensor

I use the transported masses, test functions and polynomial time weight from [part2.md](../binary/part2.md). Take the spatial test to be $\chi=\psi^2$, where $\psi$ is real, bandlimited Schwartz of Fourier radius $1/2$, at least one on the unit interval about zero. Fourier constants depending only on convention below are absorbed in absolute constants.

At each true split $I$ assume the occupied integer sites of the immediate child $i$ lie within $b\ge1$ of $v+iG$, with labels a subset of $\{0,\ldots,M-1\}$ and

$$
                   G\ge A M b^2
$$

for large absolute $A$. Put $m_i=D_i$, $m=m_I=D_I$, $p_i=m_i/m$. The number of children and depth are unbounded. Use the same pure normalized cube $P_i$ as [cube.md](../partitions/cube.md) with a fixed sufficiently large thickening. Set $B_i=P_i/C_*$, where $C_*$ is a large absolute constant ensuring $0<B_i\le1$. Zero-mass children are discarded. By the cube deficit and its power extension in [cube-audit.md](../partitions/cube-audit.md),

$$
  \sum_{I,i}m_i(1-p_i) B_i^\theta\lesssim_\theta D_{\rm root}
                            \qquad (\theta>1/4).                  \tag{1}
$$

Use $\mathcal A$ for integration against $\mu(t)dx\,dt$ and $e_I=\sum_{i\ne j}c_{ij}$ for the immediate new terms. Write

$$
   S_i=m_i^{-4}\int_{|h|\ge h_0}|c_i(h)|^4\,dh,\qquad
   \mathcal T=\sum_{I,i}\mathcal A\,m_i(1-p_i)S_i.
$$

I claim

$$
       \sum_I\mathcal A m^{-3}\int |e_I(h)|^4dh
              \le C_\epsilon+\epsilon\mathcal T                 \tag{2}
$$

for every fixed $\epsilon>0$, with fixed $A,h_0$ sufficiently large independently of $\epsilon$. In particular D2 in [ap-dyadic.md](ap-dyadic.md) absorbs the last term, giving uniform bounds for both sides. This note concerns unweighted sources.

## Young reduction

At fixed $h$ there is at most one nonzero difference $d=i-j$ for the new terms, since $|h-dG|\le2b+3$. In the frame of any parent representative, the temporal spectrum of $c_{i,i-d}$ is centered at the difference of the corresponding carrier squares in this frame, negated, with error $O(MGb)$. In particular fourfold resonance in the temporal fourth power forces $i_1+i_2=i_3+i_4$, since a nonzero discrepancy costs at least $2|d|G^2$. This test still holds with a bandlimited Schwartz cutoff on a time interval of length $1/(MG)$. Freeze $\mu m^{-3}$ on each such interval, majorize its integral using this cutoff, expand, apply the exact index resonance just stated, then estimate absolute integrands pointwise before integration. The sum of the translated fourth powers of cutoffs times the frozen weights is at most a constant times the original weight by moderation in the chosen frame. This is the localization in (8) of [part2.md](../binary/part2.md) with $MG$ in place of $g$.

Set $a_i=\sqrt{m_i m_{i-d}}$ and $X_i=|c_{i,i-d}|/a_i$ for a contributing pair. The resonant sum is at most

$$
 \left(\sum_i a_i^{4/3}X_i^{4/3}\right)^3
       \le (\sum_i a_i)^2 \sum_i a_i^2 X_i^4
       \le m^2 \sum_i a_i^2 X_i^4.
$$

The first inequality on the resonance count is the discrete Young inequality for convolution from two $\ell^{4/3}$ factors to $\ell^2$, followed by squaring. Consequently the source at this parent is at most a fixed constant times

$$
       \mathcal A\frac1m\sum_{i\ne j}m_i m_j
                          \int\frac{|c_{ij}(h)|^4}{(m_i m_j)^2}dh.   \tag{3}
$$

## Tensor and pure cube bound

Put $f_i(z)=\psi(z)u_i(t,x+z)/\sqrt{m_i}$ and

$$
 K_i(z,r,s)=f_i(z)\overline{f_i(z+r)}\overline{f_i(z+s)}f_i(z+r+s).
$$

Plancherel on the parallelogram gives

$$
    \langle K_i,K_j\rangle_{z,r,s}
      = c\int |c_{ij}(h)|^4/(m_i m_j)^2\,dh\ge0,
 \qquad \|K_i\|^2\lesssim S_i+\langle t\rangle^C.                 \tag{4}
$$

Indeed apply the usual identity between the parallelogram integral of $g=f_i\bar f_j$ and the fourth power of $\widehat g$ in $L^4$. For the diagonal use the local bound on the fixed low frequencies. Let $K_i(\lambda)$ denote the Fourier transform in $z$ only, regarded as a Hilbert-space vector in $(r,s)$. Then uniformly in $\lambda$,

$$
                    \|K_i(\lambda)\|^2\lesssim \langle t\rangle^C B_i.
                                                                    \tag{5}
$$

To see this, Fourier transform in all three variables. At frequencies $(\lambda,a,d)$ the transform is a constant times

$$
 \int \widehat f_i(w+\lambda-a-d)
      \overline{\widehat f_i(w-a)}\,
      \overline{\widehat f_i(w-d)}\,\widehat f_i(w)\,dw .
$$

This uses $a=w-\xi_2,d=w-\xi_3,\lambda=\xi_1-\xi_2-\xi_3+w$. The packet bounds give $|\widehat f_i(\xi)|\lesssim\langle t\rangle^C m_i^{-1/2}F_i(\xi)$, with the positive thickened site function $F_i$ in the cube count. Square, integrate in $a,d$, and write the second integration variable as $w+u$. The eight majorants form a mixed cube with two functions translated by $\lambda$. Three face reflections bound this by the pure cube, since the pure cube of a translate is unchanged. This proves (5).

## Splitting off low tensor frequencies

Fix $R\gg1$ and choose $\beta=1/16$. Put

$$
             L_i=R B_i^{-\beta},\qquad
             T_i(\lambda)=\phi(\lambda/L_i) K_i(\lambda),
$$

with a smooth real cutoff between zero on $[-1,1]$ and one outside $[-2,2]$. Unless specified otherwise inner products in this section include $\lambda$ by Plancherel. The difference in the two Gram matrices is bounded in absolute value entrywise by

$$
 |\langle K_i,K_j\rangle-\langle T_i,T_j\rangle|
  \lesssim \langle t\rangle^C \max(L_i,L_j)\sqrt{B_i B_j}
  \lesssim R\langle t\rangle^C B_i^{1/2-\beta}.                 \tag{6}
$$

The last bound works for either index since $B_i,B_j\le1$. By (1), this replacement in (3) costs $O(R)$ over all parents after integrating.

For a block $J$ of immediate children, set $m_J=\sum_{i\in J}m_i$ and

$$
     Q_J=\frac1{m_J}\sum_{i\ne j\in J}m_i m_j\langle T_i,T_j\rangle.
$$

The value is real. Use the shifted dyadic interval averaging $\mathcal S$ of [ap-dyadic.md](ap-dyadic.md) on the immediate child labels. It includes $\mathcal A$ and the sum in dyadic sizes $s$ of integration over midpoints $z$ with $dz/s$. For $J=L\cup U$ split into halves and $C_L=\sum_{i\in L}m_i T_i$, one has

$$
       Q_J=\frac{m_L}{m_J}Q_L+\frac{m_U}{m_J}Q_U
                         +\frac{2\Re\langle C_L,C_U\rangle}{m_J}.
$$

Since singleton values vanish, summing over the grid tree bounds $\mathcal A Q_I$ above by the sum of the signed cross terms and

$$
              \mathcal S\sum_{L\text{ child of }J}
                         (1-m_L/m_J)(-Q_L)_+.                    \tag{7}
$$

For the signed cross terms we may bound by the absolute value of the signed sum. Empty halves contribute zero throughout.

For (7) choose a small fixed $0<\delta<1/2$. Call a label $i\in L$ heavy here if $m_i/m_L>\delta B_i^{1/2}$. By positivity in (4) and (6), the negative contributions from pairs touching a heavy label cost at most

$$
             C R\langle t\rangle^C
                 \sum_{i\text{ heavy in }L}m_i B_i^{1/2-\beta}.
$$

Along a path from $i$ to the top, the sum of $1-m_L/m_J$ over such $L$ is at most $1+\log(1/(\delta B_i^{1/2}))$, by telescoping logarithms with the last jump cost at most one. If $p_i>1/2$ the entire path costs at most $2(1-p_i)$. Thus after multiplying the first bound by $2(1-p_i)$ it works for every label. Since $1/2-\beta>1/4$, (1) pays this and the logarithm. On the remaining set of light indices inside $L$, the negative part of the off-diagonal form is at most the diagonal

$$
                \sum_{i\text{ light in }L}(m_i^2/m_L)\|T_i\|^2 ,
$$

by positivity of the squared norm of their sum. Along each path,

$$
        \sum_{L:\ i\text{ light}} (1-m_L/m_J)\frac{m_i}{m_L}
           \le\delta B_i^{1/2}
$$

by telescoping the differences $m_i/m_L-m_i/m_J$. Such a sum is nonempty only if $p_i\le1/2$. By (1) and (4), (7) summed over true parents is therefore bounded by

$$
                   C_{R,\delta}+C\delta\mathcal T.              \tag{8}
$$

## Spectral localization of the scalar factor

For the next argument we use a filtered version $\widetilde T_i$ **throughout** the preceding use of $Q$, including the initial replacement and (7). This matters because estimating individual approximation errors at every dyadic cross term after telescoping could incur a depth loss.

For $|\lambda|\ge R$, write $K_i^{\rm raw}(\lambda)=m_i^2 K_i(\lambda)$ so the four wave factors in the raw tensor have no scalar denominators. Set

$$
            w_i(t,x,\lambda)=m_i^{-1}\phi(\lambda/L_i),\qquad
            m_i\widetilde T_i(\lambda)
                        =\widetilde w_i K_i^{\rm raw}(\lambda).
$$

In the frame $v_i=v+iG$ replace $w_i$ by its convolution $\widetilde w_i$ with a Schwartz kernel bandlimited to time radius $b|\lambda|^{1/10}$ and space radius $|\lambda|^{1/10}$, identically one in Fourier space on the concentric half box. Use a fixed smooth multiplier dilated to these radii. Set $\widetilde T_i=0$ for $|\lambda|<R$.

All derivatives of order $(d,e)$ in time and space in that frame of $w_i$ have bounds $C_{d,e} b^d/m_i$. Indeed this holds for derivatives relative to size of $m_i$ and $B_i$ by the positive monomial formulas, and $\phi$ has bounded iterated logarithmic derivatives. In a displacement $(t',x')$ in that frame, the reciprocal of $m_i$ grows by at most $C(1+b|t'|+|x'|)^C$. Taylor expansion, the vanishing moments of the nonconstant orders of the kernel and the Schwartz tails give

$$
 |\widetilde w_i-w_i|\le C_N |\lambda|^{-N}/m_i ,
 \qquad
 \|\widetilde T_i(\lambda)-T_i(\lambda)\|
              \le C_N |\lambda|^{-N}\|K_i(\lambda)\|             \tag{9}
$$

for every fixed $N$. Thus $\|\widetilde T_i(\lambda)\|\lesssim\|K_i(\lambda)\|$. By (5) the integrated error in (6) is at most $C\langle t\rangle^C\sqrt{B_iB_j}$, so all conclusions through (8) hold for this filtered choice.

At fixed $\lambda$, in the frame of $v_{i_0}$ for any label $i_0$ in a block $J$ of length $s$ with both halves occupied, the time spectrum of $m_i\widetilde T_i(\lambda)$ lies within

$$
      -2(i-i_0)G\lambda
                +[-C sG |\lambda|^{1/10}, C sG |\lambda|^{1/10}].
                                                                    \tag{10}
$$

Indeed the four carrier signs sum to zero. The residual spatial frequency of the four waves differs from $\lambda$ by at most a fixed constant by the bandwidths of the four bump factors, and the sum of the signed residual squares costs $O(b^2)$. The raw tensor therefore has error $O(b^2+sG)$ in this frame. Changing frames for the scalar convolution adds at most $C(b+sG)|\lambda|^{1/10}$, proving (10) since $b^2\le G$, $s\ge1$. All assertions are for the Fourier transform in the centered variable $z$, with the shifts $(r,s')$ in the tensor held fixed. One may use tempered distributions in (10). On each time line the filtered functions have compact Fourier support and polynomial growth, with orders bounded independently of the list, by moderation. Products here have support contained in the sum of their spectral supports. To pair with an integrable decaying weight convolved to a disjoint spectral interval, one may first cut off the weight on compact intervals before convolution, giving Schwartz tests, then take the limit by the polynomial bounds and the large fixed decay exponent in $\mu$. Absolute bounds below justify the integrations and passage to the Hilbert-space inner products.

## The signed cross terms at one tensor frequency

Here all quantities are at fixed $|\lambda|\ge R$, all tensor norms and inner products involve only the shifts in the tensor, and $C_J=\sum_{i\in J}m_i\widetilde T_i(\lambda)$, $Y_J=C_J/m_J$. Define

$$
 \begin{split}
  \Delta_J&=m_L\|Y_L\|^2+m_U\|Y_U\|^2-m_J\|Y_J\|^2,\\
  N_J&=\frac{m_Lm_U}{m_J}(\|Y_L\|^2+\|Y_U\|^2),\qquad
  Z_J=\frac{2\Re\langle C_L,C_U\rangle}{m_J}.
 \end{split}
$$

Thus $\Delta_J=N_J-Z_J\ge0$. The grid telescope and the elementary variance identity give

$$
 \mathcal S\Delta_J=\mathcal A\left(\sum_i m_i\|\widetilde T_i\|^2
                              -m\|Y_I\|^2\right)
          \le 2\mathcal A\sum_i m_i(1-p_i)\|\widetilde T_i\|^2.    \tag{11}
$$

Take $\alpha=2^{-d}\asymp |\lambda|^{-2/5}$ with integer $d\ge3$. In the expression for $Z_J$, split both halves into depth-$d$ dyadic cells of $J$. The pair of cells adjacent to the midpoint is the only pair omitted from the following dephasing. For any other cells $V\subset L,W\subset U$, all label differences have size at least $\alpha s$. By (10) the time spectrum of $\langle C_V,C_W\rangle$ misses a neighborhood of zero of radius $c\alpha sG|\lambda|$, for $R$ sufficiently large. Subtract a low-pass convolution of $\mu/m_J$ in this frame as in [ap-dyadic.md](ap-dyadic.md). On the scale $1/(sG)$ the scalar weight is polynomially moderate and the relative first derivative is $O(sG)$. The resulting bound for the integrated cross term in absolute value is

$$
   \frac{C}{\alpha|\lambda|}\mathcal A
             \frac{m_Vm_W}{m_J}\|Y_V\|\,\|Y_W\| .
$$

This estimate uses the spectral gap of the full pair of cells, not absolute values on individual carriers before the time integral.

Sum these majorants. By $2ab\le a^2+b^2$, the sum without its prefactor is bounded by a constant times $\mathcal A(N_J+F_J)$ where $F_J$ is the sum of $\Delta$ over the first $d$ splitting generations at $J$. Indeed the sum of $m_V\|Y_V\|^2$ in $L$ differs from $m_L\|Y_L\|^2$ by the variance telescope in $L$, and the factor $m_U/m_J$ is at most one. The dyadic averaging gives $\mathcal S F_J=d\mathcal S\Delta_J$ by change of variables. The omitted central pair belongs to a centered interval $J'$ of size $2\alpha s$, so its contribution in absolute value is at most $N_{J'}$ since $m_J\ge m_{J'}$. Under the averaging $\mathcal S$ this costs exactly the bound $2\alpha\mathcal S N_J$. These shifted-grid identities follow by replacing $s$ by a dyadic multiple and translating the midpoint in $dz/s$.

Consequently

$$
 |\mathcal S Z_J|
 \le 2\alpha\mathcal S N_J+
       \frac{C}{\alpha|\lambda|}\big(\mathcal S N_J
                                      +d\mathcal S\Delta_J\big).
$$

For each finite trial the integrals are finite, since the number of actual nontrivial splits on each grid is bounded by the number of immediate children and the elementary bounds apply to the finite array. Absorb using $N_J=\Delta_J+Z_J$ and take $R$ large. From (11),

$$
    |\mathcal S Z_J|\lesssim |\lambda|^{-2/5}
               \mathcal A\sum_i m_i(1-p_i)\|K_i(\lambda)\|^2.      \tag{12}
$$

## Summation and absorption

On a dyadic range $u\le |\lambda|<2u$, with $u\gtrsim R$, (4) and (5) give

$$
  \int_{u\le |\lambda|<2u}\|K_i(\lambda)\|^2d\lambda
    \lesssim \min\left(S_i+\langle t\rangle^C,\ u B_i\langle t\rangle^C\right)
    \lesssim S_i+\langle t\rangle^C(uB_i)^{1/3}.
$$

Multiply by $u^{-2/5}$ and sum. By (1) at $\theta=1/3$, the absolute value of the signed sums in (12), integrated in $\lambda$ and summed over true parents, costs at most

$$
                    C R^{-2/5}\mathcal T + C.
$$

In conjunction with (3), (6), (8) and (9), this proves (2) by first choosing $R$ large, then $\delta$ small. Finally (D2) in [ap-dyadic.md](ap-dyadic.md) gives

$$
     \mathcal T\lesssim
       \sum_I\mathcal A m^{-3}\int |e_I(h)|^4\,dh .
$$

Indeed the high-frequency contributions of the inherited $\sum c_i$ and the new $e_I$ have disjoint supports, each new term is high, and all leaves have zero high integral. Telescoping the Jensen deficits leaves the sum of sources minus the nonnegative root high integral. Thus a sufficiently small fixed $\epsilon$ in (2) absorbs the last term. This gives the claimed uniform unweighted estimate.

The argument does not show that the source sum weighted by $(1+P_I/\delta)^{-a}$ tends to zero as $\delta$ decreases. A single AP of many children with each child a singleton can have nonvanishing pure cube count. In a sparse large AP there is a distinct difficulty, since the reduction in (3) has thrown away information on angular resonant multiplicity. This is the next issue for establishing the weighted analogue.
