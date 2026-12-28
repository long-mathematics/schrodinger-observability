# Inherited contraction at intermediate exponents

Use the AP setup and notation of [ap-dyadic.md](ap-dyadic.md), replacing the fourth power by $r$ throughout, $2\le r\le4$. In particular, at a fixed $|h|\ge h_0$ use

$$
\Delta_J=m_L|Y_L|^r+m_R|Y_R|^r-m_J|Y_J|^r,\quad
 N_J=m_Jpq(|Y_J|^r+|Y_L|^r+|Y_R|^r),\quad N_J^0=m_Jpq |Y_J|^r .
$$

For sufficiently large fixed $A,h_0$, independently of $r$, the unweighted bounds are

$$
\mathcal S N_J+
  \mathcal A\sum_i m_i(1-m_i/m_I)|f_i|^r
       \lesssim \mathcal S\Delta_J
       =\mathcal A\left(\sum_i m_i|f_i|^r-m_I|Y_I|^r\right).           \tag{Q1}
$$

The hypothesis $G\ge A b$ suffices. No common upper bound on the span, number of labels or depth is used.

## Proof

The Jensen remainder for $|z|^r$ controls uniformly the $r$-th power of the difference. Indeed the Hessian on $\mathbb R^2$ is at least $r|z|^{r-2}$ times the identity. For a unit increment $e$, among $0\le t\le 1/2$ at least length $1/4$ has $|z+te|\ge1/8$, by projecting onto $e$. Integrate the Hessian against $1-t$ and rescale. This includes $r=2$ by the constant Hessian. Thus $N_J\lesssim N_J^0+\Delta_J$.

Repeat the setup of (D1), taking $\alpha=2^{-8}$, $K$ the interval centered at the split of width $2\alpha s$, and cells of width $2^{-d}s$ for a large fixed depth $d$. Retain pairs $U\subseteq L,V\subseteq R$ except when both cells lie in $K$. Define $B_J$ as there. Uniform convexity gives

$$
\sum_{U\text{ all cells}} m_U|Y_U-Y_J|^r\le C B_J .
$$

Put $F_r(z)=|z|^{r-2}z$. For any retained pairs replacing both fields by $Y_J$ in

$$
\sum_{U,V}\frac{m_Um_V}{m_J}
                    F_r(Y_U)\overline{Y_V}
$$

costs $\epsilon N_J^0+C_\epsilon B_J$. Indeed use

$$
|F_r(z)-F_r(w)|\le C(|w|^{r-2}|z-w|+|z-w|^{r-1})
$$

and Young's inequality. The pair marginals are at most the cell masses. The omitted scalar weight times $|Y_J|^r$ is bounded by $8N_K^0+CB_J$, exactly as in (D1). The cost of the former after applying $\mathcal S$ is $16\alpha\mathcal S N_J^0$.

For each retained pair use the frame of a representative label $i_0\in U$. In this frame let

$$
X=C_U,\qquad Z=e^{2i(j_0-i_0)Ght} C_V,
$$

where $j_0\in V$ is a fixed label. On each frame line both time spectra lie in $[-B,B]$ with

$$
B=C\big((b+2^{-d}sG)|h|+sG\big)\ge sG .
$$

This follows from the unit bandwidth of the spatial test and the immediate child bandwidths exactly as in (D1). Write $P=m_Um_V/m_J$. The scalar factor in the signed integral, apart from the carrier of frequency $2(j_0-i_0)Gh$, is

$$
W=\frac{\mu P}{m_U^{r-1}m_V}.
$$

Its relative derivative is bounded by $CsG$, uniformly in $r$. The two positive weights

$$
W_U=\mu P/m_U^r,\qquad W_V=\mu P/m_V^r
$$

satisfy $W=W_U^{(r-1)/r} W_V^{1/r}$. Each is polynomially moderate along the frame line on scale $1/(sG)$, hence also on scale $1/B$.

The weighted Bernstein estimate

$$
\int W_U|X'|^r\le C B^r\int W_U|X|^r
$$

holds on the frame line, and similarly for $Z,W_V$. Indeed use a smooth reproducing Fourier cutoff at radius $B$; its derivative kernel is bounded by $C_N B^2(1+B|t|)^{-N}$. Weighted Young or Jensen and the moderation bound give the estimate for fixed sufficiently large $N$. All constants are independent of the parameters of the pair and of $2\le r\le4$.

Integrate the oscillatory phase by parts once, using $|(F_r(X))'|\le3 |X|^{r-2}|X'|$ with the evident convention at $r=2$. Hölder with the two weights and the Bernstein estimate then bound the absolute integrated summand by

$$
C\frac{B}{\alpha sG |h|}\,
         \mathcal A\left[P(|Y_U|^r+|Y_V|^r)\right].
$$

Indeed the inverse frequency is at most $C/(\alpha sG|h|)$, and each differentiated term has norm cost at most $CB$ times
$(\int W_U|X|^r)^{(r-1)/r}(\int W_V|Z|^r)^{1/r}$.
One can insert cutoffs tending to one in the integration by parts. The undifferentiated and differentiated products are integrable on almost every frame line by the local bounds, Hölder and Bernstein, which also justify the integration over the transverse coordinate.

The sum of the majorants without $CB/(\alpha sG|h|)$ is at most $C\mathcal A(N_J^0+B_J)$. The factor can be made arbitrarily small by taking $d$ large and fixing $A,h_0$ sufficiently large, since $s\ge1$. Apply $\mathcal S$, use $\mathcal S B_J=d\mathcal S\Delta_J$, and absorb the small multiples of $\mathcal S N_J^0$. This proves its bound and thus the first term in (Q1). For the second term the immediate-child argument following (D1) applies verbatim: replace the factor eight by $2^{r-1}\le8$, and use the uniform convexity inequality above for the terminal Jensen error. This proves (Q1).

In particular, after integrating over high $h$ and summing over true parents, the right side of (Q1) is bounded by the sum of sources

$$
\sum_I \mathcal A m_I^{1-r}\int |e_I(h)|^r\,dh,             \tag{Q2}
$$

using disjointness of the new and inherited frequency regions. One may insert a common nonnegative weight in $h$ in both integrals.

## A signed estimate on the full array of artificial splits

Assume the hypotheses and conclusion of [ap-source.md](ap-source.md). For $1/2<\beta<1$, (Q1) at $r=2$ gives

$$
\sum_I \int_{|h|\ge h_0} |h|^{-\beta}
   \left(\mathcal S N_J+\mathcal A\sum_i m_i(1-p_i)|f_i(h)|^2\right)dh
                        \lesssim_\beta 1.                            \tag{Q3}
$$

Indeed (Q2) with this weight is at most

$$
\left(\sum_I\mathcal A m_I^{-3}\int |e_I|^4\right)^{1/2}
 \left(C_\beta\sum_I\mathcal A m_I G_I^{1-2\beta}\right)^{1/2}.
$$

Here $G_I$ is the spacing at split $I$, and $e_I$ is supported where $|h|\gtrsim G_I$. The first factor is bounded by the unweighted source estimate. For the second distribute masses to the leaves and observe that the spacings grow at least geometrically upward on any path, since $G_I\ge A b_I^2$ and each immediate child's diameter is bounded by $2b_I$ but is at least half its own spacing if it splits.

For the quadratic exponent put

$$
Z_J(h)=2\Re(C_L\bar C_R)/m_J,\qquad
   N'_J(h)=m_Jpq(|Y_L|^2+|Y_R|^2).
$$

For every fixed $\kappa<1$ with $\kappa>\beta$, one obtains

$$
\sum_I\int_{|h|>H}\big|\mathcal S Z_J(h)\big|\,dh
                     \lesssim_{\beta,\kappa} H^{\beta-\kappa},
                  \qquad H\ge h_0.                                 \tag{Q4}
$$

To prove this, fix $h$, take a dyadic $\alpha=2^{-d}\asymp |h|^{-\kappa}$ and omit only the pair of central cells of width $\alpha s$. In the frame of a representative of $J$, the time spectrum at each label differs from its label carrier by $O(b^2+sG)$, since nonzero $f_i(h)$ requires $|h|\lesssim b$. A far cell pair therefore has gap $\gtrsim\alpha sG |h|$ once $|h|$ exceeds a sufficiently large threshold depending on $\kappa$. On this scale subtract the convolution of $\mu/m_J$ with a Schwartz kernel of mass one, identically one in frequency near zero and supported inside the gap. Scaled derivatives of all orders of $\mu/m_J$ on the scale $1/(sG)$ are bounded by constants times its value. Thus Taylor subtraction at order $n$ costs $C_n(\alpha |h|)^{-n}\mu/m_J$, using polynomial moderation. This gives

$$
|\mathcal S Z_J|\le 2\alpha\mathcal S N'_J
        +C_n(\alpha |h|)^{-n}(\mathcal S N'_J+d\mathcal S\Delta_J)
$$

by the same quadratic cell summation as in the proof of (12) of [ap-source.md](ap-source.md). Take $n(1-\kappa)>\kappa$ and use (Q1). The remaining bounded values of $h$ follow by $|Z_J|\le N'_J$. Integrating with (Q3), or with its proof for $\mathcal S\Delta_J$, proves (Q4).

The signed integral in (Q4) is taken before its absolute value. This bound alone does not cover the varying external factor $m_J/D_{\rm root}$ of the original stopped comparison.
