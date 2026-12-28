# Independent audit of the AP source and selector estimates

Reviewed [ap-source.md](ap-source.md) and [ap-select.md](ap-select.md), with the child convention and grid averaging from [ap-dyadic.md](ap-dyadic.md). Verdict: the unweighted source bound and the removal of exceptional pairs are valid under the stated $G\ge A M b^2$, including arbitrary finite branching counts and depth. The selector proof does require the positive, polynomial-tail spatial test as written, or a separate majorization for its differentiated norm. The stated argument for transferring the source estimate back to Schwartz tests works. The estimate for the retained pairs still needs the additional angular-cube argument.

## Top resonance and normalization

For the four packet products in the top time localization, write $v_i=v+iG$, $v_0'$ the chosen frame frequency in the parent. The center is

$$
-(v_i-v_0')^2+(v_{i-d}-v_0')^2
       =-2dG(v_i-v_0')+d^2G^2.
$$

Each error costs $O(MGb+b^2)$, since the sites have deviations at most $b$ and the packet width is one. The translated spatial test adds no further time dependence in the moving coordinate. At fixed $h$ the bandlimited test and child supports give a unique nonzero label difference $d$ for a new term. A bandlimited time majorant on intervals of length $1/(MG)$ adds $O(MG)$. Thus a nonzero $i_1+i_2-i_3-i_4$ cannot contribute, uniformly in $M$. The original weight is moderate at that scale in the parent frame. The same localization works with any extra upper-bounded, relatively moderate positive weight. One first expands against a frozen positive scalar times the translated fourth power of a cutoff, enforces the resonance over the entire time line, and takes absolute values only after that step.

The resonant sum is a squared convolution norm. Young's inequality for $4/3,4/3\to2$ gives the cubic power of the sum of $a_i^{4/3}X_i^{4/3}$. Writing each summand as $a_i^{2/3}(a_i^2 X_i^4)^{1/3}$ gives the next bound, and Cauchy gives $\sum_i a_i\le m$. With the original factor $m^{-3}$, this gives exactly (3). It works also on a pointwise subset of the coefficients after the signed time integration and positive majorization.

## Parallelogram tensors

For $g=f_i\bar f_j$ the inner product in (4) is $\int g(z)\bar g(z+r)\bar g(z+s)g(z+r+s)\,dz\,dr\,ds$. Fourier inversion gives a positive fixed constant times $\int |\hat g|^4$. The required normalization follows from $\hat g=c_{ij}/\sqrt{m_i m_j}$. Entrywise nonnegativity is used only for the full Gram matrix including the integral in $\lambda$. At a fixed tensor frequency it need not hold.

The displayed Fourier transform preceding (5) has the correct signs: with the last frequency $w$, the middle two frequencies are $w-a,w-d$ and the first is $w+\lambda-a-d$. For each packet, the spatial Fourier transform of $\psi(z)u_k(t,x+z)$ is supported within $3/2$ of the site and has modulus at most $C\langle t\rangle^C\sqrt{D_k}$ by the packet estimate, spatial moderation and integrability of $|\psi(z)|\langle z\rangle^{10}$. This gives the asserted thickened majorant. After squaring and changing the second base variable to $w+u$, the relevant vertices have base $w$, steps $-a,-d,u$, with the function translated by $\lambda$ at the two vertices using both first steps. Cube Cauchy–Schwarz and translation invariance of the pure count prove (5), uniformly in $\lambda$. The diagonal integral at low $h$ costs at most a polynomial in time, with a constant depending on the fixed cutoff $h_0$. The power version of the cube deficit is needed at $1/3$ and $7/24$, both strictly above $1/4$.

The low-frequency replacement costs at most a constant times $R\max(B_i^{-1/16},B_j^{-1/16})\sqrt{B_i B_j}$. For either specified first label this is bounded by $R B_i^{7/16}$, since $B_i,B_j\le1$.

## Grid telescope and signs

The identity

$$
Q_J-Q_L-Q_U=Z_J-(1-m_L/m_J)Q_L-(1-m_U/m_J)Q_U
$$

holds after integration in tensor frequency, with $Z_J$ the integrated signed cross term. It gives exactly the direction in (7), since the terminal off-diagonal terms vanish. Only the positive parts of the two losses need bounding. For each heavy label the total loss factors up its path are at most $1+\log(1/(\delta\sqrt{B_i}))$ before the share drops below the threshold, counting the last jump separately. If its global share exceeds $1/2$, the entire path costs at most $-\log p_i\le2(1-p_i)$. Otherwise $2(1-p_i)\ge1$. Thus both cases allow a common factor $2(1-p_i)$ times the first bound. Pairs touching two heavy labels can be counted twice harmlessly. For the remaining submatrix the negative off-diagonal sum is bounded by the positive diagonal by the norm-square identity. The light-path sum telescopes because

$$
(1-m_L/m_J)m_i/m_L=m_i/m_L-m_i/m_J.
$$

It starts only after the inner share is at most $\delta\sqrt{B_i}$. Such an index has $1-p_i\ge1/2$, so the contribution is $O(\delta(1+\mathcal T))$, including the polynomial term. In particular there is no depth loss here. The filtered choice must be used from the beginning of this telescope, as the source note explicitly specifies.

## Frequency localization and dephasing

At fixed $\lambda$, the raw tensor is multiplied by $\widetilde w_i$, with $m_i\widetilde T_i=\widetilde w_i K_i^{\rm raw}$ and $K_i^{\rm raw}=m_i^2 K_i$. Consequently an error $O_N(|\lambda|^{-N}/m_i)$ in the scalar gives exactly $O_N(|\lambda|^{-N})\|K_i(\lambda)\|$ in the filtered tensor. Relative time derivatives of packet masses in their label frame cost $O(b)$ per order, also for positive sums of monomials and reciprocals appearing in $B_i$. Schwartz kernels equal to one on a frequency neighborhood of zero have all positive-order moments zero. Taylor remainder estimates after scaling the frame time by $b$, or by $b^2$ for the selectors, thus give all inverse powers of $|\lambda|$. The moderation needed for the translated reciprocal mass is polynomial, so the Schwartz tails do not create a loss.

For the raw tensor write the four wave frequencies as $v_i+\eta_j$, with signs $+,-,-,+$. In the frame of $v_{i_0}$ the time frequency is

$$
-2(i-i_0)G\sum_j\sigma_j\eta_j -\sum_j\sigma_j\eta_j^2 .
$$

The first signed sum differs from $\lambda$ by at most two because of the four bump factors. The second is $O(b^2)$. Moving the scalar cutoff between the frames adds at most $C(b^2+sG)|\lambda|^{1/10}$, valid also with the selector. As $s\ge1$ for a nontrivial split and $b^2\le G$, this proves (10). This computation is at fixed spatial shifts of the tensor, in the coordinate centered at $x$, as required.

The distributions in the scalar convolution have compact joint Fourier support after filtering. Their restrictions to a line are inverse transforms of compact distributions projected onto the line frequency; this follows by applying the compact distribution to the corresponding exponential functions. Products have spectra in sums of these supports. The packets have compact finite spectral measures for a fixed finite input. On each line the filtered scalar grows at most polynomially, with the growth order bounded by the packet moderation exponent, while the raw tensor before normalization is bounded by the finite Fourier norms times products of the bump factors. Taking the time decay exponent in $\mu$ sufficiently large justifies the approximation by Schwartz tests stated in the note. Alternatively apply this argument first at fixed shifts, then use Cauchy–Schwarz in the shifts with the tensor bounds. All absolute bounds used to pass to integrals are finite for each trial. No assertion requires uniform boundedness of the total Fourier variation of all possible inputs.

For the grid decomposition at fixed $\lambda$, $\Delta_J=N_J-Z_J$, and its telescoped expectation is the full Hilbert-space variance. The identity $\sum_{i<j}m_i m_j\|T_i-T_j\|^2/m$ gives the upper bound in (11). For all cell pairs except the central one the distance is at least $\alpha s$; since $\alpha|\lambda|\asymp|\lambda|^{3/5}\gg |\lambda|^{1/10}$, the spectral gap is uniform after taking $R$ large. The derivative bound on $\mu/m_J$ and its polynomial moderation give the factor $1/(\alpha|\lambda|)$ with no additional inverse powers of $\alpha$, since $\alpha|\lambda|\ge1$. The positivity inequality for sums of norms costs only $N_J$ and the first $d$ levels of variance. The omitted pair is controlled by $N_{J'}$ using $m_J\ge m_{J'}$. Averaging all midpoints changes this contribution by precisely the factor $2\alpha$. The same expectation applied to the first $d$ levels of variance costs $d\mathcal S\Delta_J$. The use of $|\mathcal S Z_J|$, rather than $\mathcal S|Z_J|$, is sufficient for the preceding telescope. Absorption uses $\mathcal S N_J=\mathcal S\Delta_J+\mathcal S Z_J$ and $(1+d)|\lambda|^{-3/5}\lesssim |\lambda|^{-2/5}$.

The dyadic summation in (12) retains $R^{-2/5}\mathcal T+R^{-1/15}$ up to constants, since $-2/5+1/3=-1/15$. Both terms are uniform in all lists. Thus $\epsilon\mathcal T$ may be absorbed using (D2), whose parameters are fixed before choosing $R,\delta$. The exact telescope uses disjointness of the inherited and new $h$-supports, not disjointness of the components of the new sum from one another.

## Positive test and selector derivatives

The positive two-sinc test has no shared zero of the two summands, has size comparable to $\langle x\rangle^{-2n}$, and all derivatives are bounded by a constant times that same weight. The Fourier radius is $2n/L\le1/2$. Taking $n\ge20$ suffices for the indicated packet majorization and norm estimates with the given packet weight. The reciprocal of $\chi=\psi^2$ and every derivative grow at most polynomially, so $\chi_0/\chi$ is Schwartz for a Schwartz test $\chi_0$. The convolution in $h$ transfers the full-line fourth power source estimate, including an arbitrary restriction on the ordered pairs made independently of $h$. For the displayed source application this is precisely what is needed.

In (S1), using the physical base coordinate in the moving frame before differentiating in the center removes all spatial derivatives from the oscillatory wave terms. The remaining center derivatives act on translated bumps and the normalizing masses. The carrier phases cancel at the parallelogram by the affine relation of the four arguments. Frame time derivatives of the demodulated evolution act by second spatial derivatives. By smooth reproduction, the weighted $L^1$ norm of the convolution kernel for derivative order $2j$, with weight $\langle y\rangle^{2n}$, is $O_j(b^{2j})$ for $b\ge1$. This weight permits replacement of $\psi(z)F(z+x'-y)$ by the corresponding translate of the whole windowed function in absolute bounds.

The mixed tensor of four different translates has squared norm bounded by the pure squared norm: Fourier inversion expresses the parallelogram integral of the four translates of $|f|^2$ as a single integral of four copies of its Fourier transform, up to signs and phase factors of modulus one. Hölder bounds the result by the fourth power integral of $|\widehat{|f|^2}|$. Minkowski with the weighted kernels and Cauchy–Schwarz on differentiated inner products therefore give (S1) in every order. Differentiation is justified for finite compact spectra and the polynomially decaying bump. By the chain rule the multiplicative cutoff derivatives in (S2) are uniform in their thresholds, since every derivative of the cutoff vanishes away from a fixed transition interval in the rescaled variable. A zero tensor would also cause no difficulty since the cutoff is constant near zero.

## Filtered selector estimate and the order of limits

The full matrix with selector is entrywise nonnegative. Its low-frequency deletion costs the original bound times $a_i a_j$, while the filtering error need not have these factors. Using the enlarged temporal bandwidth and the same Taylor argument yields (S4) with an arbitrary inverse power of $R$ in that second term after integration in $\lambda$. At heavy labels use

$$
B_i^{7/16}(1+|\log B_i|)\lesssim B_i^{1/3},
 \qquad
 B_i^{1/2}(1+|\log B_i|)\lesssim B_i^{1/3}.
$$

The small inverse-power term is thus summable without any selector via the cube deficit; the first term retains the required single selector. The diagonal estimate keeps its factor $\delta$. The signed estimates have the same support constants as before and their entire contribution is uniformly small at large $R$. Hence (S3) follows with constants independent of both thresholds.

On the small-$B$ selector support one has $B_i^{1/3}\le(2\eta)^{1/24}B_i^{7/24}$, where the exponent on the right is strictly admissible for the deficit. On the large-$V$ selector support the low tensor-frequency norm bound and the definition of $V_i$ give $S_i\gtrsim M\langle t\rangle^C$ for large $M$. For the mixed exception $V_i>M^2,V_j\le M$, Cauchy in the full tensors gives $A_{ij}\le M^{-1/2}U_i\lesssim M^{-1/2}S_i$. Thus the full exceptional class is negligible. The split only after upper-bounding the time-resonant integrand by its termwise absolute sum is necessary. At each fixed $d,h,t,x$ the latter is indeed an angular fourth moment with nonnegative coefficient moduli, so the factor-eight separation into two classes is legitimate even when the selection depends on $(t,x)$.

## Optional quantitative refinement

The proof actually gives a power bound in place of (S3). Write

$$
Y=\sum_{I,i}\mathcal A\,m_i(1-p_i)B_i^{1/3}a_i\langle t\rangle^C.
$$

Using the established uniform $\mathcal T\lesssim 1$, the selected left side is at most

$$
C\left[\delta+R^{-1/15}
           +(1+|\log\delta|)(R Y+R^{-2})\right].
$$

Indeed these are respectively the diagonal, signed, low-frequency and high-order scalar-filtering costs just checked. Take $R=Y^{-1/2}$ and $\delta=R^{-1}$ for sufficiently small positive $Y$. It follows that the left side is $O(Y^{1/30})$. At $Y=0$ pass to the limit in $R$, and for larger $Y$ use the uniform unweighted bound. One can therefore take the total exceptional cost $O(\eta^{1/720}+M^{-1/30})$ for the choices in the note. This is optional and no power estimate is needed for the qualitative conclusion.

The only external comparison used in the last sentence of [ap-select.md](ap-select.md) is $B_i\le H_i$. It follows by induction for the symbolic angular cube obtained by using local label matching and the geometric mean of the eight child cube values, with unit boundary values at the leaves. All estimates through removal use only $B_i$ itself.

I checked this last comparison against [ap-low.md](../partitions/ap-low.md). Formula (L1) has the required induction because every actual thickened cube has affine labels and the mixed integral is bounded by the eight pure eighth roots. Its hierarchical unnormalized extension has exactly the monotonicity, homogeneity and logarithmic derivative bounds used in (D3)–(D4). In (L3) the displayed proof permits the explicit constant $C\eta^{-3/4}$ in both cases. Thus the quantitative refinement above and the retained cost give

$$
C\left(T^2\eta^{-3/4}\delta^a+\eta^{1/720}+T^{-1/30}\right)
$$

for the sum in (L4), using $T$ for the selector threshold. Taking $\eta=\delta^{a/2}$, $T=\delta^{-a/8}$ gives $O(\delta^{a/1440})$ for sufficiently small $\delta$. This bound concerns (L4) only, since the separate drift estimate (D5) uses a qualitative order of limits.
