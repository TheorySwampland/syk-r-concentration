# Compact orbit positivity for the actual forced image

Date: 2026-10-27. Author: Lacia research team.

Status: a sufficient coefficient condition that eliminates the primitive image of every full forced solution, awaiting independent review. It does not eliminate the kernel of the primitive multiplication map, prove a one-coefficient injection for the normal map, or establish RC. The [unit entry](../ENTRY.md) was reread in full. The Markdown style skill was applied. No finite exterior instance, enumeration, or numerical rank calculation is used.

The coefficient condition is satisfied by every real primitive coefficient with exactly one singleton pair per monomial, allowing both singleton orientations. It is also satisfied by a larger real family described below. Unlike full gradient-annihilator vanishing, the conclusion retains the actual relation between the primitive vector and the same coefficient.

## Compact conjugation

Set

\[
q=2s+3\ge5,\qquad n=3s+3,\qquad
W=\bigoplus_{i=1}^n\langle e_i,f_i\rangle,
\qquad z_i=e_if_i,\qquad L=\sum_i z_i.
\]

Let \(\sigma\) be the antilinear multiplicative map determined by

\[
\sigma(e_i)=f_i,\qquad \sigma(f_i)=-e_i.
\tag{1}
\]

Thus \(\sigma L=L\), and \(\sigma^2=(-1)^k\) on \(\Lambda^kW\). Write

\[
P=P_L^{q+1}W,\qquad
J(p,p')=\operatorname{top}_W(L^{s-1}pp'),
\tag{2}
\]

where \(\operatorname{top}_W(z_1\cdots z_n)=1\). With the exterior monomial Hermitian metric for which the displayed Darboux basis is orthonormal,

\[
\boxed{\qquad
J(p,\sigma p)=(-1)^{s+2}(s-1)!\,\|p\|^2
\qquad(p\in P).
\qquad}
\tag{3}
\]

Indeed, the left side is a compact-symplectic-invariant Hermitian form on the irreducible primitive representation. It is a scalar multiple of the displayed norm. Evaluate it on \(e_1\cdots e_{q+1}\): interleaving its generators with \(f_1\cdots f_{q+1}\) gives the sign \((-1)^{(q+1)q/2}=(-1)^{s+2}\), and the complementary power of \(L\) contributes \((s-1)!\). This proves (3), including its nondegeneracy and definiteness up to one fixed sign.

For an even coefficient \(\alpha\in\Lambda^{q-1}W\) with \(\sigma\alpha=\alpha\), use the actual primitive multiplication maps

\[
\alpha u\equiv L^{s-1}C_\alpha(u)\pmod{L^s},\qquad
\beta w\equiv L^{s-1}C_\beta(w)\pmod{L^s},
\tag{4}
\]

for \(u\in\Lambda^{q-3}W\) and \(w\in\Lambda^{q-4}W\). Lefschetz decomposition commutes with \(\sigma\), so

\[
\sigma C_\alpha(u)=C_\alpha(\sigma u),\qquad
\sigma C_\beta(w)=C_{\sigma\beta}(\sigma w).
\tag{5}
\]

## Actual image theorem

Fix one symplectic irreducible coefficient summand

\[
\beta\in L^rP_L^{q-2r}W\subset\Lambda^qW.
\tag{6}
\]

Assume the compact conjugate belongs to the coefficient's infinitesimal orbit span:

\[
\boxed{\qquad
\sigma\beta\in\mathbb C\beta+
\operatorname{span}\{\rho(g)\beta:g\in\mathfrak{sp}(W)\}.
\qquad}
\tag{7}
\]

**Theorem.** If an actual primitive image

\[
p=C_\alpha(u)-C_\beta(w)\in P
\tag{8}
\]

satisfies

\[
\alpha p=0,\qquad
\beta\rho(g)p=0\quad(g\in\mathfrak{sp}(W)),
\tag{9}
\]

then \(p=0\).

The [single-summand Casimir lemma](primitive-coefficient-orbit-annihilator-20261027.md#casimir-consequence) applies to (6) and the second condition in (9). It gives

\[
\beta p=0,\qquad (\rho(g)\beta)p=0
\quad(g\in\mathfrak{sp}(W)).
\]

Consequently (7) implies \((\sigma\beta)p=0\). Equations (5) and (8) now yield

\[
\begin{aligned}
J(p,\sigma p)
&=J\bigl(p,C_\alpha(\sigma u)-C_{\sigma\beta}(\sigma w)\bigr)\\
&=\operatorname{top}_W\bigl[p\bigl(\alpha\sigma u-(\sigma\beta)\sigma w\bigr)\bigr]\\
&=0.
\end{aligned}
\tag{10}
\]

The middle equality uses \(L^sp=0\), which holds for a primitive vector of degree \(q+1\). Definiteness in (3) forces \(p=0\).

In particular, take the positive distinct-weight power coefficient

\[
A=\sum_i\lambda_i z_i,\qquad
\lambda_i>0\text{ pairwise distinct},\qquad
\alpha=A^{s+1}.
\tag{11}
\]

The [full power-radical theorem](20261027-full-power-primitive-radical.md#full-primitive-radical) gives

\[
K_\alpha=P\cap\ker(A^s\wedge-),\qquad
p\in K_\alpha\Longrightarrow\alpha p=0.
\]

Thus every \(p\) in (8) that satisfies the full forced conditions

\[
p\in K_\alpha,\qquad
\beta\rho(\mathfrak{sp}(W))p=0
\tag{12}
\]

vanishes whenever (6)--(7) hold. On the fixed source \(\Lambda^{q-3}W/\mathbb CL^s\oplus\Lambda^{q-4}W\), this is the exact equality

\[
\boxed{\quad
\{(u,w):\text{the primitive image satisfies (12)}\}
=\ker\bigl[(u,w)\mapsto C_\alpha(u)-C_\beta(w)\bigr].
\quad}
\tag{13}
\]

No injectivity of the map on the right is asserted.

There is also a version that does not require the power specialization. Suppose \(\sigma\alpha=\alpha\) and

\[
\alpha\in L^tP_L^{q-1-2t}W,
\qquad
\alpha\rho(\mathfrak{sp}(W))p=0.
\tag{14}
\]

Then the same Casimir argument gives \(\alpha p=0\): the eigenvalue of this coefficient summand is strictly below that of \(P_L^{q+1}W\), and the Lie action is even, so the argument does not require an odd coefficient. Conditions (6)--(7) and the two orbit-annihilator equations for \(\alpha\) and \(\beta\) therefore imply \(p=0\) for the actual image (8). In particular, real primitive paired coefficients \(\alpha\in P_L^{q-1}W\) qualify. No constant-kernel or alignment assertion on this restricted even-coefficient family is made.

## Real one-singleton family

Define the infinitesimal symplectic rotation

\[
\mathsf J=\sum_i\bigl(f_i\partial_{e_i}-e_i\partial_{f_i}\bigr).
\tag{15}
\]

It satisfies \(\mathsf Je_i=f_i\), \(\mathsf Jf_i=-e_i\), and \(\mathsf Jz_i=0\). Choose real paired polynomials

\[
B_i,C_i\in(T_{[n]\setminus\{i\}})_{s+1},\qquad
T_I=\mathbb C[z_j:j\in I]/(z_j^2),
\]

and set

\[
\beta=\sum_i\bigl(e_iB_i+f_iC_i\bigr).
\tag{16}
\]

Every monomial has exactly one singleton pair. Directly from (1) and (15),

\[
\sigma\beta=\sum_i(f_iB_i-e_iC_i)=\mathsf J\beta.
\tag{17}
\]

If each paired polynomial is harmonic,

\[
\sum_{j\ne i}\partial_{z_j}B_i=0,
\qquad
\sum_{j\ne i}\partial_{z_j}C_i=0,
\tag{18}
\]

then \(\beta\in P_L^qW\). Here the symbols \(\partial_{z_j}\) mean Boolean lowering on the squarefree monomial basis. Equation (18) is precisely symplectic primitivity because the singleton prevents lowering the \(i\)th pair. Thus (6)--(7) hold with \(r=0\), and the actual image theorem applies to every coefficient (16) satisfying (18).

Both singleton orientations are allowed independently. The theorem does not assert balancedness or row-map injectivity anywhere in this family.

## Larger rotation family

Let ordinary real conjugation fix the basis \(e_i,f_i\). The compact conjugation is

\[
\sigma=\exp(\pi\mathsf J/2)\circ\text{ordinary conjugation}.
\tag{19}
\]

Hence any coefficient with real Darboux coordinates and

\[
\mathsf J^2\beta=-\beta
\tag{20}
\]

satisfies \(\sigma\beta=\mathsf J\beta\). Indeed, \(\mathsf J\) is diagonalizable, (20) restricts its eigenvalues to \(\pm i\), and \(\exp(\pi\mathsf J/2)=\mathsf J\) on those two eigenspaces. Intersecting this real family with any fixed summand (6) therefore gives further coefficients covered by the theorem.

For the eigenspace decomposition \(W=X_+\oplus X_-\), where \(\mathsf J\) has eigenvalues \(\pm i\), condition (20) says that the odd coefficient has only the two bidegrees

\[
(s+2,s+1),\qquad(s+1,s+2).
\tag{21}
\]

This larger family includes real combinations with many singleton pairs. For a fixed singleton set \(S\) of odd size \(2s+1\), the rotation-weight \(\pm1\) subspace of \(\bigotimes_{i\in S}\langle e_i,f_i\rangle\) has complex dimension \(2\binom{2s+1}{s}\). Thus the conjugation condition by itself does not restrict a high-singleton block to one orientation copy.

Primitivity still matters. In the high-singleton block with one full neutral pair, it restricts the coefficient multiplicity \((T_{S^c})_1\) to the sum-zero hyperplane. The existing [mixed constant detector](20261027-diagonal-mixed-constant-kernel.md#one-actual-coefficient) uses the full multiplicity space. Its proof cannot be transferred by dimension alone: after the primitive restriction, a paired transpose defect is only forced to be a scalar multiple of \(L_{S^c}^{s+1}\), rather than zero.

## Remaining kernel

The conclusion concerns the intersection with the actual image in (8). It does not prove

\[
K_\alpha\cap\operatorname{Ann}_{\Lambda W}(\iota_W\beta)^{q+1}=0
\]

on all of \(K_\alpha\), nor does it force \(w=0\) in the normal map \(Q_\beta=A^s\Pi C_\beta\). After (13), the remaining full forced solution must satisfy \(C_\alpha(u)=C_\beta(w)\), together with its retained constant and mixed equations. The power coefficient has a nonzero \(\ker C_\alpha\), so this remaining step is substantive.

An unrestricted constant-kernel rank open need not meet the constrained coefficient family (16) or (20). No generic continuation is claimed without a same-family witness or a separate fixed-source argument controlling that remaining kernel.
