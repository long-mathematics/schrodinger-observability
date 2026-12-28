# Frequency partitions on a common detector

**The planar problem remains unresolved.** The main result here concerns the power of adaptively choosing frequency intervals in a proposed counterexample. It applies to every finite coefficient vector, with uniform constants.

## A common detector for every interval

Take the free wave on the circle of circumference $2\pi$ with integer modes and normalized squared coefficient sum one. At each time of a full period partition the frequencies into any disjoint intervals, after inspecting the wave. Observe all pieces on the same spatial set at that time and add the measured squared norms. For every positive minimum space-time area fraction $\eta$, this sum integrated in normalized time has a positive lower bound depending only on $\eta$. No restriction on the number, length or relative arrangement of the intervals is needed. Exceptional times may depend on the coefficients. In particular, at fixed positive coverage the worst measurement over all spatial sets and partitions has a uniform positive lower bound outside an arbitrarily small prescribed fraction of times.

The proof in **[recombine.md](recombine.md)** uses one-sided analytic extensions at both endpoints of every interval. It obtains the original measured first moment from the sum of block measurements. On the circle the one-density result in **[onelevel.tex](../levels/onelevel.tex)**, with the enlargement in **[boxes.md](../levels/boxes.md)**, then rules out a fixed positive space-time area. The full period and fixed frequency lattice matter in this application.

The first-moment recombination theorem itself needs no time evolution. Even on the line one can rechoose the partition on every spatial cell, as well as at every time, using the smooth unit packets. If the measurements of the separate blocks vanish on the event, so does the integral there of $\sqrt D|u|$, where $D$ is the transported packet density. This proves the equivalence of the moving-line question to its version allowing such partitions at the same coverage on lattice cells. It also preserves the stronger arbitrary-event transfer question (V).

The direction is essential. This does not allow the inference that an invisible wave remains invisible under every frequency partition. And without any time averaging the analogous implication with a second moment in place of the first is false by the example in **[audit-recombine.md](audit-recombine.md)**.

## Other results and checks

* **[fast-clocks.md](fast-clocks.md)** treats a sequence of periodic waves that refine the previous squared coefficient weights. The newest progression has arbitrary labels. The sum of the allowed clock measures is bounded, and the step is at least a constant times the square of the old bandwidth with the additional resolution in (1). The note gives a failure example below this scale if phases may be reset at each stage.
* **[cube.md](cube.md)** gives an estimate independent of the number of child groups at each split, assuming that the minimum gap is a sufficiently large absolute multiple of the largest thickened child diameter. For the normalized positive cube integral $P$, the estimate gives a strict loss proportional to $\sum_i p_i(1-p_i)P_i^\alpha$ when passing from the child average to $P_{\rm parent}^\alpha$, for every fixed $\alpha>1/4$. At $1/4$ this uniform strict loss fails. The proof compares opposite quadruples under two product laws, testing their characteristic functions at a frequency chosen from the discrete mass distribution.
* **[audit-cube.md](audit-cube.md)**, **[cube-audit.md](cube-audit.md)**, **[audit-recombine.md](audit-recombine.md)** and **[recombine-audit.md](recombine-audit.md)** are independent AI checks of the estimates, including the restrictions of their conclusions. The second recombination review covers the final fixed-coverage claim. Run `python3 verify.py` and compare with **[verify.out](verify.out)** for finite label tests. These checks do not replace the proofs.
* **[strip-clock.md](strip-clock.md)** gives an obstruction to a direct proof by testing the analytic square integral on individual moving rays. Even on a positive fraction of the base-point measure of one packet, a normalized field can be small while the analytic square integral stays large. The total weighted mass of these events vanishes. That last fact prevents this construction from giving a counterexample.
* **[clocks.md](clocks.md)** treats pointwise choice from a list of batches with bounded multiplicity and a mass-splitting condition. **[common-talbot.md](common-talbot.md)** gives another approach to flat arithmetic progressions. **[beats.tex](beats.tex)** and **[talbot_roots.tex](talbot_roots.tex)** include the contrasting calculation with different detectors per block. The TeX files are source sections. **[part2.md](../binary/part2.md)** gives the notation of the earlier binary argument and **[ap-inheritance.md](ap-inheritance.md)** handles one part of its extension to arbitrarily many child velocities. These auxiliary notes are separate from the reviewed results above.

## Missing inference

For unrestricted unit line data let $u(t)=e^{it\partial_x^2}f$, $J=[-1/2,1/2]$, $W(t,x)=\frac12\int_{-1}^1|u(t,x+y)|^2\,dy$. A sufficient estimate (V) for the plane is

$$
\forall\epsilon>0\quad\exists C_\epsilon<\infty\quad
 \int_E W\le\epsilon+C_\epsilon\int_E |u|^2
 \quad(\|f\|_2=1,\ E\subseteq J\times\mathbb R\ {\rm measurable}).
$$

The single-density result allows one fixed factor-of-two range at a time. The unresolved issue is summing the errors over all ranges. Knowing that the separated measurements imply a small first moment of the original wave does not separate an initially invisible wave. Nor does the independent cube deficit estimate the aggregate interference between the groups. The example in the binary notes excludes a direct second-moment estimate of individual mixed correlations at dense splits. A solution by negating (V) would still need to produce a single positive coverage and arbitrarily long trials, or an equivalent planar construction.

There is no claim of priority or formal verification.

[Back to the transfer results](../README.md)
