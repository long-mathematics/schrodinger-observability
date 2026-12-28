# Unbounded branching on separated progressions

**The unrestricted planar problem remains open.** This section proves transfer of vanishing measurements for a class of line spectra with unbounded branching and depth. No priority claim is made.

## Statement

Use the time interval $J=[-1/2,1/2]$. Fix an integer $K\ge1$. The Fourier support of the input $f$ is contained in finitely many intervals of radius one centered at integer sites. The sites are the leaves of a finite ordered tree of consecutive groups. At each internal node the children are indexed by distinct labels in $\{0,\ldots,M-1\}$ with some labels possibly absent. There are at least two children. For parameters $v,G,b$ of this node, $b\ge1$, assume

* every site in child $i$ lies within $b$ of $v+iG$,
* $G\ge A M b^2$ for a sufficiently large fixed constant $A$, and
* for each nonzero integer $d$ there are at most $K$ ordered child pairs $i-j=d$.

There is no shared bound on the number of active labels, $M$, the depth or the span. The conditions apply at each split separately. The same nonzero difference may reappear in many different subtrees. Individual band envelopes and phases are unrestricted. The labels at each split may for instance be arbitrary finite subsets of the powers of two, because the smaller power in a positive difference is determined by its exact power-of-two divisor.

Write $u=e^{it\partial_x^2}f$ and $W(t,x)=\frac12\int_{-1}^1|u(t,x+y)|^2dy$. For every $\epsilon>0$ there is $C_{\epsilon,K}<\infty$ such that, uniformly over this class and all measurable $E\subset J\times\mathbb R$,

$$
\int_E W\le\epsilon\|f\|_2^2+C_{\epsilon,K}\int_E |u|^2 .
$$

In fact the same holds for $D$ of [part2.md](../binary/part2.md) in place of $W$. To see the quantifiers, failure would give unit inputs with measurement tending to zero but retained mass bounded below, since the total integrals of $W,D$ are bounded. The proof rules out just these sequences. In particular for fixed positive coverage in every lattice interval of length $L$ at almost every time, the integrated $D$ measurement is at least $c(L)\eta\|f\|_2^2$ by spatial moderation and integration of the transported densities. Taking the tolerance smaller gives a positive uniform lower bound for the measured wave in this class. Parabolic scaling changes the time unit, with the frequency conditions imposed in the rescaled coordinates.

## Allowing repeated differences

The last hypothesis may be replaced by (U) of **[extension.md](extension.md)**, a uniform fourth norm bound and a uniform bound tending to zero for the measure on which a unit polynomial in the labels has modulus at most $h$, as $h\downarrow0$. For example, at each node take labels from a translate of

$$
S_1+n S_2,\qquad n\ge (1+\max S_1+\max S_2)^2 ,
$$

where the two finite integer sets have minima zero and satisfy the original difference bound individually. A single nonzero difference can now appear arbitrarily many times at a single split. The step condition $G\ge A M b^2$ remains in force.

## How to check it

* **[ap-sidon.md](ap-sidon.md)** gives a stand-alone uniform small-value theorem on the circle for a bounded number of representations of any nonzero difference. A compact rescaled frequency limit can be treated by finite differences. Escape across every scale requires a separate argument with separated annuli on the same event. **[audit-sidon.md](audit-sidon.md)** gives an independent mathematical review.
* **[estimates.md](estimates.md)** describes the estimates through (S) and (T) in **[stopped.md](stopped.md)** and lists the corresponding reviews. **[verify.py](verify.py)** and **[verify.out](verify.out)** reproduce the same 80 finite algebra tests as in [estimates.md](estimates.md).
* **[branching.md](../branching/branching.md)** contains the original local-law argument from the fixed-branching case. Read **[transfer.md](transfer.md)** as a list of replacements in that proof, beginning with its maximal pair test and continuing through (B20). The earlier analytic heavy-packet argument uses **[onelevel.tex](../levels/onelevel.tex)**. For the new hypotheses, use the integrated estimates in **[estimates.md](estimates.md)**, not the fixed-arity estimates in the first part of **[branching.md](../branching/branching.md)**.
* **[audit-transfer.md](audit-transfer.md)** and **[transfer-review.md](transfer-review.md)** give separate adversarial reviews of the argument through transfer. The final text incorporates the clarifications about the test threshold, the passage to the root event, unweighted time Plancherel for descendants, and the order of normalization in the finite approximation. In particular the squared intensity error costs $D^{-2}$ before averaging in $D$, while in (B6) one divides the mixed integral itself by $D^2$ and then squares it.
* **[extension.md](extension.md)** and **[audit-extension.md](audit-extension.md)** give the extension and its review. Run `python3 verify_extension.py` for 120 exact finite checks of the label cube, fourth moment and projection identities against **[extension.out](extension.out)**.
* These are independent AI reviews of mathematical arguments. The finite checks do not certify the limits. The limitations in earlier notes refer to their respective stages of the argument.

## Relation to the open question

There are two independent restrictions on the geometry. Large gaps allow the individual envelope translations to be approximated by carrier phases along an entire chain, with summable error. The label hypotheses control both the fourth moment on a single split and its small-value probability. For consecutive labels of growing length, at a single spatial time the normalized Dirichlet kernels violate that small-value assertion. An extension needs to use the time evolution or change the propagation argument. The small-field event has to be retained when changing scales. On the other side, spatial concentration at one time gives no construction at the arbitrarily long durations needed for a planar disproof.

The unrestricted sufficient condition and a distinct route using common detector weights appear in **[estimates.md](estimates.md)**.

[Back to the transfer results](../README.md)
