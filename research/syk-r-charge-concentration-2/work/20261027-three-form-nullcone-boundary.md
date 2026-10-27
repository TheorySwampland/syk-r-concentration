# The exterior three-form lies in the nullcone

Date: 2026-10-27. Author: Lacia research team.

Status: a global invariant-theory obstruction and an exclusion of reductive Cartan three-form models. The actual Pfaffian covariant is identified with its forced bidegree, but its nonvanishing and the generic contraction corank remain open.

The unit entry was reread in full. No finite exterior instance, enumeration, numerical rank calculation, or repeated review is used.

## Actual three-form

Let

\[
q=2s+3,\quad N=3q-3,\quad
X=\Lambda^{q-3}W,\quad B=\Lambda^qW,
\quad V=X\oplus B,
\]

and put \(c=\dim X\), \(b=\dim B\). The actual three-form is

\[
\tau((a,u),(a',u'),(a'',u''))
=\int_W(au'u''+a'u''u+a''uu').
\tag{1}
\]

Thus \(\tau\) lies entirely in \(X^*\otimes\Lambda^2B^*\). The central multiplication open makes \(b\) even, and the actual dimensions satisfy

\[
\frac bc=8+\frac{12}{q-2}>8.
\tag{2}
\]

## Nullcone theorem

Define the one-parameter subgroup of \(\operatorname{SL}(V)\)

\[
g(t)|_X=t^{-b}I_X,\qquad
g(t)|_B=t^cI_B.
\]

Its determinant is \(t^{-bc+cb}=1\). Under the usual contragredient action on three-forms, every term of (1) has the same weight:

\[
\boxed{g(t)\cdot\tau=t^{b-2c}\tau.}
\tag{3}
\]

By (2), \(b-2c>0\), so the limit as \(t\to0\) is zero. Consequently

\[
\boxed{0\in\overline{\operatorname{SL}(V)\cdot\tau}.}
\tag{4}
\]

In particular every homogeneous positive-degree scalar polynomial invariant of three-forms under \(\operatorname{SL}(V)\) vanishes at this actual \(\tau\). This follows directly from invariance and continuity along (3); it does not require a classification of three-form orbits.

Therefore a nonzero scalar invariant of the unrestricted three-form representation cannot be the desired certificate for this family. The obstruction concerns invariants of \(\tau\) alone. It does not force a covariant depending also on the contraction vector to vanish.

## Reductive Cartan model is excluded

The actual \(\tau\) has zero three-form radical, as established in the [full-pair transport theorem](20261027-full-pair-commuting-kernel-transport.md). It is also not linearly equivalent to the Cartan three-form of a reductive Lie algebra equipped with a nondegenerate invariant symmetric bilinear form.

Here is a direct explanation. A reductive Cartan three-form has its center in its radical, so a radical-free such model must be semisimple. For a complex semisimple Lie algebra, choose a compact real form and the positive metric given by minus its Killing form. In an orthonormal basis, the alternating structure tensor \(f\) of the Cartan three-form has scalar Gram operator in each slot:

\[
\sum_{j,k}f_{ijk}\overline{f_{\ell jk}}=\gamma\delta_{i\ell},
\qquad \gamma>0.
\tag{5}
\]

The same normalization can be made on every simple factor. Such a nonzero balanced tensor cannot degenerate to zero under \(\operatorname{SL}(V)\). Indeed, polar decomposition reduces the norm comparison to a positive Hermitian transformation. Diagonalize it unitarily, with logarithmic eigenvalues \(w_i\) satisfying \(\sum_iw_i=0\). The squared tensor norm is a positive sum of exponentials \(e^{-2(w_i+w_j+w_k)}\). Equation (5) makes the weighted mean of their exponents zero. Convexity therefore bounds the transformed norm below by the original positive norm. This holds for every special-linear transformation.

Thus semisimple Cartan three-forms are outside the nullcone, contradicting (4). The exclusion also holds for any choice of nondegenerate invariant symmetric form on a semisimple algebra, since it differs by invertible rescaling on its simple factors. No assertion about nonreductive quadratic Lie algebras is made.

## The actual odd-dimensional Pfaffian covariant

Suppose \(c\) is odd, so \(n_V=b+c\) is odd. Let

\[
M_x=\iota_x\tau,\qquad x=(D,\beta).
\]

The vector of signed maximal Pfaffians \(P(x)\) of the alternating matrix \(M_x\) has polynomial degree \((n_V-1)/2\). Since \(M_xx=0\), it satisfies

\[
P(x)=F(D,\beta)x
\tag{6}
\]

for a scalar polynomial \(F\), possibly identically zero. To justify the polynomial statement, on the locus of maximal possible rank the Pfaffian vector spans the kernel, hence is proportional to \(x\); if that locus is empty all its entries vanish. The polynomial identities \(x_iP_j-x_jP_i=0\) then imply divisibility by the coordinate vector over the polynomial ring.

In the \(X\oplus B\) blocks, \(M_x\) has zero \(X\)-\(X\) block, cross block linear in \(\beta\), and \(B\)-\(B\) block linear in \(D\). Counting the pairings in a Pfaffian with one \(X\) coordinate deleted gives the exact forced bidegree

\[
\boxed{
\deg_D F=\frac{b-c-1}{2},
\qquad \deg_\beta F=c-1.
}
\tag{7}
\]

Both degrees are nonnegative in the actual range. Thus the forced kernel factor in (6) does not create a negative-degree obstruction. Minimal generic contraction corank in this parity is equivalent to \(F\not\equiv0\). The nullcone statement does not decide this nonvanishing: \(F\) is a contraction covariant, not a scalar invariant of \(\tau\) alone.

When \(c\) is even, the contraction space has even dimension and its forced kernel already makes corank at least two. The size-\((n_V-2)\) Pfaffians form a bivector-valued covariant \(P_2(x)\) with \(x\wedge P_2(x)=0\). Nonvanishing of that covariant, rather than a scalar invariant of \(\tau\), detects the parity-minimal rank. No nonvanishing assertion is made here.

## Instability does not force excess corank

For every even-dimensional symplectic space \((B,\Omega)\) with \(\dim B>2\), the three-form

\[
\tau_0=e^*\wedge\Omega
\quad\text{on}\quad \mathbb Ce\oplus B
\]

has the same nullcone scaling as (3), with \(c=1\). Nevertheless, contraction by \(de+\beta\), for \(d\ne0\), has a nondegenerate \(B\)-block \(d\Omega\) and exactly the forced one-dimensional kernel. This is a uniform family, not a finite exterior-rank calculation.

Accordingly, (4) rules out scalar invariant and reductive Cartan certificates, but does not locate the actual exterior tensor in an excess-contraction-corank locus. The unresolved object is the actual Pfaffian covariant in (6), or its even-dimensional counterpart, with every exterior product in (1) retained.
