# A Gram limit for the seven-carrier primitive block

Date: 2026-10-23. Author: Lacia research team. Status: obstruction to an equivariant weighted-Gram proof, awaiting independent review. This is not an obstruction to actual coefficient injection. The unit entry was reread in full; no finite exterior instance, enumeration, or numerical rank calculation was used.

Let

\[
R=H\oplus U,\qquad \dim H=6s,\quad \dim U=7,\quad
q=2s+3,\qquad J_0=P_H^{2s+4}.
\]

The [seven-carrier construction](seven-carrier-column-kernel.md) leaves exactly \(J_0\) as its common ambient kernel. A necessary next question is whether a generic actual \(\gamma\in\Lambda^qR\) acts injectively on \(J_0\).

The total coefficient, source, and target dimension ratios suggest an asymptotic Gram slope \(64/81<1\). That conclusion does not follow because the coefficient and target split into carrier blocks with different relative sizes. In fact every weighting that respects carrier degree and is equivariant on the body primitive blocks has a Gram slope bounded asymptotically below by \(640/379>1\).

## The carrier decomposition

Writing \(\gamma=\sum_A e_A\gamma_A\), a coefficient of carrier degree \(k\) has its body part in

\[
A_k=\Lambda^{2s+3-k}H.
\]

For a source \(u\in J_0\), its output belongs to carrier degree \(k\) and body degree \(4s+7-k\). Let

\[
a_k=\binom{6s}{2s+3-k},\qquad
c_k=\binom{6s}{2s-7+k},\qquad
d_k=\binom7k.
\tag{1}
\]

Thus the coefficient and target carrier blocks have dimensions \(d_ka_k\) and \(d_kc_k\), respectively. Binomial coefficients with invalid lower index are zero. Write

\[
\kappa=\dim J_0
=\binom{6s}{2s+4}-\binom{6s}{2s+2}
\tag{2}
\]

when \(s\ge4\); the primitive source is zero for \(s<4\).

These are blocks of one actual tensor

\[
T:\Lambda^qR\otimes J_0\longrightarrow\Lambda^{2q+1}R,
\qquad (\gamma,u)\longmapsto\gamma u.
\]

In particular the carrier degree of the output equals the carrier degree of its coefficient. Different carrier degrees cannot be treated as one irreducible coefficient or target slot.

## A necessary Gram inequality

Allow arbitrary positive rescalings of the coefficient and target primitive blocks that respect carrier degree and are equivariant under the compact symplectic group of \(H\), and normalize the source Gram operator to the identity. Since \(J_0\) is irreducible under this group, the contribution from carrier degree \(k\) to that source Gram is \(w_k I\), with

\[
w_k\ge0,\qquad \sum_{k=0}^7 w_k=1.
\]

Let \(u\) and \(v\) denote the operator norms of the resulting coefficient and target Gram operators. Equality of the three partial traces of the carrier-\(k\) tensor gives

\[
w_k\kappa
\le u\,d_ka_k,\qquad
w_k\kappa
\le v\,d_kc_k.
\tag{3}
\]

This remains necessary if some coefficient or target primitive summands are discarded: using their full dimensions in (3) only weakens the bound.

Put \(\theta=u+v\) and \(t=u/(u+v)\). Summing (3) gives the necessary inequality

\[
\boxed{\qquad
\theta\ge
\frac{\kappa}{
\displaystyle\max_{0\le t\le1}
\sum_{k=0}^7d_k\min\{t a_k,(1-t)c_k\}
}.
\qquad}
\tag{4}
\]

Thus a single source/total-coefficient ratio and a single source/total-target ratio cannot establish a slope below one unless they also respect the carrier capacities in (4).

## The asymptotic capacity

Put \(B=\binom{6s}{2s}\). For each fixed \(k\),

\[
\frac{a_k}{B}\longrightarrow2^{3-k},\qquad
\frac{c_k}{B}\longrightarrow2^{k-7},\qquad
\frac{\kappa}{B}\longrightarrow12.
\tag{5}
\]

The denominator of (4), divided by \(B\), therefore converges to

\[
\max_{0\le t\le1}\phi(t),\qquad
\phi(t)=
\sum_{k=0}^7\binom7k
\min\{t\,2^{3-k},(1-t)\,2^{k-7}\}.
\tag{6}
\]

Convergence of these maxima follows from uniform convergence of the finite sum of continuous functions on \([0,1]\).

The breakpoints are

\[
t_k=\frac{2^{2k-10}}{1+2^{2k-10}},
\]

in increasing order. The function \(\phi\) is concave. Immediately before \(t_4=1/5\), its slope is

\[
\sum_{k=4}^7\binom7k2^{3-k}
-\sum_{k=0}^3\binom7k2^{k-7}
=\frac{379}{16}-\frac{379}{128}>0.
\]

Immediately afterward, its slope is

\[
\sum_{k=5}^7\binom7k2^{3-k}
-\sum_{k=0}^4\binom7k2^{k-7}
=\frac{99}{16}-\frac{939}{128}
=-\frac{147}{128}<0.
\]

Hence its maximum is attained at \(t=1/5\), with

\[
\max\phi
=\frac15\frac{379}{16}
+\frac45\frac{379}{128}
=\frac{1137}{160}.
\tag{7}
\]

Combining (4)--(7),

\[
\boxed{\qquad
\liminf_{s\to\infty}\theta
\ge\frac{12}{1137/160}
=\frac{640}{379}>1.
\qquad}
\tag{8}
\]

For comparison, collapsing all carrier blocks before computing the two ratios would produce

\[
\frac{\kappa}{\sum_kd_ka_k}
+\frac{\kappa}{\sum_kd_kc_k}
\longrightarrow
\frac{12}{2187/16}+\frac{12}{2187/128}
=\frac{64}{81}<1.
\tag{9}
\]

Equations (8) and (9) identify precisely why that collapsed estimate is unavailable.

## Scope

The conclusion concerns the standard differentiated-rank-stratum argument whose sufficient criterion is the sum of coefficient and target Gram norms below one, with equivariant block weightings. It does not prove that the actual map \(\gamma:J_0\to\Lambda^{2q+1}R\) has a kernel for generic \(\gamma\).

A positive injection theorem would require additional structure beyond these carrier-wise Gram capacities, such as an actual coefficient construction or sharper information about the simultaneous exterior-rank strata. The independent boundary-primitive problem for the seven cohomology columns also remains separate.
