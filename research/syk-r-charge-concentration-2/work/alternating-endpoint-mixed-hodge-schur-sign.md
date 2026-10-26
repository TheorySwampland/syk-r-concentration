# Sign in the mixed Hodge Schur form

Date: 2026-10-27. Author: Lacia research team.

Status: an exact grading formula and an obstruction to a proposed positivity argument, awaiting independent review. Mixing the two adjacent Hodge types escapes the earlier half-band obstruction, but the central Schur form is an imaginary Hermitian pairing, not a positive norm. No full endpoint rank bound is proved.

The unit entry was reread in full. No finite exterior instance, enumeration, numerical rank calculation, or review of a completed result is used.

## Setup

Let \(q=2m+1\ge5\), and put

\[
R=W\oplus\mathbb Cz,
\qquad W=P\oplus Q,
\qquad\dim P=\dim Q=h=3m-1.
\]

Let \(\omega\) pair the two isotropic halves, and take the actual coefficient

\[
\eta=z\omega^m+\beta_++\beta_-,
\qquad
\beta_+\in\Lambda^{m+1}P\otimes\Lambda^mQ,
\qquad
\beta_-\in\Lambda^mP\otimes\Lambda^{m+1}Q.
\tag{1}
\]

Write \(L=\omega\wedge-\), \(A=\Lambda^{2m-2}W\), and

\[
T_\pm(a)=(L^m)^{-1}(\beta_\pm a).
\]

The inverse exists because \(L^m:\Lambda^{2m-1}W\to\Lambda^{4m-1}W\) is an isomorphism. The exact Schur form is

\[
S_\beta(a,b)=\int_W\omega^m
\bigl(T_+a+T_-a\bigr)
\bigl(T_+b+T_-b\bigr).
\tag{2}
\]

Its radical dimension equals the full endpoint nullity, as established in the [Hodge-band reduction](alternating-endpoint-hodge-band-obstruction.md). All maps here retain the same actual components \(\beta_+,\beta_-\).

## Three adjacent pairing bands

Put \(K=2m-2\) and

\[
A_a=\Lambda^aP\otimes\Lambda^{K-a}Q,
\qquad 0\le a\le K.
\]

The two maps have bidegrees

\[
T_+(A_a)\subseteq\Lambda^{a+1}P\otimes\Lambda^{K-a}Q,
\qquad
T_-(A_a)\subseteq\Lambda^aP\otimes\Lambda^{K-a+1}Q.
\tag{3}
\]

Counting the two degrees in (2) gives

| Contribution to \(S_\beta(A_a,A_c)\) | Necessary condition |
| --- | --- |
| \(T_+\) against \(T_+\) | \(a+c=K-1=2m-3\) |
| \(T_+\) against \(T_-\), or conversely | \(a+c=K=2m-2\) |
| \(T_-\) against \(T_-\) | \(a+c=K+1=2m-1\) |

Thus the Schur form has three adjacent anti-diagonals in the Hodge grading. Reversing the order of the target grading produces a block tridiagonal matrix. The entries on those bands remain quadratic expressions in the shared exterior coefficients; they are not independently selectable matrices.

## The real central component

For the proposed Hodge–Riemann argument, choose a compatible complex polarization with \(Q=\overline P\) and real positive Kähler form \(\omega\). Impose

\[
\beta_-=\overline{\beta_+}.
\]

Let \(A_0^{\mathbb R}\) denote the real subspace of the central type \((m-1,m-1)\). For \(a\in A_0^{\mathbb R}\), set

\[
u_a=T_+a\in\Lambda^{m,m-1}W.
\]

Since \(L^m\) and its inverse are real,

\[
T_-a=\overline{u_a}.
\tag{4}
\]

Define on \(\Lambda^{m,m-1}W\)

\[
K(u,v)=\int_W\omega^m u\overline v,
\qquad
H(u,v)=i(-1)^{m-1}K(u,v).
\tag{5}
\]

The degree of \(u\) is \(2m-1\), which is odd. Therefore

\[
K(v,u)=-\overline{K(u,v)},
\]

so \(H\) is Hermitian. The two same-sign terms in (2) vanish on the central type by (3). Equations (2), (4), and (5) give the exact real bilinear formula

\[
\begin{aligned}
S_\beta(a,b)
&=K(u_a,u_b)-K(u_b,u_a)\\
&=2\operatorname{Re}K(u_a,u_b)\\
&=\boxed{\,2(-1)^{m-1}\operatorname{Im}H(u_a,u_b)\,}.
\end{aligned}
\tag{6}
\]

In particular, the central restriction is a pullback of the imaginary part of a Hermitian form. It is not the associated norm or real symmetric metric.

## The Lefschetz sign

Decompose the target type into primitive pieces:

\[
\Lambda^{m,m-1}W
=\bigoplus_{j=0}^{m-1}
L^j P^{m-j,m-1-j}.
\tag{7}
\]

These summands are orthogonal for the form in (5). A primitive vector \(v\) in the \(j\)-th summand before multiplication by \(L^j\) has total degree \(2m-1-2j\). Its positive Hodge–Riemann form is, up to a positive normalization,

\[
H_j(v,w)=
i(-1)^{m-j-1}
\int_W\omega^{m+2j}v\overline w.
\]

Consequently

\[
\boxed{H(L^jv,L^jw)=(-1)^jH_j(v,w).}
\tag{8}
\]

Thus the Hermitian form relevant to (6) already has alternating signs across the primitive levels. An arbitrary actual \(T_+\)-image is not known to lie in a single level.

Even if one could force the image into the primitive level \(j=0\), positivity would still not prove nondegeneracy of (6). The imaginary part of a positive Hermitian form can vanish on an injectively embedded real subspace. For example, this happens on the standard real subspace of a positive Hermitian space of any dimension. The actual image must be controlled relative to the imaginary pairing, separately from injectivity and Hermitian positivity.

The Weil operator is the identity on type \((m-1,m-1)\). Hence it cannot convert (6) into a norm: for every real central \(a\),

\[
S_\beta(a,\mathcal C a)=S_\beta(a,a)=0,
\]

whereas a nonzero primitive \(u_a\) has \(H(u_a,u_a)>0\).

## Limitation

This identifies the exact failure of the suggested positivity shortcut. It does not prove that the actual central restriction is degenerate, and degeneracy of that restriction alone would not establish a full endpoint kernel because the adjacent bands in (3) can couple it to other source types.

The tensor identification \(\beta_+\in\operatorname{Hom}(\Lambda^mP,\Lambda^{m+1}P)\) is useful bookkeeping. It does not turn \(T_+\) into ordinary matrix composition: the actual operator still wedges with \(\beta_+\) and then applies the Lefschetz inverse. No Casimir, positive-norm, or independent-block replacement for that operator is established here.
