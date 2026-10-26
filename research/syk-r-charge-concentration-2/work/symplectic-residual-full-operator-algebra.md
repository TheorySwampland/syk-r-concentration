# The full algebra of actual residual operators

Date: 2026-10-27. Author: Lacia research team.

Status: a uniform structural theorem about the actual exterior operators, awaiting independent review. They generate the full endomorphism algebra, and the radical common to all residual Schur forms is exactly the forced line. This does not bound the radical of a generic Schur form, whose vectors may move with the coefficient.

The unit entry was reread in full. No finite instance, enumeration, numerical rank calculation, or review of an unchanged result is used.

## Actual operator family

Let \(p=2m+1\ge3\), let \(H\) have dimension \(3p+1=6m+4\), and let \(\omega\in\Lambda^2H\) be symplectic. Set

\[
X=\Lambda^pH,
\qquad Y=\Lambda^{p-1}H,
\qquad a_0=\omega^m.
\]

The alternating form

\[
\Omega(u,v)=\int_H\omega^{m+1}uv
\]

is nondegenerate. For \(a\in Y\), define the actual operator \(J_a\) by

\[
\Omega(J_au,v)=\int_H\omega a u v.
\tag{1}
\]

Equivalently,

\[
J_a=(L_\omega^{m+1}|_X)^{-1}L_\omega L_a.
\]

In particular,

\[
J_{a_0}=I,
\qquad J_a^\dagger=J_a,
\tag{2}
\]

where \(\dagger\) denotes adjoint for the complex bilinear alternating form \(\Omega\), not a positive Hermitian adjoint. All operators continue to use the same fixed exterior multiplication and the same \(\omega\).

Let

\[
\mathscr A=\mathbb C\langle J_a:a\in Y\rangle
\subseteq\operatorname{End}_{\mathbb C}(X).
\]

**Theorem.** For every odd \(p\ge3\),

\[
\boxed{\mathscr A=\operatorname{End}_{\mathbb C}(X).}
\tag{3}
\]

The proof first identifies the common commutant directly from exterior multiplication, then proves semisimplicity using the actual symplectic decomposition.

## Scalar common commutant

**Lemma.** If \(M\in\operatorname{End}(X)\) commutes with every \(J_a\), then \(M\) is scalar.

**Proof.** Fix any nonzero decomposable form

\[
u=e_1\cdots e_p,
\qquad U=\operatorname{span}(e_1,\ldots,e_p).
\]

For every \(e\in U\) and every \(b\in\Lambda^{p-2}H\), the actual parameter \(a=eb\in Y\) has \(au=0\), and therefore \(J_a u=0\). Commutation gives \(J_a Mu=0\). By (1) and nondegeneracy of the full exterior pairing, this is equivalent to

\[
\omega e(Mu)b=0
\qquad\text{for every }b\in\Lambda^{p-2}H.
\tag{4}
\]

The form \(F=\omega e(Mu)\) has degree \(p+3\). Equation (4) implies \(F=0\). Indeed, products of degrees \(p-2\) and \(p\) span \(\Lambda^{2p-2}H\), the degree complementary to \(p+3\); wedging (4) with all degree-\(p\) forms and using the perfect exterior pairing proves the claim.

Thus \(L_\omega(eMu)=0\), where \(eMu\) has degree \(p+1\). The symplectic rank is \(h=(3p+1)/2\), and \(p+1<h\) for \(p>1\). Lefschetz injection in degree \(p+1\) gives

\[
e(Mu)=0\qquad(e\in U).
\]

The common exterior annihilator of all vectors in the \(p\)-plane \(U\), within degree \(p\), is the line \(\Lambda^pU\). Consequently

\[
Mu\in\mathbb Cu
\]

for every decomposable \(u\in\Lambda^pH\).

Choose a basis of \(H\). Every exterior basis monomial is therefore an eigenvector of \(M\). If two such monomials differ in one factor, their suitably signed sum is decomposable, so their eigenvalues agree. The graph of \(p\)-subsets connected by one-factor exchanges is connected. All eigenvalues are equal, proving that \(M\) is scalar. \(\square\)

This proof does not assume that \(M\) is invertible, semisimple, or adjoint-invariant. It uses the full actual parameter space \(Y\).

## Semisimplicity from the symplectic decomposition

Let \(G=\operatorname{Sp}(H,\omega)\). The exterior construction gives

\[
gJ_ag^{-1}=J_{ga},
\]

so \(G\) normalizes \(\mathscr A\). Equation (2) makes \(\mathscr A\) stable under the adjoint anti-involution \(\dagger\).

The \(G\)-module \(X\) has the multiplicity-free decomposition

\[
X=\bigoplus_{i=0}^{m}\omega^iP_H^{p-2i}.
\tag{5}
\]

These primitive representations are irreducible, pairwise inequivalent, and self-dual. The invariant form \(\Omega\) pairs distinct summands trivially. Its nondegeneracy on \(X\) therefore makes its restriction to every summand nondegenerate. It follows that every \(G\)-stable subspace of \(X\) is \(\Omega\)-nondegenerate: by complete reducibility and multiplicity-freeness, such a subspace is a sum of some of the summands in (5).

Let \(\mathscr R=\operatorname{Rad}(\mathscr A)\) be the Jacobson radical. Since \(\mathscr A\) is finite-dimensional, \(\mathscr R\) is a nilpotent two-sided ideal. Its intrinsic characterization makes it stable under both conjugation by \(G\) and \(\dagger\). Put

\[
W=\mathscr R X.
\]

This is a \(G\)-stable subspace and hence is \(\Omega\)-nondegenerate. Adjoint stability gives the exact identity

\[
W^\perp
=\{v\in X:rv=0\text{ for every }r\in\mathscr R\}
=\operatorname{Ann}_X(\mathscr R).
\tag{6}
\]

Therefore

\[
X=W\oplus\operatorname{Ann}_X(\mathscr R),
\qquad
\mathscr R W=\mathscr R X=W.
\]

If \(W\ne0\), iterating the last equality contradicts nilpotence of \(\mathscr R\). Thus \(W=0\). Since \(\mathscr A\) is an algebra of actual endomorphisms of \(X\), its action is faithful, and \(\mathscr R X=0\) implies \(\mathscr R=0\).

Hence \(\mathscr A\) is semisimple. Its action on \(X\) is completely reducible. If it were reducible, projection onto a proper direct summand would be a nonscalar element of its commutant, contradicting the preceding lemma. Thus \(\mathscr A\) acts irreducibly. Burnside's theorem over \(\mathbb C\) now gives (3).

The semisimplicity argument specifically uses (5) and nondegeneracy on each primitive summand. Closure under an indefinite adjoint alone would not justify it.

## The common Schur radical

For an actual coefficient \(\beta\in X\), retain the residual alternating form

\[
S_\beta(a,b)
=\Omega(J_a\beta,J_b\beta)
=\frac12\Omega\bigl(\beta,[J_a,J_b]\beta\bigr).
\tag{7}
\]

The actual parameter map \(a\mapsto J_a\) is injective. Indeed, if \(J_a=0\), then \(\omega a\) annihilates every product of two degree-\(p\) forms. Those products span \(\Lambda^{2p}H\), so perfect pairing gives \(\omega a=0\); Lefschetz injection in degree \(p-1\) then gives \(a=0\).

**Corollary.** The radical common to all coefficient values is exactly the forced line:

\[
\boxed{\bigcap_{\beta\in X}\ker S_\beta=\mathbb C\omega^m.}
\tag{8}
\]

**Proof.** If \(a\) lies in the left side, then for every \(b\in Y\) the quadratic polynomial \(\Omega(\beta,[J_a,J_b]\beta)\) vanishes identically. The commutator \([J_a,J_b]\) is \(\Omega\)-skew-adjoint, so its associated bilinear form is symmetric. Polarization and nondegeneracy of \(\Omega\) give \([J_a,J_b]=0\) for every \(b\). The scalar-commutant lemma therefore gives \(J_a=\lambda I\). By injectivity and \(J_{\omega^m}=I\), this means \(a=\lambda\omega^m\). The reverse inclusion follows directly from (7). \(\square\)

## Scope

The theorem rules out a common invariant decomposition and any additional coefficient-independent Schur-radical direction for the actual exterior family. It does not identify the radical at generic \(\beta\) with the intersection in (8). The former may contain vectors depending on \(\beta\), and generation of the full associative algebra does not by itself bound that moving radical. The endpoint nullity target remains open.
