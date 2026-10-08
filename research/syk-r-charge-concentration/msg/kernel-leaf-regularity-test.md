# Kernel leaf regularity test

Date: 2026-10-06. Author: `/root/upstream_map/kernel_regularity`. Scope: actual odd forms on $3q$ variables. No new RC range is claimed. The cubic positive argument received a separate derivation from `/root/upstream_map/kernel_regularity/cubic_leaf`; that reviewer also checked the written counterexample and incidence count, with two scope clarifications incorporated below. The counterexample uses an independently reviewed upstream degree-three rank certificate plus one new exact lower-degree minor.

## Result

Write $E_j=\Lambda^jV$, $\dim V=3q$, and $K_C=\operatorname{Ann}^q(C)$. The proposed property is
\[
\tag{LR}
\text{For every }0\ne B\in K_C,\quad B:E_{q-1}\longrightarrow E_{2q-1}\text{ is injective.}
\]

* **Generic cubic case: proved.** Property (LR) holds on a nonempty Zariski-open subset of all nine-variable cubics.
* **Deduction from only the two listed hypotheses: false.** There is an actual cubic $C$ with globally maximal degree-three rank and injective degree-two multiplication, for which (LR) fails.
* **General odd $q$: unresolved.** The counterexample does not disprove (LR) on a smaller generic open for higher $q$. A precise closed incidence and sufficient rank-stratum codimension condition are given below; their required non-dominance is additional information, not a consequence of ordinary generic lower injectivity.

## Generic cubic proof

Use the four affine-plane cubics
\[
\begin{aligned}
a&=e_{123}+e_{456}+e_{789},&b&=e_{147}+e_{258}+e_{369},\\
c&=e_{159}+e_{267}+e_{348},&d&=e_{168}+e_{249}+e_{357},
\end{aligned}
\]
and put $C=a+3b+11c+29d$, $S=\langle a,b,c,d\rangle$. The accepted [uniform action theorem](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/vinberg-uniform-quadratic-action.md), with its [independent review](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/vinberg-uniform-quadratic-action-independent-review.md), gives
\[
K_C=S,\qquad C:E_2\hookrightarrow E_5,
\]
and, for every nonzero $[B]\in S/\mathbf CC$,
\[
\ker(E_2\xrightarrow{\eta\mapsto[\eta B]}H_C^5)
=J_C:=\{\iota_vC:v\in V^*\}.
\]

Every nonzero $B\in S$ is concise: the nine contractions $\iota_{e_p^*}B$ have distinct characters $-p\in\mathbf F_3^2$, since every affine-line triple has character zero. Each contraction is nonzero. Indeed, any nonzero Cartan coefficient contributes the unique line of its parallel class through $p$, and its remaining pair cannot occur from a different line through $p$. Thus these nine contractions are linearly independent, so $\iota_vB=0$ implies $v=0$.

Suppose now $B\eta=0$ with $B\in S\setminus\{0\}$ and $\eta\in E_2$. For $B\in\mathbf CC$, injectivity of $C$ already gives $\eta=0$. Otherwise, the uniform action theorem yields $\eta=\iota_vC$. Differentiating the literal identity $CB=0$ by contraction gives
\[
(\iota_vC)B-C(\iota_vB)=0.
\]
The degree-two factor commutes with $B$, so $0=B\eta=C(\iota_vB)$. Injectivity of $C:E_2\to E_5$ gives $\iota_vB=0$, and conciseness gives $v=0$. This proves (LR) for this $C$ and, in fact, proves that every nonzero member of $S$ has injective degree-two multiplication.

For any odd $q$, the failure locus of (LR) is closed. Namely, set $W=E_q$ and consider
\[
\mathcal Z=\{(C,[B])\in W\times\mathbf P(W):CB=0,\ \operatorname{rank}(B:E_{q-1}\to E_{2q-1})<\dim E_{q-1}\}.
\]
The equations are bilinear incidence equations and maximal minors, so $\mathcal Z$ is closed. Projection to $W$ is proper because the other factor is projective; its image is therefore closed. Its complement is exactly the (LR) locus. The explicit cubic just proved makes this complement nonempty at $q=3$. No assumption that $\dim K_C$ is constant is needed for this openness argument.

## Actual counterexample to the stronger implication

The [nilpotent endpoint example](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/critical-endpoint-actual-nilpotent-operator-counterexample.md), with its [passing independent review](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/critical-endpoint-nilpotent-and-generic-nonclosure-independent-review.md), gives
\[
C=e_{123}+e_{456}+e_{178}+e_{249}+e_{367}+e_{258}+e_{169}+e_{359},
\]
with globally maximal rank
\[
\operatorname{rank}(C:E_3\to E_6)=80,
\]
and with
\[
0\ne B=-e_{125}-e_{279}+e_{567}\in K_C.
\]
This use of the degree-three rank is a previously reviewed source input, not a new re-audit. Its upper bound is the dense Cartan-family bound, and its lower bound is the recorded principal minor of determinant $4$.

The newly checked datum is
\[
\operatorname{rank}(C:E_2\to E_5)=36.
\]
In lexicographically ordered increasing subsets of $\{1,\ldots,9\}$, take all $36$ degree-two columns and the degree-five rows with zero-based indices
\[
\begin{gathered}
0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,17,18,21,22,23,24,\\
27,30,31,32,33,34,35,41,47,51,52,53,54,69.
\end{gathered}
\]
The resulting square minor has determinant exactly $2$. This proves injectivity over $\mathbf C$ and hence the full lower gap in degrees below three: any nonzero lower-degree annihilator extends by a suitable exterior monomial to a nonzero degree-two annihilator.

Nevertheless,
\[
B e_{27}=0,
\]
because every monomial of $B$ meets $\{2,7\}$. Thus (LR) fails. The [small certificate](../work/kernel_leaf_regularity_certificate.py) checks the determinant and the literal products $CB=0$, $Be_{27}=0$; run it with `uv run --with sympy python research/syk-r-charge-concentration/work/kernel_leaf_regularity_certificate.py` from the repository root.

Consequently global maximal degree-$q$ rank, the lower gap, and their square-zero consequence $K_CK_C=0$ do not themselves imply (LR). The example remains a special cubic and does not conflict with the nonempty generic open proved above.

## Precise remaining incidence

Let $A=\dim W$, let $\Omega_0$ be the intersection of the globally maximal degree-$q$ rank open and the degree-$(q-1)$ injection open, and set
\[
\Delta=\{[B]\in\mathbf P(W):\operatorname{Ann}^{q-1}(B)\ne0\}.
\]
The set $\Omega_0$ is nonempty by the accepted generic lower-gap theorem and irreducibility of the coefficient space.
The question is exactly whether the projection
\[
\mathcal J=\{(C,[B])\in\Omega_0\times\Delta:CB=0\}\longrightarrow\Omega_0
\]
is dominant. Because this is the restriction of the proper projection above, non-dominance proves generic (LR), while dominance means every $C$ in the full coefficient space fails (LR): the full bad image is closed and contains the dense open $\Omega_0$.

For each possible $s$, let $\Delta_s^{\mathrm{reach}}$ be the constructible locus of $[B]\in\Delta$ satisfying
\[
\dim\operatorname{Ann}^q(B)=s,\qquad
\operatorname{Ann}^q(B)\cap\Omega_0\ne\varnothing.
\]
Over each such $[B]$, the coefficient fiber is a nonempty open subset of the $s$-dimensional linear space $\operatorname{Ann}^q(B)$. After a finite locally closed stratification, therefore,
\[
\dim\mathcal J_s=\dim\Delta_s^{\mathrm{reach}}+s.
\]
In particular the sufficient test is
\[
\boxed{\operatorname{codim}_{\mathbf P(W)}\Delta_s^{\mathrm{reach}}\ge s
\quad\text{for every nonempty stratum}.}
\]
It forces $\dim\mathcal J_s\le A-1$ and hence non-dominance. Failure of this dimension test alone does not prove dominance; incidence components can still have proper images.

This is stronger than knowing that $\Delta$ is proper. For positive degree-$q$ rank jumps $j>0$, the accepted reachable-jump bound $\operatorname{codim}\ge j+1$, where $s=k+j$ and $k$ is the generic kernel dimension, also falls short by $k-1$ unless additional lower-gap information sharpens it. That upstream bound does not cover $j=0$. Ordinary generic injectivity controls a generic $B$ in the ambient coefficient space; the desired statement controls every nonzero $B$ in one correlated kernel leaf.

## Useful conditional bridge

The cubic proof has an exact all-$q$ formulation. If a lower-regular $C$ satisfies, for every $B\in K_C\setminus\mathbf CC$,
\[
\ker(E_{q-1}\to H_C^{2q-1},\ \eta\mapsto[\eta B])=J_C,
\qquad J_C=\{\iota_vC:v\in V^*\},
\]
and every nonzero $B\in K_C$ is concise, then (LR) follows by the same contraction identity. For odd $q$, the degree $q-1$ contraction has even parity, so the sign calculation is unchanged. These are sufficient extra hypotheses; neither is supplied uniformly in higher $q$ by the currently accepted lower-gap and maximal-rank statements.

## Coefficient action at the counterexample

The failure of literal leaf regularity does **not** threaten the original relative-product inequality at this special cubic. In fact every nonzero endpoint class has coefficient rank at least $21$, whereas $h=\dim H_C^3=3$.

Retain the displayed nilpotent $C$, and use its reviewed kernel basis
\[
\begin{aligned}
A_7&=-3e_{126}+e_{137}+e_{145}-2e_{235}-e_{479}-e_{569}+e_{578},\\
A_{13}&=-2e_{159}+e_{167}-e_{247}+e_{256}+e_{357},\\
A_{19}&=-e_{125}-e_{279}+e_{567}=B.
\end{aligned}
\]
Their classes form a basis of $H_C^3$. For $\alpha\in\langle A_7,A_{13},A_{19}\rangle$, coefficient rank is exactly
\[
\rho_C(\alpha)
=\dim\frac{\alpha E_2+CE_2}{CE_2}
=\operatorname{rank}[m_C\mid m_\alpha]-36.
\]
The products are automatically cycles because $C\alpha=0$, so this quotient computes the true cohomological action without an additional cocycle restriction. Exact rational elimination gives

| Form | Joint rank $\operatorname{rank}[m_C\mid m_\alpha]$ | Coefficient rank $\rho_C(\alpha)$ |
| --- | ---: | ---: |
| $A_7$ | 63 | 27 |
| $A_{13}$ | 62 | 26 |
| $A_{19}$ | 57 | 21 |

These three values control every endpoint class, not just three samples. Give $e_1,\ldots,e_9$ weights
\[
(10,19,-26,-17,28,-8,37,-44,1).
\]
Then $C$ has weight $3$, while $A_7,A_{13},A_{19}$ have respective weights $21,39,57$. The diagonal torus therefore preserves $CE_2$, and coefficient rank is unchanged along each torus orbit in the projective endpoint. Every nonzero $\alpha=xA_7+yA_{13}+zA_{19}$ specializes projectively to its lowest-weight nonzero basis summand as the torus parameter tends to zero. Rank cannot increase on specialization. Consequently
\[
\rho_C(\alpha)\ge\min\{27,26,21\}=21,
\]
and equality is attained at $[A_{19}]$. Thus the minimum rank on the entire $\mathbf P(H_C^3)$ is exactly $21$.

In particular $\rho_C(\alpha)+\dim P_\alpha\ge h$ holds trivially for every class, independently of the conormal product term. The stronger literal leaf regularity is a sufficient structural route whose failure here leaves the intended relative-product conclusion intact.

The [action-rank certificate](../work/kernel_leaf_coefficient_rank.py) reconstructs the three joint matrices over $\mathbf Q$, verifies their homogeneous weights, and checks the displayed ranks. It imports the earlier literal wedge helper and uses the previously certified $\operatorname{rank}m_C=36$; it does not rerun the global degree-three rank computation. Run `uv run --with sympy python research/syk-r-charge-concentration/work/kernel_leaf_coefficient_rank.py` from the repository root.

The separate reviewer `/root/upstream_map/kernel_regularity/cubic_leaf` checked the torus conjugacy, projective specialization, coverage of all endpoint classes, and the resulting global minimum argument. That review takes the three exact joint ranks from the supplied computation and did not repeat their elimination.
