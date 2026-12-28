# Simultaneous separation of arbitrarily many thin lacunary groups

An auxiliary shift with independent continuous increments avoids digit rounding. The result is purely spatial and the observation set can be arbitrary. It allows unrestricted span and rank, subject to the relative width and separation assumptions below.

## Statement

For each member of a sequence let $f=\sum_{j=0}^m f_j$ have unit $L^2(\mathbb R)$ norm, allowing $m$ to vary freely. Write $c\in\mathbb R$, $d_j\ne0$ of either sign for $j\ge1$. Assume, for a common $\delta\to0$,

$$
\begin{split}
  & |d_j|\le\delta |d_{j+1}|,\qquad 1\le j<m,\\
  & \operatorname{supp}\widehat f_j\subset
        [c+d_j-\delta|d_j|,c+d_j+\delta|d_j|],\qquad j\ge1,\\
  & \operatorname{supp}\widehat f_0\subset
        [c-\delta|d_1|,c+\delta|d_1|].
 \end{split} \tag{1}
$$

The case $m=0$ is immediate. For every sequence of measurable sets $E$,

$$
\int_E |f|^2\to0
         \quad\Longrightarrow\quad \int_E\sum_{j=0}^m |f_j|^2\to0 . \tag{2}
$$

The same holds for arbitrary time-dependent events on a unit slab of free evolution. There is no change of detector between the pieces.

## A martingale estimate

Consider a finite sequence

$$
M_0=A_0,\qquad M_j=M_{j-1}+A_j e^{iU_j},\qquad 1\le j\le m,
$$

where $U_j$ are independent uniform angles and $A_j$ depends only on prior angles and an independent base variable. The base measure need only be sigma-finite. Put $M_*=\max_{0\le j\le m}|M_j|$, $S^2=\sum_{j=0}^m |A_j|^2$, and write $\mathbb E$ for integration on the product. Suppose $\mathbb E S^2=\mathbb E|M_m|^2\le1$. Then uniformly over these choices and events $B$,

$$
\mathbb E[1_B|M_m|^2]\to0
              \quad\Longrightarrow\quad \mathbb E[1_B S^2]\to0. \tag{3}
$$

Here are details. Doob's inequality gives $\mathbb E M_*^2\le4$, by conditioning on the base. For dyadic $R>0$ stop at the first visit to $|M_j|\ge R$. On a visit with position at most $2R$, continue until the end, the first time the modulus exceeds $2R$, or just before a step with $|A_j|>4R$, whichever comes first. The last rule is predictable and cannot affect paths staying inside $2R$, since such a step would take them outside. The stopped modulus is at most $6R$. The truncated logarithm

$$
\max\{\log(|M_j|/R),\ \log\epsilon\}
$$

is a submartingale for $0<\epsilon<1$ by the circle mean inequality for the subharmonic function of the point $M_j$. At the visit the value is nonnegative. At the stop it is at most $\log 6$ and is $\log\epsilon$ if the modulus is at most $\epsilon R$. Conditional expectation therefore gives

$$
\Pr\{R\le M_*\le 2R,\ |M_m|\le\epsilon R\}
       \le \frac{\log 6}{\log(6/\epsilon)}\Pr\{M_*\ge R\}. \tag{4}
$$

Here probabilities can be read as measures, first proving the bound conditionally. Multiply by $4R^2$ and sum in $R$. On the remaining paths in each dyadic range, $M_*^2\le4\epsilon^{-2}|M_m|^2$. Hence

$$
\mathbb E[1_B M_*^2]\lesssim
    1/\log(6/\epsilon)+\epsilon^{-2}\mathbb E[1_B|M_m|^2].
$$

This tends to zero in the successive limits.

To transfer to the square function, run the same stopping rule at $2R$ from the start, setting the entire process to zero if $|M_0|>2R$. Write $N_j$ for this stopped martingale, $N_*$ for its maximum and $S_N$ for its square function, including its initial value. Then $N_*\le\min(M_*,6R)$, and $S_N=S$ when $M_*\le2R$. The elementary inequality $\mathbb E S_N^4\lesssim\mathbb E N_*^4$ follows from

$$
S_N^2=|N_m|^2-2\Re\sum_{j=1}^m
                       \overline{N_{j-1}}(N_j-N_{j-1}).
$$

The terms in the sum are orthogonal by conditioning, so its squared norm is at most $\mathbb E N_*^2S_N^2$. Apply Cauchy–Schwarz and absorb. These fourth moments are finite by the cutoff, the finite number of steps, and square integrability. Consequently

$$
\mathbb E\frac{S^4}{M_*^2}
   \ \lesssim\ \sum_{R\ {\rm dyadic}} R^{-2}
           \mathbb E[\min(M_*,6R)^4]
   \ \lesssim\ \mathbb E M_*^2,
$$

using value zero where $M_*=0$. Apply Cauchy–Schwarz to $1_B S^2$ to prove (3).

## Shift construction

Demodulate by $c$, so $c=0$ in (1). On the product of the spatial line and the independent angles define

$$
h_j=\sum_{l=1}^j U_l/d_l,\qquad h_0=0,\qquad h=h_m,
       \qquad A_0(x)=f_0(x),\qquad
       A_j(x)=f_j(x+h_{j-1}) .
$$

The orthogonality of the disjoint bands gives $\mathbb E S^2=1$. For $j\ge1$, uniformly on its band,

$$
|\xi(h-h_{j-1})-U_j|
   \le 2\pi\delta + 2\pi(1+\delta)
                      \sum_{l>j}|d_j/d_l|\lesssim\delta .
$$

Also $|\xi h|\lesssim\delta$ on the zero band. For each fixed choice of angles, Plancherel thus gives

$$
\int |f(x+h)-M_m(x)|^2 dx
   =\sum_{j=0}^m\int|f_j(x+h)-A_j(x)e^{iU_j}|^2 dx
   \lesssim\delta^2, \tag{5}
$$

using $U_0=0$ in the display. This is a total error bound independent of the rank.

Use $B=\{(x,U):x+h\in E\}$. The hypothesis and (5) imply the left side of (3) is small. By (3) and the individual errors in (5),

$$
\int_E \sum |f_j|^2=
      \mathbb E\left[1_B\sum |f_j(x+h)|^2\right]\to0 .
$$

This proves (2). For the time-dependent assertion use space and time jointly as base variables. At each fixed time the spectral supports persist and the squared norms still sum to one. No equation beyond that preservation is required.
