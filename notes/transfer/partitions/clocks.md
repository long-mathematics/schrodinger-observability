# A common postselected clock for many AP blocks

This is a restricted test of a proposed counterexample. In the rigid product model, allow the alleged successful time scale to be chosen **after** inspecting the entire wave, even separately at every space-time point. The selected node fields are observed on a single event. Their summed intensities still obey spatial transfer in the situation below.

On the normalized two-torus write

$$
P_I(t,x)=\sum_{k\in I} a_k e^{ikx-ik^2t},\qquad
   m_I=\sum_{k\in I}|a_k|^2,\qquad m_{\rm root}=1
$$

for an arbitrary finite tree of subsets of distinct integers, each split a partition. No equality of coefficients, spacings or branching counts is required. Consider any deterministic list of batches of nodes, with each batch an antichain and each node occurring in at most $L$ batches. A batch may be the entire list of AP blocks at some particular resolution. The admissible nodes are leaves and those with

$$
\sum_{J\ {\rm child}}m_J^2\le(1-\kappa)m_I^2,
                       \qquad 0<\kappa<1.                       \tag{1}
$$

An all-level list on a tree of equal-mass subdivisions has $L=1$, $\kappa=1/2$, independently of how large or uneven the branching numbers are.

Select one batch $\mathcal C(t,x)$ measurably at each point, with no restriction on the selection rule or dependence on the phases. Put

$$
Y=\sum_{I\in\mathcal C(t,x)}|P_I|^2,\qquad
            X=\sum_{I\in\mathcal C(t,x)}m_I.
$$

Then uniformly for fixed $L,\kappa$, every sequence of events satisfies

$$
\int_E Y\to0\quad\Rightarrow\quad
                          \int_E X\to0 .                         \tag{2}
$$

In particular events of positive area cannot have vanishing measurement by a postselected **full level**. This excludes synchronized Talbot recurrences with a common detector for the separated block fields in this model. Block-dependent observation sets or independent stopping choices for every branch are different requirements.

## Small nodes

For $0<d<1$ retain nodes with $m_I\le d$. For each fixed batch $\mathcal B$ the nonconstant terms of the selected intensity are orthogonal, since equality of the ordered differences $(k-l,k^2-l^2)$, $k\ne l$, determines both endpoints and every pair appears at most once. Consequently

$$
\left\|\sup_{\mathcal B}
  \left|\sum_{I\in\mathcal B,\,m_I\le d}(|P_I|^2-m_I)\right|
           \right\|_2^2
 \le\sum_{\mathcal B}\sum_{I\in\mathcal B,\,m_I\le d,\ I\ {\rm split}}
                                  m_I^2
 \le Ld/\kappa.                                                   \tag{3}
$$

For the last inequality charge each balanced node to the potential drop $m_I^2-\sum m_J^2$, and sum below the first nodes of mass at most $d$. Their squares sum to at most $d$ because their masses sum to at most one. Thus the contribution of the small nodes to $\int_E X$ is bounded by $\int_E Y+\sqrt{Ld/\kappa}$.

## Large nodes

There are at most $1/(\kappa d^2)+1/d$ distinct candidates of mass above $d$, by the same telescope from the root and the leaf mass sum. For a single node of positive mass the lower tail of $|P_I|^2/m_I$ at zero vanishes uniformly in the integers and coefficients. For completeness, this follows from the single-level theorem in [onelevel.tex](../levels/onelevel.tex). If it fails, a sequence of normalized periodic sums $P$ has $\int_E|P|^2\to0$ while the torus event has fixed positive area. Pass to a fixed physical time interval of length one with event area bounded below by covering a period with finitely many such intervals. Recenter the Fourier phases. Use the spatial dilation of the envelope only, taking the unit line data

$$
f_A(x)=A^{-1/2}G(x/A)P(0,x)
$$

with $G$ unit Schwartz, compact Fourier radius $1/10$, and $A$ arbitrarily large after each polynomial is chosen. The Fourier bumps are disjoint and lie on plateaus of a suitable unit packet partition. On $|x|\le cA$ the transported density $D$ is comparable to $A^{-1}$ uniformly by choosing $G(0)\ne0$, $c$ small and $A\gg1+\max |k|$. The free line wave differs from $A^{-1/2}G(x/A)P(t,x)$ by $o(1)$ in spatial $L^2$, uniformly on the time slab, by translating the envelopes in their individual packet frames. Copy the periodic event in that spatial interval. Its line cost tends to zero, but the deposited $D$-mass stays bounded below. Use the single-level theorem in the version for $D$ or $w*|u|^2$ with their equivalence in [boxes.md](../levels/boxes.md), covering the fixed range factor by a bounded number of dyadic intervals. This contradiction proves the asserted lower-tail property.

For each large candidate use this fact on the subset of $E$ where its node is selected. The squared cost there is at most $\int_E Y$, and $m_I>d$. Sum over the bounded list, take the sequence limit at fixed $d$, and then decrease $d$. This proves (2). If the candidates are all small, (3) alone gives direct control without using the single-level result.

## True line waves with different broad profiles

There is a version permitting arbitrary real carriers of separation at least ten and arbitrary pointwise populations. Use a finite label set of size $N$, carriers $\xi_k$, and profiles $G_k$ of common Fourier radius one with $\sum\|G_k\|_2^2=1$. Let $H=1+\max|\xi_k|$. Choose $\ell$ with $\ell/H\to\infty$ so large that the distinct values of $\xi_k-\xi_l$, including zero, have minimum separation greater than $2/\ell$. Take $A$ so large that $\sqrt N\ell/A\to0$. These choices are after the array is fixed. Use unit line data $\sum e^{i\xi_k x}A^{-1/2}G_k(x/A)$ and the genuine free evolution, with subsums $u_I$. Let $a_k(t,x)=u_k(t,x)$, $m_I(t,x)=\sum_{k\in I}|a_k|^2$. For the same list of batches allow any selected batch $\mathcal C(t,x)$. In the new version put

$$
Y=\sum_{I\in\mathcal C(t,x)} |u_I(t,x)|^2,\qquad
      X=\sum_{\substack{I\in\mathcal C(t,x)\\
                     I\text{ is a leaf or satisfies (1) at }(t,x)}}m_I(t,x).
$$

Thus all selected nodes enter the measurement; only those satisfying the local balance criterion are charged on its left side. Formula (2) holds on the line and unit time slab.

To see this, freeze at each $x$ the carrier coefficients $b_k=A^{-1/2}G_k(x/A)e^{i\xi_kx}$, and put $Z=\sum|b_k|^2$. Use a random shift $\ell s$, where $s$ has a fixed Schwartz probability density of Fourier support in $[-1,1]$. Test over this variable and over time on the slab. The model fields are

$$
P_I(t,s)=\sum_{k\in I} b_k e^{i\xi_k\ell s-it\xi_k^2}.
$$

At the fixed base point apply (3) to the normalized coefficients $b_k/\sqrt Z$ when $Z>0$, retaining from each candidate batch just its base-point balanced nodes. The proof of the square bound costs only an additional fixed constant. Indeed distinct spatial differences are killed by the $s$-average. For identical nonzero differences the temporal frequencies are separated by at least $200$, since $2|\xi_k-\xi_l|\,|\xi_k-\xi_{k'}|\ge200$. Majorize the unit time interval by a nonnegative Schwartz function of Fourier radius one, which removes all such mixed products. Hence the upper bound is $CLd/\kappa$. The large-node argument also holds uniformly for this law of $(t,s)$. In the single-level proof above use an envelope $G(x'/\ell)$ at spatial scale $\ell$ and spatial coordinate $x'=\ell s$. Any alleged positive-probability event on which the normalized sum tends to zero has fixed positive ordinary $(t,s)$ measure on some bounded $s$-interval by the Schwartz upper bound and tail. Choose $G$ bounded below on that interval, with small Fourier radius. For noninteger carriers each bump can lie in several unit packet projections. At least one projection has multiplier bounded below by a fixed constant across a given sufficiently narrow bump, by the partition of unity. All other carriers are far outside that projection. Thus the upper and lower packet estimates and the uniform norm errors are as before since $H/\ell\to0$.

Apply this uniform implication to the event and batch selected at $(t,x+\ell s)$; their dependence on the new variables is arbitrary. In integrated form it costs at most an arbitrary additive tolerance times $Z(x)$ plus a fixed penalty times the observed model integral. This follows by normalizing the vector and using the total selected mass bound one, with zero vectors trivial. Integration in $x$ costs one for the tolerance.

To pass back to true fields, the sum in $k$ of the spatial squared errors, integrated also in the auxiliary shift and time, is $O((\ell/A)^2)$ by Plancherel on the individual envelopes. For an arbitrary antichain the summed squared errors of the subsums are pointwise at most $N$ times the summed squared errors of individual terms. Thus the observed model integral still tends to zero. For the balance test use parameter $\kappa/2$ on the frozen coefficients. The integrated $\ell^1$ change in the vector of leaf squared moduli is $O(\ell/A)$ by Cauchy–Schwarz. If an actually balanced node fails this relaxed test when frozen, its actual mass is at most a constant times $1/\kappa$ times the change of the leaf squared moduli summed inside that node. Indeed when this change is below half the actual mass the two normalized child vectors differ in $\ell^1$ by at most twice the change divided by the actual mass, and the sum of squares is Lipschitz with constant two. The same bound is immediate when the change exceeds half the mass. Sum over the disjoint selected nodes and change variables. This proves the asserted line version.

The argument is silent on very narrow moving envelopes, where different upper branches may be present at different times inside a single lower recurrence window. Also, replacing all batches by every possible independent cutting of the tree destroys the bounded reuse of nodes. Those are genuine missing cases in using this exclusion to handle general spatially varying inputs.
