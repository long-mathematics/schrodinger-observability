# A mixed variance estimate without power separation in the full binary digit model

In this note the integer base $B$ is a fixed sufficiently large constant. The binary tree has children

$$
L=\{\sum_{j=0}^{d-1}\epsilon_j B^j: \epsilon_j\in\{0,1\}\},
 \qquad R=B^d+L.
$$

An overall frequency shift is harmless. These children have only a fixed separation ratio. The argument below estimates the highest fractions of the logarithmic range of angular differences, where the bounded-generation argument of [part2-powers.md](part2-powers.md) fails. It tolerates arbitrary phases and arbitrary local variation of coefficients subject to a flatness bound described below.

## Counting coincident rectangles

For $x,y\in L$ and $z,w\in R$, suppose $h=x-y=z-w$ and write $v=z-x-B^d$. At each digit, the possible pairs $(h_j,v_j)$ are

$$
(0,0),\quad (0,\pm1),\quad(\pm1,0),
$$

the first with multiplicity two, all others with multiplicity one. This follows by taking differences of the two bits at that place, since $B$ is large enough to exclude carries. Put $P=h(1+v/B^d)$. Compare two such rectangles with data $(h,v),(h',v')$, requiring $|P-P'|\le C$ for a fixed constant $C$. Suppose both $h,h'$ have top nonzero digit $m\in\{0,\ldots,d-1\}$ and that digit is positive. Then the number of ordered pairs of rectangles satisfying these conditions is at most

$$
C' 16^d (61/80)^m .                            \tag{1}
$$

The bound also holds with both signs reversed. The constant $C'$ depends on $C$.

Here is a direct finite-state count. Set $q=d-m$. Reveal the digit pairs $H_i=(h_i,h'_i)$ above $m$, which are fixed zero. For $j=m,m-1,\dots,0$, reveal simultaneously $H_j$ and $(v_{j+q},v'_{j+q})$, taking missing digits above $d-1$ to be zero. Before this step the digits of $h,h'$ above $j$ and of $v,v'$ above $j+q$ are known. For all $j$ except a bounded number of final steps the revelation must satisfy

$$
h_j-h'_j+v_{j+q}-v'_{j+q}=s                 \tag{2}
$$

for a single integer $s$ depending only on the past. In fact write $h=H+\tilde h$, $v=V+\tilde v$, where capital letters denote already revealed sums. Then

$$
P=H(1+V/B^d)+\tilde h(1+V/B^d)+h\tilde v/B^d .
$$

After subtracting the known term and dividing by $B^j$, this is $h_j+v_{j+q}+O(1/B)$, since $V/B^d=O(1/B)$ and $h/B^m=1+O(1/B)$. The same estimate holds for the primed rectangle. Thus (2) holds once $C/B^j$ and the absolute $O(1/B)$ error together are smaller than one half. The first step $j=m$ can be treated trivially since the revealed $H_m=(1,1)$ is fixed and there are no new valid $v$ digits.

A pending pair $H_i$, whose corresponding $v,v'$ digits are yet to be assigned, receives weight $f_0=1,f_1=3/10,f_2=1/10$ according as it has zero, one or two nonzero digits. The total weight is the product over pending pairs, counting raw multiplicities when the $v,v'$ digits are revealed. For a pair of type $k$ being retired, the counts of $v_i-v'_i$, indexed by $-2,-1,0,1,2$, are

$$
(1,4,6,4,1),\qquad(0,1,2,1,0),\qquad (0,0,1,0,0)
$$

for $k=0,1,2$ respectively. The new weighted counts of $h_j-h'_j$ are $(f_2,2f_1,f_0+2f_2,2f_1,f_2)$. All are symmetric and unimodal, so the convolution required in (2) is largest at zero. This also follows by expanding the sequences as nonnegative sums of centered interval indicators. Accordingly the total weight grows per step by at most $61/5$, as certified by

$$
\begin{pmatrix}6&16&14\\2&4&4\\1&0&2\end{pmatrix}
 \begin{pmatrix}1\\3/10\\1/10\end{pmatrix}
 \le \tfrac{61}{5}\begin{pmatrix}1\\3/10\\1/10\end{pmatrix}.
$$

The bounded number of exceptional steps cost a fixed factor. Finally there remain $q$ pending pairs at the bottom, each of which can be retired at cost at most $16$, because $(16,4,1)\le16(f_0,f_1,f_2)$. Thus the count is $O_C((61/5)^m16^q)$, proving (1).

## Use for continuous packets

Return to the notation in [part2.md](part2.md), and let $I$ have these two children. The relevant time length is comparable to $B^{-d}$. Assume that at the center of such a time box on the ray of a site of $I$ the amplitudes satisfy

$$
\max_{k\in L}D_k/D_L,\quad\max_{k\in R}D_k/D_R
                        \le C_0 2^{-\alpha d}.                    \tag{3}
$$

For any fixed $0<\beta<1$, restrict $Z_I$ of [part2.md](part2.md) to frequencies with spatial integer offset having top digit $m\ge\beta d$. Such a restriction may be performed by separating the correlations into the indicated packet pairs. The average of its squared modulus over that box, on the indicated ray, is

$$
\lesssim_{C_0} 2^{4(1-\alpha)d}(61/80)^{\beta d}
                   (1+|t_{\rm center}|)^C .                       \tag{4}
$$

Indeed, integrate the product of correlations over the spatial offset before the time averaging. The two integer differences must agree within a fixed radius from the bandwidth of the cutoffs and leaf packets. To make this equality exact, a fixed initial dilation of the entire spectrum by an integer $D_0\ge 20$ is understood, or alternatively one can group the bottom digit as a fixed wider leaf and adjust constants. With the initial dilation the time box has length $(D_0 B^d)^{-1}$, and the spatial offset is in a fixed neighborhood of $D_0h$. After multiplying by a Schwartz time cutoff of Fourier radius $D_0 B^d$ and modulus at least one on the box, a rectangle has time spectrum in

$$
2 D_0^2 B^d P+[-C D_0B^d,C D_0B^d]
$$

in the moving frame, by the same unit-band uncertainty as in (8) of [part2.md](part2.md). Distinct top digits or signs do not overlap except for bounded digits, since $P$ is within a relative $O(1/B)$ of its top signed power. Squaring and integrating on the time line therefore keeps only pairs with $|P-P'|\le C$. By moderation the absolute value of each surviving integrated summand, divided by the box length and by $(D_LD_R)^2$ at the center, is at most $C 2^{-4\alpha d}(1+|t_{\rm center}|)^C$. Sum (1) over $m\ge\beta d$ to get (4).

Thus for every fixed $\beta>0$ and $\alpha$ sufficiently close to one there is uniform exponential decay in $d$ at these high offsets, even for only a fixed ratio of separation, with no assumption of random phases. The proof counts the approximate area resonances exactly at the permitted resolution. It does not justify (4) without (3). In the arbitrary-coefficient problem, the states of the digit recursion record the two differences but not yet the underlying binary coordinates at the pending digits. Those coordinates may affect the conditional mass splits of all the digits below them. Bounding the corresponding weighted count is left open here.
