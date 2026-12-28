# Independent audit of [transfer.md](transfer.md)

I reviewed the earlier draft of [transfer.md](transfer.md), including its changes to [branching.md](../branching/branching.md), the phase law from [ap-sidon.md](ap-sidon.md), and its uses of the earlier estimates. **I found no obstruction to the claimed transfer for the stated AP trees with fixed bounded difference multiplicity.** Several transitions in the draft use implicit estimates. I record them here, including the precise denominator in the descendant approximation. This review assumes the earlier theorems with their stated hypotheses, and checks the changes needed when the test or the arity changes.

## Small qualifications and missing details to make explicit

* The threshold $h_0$ excludes individual intensities tested with $\chi$. A changed test $\psi=\chi\phi$ uses its own $H$, chosen sufficiently large depending on the Fourier radius and the dephasing constants. The displayed lower bound $H>h_0+2R_\phi+2$ alone need not give the later dephasing constants. The draft permits increasing $H$, which is sufficient. The inner retained spacing cutoff should be fixed after $H,\phi$, independently of the upper range cutoff $H'$.
* In the changed-test argument, enlarge the normalization $T(t)$ by a fixed multiplicative constant depending on the test, keeping the original polynomial exponent. The original $U_i$ remains the normalizing majorant. Its comparison with the new field is an **upper** bound on the new fourth power, with no lower bound needed. The constants may depend on the test. No change to the common time weight $\mu$ is necessary.
* The changed-test (R1) concerns the local event $H_I\le\gamma$. Passing to the root event uses the second bound of (M1) for the changed test, obtained from its (M2) exactly as in the original proof. This last step is implicit in the draft and is given below.
* The call to (P5) in the maximal pair estimate means the **time Plancherel argument** of (P5), now with no positive powers and with a descendant on one side. In the original statement of (P5) the first exponent is positive. The elementary zero-power overlap proof below supplies the required variant directly.
* The error $O_\psi((\alpha+R)^{1/4})$ in the net approximation is correct for the normalization by $D^2$ on $R\le1$. If the approximation is made after replacing the denominator by $m_i m_j$, use $O_{c,\psi}((\alpha+R)^{1/4})$ instead, with a possible factor $c^{-4}$. This does not affect the limits. A convenient order is to approximate in the $D^2$ normalization, then enlarge just the representative term for the overlap estimate.
* In the cell extraction, the errors in (S) become $D^{-2}\sup_C|L_C-B_C|$ at a base point before integration against $D\,dx\,dt$. In (B6) it is the mixed correlation inside the absolute value that is divided by $D^2$, and this normalized quantity is then squared. The phrase about normalizing the pointwise costs by $D^2$ should be read with this distinction.
* For the chain limits, choose the fixed observed interval $Q$ strictly inside an interval where $\chi$ is bounded below. Then the slightly enlarged interval needed for the shifted joint laws and their uniform integrability incurs only a fixed factor. The positive polynomial-tail test makes this possible for any fixed bounded $Q$.

## Changed tests and time averaging

Let $R_\psi=1+R_\phi$. For each child and each tested offset $|h|>H$, one has

$$
c_i^\psi(h)=(2\pi)^{-1}\int \widehat\phi(s)c_i(h-s)\,ds,
                     \qquad |h-s|>h_0.
$$

For $q=4-1/4096$ and for exponent four, Young's inequality gives the high integral bound by its original counterpart times a constant depending on $\phi$, pointwise in the other variables. This preserves (C4), (L5), and the first bound in (M1). The unrestricted fourth norm for $U_i$ is likewise majorized by the original unrestricted norm. At $|h|>H$, the input and output offset sizes are comparable, so the weighted angular integral used in (Q3) is also controlled by convolution, for example by Jensen followed by changing variables in $h$. The statements required from (Q3) use the terminal integrals $\sum_i m_i(1-p_i)|f_i|^2$; there is no need to commute a changed test with a time-dependent selection.

To check the time spectra directly, fix a representative $v+i_0G$ and frequencies $v+iG+\eta, v+iG+\eta'$ in a child, with $|\eta|,|\eta'|\le b+1$. On this line the temporal frequency is

$$
-2(i-i_0)G(\eta-\eta')-(\eta^2-(\eta')^2).
$$

The spatial test enforces $|\eta-\eta'-h|\le R_\psi$. Thus the error from the center $-2(i-i_0)Gh$ is bounded by

$$
2|i-i_0|G R_\psi+C b\min(b,|h|+R_\psi).
$$

At fixed $h$ in a group of label length $s$, this is $O_\psi(sG+b^2)$. For the variable near-pair width of the drift proof, retain the sharper bound $O_\psi(lG+b(|h|+1))$ at actual distance $l\ge1$. The first term is small relative to $lG|h|$ for sufficiently large $H$; the second uses $b/G\lesssim G^{-1/2}$ for the retained parents. The small auxiliary cell width then handles the within-cell label uncertainty exactly as in (D7). This ordering does not require $H$ to grow with the auxiliary aperture. The carrier in space remains within $R_\psi$ of $h$, so the reproducers in (M5)–(M6) can have that fixed larger radius. Differentiation of the demodulated wave in its own label frame still costs $O_d(b^{2d})$ for derivative order $d$; the test is fixed in the centered variable. The same convolution and spatial moderation arguments give the updated $G_i$ estimates with constants depending on the test.

For the bounded angular range $H<|h|\le H'$, restrict the true splits to $G\ge G_0$, where $G_0$ is chosen large as just described and ensures disjoint new and inherited supports and new support above $H$. Descendant spacings strictly decrease. Indeed an internal child at spacing $G'$ has diameter at least $G'-2b'\gtrsim G'$ and at most $2b$, while $G\ge AM b^2$. Thus the retained nodes are an initial tree, possibly empty, and the cut terminals partition the leaves. If a terminal is not a leaf, its spacing below $G_0$ bounds both the label length and the radius, hence its diameter and number of integer sites. The diagonal in (L1) gives $H_T\gtrsim (\#T)^{-3}$ at those terminals, so $W_T\lesssim_{G_0}\delta^a$. The extra terminal energies in the quadratic telescope over the bounded range cost $O_{\psi,H',G_0}(1)$ unweighted and $O_{\psi,H',G_0}(\delta^a)$ weighted by the local packet bound and $\sum_T m_T=D$. Any contributing new source has $G\lesssim_\psi H'$ by its support; the same bounded-cardinality and weight estimates apply to it. The number of such true nodes on a path is bounded in terms of $\psi,H'$, so their sum obeys the same bounds. In particular (A2) applies after the cut without changing its order of limits.

For the tail, at tensor frequency $\lambda=h-h'$ both changed-test errors are $O_\psi(sG+b^2)$ before filtering. The filtered inclusion acquires the same powers of $|\lambda|$ as in (M9)–(M12); increasing the initial constant in the high tensor cutoff suffices for every far gap. The original $U_i$ majorizes $\int (G_i^\psi)^4$ up to a fixed factor by spatial Jensen and moderation, and obeys the original derivative estimates. This gives the changed-test (M2) from the existing bounded $q$ sum. The same checks give (R2)–(R13) with the new fields: the fixed angular cut is outside all time differentiation, and polynomial moderation under spatial displacement on $H_I$ still gives the restriction transfer in (R13). The high $|h|^{-2}$ filter errors use the convolution version of (Q3). In particular (R1) holds for the retained parents with the outer cutoff $H'\to\infty$.

To pass from the local event to the root event, the changed-test (M2) gives

$$
\sum_I\mathcal A r_I m_I \sum_{i\ne j}p_i p_j
        |\Gamma_{ij}^{\psi,>H'}|^{3/2}\lesssim_\psi1,
$$

where $\Gamma$ uses normalized $g_i=c_i^\psi/(m_i T)$ and the sum may be restricted to the retained true parents. Indeed apply Hölder with exponents $4/3,4$ to (M2) and the other factor $\sum\mathcal A r_I^4 m_I\sum p_i p_j(U_iU_j)^{3/16}$, bounded by the squared mass drop and the original unweighted fourth-power estimate. All constants here may be independent of $H'$. Nodes with $r_I\le\tau$ then cost $O_\psi(\tau^{1/3})$ in first power by summing the squared mass drops below the maximal such nodes. Else $H_I\le H_{\rm root}/\tau^4$. On the unit slab all normalizing powers of $T$ and $\mu^{-1}$ are bounded. This completes the modified signed comparison, sending the root threshold to zero before $H'\to\infty$, then decreasing $\tau$.

## Local fourth moments and the maximal pair test

Write $A_C=\int \chi(y-x)^2 |u_C(t,y)|^4dy$. The unnormalized one-step inequality is

$$
A_I\le\sum_i A_i+
       \frac{1+K}{2\pi}\sum_{i\ne j}\int c_i(h)\overline{c_j(h)}\,dh.
$$

The inherited square contributes its own child squares and coefficient one on the ordered mixed sum. The new square contributes at most coefficient $K$ on exactly the same full sum, by bounded nonzero difference multiplicity and Parseval. For an enlarged test the same identity holds on the retained true splits, since distinct nonzero differences are still disjoint in $h$ after taking $G_0$ large. Use this one common coefficient before restricting the integration in $h$. The low absolute contribution on the unit slab is bounded by $C_K(m_I^2-\sum m_i^2)$. The high signed error, after taking its absolute value at each parent and summing, is

$$
R=\frac{1+K}{2\pi D^2}
       \sum_I\left|\sum_{i\ne j}
                  \int_{|h|>h_0} c_i\overline{c_j}\,dh\right|.
$$

Its integral against $D$ on the diffuse event vanishes by (A1). The pure leaf terms are bounded by $C m_k^2$. Stopping a recursion at $T\subseteq C$ keeps exactly $A_T$ with coefficient one, so the bound on $A_C-A_T$ is valid with the same error. A frequency of $u_C-u_T$ is too far from the frequencies of $T$ at their first separating split to enter the term linear in the difference, even after the fixed bandwidth of $\chi^2$. The quartic convexity remainder therefore yields

$$
D^{-2}\int\chi^2 |u_C-u_T|^4\lesssim_K r_C-r_T+R .
$$

The maximal bound (B7) uses no count of children. On a path from $j$ down to a descendant with mass at least $c m_j$, each off-path child $O$ of a split $A$ has $1-m_O/m_A\ge c$, and such $O$'s are disjoint on the path. Jensen with coefficients $m_O/m_j$ handles their correlations. The new terms $e_A$ on this path are disjoint in $h$; their fourth-power cost is additive. For the supremum it is safe to include, in the positive upper bound, every $A$ with $m_A\ge c m_j$ and all its eligible off-path children. For a fixed $A$ the sum of ancestor losses $1-p_j$ is at most $1+\log(1/c)$ by leaving out the last upward jump. In the new-source term $m_j^{-3}\le m_A^{-3}$. In the off-path term use $m_O\le c^{-1}m_O(1-m_O/m_A)$. Thus (D2) and the unweighted source estimate suffice, with at most polynomial dependence on $1/c$. Convolution as in the first section transfers this maximal bound to the new test.

On a qualifying tuple $r_I,p_i,p_j\ge c$ one has

$$
b_{ij}=\frac{m_i^2m_j}{m_Lm_J}\ge m_I p_i^2p_j\ge c^4D,
    \qquad m_i m_j\ge c^4 D^2,\qquad H_i\le H_{\rm root}/c^8.
$$

Hence $W_i\ge2^{-a}$ on the indicated event for $\delta=\xi/c^8$. The probability of a far separating grid node for this geometrically fixed pair is at least half, even if the pair is selected at the target point before averaging the auxiliary grid.

In the $i$ frame, fix the separating grid split of size $s$ and a net representative $T\subseteq j$ on one time interval of length $1/(sG)$. Freeze

$$
\frac{\mu b_{ij}W_i}{(m_i m_j)^2}
$$

at its center. All of these factors use only velocities under the grid split. At a fixed $h$, $c_i^\psi\overline{c_T^\psi}$ has time spectrum in $2(j-i)Gh+[-C_\psi sG,C_\psi sG]$ by the computation above and $b^2\le G$. The far condition $|i-j|\ge s/4$ gives bounded overlap for unit angular intervals using the bandlimited Schwartz time majorant. Plancherel and Cauchy in each unit angular slice give the frozen integral bound by the time integral of that majorant squared times

$$
C_\psi\mu b_{ij}W_i
                (m_T/m_j)^2\sqrt{S_i^\psi S_T^\psi},
$$

allowing the usual polynomial displacement factors for unfreezing; here the $S^\psi$'s are normalized by their own masses and restricted to $|h|>H$. The factor $(m_T/m_j)^2\le1$ can be discarded. This proves the zero-power variant directly. For a center-chosen net member the lower proportion inside $j$ persists at normalized distance $2^n$ with a polynomial loss. The translated cutoff tails absorb both the polynomial growth of (B7) and the $O(2^n)$ possible centers at such distances. The packing of a net uses two endpoints in cumulative mass and hence $O(\alpha^{-2})$ representatives. Use the enlarged (B7) on the $j$ side of (P4) and $W_i^2\le W_i$ on the $i$ side, obtaining exactly the stated first-factor square root. Its vanishing follows from (C4) on $H_i\le\sqrt\delta$, and $W_i\le\delta^{a/2}$ on the complement.

For small enough $\alpha$ depending on $c$, the desired descendant and its representative must be nested because each has positive minimum share and their symmetric difference has relative mass $O(\alpha)$ on the time interval. The fourth-power difference bound and Cauchy therefore control the mixed numerator divided by $D^2$ with error $C_{K,\psi}(\alpha+R)^{1/4}(1+R)^{3/4}$. For the maximizing tuple first take expectation on its far-grid event, approximate there using this uniform bound, and then enlarge the denominator factor and upper-bound only the representatives by the sum. This order prevents multiplication of the approximation error by the grid or net counts. Its square on $R\le1$ costs $O(\sqrt\alpha)+o(1)$ against $D$ on the diffuse event. The complement has vanishing $D$-mass. This establishes the required form of (B6).

## Selection and conditional moments

The single-packet proof (B8) uses separation only to isolate a fixed unit packet by a bounded-band multiplier, valid here. Failure of transfer supplies positive observed-event $D$-mass since $W\lesssim D$. By (B8) a positive portion survives with the maximal leaf share uniformly tending to zero, and spatial moderation gives the same on fixed enlargements. Both directions of the cube comparison used in the draft are correct, by the single-label terms in (L1) and the bounded multiplicity exponent in (T).

At selected centers the normalization of all fields is by $D^{-1/2}$. The normalized squared difference of intensities is consequently divided by $D^2$. The mass bound and (S) therefore allow the diagonal extraction of vanishing errors for each fixed $N$. Before any averaging, the proof of (T) bounds $B_{\rm root}/D^2$ by $C_K/(2N+1)+C R$. It is this pointwise inequality, combined with (S), that yields (B9) at one common sequence of selected cells. Merely using the separate limsup integral bounds in (T) for all $N$ would not by itself suffice. The draft uses the correct stronger argument. The remaining selection conditions are countably many errors tending to zero in measure, together with the positive-length and non-escaping leaf-square conditions of (B9). The latter use the independent integrated truncation of $w*X_{\rm root}$ and local packet reproduction. These steps are unaffected by the number of child labels.

For (B10), a spectral test supported on a bounded band excludes all contributions from sufficiently large spacing. All remaining true nodes have uniformly bounded cardinality, and a leaf belongs to only boundedly many of them by spacing growth. Their shares tend uniformly to zero by diffuseness. The local cost before inserting the factor $1-(1-r_I)^N\le N r_I$ is $O(m_I/D)$ for each such node, by the local packet estimate applied to the parent and the sum over children. This gives vanishing of the difference against each fixed bandlimited test. The expected sum on any disjoint cut has polynomial local $L^1$ bounds as in (B10). Using (B9) for fixed $N$ and then increasing $N$ identifies the deterministic leaf-square limit with the conditional second moment, first on the cell and then against the required global tests. In particular, the convergence of the low correlations against $\chi\phi$ follows by Cauchy with $\phi\in L^2$; for $\chi$ alone one can truncate spatially and use polynomial decay. The low correlations have uniform bounds on bounded angular intervals. Common fourth moment bounds on weighted space imply uniform integrability of the second moments used here.

For (B11), take the limit law with spatial density proportional to $\chi^2$ and use the measurable indicator as a joint coordinate. The cross moment at a qualifying pair is bounded by conditional Fatou and the limit of the low correlations, since (B6) discards the high correlation. Send $H\to\infty$ after the cell sequence limit. For a single subtree iterate the enlarged-test one-step fourth bound on all retained nodes. The sum of the low mixed terms is exactly the initial low squared norm minus the low squared norms of the terminal groups, which are nonnegative. The high signed sum is bounded by the selected errors. For the terminal fourth powers, uniform bounded width and the packet estimate give $O_{\psi,H,G_0} (\sum_T r_T^2)=o(1)$, since the terminal groups are disjoint and have maximal share tending to zero. Plancherel gives the limiting bound with coefficient $1+K$, independent of the test. Localizing the two inequalities uses density of the real factors $\phi$, the fixed positive weight $\chi^2$, and the integrability of the conditional moments. This is a Fatou upper bound for limiting fourth moments, not an assertion of convergence of fourth moments. The polynomial tails of the fixed positive test suffice, since normalized packet intensities grow only by a fixed polynomial on unit translates. One may first take all $H$ in a sufficiently large integer tail for each member of a countable dense test family.

The two truncations of the atomic list in (B12) are still necessary when a single split has many children. The argument there uses $\sum_S r_S\le1$, the estimate $O(N r_S^2)$ in $L^1$ for replacing an unhit subtree by its full field square, and (B9) on a first finite list, followed by a second larger finite list after fixing $N$. No factor counting all children is introduced. For two different positive limiting atoms at one split use (B6) with the descendant equal to the other child. For different splits use the earlier side child and the later descendant in the path child, with a common positive lower share for this fixed pair. Consequently (B13) and (B14), including the cross-bracket estimate, continue to hold by finite summation and the conditional $L^2$ tail criterion. The conditional means on marked intervals remain Lipschitz in the mark difference by the single-packet density bounds.

## Motion, the martingale and zero brackets

With the occupied span convention, if the endpoints of the occupied labels are $i_-<i_+$, then $M_j=i_+-i_-+1$ and

$$
\operatorname{diam}(I_j)\ge (M_j-1)G_j-2b_j\gtrsim M_jG_j.
$$

This is bounded above by $2b_{j+1}$ on a chain before the last step. Hence the next spacing controls quadratic growth, and tail shifts starting at step $j$ have deterministic size $O(1/G_j)$. The innermost spacing tends to infinity because bounded spacing forces bounded cardinality and a fixed positive share is incompatible with uniform leaf diffuseness. The demodulation by one terminal site changes all residual frequencies at split $j$ by at most $2b_j+1$ relative to $(i-i_0)G_j$. Smooth reproduction on that residual bandwidth gives the local derivative bound with factor $C b_j$, with polynomial growth under unit translations. The error from the present and future envelope motion and the future carrier motion in weighted $L^2$ for one side is at most

$$
C\left(\frac{b_j}{G_j}+\frac{M_jG_j}{G_{j+1}}\right)
                                  \sqrt{r_{S_{ji}}},
$$

omitting the last term when there is no next step. For fixed random shifts the error remains in the original shifted frequency block after the common demodulation. The fixed bandwidth of $\chi$ preserves separation. Thus summing in quadrature over the side labels is valid, and both scalar and vector errors vanish. The core uses the first envelope bound. The bracket replacement follows by Cauchy–Schwarz and the local integrated sum-of-squares bounds. This calculation does not require the AP step to be integral, since the phase in the angular translation is an integer label difference times the uniform angle.

The indicator used in the joint law must be the indicator at the **final shifted position**, as in (B15). For each realization the change of variable to this position costs $O(|h|)$ in endpoint length, and the initial coordinate differs by $o(1)$ uniformly. No translation regularity of the sets is needed. Uniform integrability of squared fields follows from weighted fourth bounds on a slightly larger fixed interval and the vanishing $L^2$ errors. For the brackets it follows from the $L^1$ approximation in (B12), also valid on that enlargement. This justifies testing the finite martingale identities against bounded continuous functions of the initial coordinate and earlier marked values, as in (B15). The event indicator is excluded from the filtration.

Every increment has no zero harmonic and inherits the fixed difference multiplicity. In the arbitrary-target estimate in [ap-sidon.md](ap-sidon.md), adding the constant can increase a given nonzero ordered difference count by at most two, and normalization can only reduce the requested radius. Thus the conditional estimate is uniform whenever $v_j>0$. At a gap, apply it first on $v_j>\alpha>0$ and use the open-set inequality for the joint law, then decrease the disk radius and finally $\alpha$. This gives (B16) even for a split with infinitely many limiting side atoms. The fourth moment of each increment is bounded by $(1+K)v_j^2$ by the difference count.

For the replacement of (B17), the stopping decision uses the next conditional variance and is predictable. In expanding the fourth power, the linear term vanishes by centering. The cubic term has conditional size at most $C_K |S_{i-1}|v_i^{3/2}$, bounded by $C_K(|S_{i-1}|^2 v_i+v_i^2)$. The other quadratic terms satisfy the same estimate. Sum over retained steps, use $\sum v_i^2\le(V')^2$ on those steps, and apply Doob's fourth-norm estimate conditionally on the initial coordinate. Solving the resulting quadratic inequality in $(\mathbb E|S_{\rm end}|^4)^{1/2}$ gives $\mathbb E|S_{\rm end}|^4\le C_K\mathbb E(V')^2$ with $V'\le\min(V,d)$.

The limit passage uses exactly the correct semicontinuity: $|z|^4 1_{v<d}$ is nonnegative lower semicontinuous, while $\min(v,d)^2$ on $v\ge0$ is bounded continuous. Multiplying by nonnegative continuous functions of the initial coordinate and passing to the joint law gives the conditional estimates simultaneously for a countable set of endpoints and thresholds. After fixing a good coordinate, (B14) and (B15) extend the bracket and field by $L^2$ continuity to the full compact mark set. The same lower semicontinuity passes the truncated estimate to all endpoint pairs. Decreasing $d$ to zero kills the displacement on a zero bracket. Increasing $d$ to infinity gives the fourth moment bound $C_K m(s,t)^2$, which implies uniform integrability of the mean-normalized squared displacements in (B19). No exponential tail bound is needed anywhere else in that argument. The increasing sigma fields at the successive times in the last-zero proof recover the limiting zero event by continuity in $L^2$, and nonpositive covariance of disjoint bracket intervals follows from (B14). These facts justify the terminal-zero argument without any restriction on the number of jumps or atoms.

## Final split and conclusion

At the last macroscopic node $T$, a single translation by the angular variable divided by $G_T$ includes one zero harmonic. The target is zero, so (1) in [ap-sidon.md](ap-sidon.md) applies with the same coefficient normalization by the square root of the sum of the child intensities. The shift approximation is in local $L^2$ uniformly by quadrature. Set $A(y)=\sum_i|u_i(y)|^2$ for these children in normalized coordinates. The disjoint inherited and new frequency regions give $\int\chi^2 A^2\le\int\chi^2|u_T|^4$, a uniform bound. Thus the event of small observed amplitude has vanishing intersection in measure with $A\ge\eta$ for every fixed $\eta>0$, by the angular disk bound and the vanishing observed norm at the shifted position. One first sends the trial index to infinity at fixed disk radius and then decreases that radius. Uniform integrability, the vector envelope estimate for $A$, and the interval endpoint estimate remove the shift. The remaining path child has share below the fixed $c$, so its remaining disjoint side subtrees and final leaf cost $O(c)$ on the cell. The cases of a trivial or vanishing limiting chain are covered by local Bessel on the lost mass. This proves the uniform path assertion (B20) by its arbitrary-subsequence argument.

For fixed $N$, all stopped terminals from the root are covered by the selected paths and their side branches. The measured expected terminal intensity tends to zero by (B20), with a factor at most $N$. Then (B9) bounds the limiting observed leaf-square integral by $O_K(N^{-1/2})$. Increasing $N$ contradicts the positive length lower bound since the nonzero nonnegative analytic leaf-square limit has a null zero set and convergence is locally uniform. Thus the restricted transfer conclusion survives this audit. No step here removes the AP spacing or fixed multiplicity assumption.
