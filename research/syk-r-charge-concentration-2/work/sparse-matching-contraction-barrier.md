# Sparse contraction and coordinate replacement

Date: 2026-10-20. Author: Lacia research team.

Status: direct analytic calculation, not independently reviewed. The unit's `ENTRY.md` was read in full. This gives an exact sparse chain contraction for disjoint monomial coefficients and identifies a family in which cyclic inverse corrections are only a change of coordinates. It supplies no new RC parameter.

## Exact sparse contraction

Let \(q\ge3\) be odd, and split

\[
V=A_1\oplus\cdots\oplus A_m\oplus S,
\qquad \dim A_i=q,\quad \dim S=s.
\]

Choose oriented monomial volumes \(v_i\) of \(A_i\), and put

\[
d_0=\sum_{i=1}^m a_i\epsilon_{v_i},
\qquad
k_0=\sum_{i=1}^m a_i^{-1}\iota_{v_i^*},
\qquad a_i\ne0.
\]

Here \(\epsilon\) is left exterior multiplication, and contraction is normalized by \(\iota_{v_i^*}v_i=1\). Since the blocks are disjoint and \(q\) is odd, cross anticommutators vanish. Consequently

\[
d_0k_0+k_0d_0=\Delta=\sum_{i=1}^m\Pi_i,
\tag{1}
\]

where \(\Pi_i\) is the diagonal projection onto monomials having either zero or \(q\) occupied coordinates in \(A_i\). On a monomial \(e_X\), write

\[
\kappa(X)=\#\{i:X\cap A_i=\varnothing\text{ or }A_i\subset X\}.
\]

Then \(\Delta e_X=\kappa(X)e_X\). Both \(d_0\) and \(k_0\) preserve \(\kappa\). Let \(P\) project onto the span of monomials satisfying

\[
0<|X\cap A_i|<q\qquad\text{for every }i.
\]

Define \(h=k_0\Delta^{-1}\) on the complement of \(P\) and set \(hP=0\). The exact identities are

\[
d_0h+hd_0=1-P,\qquad h^2=0,\qquad Ph=hP=0.
\tag{2}
\]

Each column of \(h\) has at most \(m\) nonzero entries. Formula (2) is an actual chain contraction, with rational coefficients \(a_i^{-1}/\kappa(X)\), rather than an independently chosen inverse matrix.

In particular, \(P\) gives monomial representatives of the complete cohomology, with generating polynomial

\[
\sum_p h_{C_0}^p z^p
=\big((1+z)^q-1-z^q\big)^m(1+z)^s,
\qquad C_0=\sum_i a_i v_i.
\tag{3}
\]

This follows directly from (2): \(d_0P=Pd_0=0\), every closed vector outside \(P\) is exact, and a boundary has zero \(P\)-projection.

## Cyclic return need not terminate

The sparse contraction does not imply that \(h\delta\) is nilpotent for another actual \(q\)-form perturbation.

Take two blocks

\[
A=\mathbb Ca\oplus A',\qquad
B=\mathbb Cb\oplus B',
\qquad \dim A'=\dim B'=q-1,
\]

with volumes \(\alpha,\beta\) on \(A',B'\), respectively. Set

\[
C_0=a\alpha+b\beta,\qquad
D=xb\alpha+ya\beta,\qquad \delta=\epsilon_D.
\tag{4}
\]

On the span of \(a,b\), direct multiplication gives

\[
\delta(a)=-x\,d_0(b),\qquad
\delta(b)=-y\,d_0(a).
\]

The degree-one vectors have \(\kappa=1\), so \(hd_0\) is the identity there. Thus

\[
(h\delta)(a)=-xb,\qquad
(h\delta)(b)=-ya,\qquad
(h\delta)^2=xy\,1.
\tag{5}
\]

When \(xy\ne0\), arbitrarily high powers are nonzero. Moreover,

\[
(1+t h\delta)^{-1}
=\frac{1-t h\delta}{1-t^2xy}
\tag{6}
\]

on this two-dimensional subspace. The inverse is sparse and rational, but its formal expansion does not terminate.

The same calculation holds after wedging both vectors with any fixed spectator monomial. It can therefore occur in a balanced physical block. For example, at \((q,p,n)=(9,11,31)\), take two disjoint nine-dimensional blocks, thirteen spectator coordinates, and wedge \(a,b\) with a fixed degree-ten spectator monomial.

This is a failure of a proposed universal truncation mechanism, not a rank obstruction for a general coefficient.

## Coordinate replacement cannot improve the rank

The cyclic example belongs to a larger family with completely determined cohomology. Write

\[
A_i=\mathbb Ca_i\oplus A_i',
\qquad \alpha_i=\operatorname{vol}_{A_i'},
\]

and let \(M\) be any \(m\times m\) coefficient matrix. Define the actual homogeneous form

\[
C_M=\sum_{i=1}^m\alpha_i\ell_i,
\qquad
\ell_i=\sum_{j=1}^m M_{ij}a_j.
\tag{7}
\]

When \(M\) is invertible, the \(\ell_i\) form a basis of \(\operatorname{span}\{a_1,\ldots,a_m\}\). The subspaces

\[
\widetilde A_i=A_i'\oplus\mathbb C\ell_i
\]

are therefore a direct sum, each of dimension \(q\), and \(C_M\) is a sum of their disjoint volumes. Thus every invertible \(M\) is equivalent under a linear change of coordinates to \(C_0\), and its cohomology is exactly (3).

The invertible matrices form a dense open subset of the full \(M\)-space. Since every multiplication rank is constant there and rank cannot increase at a specialization, singular \(M\) cannot improve any of these ranks.

In the two-block example (4), the change of coordinates is

\[
a'=a+xb,\qquad b'=b+ya,
\qquad \det\begin{pmatrix}1&x\\y&1\end{pmatrix}=1-xy.
\]

The rational denominator in the inverse detects this coordinate degeneration. Its cyclic return gives no additional generic rank over the original disjoint-volume family.

At the nonic target, choose \(q=9,m=3,s=4,n=31\). Formula (3) gives

\[
h_{C_M}^{11}
=[z^{11}]\big((1+z)^9-1-z^9\big)^3(1+z)^4
=82\,556\,010
\tag{8}
\]

for every invertible \(M\). The cohomology polynomial starts in degree three, so the degree-two multiplication is injective and has image dimension \(\binom{31}{2}=465\). Consequently

\[
\dim\ker(C_M:\Lambda^{11}V\to\Lambda^{20}V)
=82\,556\,475.
\tag{9}
\]

Every singular \(M\) has at least this raw kernel dimension. Hence the entire coordinate-replacement family (7) is excluded from the current raw-kernel target \(919\).

## Scope

The exact contraction (2) is useful for constructing physical lifts and retaining coefficient dependence. Formula (5) rules out universal nilpotence of the ensuing return operator. The family (7) shows that cyclic returns can be pure coordinate effects even when their rational inverse is explicit.

These statements do not exclude general replacements involving several coordinates per block, arbitrary sparse coefficients, or bounded-component rational elimination. The separate [finite-color inverse lemma](finite-color-matching-inverse.md) gives a way to retain cycles inside exact small components; it is not based on a terminating geometric series.
