# Relative product investigation

Date: 2026-10-06. This report follows the first strategic map. No new generic RC dimension is claimed. No input source was modified and no commit was made by this investigation.

## Original target and corrected provenance

At $n=3q$, for an actual odd $q$-form $C$ with the lower gap and globally maximal degree-$q$ rank, put
\[
K=\operatorname{Ann}^q(C),\quad H=K/\mathbb CC,\quad h=\dim H,\quad
L=\operatorname{Ann}^{q+1}(C),\quad A=\Lambda^{q-1}V.
\]
For $0\ne[\alpha]\in H$, define
\[
D_\alpha=\{a\in A:a\alpha\in CA\},\qquad
\rho(\alpha)=\dim A-\dim D_\alpha,
\]
\[
\widetilde B_\alpha=L\cap\operatorname{Ann}^{q+1}(\alpha),\qquad
P_\alpha=(D_\alpha\widetilde B_\alpha+CE_q)/(CE_q).
\]
The desired sufficient relative-product inequality is
\[
\dim P_\alpha\ge h-\rho(\alpha).
\]
The exact tangent interpretation and ordinary density obstruction were already present in the upstream [fixed-endpoint note](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/fixed-endpoint-coefficient-rank-strata.md), with a [passing review](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/fixed-endpoint-coefficient-rank-strata-generator-gap-review.md). The initial map independently rediscovered the criterion; it should not be represented as a new theorem. Subtracting the whole boundary dimension from ambient product density was already known to lose too much.

The generic maximal-rank relative-product inequality remains unproved, and no actual counterexample satisfying its generic hypothesis was found. The new work below instead gives a sufficient replacement mechanism and tests precisely which hypotheses it needs.

## New finite-projection mechanism

The [complete source](../work/regular-kernel-cone.md), frozen at SHA-256 68acd07a73abf6a180175d5997b4143f23ca8102d5a52479db17028d68cbdd55, proves the following tensor statement.

Let $\mu:K\otimes A\to E$ be nonsingular over $\mathbb C$, meaning $\mu(k,a)\ne0$ whenever both inputs are nonzero. Fix $0\ne c\in K$, set $W=\mu(c,A)$, and define $f_\alpha:A\to E/W$ for $\alpha\in K/\mathbb Cc$. For $t=\dim A$ and $\rho<t$,
\[
\dim\{[\alpha]:\operatorname{rank}f_\alpha\le\rho\}\le\rho-1.
\]
The proof uses the finite linear projection of the Segre variety induced by $\mu$. The inverse image of $\mathbb P(W)$ has dimension $t-1$, while lifting a parameter stratum from $\mathbb P(K/\mathbb Cc)$ adds one dimension and its coefficient kernel adds $t-\rho-1$. This gives the bound, including the empty rank-zero case.

Consequently a generic $a\in A$ induces an injection
\[
K/\mathbb Cc\longrightarrow E/W.
\]
There is no restriction on $\dim K$ in this consequence: the rank-$t$ stratum contributes no nonzero coefficient kernel, so it needs no dimension bound. This improves the scope of the older coarse stratum test, which unnecessarily tested the full-rank stratum as well.

The exact principal application is:
\[
\boxed{\text{If every }0\ne\alpha\in\operatorname{Ann}^q(C)
\text{ is injective on }\Lambda^{q-1}V,\text{ then some }
C+za\text{ is GCW at }3q+1.}
\]
The proof retains the actual wedge tensor, the boundary quotient, the cone sequence, and duality. It needs no separate endpoint multiplicity bound. Complete kernel regularity itself is open in the full coefficient space by a two-projective-factor incidence; one witness would therefore establish generic regularity.

The tensor statement and its coefficient consequence received separate derivations and a focused independent check. The parent was asked to commission a fresh review of the complete frozen source and physical application. This report does not treat that whole-source review as already completed.

The mechanism bypasses the relative-product inequality rather than proving it at every point. A nonsingular bilinear tensor need not have a sufficiently small determinantal tangent space at a singular rank-stratum point. For example, polynomial multiplication with $K=\langle1,x,x^2\rangle$, $A=\langle1,x\rangle$, $c=x^2$, and $E=\mathbb C[x]_{\le3}$ gives, after quotienting by $cA$, the matrix
\[
f_{a+bx}=\begin{pmatrix}a&0\\b&a\end{pmatrix}.
\]
At $\alpha=x$, its rank is one and its kernel-to-cokernel derivative is zero, although $h-\rho=1$. Generic coefficient action is still injective. This abstract example only warns against upgrading the finite-projection theorem to the stronger pointwise product inequality; it is not a principal-form counterexample.

## Actual test of the regularity premise

The [kernel regularity report](kernel-leaf-regularity-test.md) supplies:

* A proof that the complete kernel-regularity premise holds for generic nine-variable cubics, using the accepted Cartan family and its uniform quadratic action.
* An actual cubic with globally maximal degree-three rank and the full lower gap for which complete kernel regularity fails:
  \[
  C=e_{123}+e_{456}+e_{178}+e_{249}+e_{367}+e_{258}+e_{169}+e_{359}.
  \]
  The reviewed upstream degree-three rank is $80$; a new degree-two minor has determinant $2$. Yet
  \[
  B=-e_{125}-e_{279}+e_{567}\in\operatorname{Ann}^3(C),
  \qquad Be_{27}=0.
  \]
  Thus global maximal rank plus the lower gap is insufficient to imply regularity on the entire such locus. This special example does not refute regularity on a smaller generic open.
* The exact remaining incidence criterion. If $\Delta_s^{\rm reach}$ is the projective locus of lower-noninjective forms $B$ with $\dim\operatorname{Ann}^q(B)=s$ and an annihilator containing a point in the common generic open, then
  \[
  \operatorname{codim}\Delta_s^{\rm reach}\ge s
  \]
  for every stratum is sufficient for generic regularity. The old reachable-jump estimate falls short by the generic endpoint dimension.

At $q=5$, the accepted strong15 witness already gives regularity trivially, because its degree-five kernel is the line $\mathbb CC$. The new missing generic regularity problem therefore starts at $q=7$.

A further exact diagnostic computes minimum coefficient rank $21$ over all endpoint classes of the special cubic above, while $h=3$. Thus the relative-product inequality is trivial on that entire example despite its failure of complete kernel regularity; see the follow-up certificate and addendum linked by the kernel regularity report.

## Nullcone test and a uniform excluded family

The suggested implication “lower noninjectivity implies $\operatorname{SL}_{3q}$-instability” is false for every odd $q\ge5$. The [new full source](../work/semistable-lower-kernel.md), accepted by its [whole-source independent review](semistable-lower-kernel-review.md), has final source SHA-256 7a4dc1abe9a2a272249e5f5d80601956862a4a9195a710337739ebe2bb8c06e8.

For $V=X_q\oplus Y_q\oplus Z_q$, the actual form
\[
B=\operatorname{vol}_X+\operatorname{vol}_Y+\operatorname{vol}_Z
\]
has a degree-$(q-1)$ annihilator meeting all three blocks. It is nevertheless semistable. Its contraction Gram is the identity, so every trace-zero Hermitian infinitesimal action has zero expectation on $B$. Convexity of $\|\exp(tH)B\|^2$ and polar decomposition give $\|gB\|^2\ge3$ for every $g\in\operatorname{SL}_{3q}(\mathbb C)$, excluding degeneration to zero.

The same source proves that this entire projective $\operatorname{GL}_{3q}$ orbit is absent from $\mathbb P\operatorname{Ann}^q(C)$ for generic $C$, with incidence-image codimension at least
\[
3\binom{2q}{q}-6q^2-6>0.
\]
The bounds are $600$ at $q=5$ and $9996$ at $q=7$. Thus the counterfamily invalidates a blanket nullcone filter but is itself harmless generically. Other semistable and unstable lower-noninjective strata remain uncontrolled.

## Additional direct product evidence

The [separate mechanism report](relative-product-mechanism-progress.md) contains two new analytic principal-form calculations and independent reviews:

* A monomial cubic admits an injective coefficient action while failing the relative-product inequality. It fails the generic lower-gap/maximal-rank assumptions, so it only shows that actual exterior origin and successful coefficient action do not make the inequality necessary.
* The relative-product inequality holds for every endpoint class of the three-volume cubic on nine variables. This form has the lower gap but not globally maximal degree-three rank. Some classes satisfy $\rho<h$, so the proof genuinely uses the product contribution rather than the trivial $\rho\ge h$ case. The method estimates conormal images separately in actual target blocks instead of subtracting the whole ambient boundary dimension.

Neither calculation is a generic higher-degree proof. They are retained because they test the proposed inequality against exact principal modules and identify an actual way that a refined product bound can work.

## Next precise question

The cleanest next test is whether the closed incidence
\[
\{(C,[B],[a]):CB=0,\ Ba=0\}
\]
fails to dominate the $C$-space for odd $q\ge7$, with $\deg B=q$ and $\deg a=q-1$. This would supply the regular-kernel premise and prove the entire first incoming-boundary layer by the finite-projection theorem. It remains a sufficient route, not an equivalence with universal RC; higher cohomological layers require an additional argument.

The original relative-product inequality is still available as a separate route, now with two concrete lower-gap models and an exact awareness of the overly strong pointwise tangent requirement. No part of this report proves or refutes full universal RC.
