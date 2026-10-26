# Coupled scalar and commutator incidence

Date: 2026-10-27. Author: Lacia research team.

Status: an actual coefficient-codimension bound coupling the full scalar radical equations to a commutator-kernel condition, and a rank-stratum criterion sufficient for full corank at most three. The remaining global rank-stratum dimension estimate is not proved here.

The unit entry was reread in full. No finite exterior instance, enumeration, numerical rank calculation, or review of an unchanged result is used.

## Actual family

Retain

\[
p=2m+1,\quad X=\Lambda^pH,\quad Y=\Lambda^{2m}H,
\quad a_0=\omega^m,
\quad Y_s=\omega^{m-s}\Lambda^{2s}H,
\]

and the actual Schur form

\[
S_\beta(a,b)=\frac12\Omega\bigl(\beta,[J_a,J_b]\beta\bigr).
\]

Write the [higher-test constants](symplectic-higher-test-commutator-height.md) as

\[
T_s=\binom{6m+4}{2s}-1,
\qquad
R_s=\binom{2(m-s)}{m-s+1}
\left[\binom{2m+4}{m-s}-\binom{2m+4}{m-s-2}\right].
\]

For every \(a\notin Y_s\), the actual quadrics

\[
\beta\longmapsto S_\beta(a,t),\qquad t\in Y_s,
\]

span a \(T_s\)-dimensional space, every nonzero member of which has matrix rank at least \(2R_s\).

## Coupled coefficient bound

Fix \(a\notin Y_s\), an arbitrary symbol \(b\), and put

\[
C=[J_a,J_b],\qquad \kappa=\operatorname{rank}C.
\]

Define

\[
F_s(\kappa)
=\kappa+\min\bigl(T_s,\max(R_s-\kappa,0)\bigr).
\tag{1}
\]

**Theorem.** The actual coupled coefficient locus satisfies

\[
\boxed{
\operatorname{codim}_X
\{\beta:C\beta=0,\ a\in\ker S_\beta\}
\ge F_s(\kappa).
}
\tag{2}
\]

This adds scalar-equation height to the commutator rank. In particular, if
\(\kappa\le R_s-T_s\), the right side is \(\kappa+T_s\).

**Proof.** Let \(E=\ker C\), of codimension \(\kappa\). Restrict a symmetric bilinear form of rank \(r\) to a subspace of codimension \(\kappa\). Its rank decreases by at most \(2\kappa\): in a block matrix, the omitted rows and columns contribute at most \(2\kappa\) to total rank.

If \(\kappa<R_s\), every nonzero higher-test quadric therefore restricts to a form on \(E\) of rank at least

\[
2R_s-2\kappa>0.
\]

Consequently the restriction map on that \(T_s\)-dimensional actual quadric space remains injective. The quadric-height lemma gives common-zero codimension within \(E\) at least

\[
\min(T_s,R_s-\kappa).
\]

Adding the codimension \(\kappa\) of \(E\) proves (2). If \(\kappa\ge R_s\), the kernel condition alone gives codimension \(\kappa\), which is (1). \(\square\)

All restricted equations remain the original equations \(S_\beta(a,t)=0\), evaluated at the same coefficient \(\beta\). The argument never asserts \([J_a,J_t]\beta=0\) for an arbitrary test symbol \(t\).

## Application to a moving radical plane

Put

\[
V=Y/\mathbb C a_0,
\qquad V_s=Y_s/\mathbb C a_0.
\]

For a two-plane \(U\subset V\), choose independent lifts \(a,b\in Y\). The projective operator

\[
[C_U]=[[J_a,J_b]]
\]

is independent of the basis and the lifts. The [exact centralizer theorem](symplectic-same-level-centralizer.md) shows that it is nonzero for every \(U\). In particular, \(\kappa(U)=\operatorname{rank}C_U\) is well defined.

Take \(\beta\) in the maximal-rank open of the full actual family. Differentiating the form on two local radical sections gives

\[
U\subseteq\ker S_\beta/\mathbb C a_0
\quad\Longrightarrow\quad C_U\beta=0.
\tag{3}
\]

If \(U\not\subseteq V_s\), choose a lift \(a\in U\) outside \(Y_s\). The same radical-plane condition also gives all the scalar equations \(S_\beta(a,Y_s)=0\). Theorem (2) therefore applies to the coefficient fiber over this actual plane, giving codimension at least \(F_s(\kappa(U))\).

The test level may be chosen separately on different plane strata. Let \(\mathcal A_\nu\subseteq\operatorname{Gr}(2,V)\) be a finite constructible stratification of the plane family still capable of meeting the generic radical. Suppose that on each stratum:

* its dimension is \(t_\nu\);
* the actual commutator rank is the constant \(\kappa_\nu\);
* one has chosen \(s_\nu\) with \(U\not\subseteq V_{s_\nu}\) throughout that stratum.

The resulting radical-plane incidence has dimension at most

\[
\dim X+\max_\nu
\bigl(t_\nu-F_{s_\nu}(\kappa_\nu)\bigr).
\tag{4}
\]

Let \(d\) be the generic full corank. If \(d\ge3\), the two-plane family in its quotient radical is

\[
\operatorname{Gr}(2,d-1),
\qquad \dim\operatorname{Gr}(2,d-1)=2d-6.
\]

Over the maximal-rank coefficient open this is a Grassmann bundle, so (4) implies

\[
\boxed{
2d-6\le
\max_\nu\bigl(t_\nu-F_{s_\nu}(\kappa_\nu)\bigr).
}
\tag{5}
\]

In particular, a sufficient condition for the full target is

\[
\boxed{
t_\nu\le F_{s_\nu}(\kappa_\nu)+1
\quad\text{on every remaining plane stratum}
\quad\Longrightarrow\quad d\le3.
}
\tag{6}
\]

Known forbidden symbol families may be removed before forming these strata. For example, a plane containing a nonzero symbol of a border rank already excluded from the generic full radical cannot occur. Likewise, when a higher-test theorem gives \(\ker S_\beta\cap Y_s=\mathbb C a_0\), no radical plane can be contained in \(V_s\). These removals use generic coefficient opens already available for the actual family.

## Finite commutator projection

The centralizer theorem also gives a geometric normalization of the plane parameter. The linear commutator map on \(\Lambda^2V\) has no zero on the Plücker Grassmannian, so it induces a morphism

\[
\varphi:\operatorname{Gr}(2,V)
\longrightarrow\mathbb P(\mathfrak{sp}(X,\Omega)).
\]

Its pullback of \(\mathcal O(1)\) is the ample Plücker line bundle. Hence it has no positive-dimensional fiber: any projective curve in such a fiber would have degree zero for this ample bundle. A proper quasifinite morphism is finite. Therefore

\[
\boxed{\dim\mathcal A=\dim\varphi(\mathcal A)}
\tag{7}
\]

for every constructible plane stratum \(\mathcal A\). The rank-stratum dimensions in (5) may equivalently be measured on the actual commutator image. This does not bound those dimensions by itself, and injectivity of \(\varphi\) is not asserted.

## Remaining estimate

The coupled bound (2) uses more than a bare commutator-kernel incidence: it retains scalar equations imposed by a full radical symbol and proves how much codimension survives restriction to the commutator kernel. It therefore provides an adaptive target for the genuinely higher-symbol rank strata.

The exact dimensions of the remaining low- and intermediate-rank strata in the finite commutator image are not known. Neither (7) nor equation independence supplies those bounds. Thus (6) is a proved sufficient criterion for full corank at most three, but its global hypothesis remains open.
