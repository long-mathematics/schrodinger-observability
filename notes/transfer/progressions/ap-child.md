# A child-weight strengthening of the inherited tail bound

In [ap-dyadic.md](ap-dyadic.md), under the same order of limits, (D5) strengthens to

$$
\mathcal A\sum_i m_i W_i(1-m_i/m_I)|f_i|^4
                        \le C_\epsilon T_W+\epsilon T.                 \tag{C1}
$$

This matters when all the immediate proportions are very small. It controls small symbolic cube values at the actual children even if the immediate split has arbitrarily many of them.

For an artificial edge $s\subset J$ put $r_s=m_s/m_J$, $g_s=(W_s-W_J)_+$. The proof of (D9) in fact gives

$$
\mathcal S\left(w_J\Delta_J+(W_J-w_J)N_J^0+
                  \sum_{s=L,R} g_s m_s|Y_s|^4\right)\le T_W+o(T).     \tag{C2}
$$

Indeed the proof paid only the losses $d_L,d_R$ after writing out the weighted telescope. The positive jumps remain in full. The argument of (D10) therefore still applies unchanged.

For the lighter child $s$, the negative jump at its sibling is at most $C\nu$ by (D6), so $W_s\le g_s+w_J+C\nu$. This same bound holds for both children when both proportions are bounded below by $\tau$, replacing the last constant by $C_\tau$. For a heavy child with sibling proportion below $\tau<1/4$, use $W_s\le g_s+W_J$ and compare $Y_s$ to $Y_J$ as in the proof of (D13). Consequently

$$
\mathcal S\sum_{s=L,R} m_s
           \left[(1-r_s)W_s+g_s\right]|Y_s|^4\le C T_W+o(T).          \tag{C3}
$$

The errors here before taking limits are bounded by $C(C_\tau\nu+\tau^4)\mathcal S N_J$, by (D1).

Use the same upward path from a terminal $i$ as in the proof of (D5). Write $\mathcal E_i$ for the considered edges, so that $m_s\le(1+\sigma)m_i$ for each of their children $s$. Then

$$
\frac{\sigma}{1+\sigma}W_i(1-m_i/m_I)
      \le \sum_{\mathcal E_i}(1-r_s) W_i
      \le \sum_{\mathcal E_i}\big[(1-r_s)W_s+2g_s\big].
$$

Indeed $W_i\le W_s+\sum_{\text{edges strictly below}}g_{s'}$ on this path and $\sum_{\mathcal E_i}(1-r_s)\le2$. The sum of the coefficients on the right is bounded by a fixed constant. To check this it suffices to bound the sum of $g_s$. All but the last considered edge have $r_s\ge(1+\sigma)^{-1}$, so the sum of negative jumps on these edges is at most $C\nu\sum(1-r_s)$ by (D6). The last one costs at most one. The sum of positive jumps is at most one plus the sum of negative jumps by telescoping.

Multiply by $m_i|f_i|^4$, use the same off-path estimate

$$
m_i |f_i|^4\lesssim m_s|Y_s|^4
                               +\sigma^3\sum_O m_O|Y_O|^4
$$

and charge each considered edge and off-path sibling to the unique possible terminal as in the last paragraph of [ap-dyadic.md](ap-dyadic.md). The coefficient sum just proved allows the same bound on the off-path cost. Thus (C3) and (D1) give $C\sigma^{-1}(C T_W+o(T))+C\sigma^2T$, proving (C1).

In the setting of [ap-low.md](../partitions/ap-low.md), with $H_i$ its symbolic angular weight, this yields

$$
\lim_{\gamma\downarrow0}\sup_{\rm arrays}
      \sum_{I,i}\mathcal A\,m_i(1-p_i)
                              1_{\{H_i\le\gamma\}} S_i=0.          \tag{C4}
$$

Indeed choose the error tolerance first, then a sufficiently small fixed $a>0$, and send $\delta=\gamma$ to zero. The weighted source sum vanishes by (L4), the total unweighted deficit stays bounded, and $W_i\ge 2^{-a}$ on the event. This argument is complementary to (L5), where it was the parent weight that was small. In particular, one cannot simply drop the positive power of $p_i$ in (L5) while keeping the event defined by the parent.
