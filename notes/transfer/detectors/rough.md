# Rough detector weights on separated progressions

**Unaudited outline.** The statements below are targets of the argument. They are excluded from the reviewed claims in the detector guide.

Use (1) of [combs.md](combs.md), the masses $m_I$ there, $D=m_{\rm root}$, the probability $\mathbb P=D\,dt\,dx/\int w$ on the unit time slab for unit inputs, and the symbolic cubes $H_I$ in [ap-low.md](../partitions/ap-low.md). Let $Q(x)$ denote the unit lattice interval containing $x$. For $0\le g(t,z)\le1$ put

$$
L_I=\int_{Q(x)}g(t,z)|u_I(t,z)|^2\,dz,\qquad
 \Gamma=\left\{\int_{Q(x)}g(t,z)\,dz\ge\eta\right\},\qquad \eta>0.
$$

Take sequences with $L_{\rm root}/D\to0$ in probability. This includes vanishing observed energy, by integration in the base point. The proposed conclusions are

* for every $\delta>0$, $\mathbb P(\Gamma\cap\{H_{\rm root}\ge\delta\})\to0$ without additional conditions on $g$,
* on the remaining diffuse sequences, exclusion of $\Gamma$ where the Fourier transform of the zero-extended cell weight is bounded in $L^p$ for fixed $1\le p<q/(q-1)$, $q=4-1/4096$.

## Positive cube values

The proposed reduction uses (P) in [prefix.md](prefix.md). At a node with $H_I\ge\delta$ let $a=1-\max_i p_i$ and let $i_*$ be the largest child. The constant cube gives the main term in

$$
H_I\le (1-a)^4 H_{i_*}+C a^2 .
$$

Each remaining cube has at least four vertices off the largest label. In the two complementary determining quadruples of the cube proof, separate by the sets of off-label positions. Cauchy–Schwarz on the partial matching gives $a^{(s+t)/2}$ if there are $s,t$ such positions on the two sides. There are only finitely many patterns.

For $a$ below a sufficiently small fixed multiple of $\delta$, passing to the largest child increases $H$ by a factor at least $1+c a$. Follow this child to a leaf or the first split above the threshold for $a$. The whole chain has bounded $\sum a$ depending on $\delta$, so its terminal mass is comparable to its initial mass. This is where (P) is needed with an ancestor chosen after observing the detector.

At the other splits, the cube deficit in [cube.md](../partitions/cube.md) applied to the symbolic cubes gives an increase by a fixed factor in the mean child value, since $a$ has a fixed lower bound. A fixed positive fraction of the mass thus has a definite increase in $H$. The large-cube part of (15) in [combs.md](combs.md) is intended to transfer small measurements to those children. Each such increase can occur only a bounded number of times. The proposed endpoint is a collection of leaves of positive total share with vanishing normalized measurement on $\Gamma$. Spatial analyticity on a single band and the inverse localization estimate in [wiener.md](wiener.md) should then exclude this outcome. The uniform summed exceptional bounds for the adaptive chains are essential for this argument.

## Small cube values

Use the strictly positive polynomial-tail test $\chi$ of [ap-select.md](../progressions/ap-select.md). Let $c_I$ be the Fourier transform in $y$ of $\chi(y)|u_I(t,x+y)|^2$ and $S_I=m_I^{-4}\int_{|h|\ge h_0}|c_I(h)|^4dh$ for a sufficiently large fixed $h_0$. The proposed estimates at the root are

$$
\lim_{\gamma\downarrow0}\sup_u \mathbb E[1_{\{H_{\rm root}\le\gamma\}} S_{\rm root}]=0,
 \qquad
 \sup_u \mathbb E\int_{|h|\ge h_0}|c_{\rm root}/D|^qdh<\infty .
$$

For the first, the signed telescope in (D9) of [ap-dyadic.md](../progressions/ap-dyadic.md) retains the negative root term. Write $W_I=(1+H_I/\gamma)^{-\nu/4}$, and let $\mathcal A$ denote integration with the fixed polynomial time weight. Disjointness of new and inherited supports, with no leaf high part, gives

$$
\sum_I\int_{|h|\ge h_0} T_{W,I}\,dh
   =\sum_I\mathcal A W_I m_I^{-3}\int_{|h|\ge h_0}|e_I|^4\,dh
                  -\mathcal A W_{\rm root}D S_{\rm root}.
$$

Drop the nonnegative left side of (D9) to bound this expression below by a small multiple of the negative unweighted deficit sum, which is bounded in magnitude by [ap-source.md](../progressions/ap-source.md). Take $\nu$ sufficiently small for the tolerance and then $\gamma$ small, using (L4) in [ap-low.md](../partitions/ap-low.md) to discard the weighted source. On the selected event $W_{\rm root}\ge2^{-\nu/4}$.

For the second estimate, Jensen with weights $m_i/m_I$ bounds the root integral with density $D$ by the sum with integrands $m_I^{1-q}\int |e_I|^q$. The time interpolation in the proof of (M4) of [ap-mixed.md](../progressions/ap-mixed.md) and the subsequent bootstrap are the proposed inputs. Interpolation would give smallness of the normalized high part in $L^r$ for $q<r<4$. For $4<r<\infty$ use the uniform pointwise bound from (9) of [combs.md](combs.md). The case $p=1$ is covered by $p=4/3$ since the transform of the cell weight is bounded by one.

The intended last step is Fourier duality after dividing the cell weight by $\chi$ with a smooth cutoff. The remaining low frequencies give a bounded analytic family. One needs a nonzero limit on the selected cells and a nonnegative limit against positive weights. The inverse localization in [wiener.md](wiener.md) and the spectral separation between distinct sites are the relevant inputs. This outline supplies no control for arbitrary cell indicators whose Fourier norms escape the stated range.

[Detector guide](README.md)
