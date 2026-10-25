# Rank-four body boundary at the alternating endpoint

Date: 2026-10-25. Author: Lacia research team.

Status: two structural results, awaiting independent review. The actual two-body carrier kernel lines obey a Pfaffian span constraint, so their perturbation coefficients cannot be replaced by an arbitrary alternating matrix. In contrast, a generic rank-four third body quadric removes the continuous common symmetry used in the rank-two obstruction once \(q\ge7\). Neither result establishes endpoint nullity at most two, or a new lower bound for the rank-four family.

The unit entry was reread in full before this continuation. No finite exterior instance, enumeration, numerical rank calculation, or review of a completed result is used.

## Setup

Let \(q\ge5\) be odd and set

\[
q=2s+1,\qquad h=q-2=2s-1,
\qquad R=H\oplus U,
\qquad \dim H=2h,\quad\dim U=q.
\]

For a generic pair of actual body bivectors, choose their common paired decomposition

\[
H=\bigoplus_{i=1}^h P_i,
\qquad x=\sum_i e_if_i,
\qquad y=\sum_i\lambda_i e_if_i,
\tag{1}
\]

with distinct \(\lambda_i\). Consider

\[
\eta_0\in(\mathbb C[x,y]\otimes\Lambda U)^q.
\]

Write its body-degree-two part as \(x\alpha+y\beta\), with \(\alpha,\beta\in\Lambda^{q-2}U\). A carrier volume identifies these with alternating forms \(A,B\) on \(U\). The carrier kernel line at the missing body plane \(i\) is

\[
\ell_i=\ker(A+\lambda_iB)
\tag{2}
\]

whenever the indicated alternating matrix has rank \(q-1\). The resulting literal two-body kernel sector is

\[
K=\bigoplus_{i=1}^h
\left(\bigotimes_{j\ne i}P_j\right)\otimes\ell_i.
\tag{3}
\]

## The carrier span constraint

**Proposition.** If the odd alternating pencil \(A+tB\) has generic rank \(q-1=2s\), then its kernel lines are contained in a fixed subspace of \(U\) of dimension at most \(s+1\). In particular,

\[
\dim\operatorname{span}(\ell_1,\ldots,\ell_h)\le s+1.
\tag{4}
\]

**Proof.** In a basis of \(U\), form the Pfaffian cofactor vector

\[
v(t)=\sum_{a=1}^{2s+1}(-1)^{a-1}
\operatorname{Pf}\!\left((A+tB)_{\widehat a,\widehat a}\right)u_a.
\tag{5}
\]

The Pfaffian expansion identity gives \((A+tB)v(t)=0\). Every coordinate in (5) has degree at most \(s\), so

\[
v(t)=v_0+t v_1+\cdots+t^s v_s.
\tag{6}
\]

At every parameter where the pencil has rank \(2s\), some maximal Pfaffian is nonzero. Thus \(v(t)\ne0\) there and spans the unique kernel line. All these lines lie in \(\operatorname{span}(v_0,\ldots,v_s)\), proving (4). A common polynomial factor in (5) can only lower the span bound. \(\square\)

For an actual carrier coefficient \(\theta\in\Lambda^{q-2}U\), let

\[
\Theta(u,v)=\int_U\theta uv,
\qquad R_{ij}=\Theta(v(\lambda_i),v(\lambda_j)).
\]

If \(C\) has columns \(v_0,\ldots,v_s\) and \(V\) is the evaluation matrix \(V_{a i}=\lambda_i^a\), \(0\le a\le s\), then

\[
\boxed{R=V^{\mathsf T}S V,
\qquad S=C^{\mathsf T}\Theta C\ \text{alternating}.}
\tag{7}
\]

Consequently

\[
\operatorname{rank}R
\le 2\left\lfloor\frac{s+1}{2}\right\rfloor
\le s+1.
\tag{8}
\]

Rescaling the individual generators of the lines \(\ell_i\) changes \(R\) by diagonal congruence and does not change this bound.

Thus the \(h=2s-1\) lines cannot be treated as independent when \(s>2\). In particular, an arbitrary alternating \(h\)-by-\(h\) matrix is not an allowed independent parameter for the two-body kernel sector. A matrix supported on one three-cycle and a matching of the remaining vertices has rank \(h-1=2s-2\) when all relevant weights are nonzero; this exceeds (8) for \(s\ge4\). Such a proposed uniform construction would violate the actual carrier-pencil constraint.

Independent carrier lines can be chosen if the body-degree-two carrier coefficients are independent for all paired planes. That enlarges the initial body algebra beyond \(\mathbb C[x,y]\), so it does not address the stated three-body family.

## What the constraint says about a third-form perturbation

Let \(z\in\Lambda^2H\) have rank at most four and consider a perturbation \(\delta=z\eta_1\), where \(\eta_1\) has degree \(q-2\). On the sector (3), only its body-degree-zero carrier coefficient \(\theta\in\Lambda^{q-2}U\) contributes to the endpoint pairing. With compatible volume conventions,

\[
B_\delta(p_i\ell_i,p_j'\ell_j)
=R_{ij}\int_H z\,p_i p_j'.
\tag{9}
\]

The diagonal block is zero. For distinct \(i,j\), the block uses the actual \(P_i\otimes P_j\) component of \(z\), together with the usual exterior pairings on all other planes. If

\[
z=a_1b_1+a_2b_2,
\]

that component is

\[
\sum_{r=1}^2
\left(a_{r,i}b_{r,j}-b_{r,i}a_{r,j}\right).
\tag{10}
\]

Equations (7), (9), and (10) retain both the carrier-pencil constraint and the rank-four body constraint. The scalar rank bound (8) by itself does not bound the rank of the full tensor-block matrix (9). No corank claim for (9) follows here.

Moreover, (9) is a restricted first-order pairing on a known subspace of \(\ker\eta_0\). Its radical is not automatically a literal kernel of multiplication by a perturbed coefficient, and no such inference is made.

## Generic rank-four symmetry collapse

**Proposition.** Fix a generic body pair \(x,y\) as in (1). If \(h\ge4\), a generic rank-four bivector \(z\in\Lambda^2H\) has

\[
\operatorname{Stab}_{\operatorname{GL}(H)}(x,y,z)=\{I_H,-I_H\}.
\tag{11}
\]

Thus for the present odd \(h=q-2\), the statement applies whenever \(q\ge7\). In particular, no positive-dimensional common body symmetry survives generically.

**Proof.** Distinct eigenvalues of the pencil imply that a transformation preserving both \(x\) and \(y\) preserves every \(P_i\). Hence their common stabilizer is

\[
G=\prod_{i=1}^h\operatorname{SL}(P_i).
\]

Write a rank-four \(z\) as the image of a nondegenerate bivector on a four-dimensional symplectic space \(W\) under an injective map

\[
F:W\hookrightarrow H,
\qquad F_i:W\longrightarrow P_i.
\]

On the generic set, each \(F_i\) is surjective and \(L_i:=\ker F_i\) is a symplectic two-plane in \(W\). An element \((g_i)\in G\) preserves \(z\) precisely when there is a symplectic transformation \(T\in\operatorname{Sp}(W)\) with

\[
g_iF_i=F_iT\quad\text{for all }i.
\]

Equivalently, \(T\) preserves every \(L_i\). Conversely, such a \(T\) induces determinant-one maps on the two-dimensional quotients \(W/L_i\), hence the required elements \(g_i\). Surjectivity of the \(F_i\) makes them unique.

It remains to compute the stabilizer of four generic symplectic two-planes in \(W\). Split

\[
W=L_1\oplus L_1^{\perp}.
\]

A transformation preserving \(L_1\) has the form \((g_1,g_2)\in\operatorname{SL}_2\times\operatorname{SL}_2\). On the open set where the other three planes are graphs of invertible maps \(T_2,T_3,T_4:L_1\to L_1^{\perp}\), preserving the second graph forces

\[
g_2=T_2g_1T_2^{-1}.
\]

Preserving the third and fourth graphs then says that \(g_1\) commutes with both

\[
T_2^{-1}T_3\quad\text{and}\quad T_2^{-1}T_4.
\]

Two generic two-by-two matrices have only scalar common centralizers: diagonalize the first with distinct eigenvalues, and take the second with both off-diagonal entries nonzero. A commuting diagonal matrix must then have equal diagonal entries. In \(\operatorname{SL}_2\), the remaining scalars are exactly \(\pm I\). The graph planes are symplectic on an open set, so this calculation applies generically.

The kernels \(L_i\) can be chosen as generic symplectic two-planes independently: choose the surjections \(F_i\) with those kernels, and their direct sum is generically injective. Therefore the preceding open stabilizer calculation applies to generic rank-four \(z\). Additional planes do not remove \(\pm I\), which already preserve every bivector. This proves (11). \(\square\)

## Remaining boundary

The [rank-two third-body obstruction](alternating-endpoint-rank-two-third-body-obstruction.md) relied on a common diagonal \(\operatorname{SL}_2\). Proposition (11) shows that this mechanism does not extend to a generic rank-four third body quadric for \(q\ge7\).

This symmetry escape is not a rank certificate. A successful forced-sector construction must still respect the evaluation form (7), use actual rank-four cross blocks (10), and control the full matrix (9). Even a favorable rank calculation on (9) would require additional work to imply the desired full endpoint bound.
