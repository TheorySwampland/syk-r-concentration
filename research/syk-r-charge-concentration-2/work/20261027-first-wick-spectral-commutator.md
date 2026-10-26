# Spectral reduction of an actual first Wick commutator

Date: 2026-10-27. Author: Lacia research team.

Status: an exact spectral linearization of the actual inverse-Lefschetz commutator, awaiting independent review. A generic middle-degree quotient $L_\omega^{-1}L_a$ is semisimple but has only $q$ distinct eigenvalues, each of Catalan multiplicity. This gives a concrete correlated block form for each split-core Schur summand. It does not prove small corank for one actual sum.

The [unit entry](../ENTRY.md) was reread in full. This continues the [split-core Schur reduction](20261027-critical-split-core-schur.md) and the accepted [primitive common-radical theorem](20261027-first-wick-primitive-commutator.md), without reviewing their proofs. No finite instance, enumeration, or numerical rank computation is used.

## Actual middle Lefschetz quotient

Let $q=2m+1\ge5$, let $\dim B=2q$, and put
\[
E=\Lambda^{q-1}B,\qquad
N=\dim E=\binom{2q}{q-1},
\qquad
C_q=\frac1q\binom{2q}{q-1}
=\frac1{q+1}\binom{2q}{q}.
\tag{1}
\]
Thus $C_q$ is the $q$th Catalan number.

Fix a symplectic two-form $\omega$. For any actual two-form $a$, define
\[
T_a=L_\omega^{-1}L_a:E\longrightarrow E.
\tag{2}
\]
The inverse is the ordinary inverse of the middle Lefschetz isomorphism $L_\omega:E\to\Lambda^{q+1}B$. Relative to the nondegenerate symmetric pairing
\[
Q_\omega(u,v)=\operatorname{top}_B(u\,\omega v),
\tag{3}
\]
the operator $T_a$ is self-adjoint:
\[
Q_\omega(u,T_av)=\operatorname{top}_B(uav)
=Q_\omega(T_au,v).
\]

The actual Schur summand becomes
\[
S_\omega(a,b)=L_\omega[T_a,T_b].
\tag{4}
\]
This is an identity of the original body multiplication maps. In particular its alternating pairing is $Q_\omega(u,[T_a,T_b]v)$.

## Determinant identity

Fix the volume convention used for the Pfaffian of a two-form. For every actual two-form $\alpha$,
\[
\boxed{\qquad
\frac{\det L_\alpha}{\det L_\omega}
=
\left(\frac{\operatorname{Pf}(\alpha)}
{\operatorname{Pf}(\omega)}\right)^{C_q}.
\qquad}
\tag{5}
\]
Here the determinants are taken between the same fixed bases of $\Lambda^{q-1}B$ and $\Lambda^{q+1}B$.

To prove (5), first take $\alpha=g\omega$ with $g\in\operatorname{GL}(B)$. Equivariance gives
\[
L_{g\omega}
=(\Lambda^{q+1}g)L_\omega(\Lambda^{q-1}g)^{-1}.
\]
Using $\det(\Lambda^k g)=(\det g)^{\binom{2q-1}{k-1}}$, the determinant multiplier is
\[
(\det g)^{
\binom{2q-1}{q}-\binom{2q-1}{q-2}}
=(\det g)^{C_q}.
\]
The Pfaffian multiplier is $\det g$. This proves (5) on the open set of symplectic forms, and polynomial continuation proves it for all $\alpha$.

Consequently
\[
\boxed{\qquad
\det(zI-T_a)
=
\left(
\frac{\operatorname{Pf}(z\omega-a)}
{\operatorname{Pf}(\omega)}
\right)^{C_q}.
\qquad}
\tag{6}
\]
Thus the exterior operator has the roots of the ordinary symplectic pencil, but with large and fixed multiplicities.

## Complete eigenspace at a generic pencil

On the nonempty open where the pencil has $q$ distinct roots, choose symplectic coordinates with
\[
\omega=\sum_{j=1}^q x_jy_j,
\qquad
a=\sum_{j=1}^q\lambda_jx_jy_j,
\qquad
\lambda_i\ne\lambda_j\quad(i\ne j).
\tag{7}
\]
For each $j$, let
\[
Z_j=\operatorname{span}(x_j,y_j),
\qquad
W_j=\bigoplus_{k\ne j}\operatorname{span}(x_k,y_k),
\]
and write
\[
\alpha_j=a-\lambda_j\omega.
\]
The form $\alpha_j$ is zero on $Z_j$ and symplectic on the $2q-2$ dimensional space $W_j$.

The $\lambda_j$ eigenspace of $T_a$ is
\[
F_j=\ker L_{\alpha_j}|_E.
\]
Decompose the source by its degree in $Z_j$:
\[
E=
\Lambda^{q-1}W_j
\oplus\bigl(Z_j\otimes\Lambda^{q-2}W_j\bigr)
\oplus\bigl(\Lambda^2Z_j\otimes\Lambda^{q-3}W_j\bigr).
\]
On the last two summands, multiplication by $\alpha_j$ is injective: in the middle summand it is the middle Lefschetz isomorphism for $W_j$, and in the last summand it is below that degree. On the first summand, its kernel is the middle primitive exterior power. Hence
\[
\boxed{\qquad
F_j=P_{\alpha_j}^{q-1}(W_j)
\subset\Lambda^{q-1}W_j,
\qquad
\dim F_j
=\binom{2q-2}{q-1}-\binom{2q-2}{q-3}
=C_q.
\qquad}
\tag{8}
\]

Equation (6) says that the algebraic multiplicity of $\lambda_j$ is also $C_q$. Therefore every eigenvalue is semisimple, and
\[
\boxed{\qquad
E=\bigoplus_{j=1}^qF_j,\qquad
T_a|_{F_j}=\lambda_jI_{F_j}.
\qquad}
\tag{9}
\]
The summands are pairwise orthogonal for $Q_\omega$. Each restricted pairing is nondegenerate because $Q_\omega$ is nondegenerate on their direct sum.

In particular, a generic actual $T_a$ does not have simple spectrum on the large exterior space. Its eigenvalue multiplicity is the Catalan number $C_q$ for every eigenvalue.

## Correlated block form

Let $\Pi_j$ be the spectral projector onto $F_j$:
\[
\Pi_j=\prod_{k\ne j}
\frac{T_a-\lambda_kI}{\lambda_j-\lambda_k}.
\]
For another actual two-form $b$, put
\[
B_{ij}(b)=\Pi_iT_b|_{F_j}:F_j\longrightarrow F_i.
\]
Then the complete commutator has blocks
\[
\boxed{\qquad
[T_a,T_b]_{ij}
=(\lambda_i-\lambda_j)B_{ij}(b),
\qquad
[T_a,T_b]_{ii}=0.
\qquad}
\tag{10}
\]
Thus (4) is an exact $q$-partite alternating block operator. Every part has dimension $C_q$.

The blocks in (10) are linear functions of the same body two-form $b$. They are not independent $C_q$-by-$C_q$ matrices. Their adjoints are tied by the $Q_\omega$ self-adjointness of $T_b$, and they obey the additional relations forced by the already established common radical
\[
I_\omega=\omega\Lambda^{q-3}B.
\]
For example, every $u\in I_\omega$ satisfies
\[
\sum_{j=1}^q
(\lambda_i-\lambda_j)B_{ij}(b)\Pi_ju=0
\qquad\text{for every }i\text{ and every }b.
\tag{11}
\]
These relations use the entire source. Dropping them would replace the actual commutator by a different matrix family.

For the split core with distinct symplectic forms $\omega_i$, one may apply (7)–(10) to each summand
\[
S_{\omega_i}(a_i,b_i)
\]
separately. Their spectral decompositions need not coincide. The first-block problem remains the rank of the one actual sum on the image of the primitive quotient map $\Phi$ from the common-radical note.

## Remaining rank problem

The reduction identifies two concrete limitations on a simple commutator argument:

* Genericity of the body pencil gives only $q$ eigenvalues on $E$, each of multiplicity $C_q$.
* The off-diagonal blocks all arise from one actual two-form and retain the relations (11).

It is therefore insufficient to invoke the behavior of a commutator with a simple-spectrum matrix, or to fill the off-diagonal blocks independently. A small-corank witness requires rank control for these correlated blocks, followed by control of their sum across the distinct cores.

The separate [divisibility-vanishing result](20261027-distinct-core-divisibility-vanishing.md) addresses the common-kernel gate at lower body degree. The present note addresses the form of one actual restricted pairing. It establishes neither a generic maximal-rank theorem for that pairing nor a new critical witness.
