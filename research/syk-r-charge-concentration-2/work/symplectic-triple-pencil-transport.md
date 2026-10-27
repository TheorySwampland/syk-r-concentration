# Triple-pencil variation and principal-cycle transport

Date: 2026-10-27. Author: Lacia research team.

Status: exact structure and transport identities for the enhanced limiting-plane equations, awaiting independent review. The identities preserve the original equation space; no additional height gain or full-corank bound is asserted.

The unit entry was reread in full. No finite exterior instance, enumeration, numerical rank calculation, or review of an unchanged result is used.

## Actual setup

Use the notation of the [limiting-plane note](symplectic-even-coefficient-limiting-plane.md):

\[
p=2m+1,\quad \dim H=3p+1,\quad R=H\oplus\mathbb Cz,
\quad X=\Lambda^pH,\quad Y=\Lambda^{p-1}H,
\quad a_0=\omega^m.
\]

The actual operators satisfy

\[
D=\omega^{m+1}\wedge-:X\xrightarrow{\sim}\Lambda^{2p+1}H,
\qquad J_t=D^{-1}(\omega t\wedge-),
\]

\[
\Omega(u,v)=\int_H\omega^{m+1}uv,
\qquad J_t^\dagger=J_t,
\qquad J_{a_0}=I.
\]

Fix lifts \(a,b\) of an independent quotient plane in \(Y/\mathbb Ca_0\), and put

\[
A=J_a,\qquad B=J_b,\qquad C=[A,B],
\qquad K=\ker C,
\qquad \kappa=\operatorname{rank}C.
\]

For \(t\in Y\), write \(T=J_t\) and

\[
E_t=ATB-BTA.
\tag{1}
\]

All these are the original exterior operators. For a coefficient \(\beta\), set

\[
u=A\beta,\qquad v=B\beta.
\]

The enhanced fiber retains

\[
a,b\in\ker S_\beta,
\qquad C\beta=0,
\qquad \omega uv=0.
\tag{2}
\]

The last equation is equivalent to the actual triple-operator pencil

\[
\frac12\Omega(\beta,E_t\beta)=0
\qquad(t\in Y).
\tag{3}
\]

## Denominator variation

For an even coefficient \(\alpha\in Y\) with \(M=J_\alpha\) invertible, the actual denominator and operators are

\[
D_\alpha=DM=\omega\alpha\wedge-,
\qquad \Omega_\alpha(x,y)=\Omega(Mx,y),
\qquad J_t^{(\alpha)}=M^{-1}J_t.
\]

The commutator for the same two symbols is

\[
C^{(\alpha)}=[M^{-1}A,M^{-1}B].
\]

Its symmetric bilinear form, written relative to \(\Omega\), has operator

\[
F_\alpha=MC^{(\alpha)}
=AM^{-1}B-BM^{-1}A.
\tag{4}
\]

Thus \(\Omega(x,F_\alpha y)\) is symmetric, and \(\operatorname{rank}F_\alpha=\operatorname{rank}C^{(\alpha)}\).

At \(\alpha=a_0+\epsilon t\), one has \(M=I+\epsilon T\), and

\[
\boxed{F_{a_0+\epsilon t}=C-\epsilon E_t+O(\epsilon^2).}
\tag{5}
\]

Consequently, the restricted symmetric form \(\Omega(-,E_t-)\vert_K\) is exactly the first variation on the old kernel of the denominator-dependent commutator form. If this restricted form has rank \(r_t\), the commutator rank along this actual denominator curve is at least \(\kappa+r_t\) for generic small nonzero \(\epsilon\). This follows by taking a complement on which the symmetric form \(\Omega(-,C-)\) is nondegenerate and using its Schur complement.

In particular, if \(\kappa_{\max}\) is the maximum commutator rank obtained by varying the actual invertible denominator \(\alpha\), then

\[
r_t\le\kappa_{\max}-\kappa.
\tag{6}
\]

If \(a_0\) already has that maximum rank, every restricted first-variation form is zero. No converse is claimed: first-order vanishing need not prevent a higher-order rank increase.

## Forced parameter and coefficient quotients

There are three forced zero parameters in the restricted triple pencil:

\[
E_{a_0}=C,
\qquad E_a=AC+CA,
\qquad E_b=CB+BC.
\]

Since \(C\) is \(\Omega\)-skew-adjoint, each has zero bilinear restriction to \(K\). Thus the restricted pencil factors through

\[
Y/\operatorname{span}(a_0,a,b).
\tag{7}
\]

There is also a forced quotient on the coefficient side. Put

\[
U_0=\omega^mH\subset X.
\]

Every actual commutator kills \(U_0\). More generally, at an invertible denominator \(\alpha\),

\[
J_t^{(\alpha)}(\alpha\ell)=t\ell
\qquad(\ell\in H),
\]

so \(C^{(\alpha)}(\alpha H)=0\). Differentiating \(F_\alpha(\alpha\ell)=0\) at \(\alpha=a_0\) and using (5) gives the exact relation

\[
\boxed{E_t(\omega^m\ell)=C(t\ell).}
\tag{8}
\]

For every \(x\in K\), its pairing with the right side is zero. Hence \(U_0\) is in the radical of every restricted triple form. The genuine restricted equation space lives on

\[
\boxed{K/U_0,\qquad \dim(K/U_0)=\dim X-\kappa-\dim H.}
\tag{9}
\]

The old scalar radical quadrics also descend to this quotient, since their commutators kill \(U_0\) on all of \(X\).

Equivalently, the enhanced fiber is invariant under \(\beta\mapsto\beta+\omega^m\ell\). Indeed, the scalar Schur form and \(C\beta\) are unchanged, while

\[
\omega(u+a\ell)(v+b\ell)-\omega uv
=-\omega(av-bu)\ell=0
\]

on \(K\). Here \(D C\beta=\omega(av-bu)\). This verifies the coefficient quotient directly in the exterior algebra.

## Exact change of principal vector

Let \(P,Q,R_1\) be an operator basis of \(\operatorname{span}(I,A,B)\), with

\[
P=xI+yA+zB
\]

invertible. Let \(\Delta\ne0\) be the determinant of the coefficient matrix of \((P,Q,R_1)\) in the ordered basis \((I,A,B)\). The subscript on \(R_1\) distinguishes this operator from the exterior space \(R\).

The following identity holds without any condition on \(\beta\):

\[
\boxed{
QP^{-1}R_1-R_1P^{-1}Q
=\Delta P^{-1}CP^{-1}.
}
\tag{10}
\]

To verify it, first note

\[
\begin{aligned}
P^{-1}A-AP^{-1}&=zP^{-1}CP^{-1},\\
P^{-1}B-BP^{-1}&=-yP^{-1}CP^{-1},\\
AP^{-1}B-BP^{-1}A&=xP^{-1}CP^{-1}.
\end{aligned}
\]

The first two follow from the inverse-commutator identity. The third follows by inserting \(P=xI+yA+zB\) into the identity with one argument \(P\); the scalar case follows directly, or by continuity. Alternating bilinearity in \(Q,R_1\) gives (10).

Let \(\alpha,q,r\in\operatorname{span}(a_0,a,b)\) be the corresponding symbols. Equation (10) is the actual commutator form at denominator \(\alpha\), for the quotient plane represented by \(q,r\). Therefore

\[
\operatorname{rank}[J_q^{(\alpha)},J_r^{(\alpha)}]=\kappa,
\qquad
\ker[J_q^{(\alpha)},J_r^{(\alpha)}]=PK.
\tag{11}
\]

Changing the principal vector within the three-plane cannot improve its commutator-rank stratum: that rank is exactly invariant. It can nevertheless provide a convenient invertible principal symbol while preserving all incidence data.

## Transport of the complete enhanced system

For \(\beta\in K\), put \(\beta'=P\beta\). Since every commutator between two operators in \(\operatorname{span}(I,A,B)\) is a scalar multiple of \(C\),

\[
J_q^{(\alpha)}\beta'
=P^{-1}QP\beta=Q\beta,
\qquad
J_r^{(\alpha)}\beta'=R_1\beta.
\tag{12}
\]

Thus the new coefficient and its two graph images are obtained from \((\beta,u,v)\) by the same invertible three-by-three basis change. The three retained exterior product equations are

\[
\omega\beta u=0,
\qquad\omega\beta v=0,
\qquad\omega uv=0.
\tag{13}
\]

They transform by the exterior square of that basis change. In particular, their simultaneous vanishing is equivalent to

\[
\omega\beta'(Q\beta)=0,
\qquad\omega\beta'(R_1\beta)=0,
\qquad\omega(Q\beta)(R_1\beta)=0.
\]

The first two are the full scalar radical equations in the new denominator, and the third is its enhanced equation. Together with (11), this gives a linear isomorphism between the complete enhanced coefficient fibers, implemented by \(\beta\mapsto P\beta\).

This transport preserves their dimensions and codimensions. More precisely, on the respective commutator kernels, the full restricted scalar equation spaces are related by an invertible change of the three product pencils and a linear congruence of coefficient variables. Their span dimensions, minimum nonzero symmetric matrix ranks, and common-zero heights are therefore preserved. The forced coefficient quotient is also respected, since

\[
P(\omega^mH)=\alpha H.
\]

The entire old and new equation space is retained in this statement. The enhanced pencil alone can mix with the two scalar radical pencils under a change of principal vector.

## Cubic wedge-zero consequence

There is an additional exterior identity, already implied by the retained equations. Define

\[
\psi_0=\beta+za_0,
\qquad\psi_a=u+za,
\qquad\psi_b=v+zb.
\]

The graph identities and (2) are equivalent to

\[
\omega\psi_0\psi_a
=\omega\psi_0\psi_b
=\omega\psi_a\psi_b=0.
\tag{14}
\]

**Exterior lemma.** If three odd degree-\(p\) forms \(x,y,w\) satisfy \(\omega xy=\omega xw=\omega yw=0\), and \(\operatorname{rank}\omega>3p\), then \(xyw=0\).

**Proof.** Contract \(\omega xy=0\) by an arbitrary covector \(\xi\) and multiply by \(w\). The terms containing \(\omega\) vanish by the other two pair equations, leaving

\[
(\iota_\xi\omega)xyw=0.
\]

Thus the image of the symplectic map \(\omega^\sharp\) annihilates \(xyw\). A nonzero exterior form of degree \(3p\) has linear annihilator of dimension at most \(3p\): independent annihilating vectors must all divide it. The rank hypothesis forces \(xyw=0\). \(\square\)

Here \(\omega\) has rank \(3p+1\) on \(R\). Applying the lemma to (14) gives

\[
\boxed{\psi_0\psi_a\psi_b=0.}
\tag{15}
\]

Its two components are

\[
\boxed{
\beta uv=0,
\qquad a_0uv-\beta(av-bu)=0.
}
\tag{16}
\]

Since \(\omega uv=0\), the second equation reduces further to

\[
\boxed{\beta(av-bu)=0.}
\tag{17}
\]

The same lemma shows that any limiting full kernel satisfying pairwise \(\omega\)-product zero has ordinary cubic exterior product zero on every triple. Equations (15)–(17) are consequences, not additional independent equations whose heights may be added.

## Scope

The triple pencil is the first denominator variation of the actual commutator form. Its restricted parameter and coefficient quotients, its exact behavior under a principal-cycle change, and the retained cubic exterior identities are now explicit. In particular, a principal-cycle change transports the enhanced fiber but cannot move it into a better commutator-rank stratum.

A strict improvement in the enhanced fiber height still requires a rank or height estimate for the complete restricted scalar space on \(K/\omega^mH\). No vanishing from a Hamiltonian or associative Lie closure has been added, and no bounded endpoint corank is claimed.
