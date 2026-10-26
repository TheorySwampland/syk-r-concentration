# Even-coefficient variation and the limiting radical plane

Date: 2026-10-27. Author: Lacia research team.

Status: a stronger actual plane incidence for the full quadratic-factor endpoint family, obtained by allowing its even coefficient to vary. The additional equations are not asserted for every radical plane of the special Schur slice. Their global height is still unknown.

The unit entry was reread in full. No exterior instance, enumeration, numerical rank calculation, or repeated review is used.

## Full family and special slice

Let

\[
p=2m+1,\qquad R=H\oplus\mathbb C z,
\qquad \dim H=3p+1=6m+4,
\]

with symplectic form \(\omega\) on \(H\). Put

\[
X=\Lambda^pH,\qquad Y=\Lambda^{p-1}H,
\qquad a_0=\omega^m.
\]

Consider the actual endpoint family

\[
\eta_{\alpha,\beta}=\omega(\beta+z\alpha),
\qquad (\alpha,\beta)\in Y\oplus X.
\tag{1}
\]

The source \(\Lambda^pR\) is \(X\oplus zY\). With the orientation having \(z\) first, its alternating form is

\[
\mathcal B_{\alpha,\beta}(u+za,v+zb)
=\int_H\omega\bigl(\alpha uv-a\beta v+b\beta u\bigr).
\tag{2}
\]

The vector \(\psi_{\alpha,\beta}=\beta+z\alpha\) is always in the kernel, because its exterior square is zero.

At \(\alpha=a_0\), use

\[
\Omega(u,v)=\int_H\omega^{m+1}uv,
\qquad
\Omega(J_a u,v)=\int_H\omega a uv.
\]

The form \(\Omega\) is nondegenerate, \(J_a\) is \(\Omega\)-self-adjoint, and \(J_{a_0}=I\). The Schur form is

\[
S_\beta(a,b)=\Omega(J_a\beta,J_b\beta).
\]

The exact kernel graph is

\[
\ker\mathcal B_{a_0,\beta}
=\{J_a\beta+za:a\in\ker S_\beta\}.
\tag{3}
\]

Thus the forced vector corresponds to \(a_0\).

## Two derivative equations

At a maximal-rank point of any alternating matrix family, its derivative vanishes on two kernel vectors. This follows by differentiating local kernel sections and using that the original matrix kills them.

For graph vectors \(J_a\beta+za\) and \(J_b\beta+zb\) at the special slice, varying the odd coefficient by \(\xi\in X\) gives

\[
\partial_\beta\mathcal B(\xi)
=-\Omega\bigl(\xi,[J_a,J_b]\beta\bigr).
\]

Consequently the odd-coefficient derivative condition is

\[
\boxed{[J_a,J_b]\beta=0.}
\tag{4}
\]

Varying the even coefficient by \(t\in Y\) instead gives

\[
\partial_\alpha\mathcal B(t)
=\int_H\omega t(J_a\beta)(J_b\beta).
\]

Perfect exterior pairing identifies its vanishing for every \(t\) with

\[
\boxed{\omega(J_a\beta)(J_b\beta)=0.}
\tag{5}
\]

These are additional actual quadratic coefficient equations. In operator form, define

\[
E_{a,b;t}=J_aJ_tJ_b-J_bJ_tJ_a.
\]

Then

\[
\int_H\omega t(J_a\beta)(J_b\beta)
=\frac12\Omega(\beta,E_{a,b;t}\beta).
\tag{6}
\]

Every operator and coefficient in (6) belongs to the original exterior family. At \(t=a_0\), it reduces to the commutator quadric, so that member of the enlarged pencil is redundant.

## Why the equations apply to a limiting plane

Let \(d\) denote the generic corank of the full family (1). It may be smaller than the generic corank of the special slice. Therefore one cannot impose (5) on every special-slice radical plane by simply differentiating in \(\alpha\).

Instead choose a sufficiently general direction \(t_0\in Y\) and use

\[
\alpha(\epsilon)=a_0+\epsilon t_0.
\]

The direction can be chosen so that \(\mathcal B_{\alpha(\epsilon),\beta}\) has the full-family generic rank for generic \((\epsilon,\beta)\) with \(\epsilon\ne0\). Indeed, a nonzero maximal minor of the full family stays a nonzero polynomial after substitution for a general direction; the union of lines through \(a_0\) covers \(Y\).

For generic \(\beta\), properness of the Grassmannian gives a limit

\[
L_0\subseteq\ker\mathcal B_{a_0,\beta},
\qquad \dim L_0=d,
\qquad \beta+za_0\in L_0.
\tag{7}
\]

For \(\epsilon\ne0\), all pairs in the kernel satisfy the derivative equations for every actual \(\alpha\)- and \(\beta\)-direction, because these points lie in the full-family maximal-rank open. Those equations are polynomial and pass to the limit. By (3), the subspace \(L_0\) corresponds to a \(d\)-dimensional subspace

\[
A_0\subseteq\ker S_\beta,
\qquad a_0\in A_0,
\]

and every pair \(a,b\in A_0\) satisfies both (4) and (5).

One can make the dimension statement uniformly by taking the closure of the kernel Grassmann bundle over \(\epsilon\ne0\) and then its special fiber. Properness ensures a dominant family over the generic \(\beta\)-space; equivalently, one may take a finite extension of its function field and a valuation centered at \(\epsilon=0\). Every limiting \(A_0/\mathbb C a_0\) contains a copy of

\[
\operatorname{Gr}(2,d-1),\qquad \dim=2d-6,
\]

when \(d\ge3\). Thus the enhanced actual two-plane incidence dominates coefficient space and has dimension at least \(\dim X+2d-6\).

## Intrinsic quotient-plane equation

Put \(V=Y/\mathbb C a_0\). For a two-plane \(U\subset V\), choose lifts \(a,b\). Define its enhanced coefficient fiber by

\[
Z_U^+=\left\{\beta:
\begin{array}{l}
a,b\in\ker S_\beta,\\
[J_a,J_b]\beta=0,\\
\omega(J_a\beta)(J_b\beta)=0
\end{array}
\right\}.
\tag{8}
\]

This fiber is independent of the lifts and the chosen basis. In fact, the scalar radical equations imply

\[
\omega\beta(J_a\beta)=\omega\beta(J_b\beta)=0.
\]

Replacing a lift by \(a+\lambda a_0\) changes its graph image by \(\lambda\beta\), so the product equation (5) changes only by terms already zero. A basis change scales the alternating pair equations by its determinant.

Let \(\mathcal A_\nu\subset\operatorname{Gr}(2,V)\) be a finite constructible stratification of the planes still eligible for (8). Suppose its dimension is \(t_\nu\), and every enhanced coefficient fiber on it has codimension at least \(h_\nu^+\). The limiting-plane argument gives

\[
\boxed{
2d-6\le\max_\nu(t_\nu-h_\nu^+)
\qquad(d\ge3).
}
\tag{9}
\]

In particular, the sufficient global target becomes

\[
\boxed{
t_\nu\le h_\nu^++1\quad\text{for every remaining stratum}
\quad\Longrightarrow\quad d\le3.
}
\tag{10}
\]

This bounds the generic corank of the full quadratic-factor endpoint family, even if the special slice itself has a larger corank.

## Retained coupled bound

The enhanced fiber is contained in the fiber used in the [coupled commutator incidence](symplectic-coupled-commutator-incidence.md). If \(U\not\subset Y_s/\mathbb C a_0\) and its actual commutator rank is \(\kappa\), that theorem therefore still gives

\[
h_U^+\ge F_s(\kappa)
=\kappa+\min\{T_s,\max(R_s-\kappa,0)\}.
\tag{11}
\]

The new equations may improve (11), but no strict improvement is asserted without a rank or height estimate for their restriction. One exact way to organize such an estimate is to restrict all actual scalar quadrics from (8), including (6), to \(\ker[J_a,J_b]\). If their span there has dimension \(k_U\) and minimum nonzero symmetric matrix rank \(r_U\), the quadric-height lemma gives

\[
h_U^+\ge\kappa+\min\{k_U,\lceil r_U/2\rceil\}.
\tag{12}
\]

Equation (12) concerns one actual restricted equation space; it does not assume independence between the old and new pencils.

The global stratum estimate needed in (10), or a sufficiently strong bound for the actual triple-operator pencil in (6), remains open. The gain here is the additional necessary product equation for limiting radical planes of the full family, with its scope separated from the special-slice radical.
