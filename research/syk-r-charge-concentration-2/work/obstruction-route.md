# Obstruction route

Date: 2026-10-20.

This route began independently of the previous unit's calculations. It asks whether a universal parity constraint, representation restriction, or polynomial syzygy can force generic cohomology outside the RC window. No counterexample has been obtained.

## Parity constraint

Write \(m_C^p:\Lambda^p V\to\Lambda^{p+q}V\). Top-wedge pairing identifies the transpose of \(m_C^p\), up to a sign, with \(m_C^{N-p-q}\). Therefore a differential can itself be symmetric or alternating only when

\[
2p+q=N.
\]

Since \(q\) is odd, this requires odd \(N\). At that degree the bilinear form is

\[
B_C(x,y)=[C\wedge x\wedge y]_{\mathrm{vol}},
\qquad
B_C(y,x)=(-1)^p B_C(x,y).
\]

If \(p\) is odd, its rank is even. The affected cohomology degree is the endpoint \(p=(N-q)/2\), and its residue has zero Euler index. The elementary alternating-matrix obstruction therefore does not contradict RC.

There is a second parity constraint on cohomology itself. The top-wedge pairing descends to a perfect pairing

\[
H_C^p\times H_C^{N-p}\longrightarrow\mathbb C.
\]

For \(N=2p\) and odd \(p\), it is alternating, so \(h_C^p\) is even. The central RC index in this residue is automatically even: its central term \(\binom{2p}{p}\) is even, and every noncentral term occurs in an equal pair with the same alternating sign. Thus this constraint also agrees with RC.

The transpose calculation is also Proposition 2.2 of [Lundqvist–Nicklasson](https://arxiv.org/html/1803.03563v1#S2). The statements above include their short derivations to isolate precisely where a parity obstruction can occur.

## One-variable extension

Let \(W\) have odd dimension \(M\), let \(V=W\oplus\mathbb C e\), and write

\[
C=C_0+e\wedge A,\qquad
C_0\in\Lambda^qW,\quad A\in\Lambda^{q-1}W.
\]

Since \(q-1\) is even, multiplication by \(A\) commutes with multiplication by \(C_0\). Writing elements as \(x+e\wedge y\) gives

\[
d_C(x+e\wedge y)
=C_0\wedge x+e\wedge(A\wedge x-C_0\wedge y).
\]

The resulting mapping-cone sequence yields a short exact sequence of vector spaces

\[
0\longrightarrow
\operatorname{coker}\bigl(
A:H_{C_0}^{p-q}\to H_{C_0}^{p-1}
\bigr)
\longrightarrow H_C^p
\longrightarrow
\ker\bigl(
A:H_{C_0}^{p}\to H_{C_0}^{p+q-1}
\bigr)
\longrightarrow0.
\]

Suppose \(C_0\) already has closed-window support, and put \(\ell=(M-q)/2\). The only possibly nonzero cohomology below the even-dimensional window after extension is

\[
H_C^\ell
\cong
\ker\bigl(
A:H_{C_0}^{\ell}\to H_{C_0}^{\ell+q-1}
\bigr).
\]

The upper violation is its top-wedge dual. Consequently, one possible obstruction would be a forced failure of injectivity for this space of induced multiplication maps. Neither a common kernel nor a dimension or parity obstruction has been established.

This formulation distinguishes two potential outcomes. Finding one injective induced multiplication map proves the required even-dimensional extension. Proving that every such map is singular for every generic \(C_0\) would provide a genuine generic obstruction. A singular map for one structured \(C_0\) does not do so.

## Relative-invariant reduction

The previous-unit synthesis, communicated after the independent parity analysis, identifies \(N=3q+3,\ p=q+1\) as the first unresolved degree after the established uniform range. A sufficient route to that even-dimensional case is the stronger endpoint-vanishing statement in dimension

\[
M=3q+2,\qquad p=q+1.
\]

Here \(p\) is even. Put \(D=\binom Mp\), \(U=\Lambda^pW\), and fix volume forms. The zero-index residue consists of the four degrees

\[
1,\quad q+1,\quad 2q+1,\quad 3q+1.
\]

Its complex is

\[
0\longrightarrow W
\xrightarrow{J_C}U
\xrightarrow{B_C}U^*\otimes\det W
\xrightarrow{\pm J_C^t}W^*\otimes\det W
\longrightarrow0,
\]

where \(J_C(v)=C\wedge v\), and \(B_C\) is symmetric. Its radical contains \(\operatorname{im}J_C\).

On the open set where \(J_C\) is injective, \(B_C\) descends to a symmetric form on the quotient \(U/\operatorname{im}J_C\), of dimension \(D-M\). This quotient form is nondegenerate exactly when \(H_C^{q+1}=0\); top-wedge duality then also gives \(H_C^{2q+1}=0\).

There is a single polynomial testing this nondegeneracy. Let \(K_C=\bigwedge^M J_C\), whose coordinates are the maximal minors of \(J_C\) and have coefficient degree \(M\). The complementary-minor tensor of \(B_C\), of size \(D-M\), factors as

\[
\operatorname{Adj}_M(B_C)=F_q(C)\,K_C\otimes K_C,
\]

with the usual complementary-index signs and fixed volume identifications. To see the factorization, choose a basis whose first \(M\) vectors span \(\operatorname{im}J_C\). The first \(M\) rows and columns of \(B_C\) vanish. Its complementary-minor tensor then has only the one quotient determinant component. This argument also applies when that determinant vanishes.

Initially \(F_q\) is a regular function on the injective-\(J_C\) locus. Its possible complement consists of forms with a linear factor: \(J_C(v)=0\) for some nonzero \(v\) if and only if \(C=v\wedge C'\). The incidence variety gives the codimension bound

\[
\operatorname{codim}\{\operatorname{rank}J_C<M\}
\ge
\binom{M-1}{q}-(M-1)>1.
\]

A regular function outside a codimension-at-least-two subset of affine space extends polynomially. Thus \(F_q\) is a polynomial, possibly the zero polynomial.

Its coefficient degree and relative weight are

\[
\deg F_q=D-3M,
\qquad
F_q(gC)=
(\det g)^{\,q(D-3M)/M}F_q(C).
\]

The degree follows from the complementary minors, of degree \(D-M\), after dividing by the two degree-\(M\) kernel tensors. The character follows from equivariance; evaluating scalar \(g\) determines its exponent. The exponent is an integer because \(\gcd(M,q+1)=1\) and therefore \(M\mid\binom M{q+1}\).

There is no central-character inconsistency. Both the degree and the determinant weight are odd: writing \(p=q+1\) and \(M=3p-1\), the lowest nonzero binary digit of the even number \(p\) occurs in a position where \(M\) has a zero, so Lucas parity gives \(\binom Mp\) even. Since \(M\) is odd and divides \(D\), the claimed parity follows. Odd degree by itself is not an obstruction, as the known cubic case \(M=11\) already requires the nonzero odd-degree polynomial in the table below.

For the first two values,

\[
\begin{array}{c|c|c|c|c}
q&M&D&\deg F_q&\text{determinant weight}\\
\hline
3&11&330&297&81\\
5&17&12376&12325&3625
\end{array}
\]

This yields the precise equivalence

\[
F_q\not\equiv0
\quad\Longleftrightarrow\quad
\text{generic }H_C^{q+1}=0
\text{ in dimension }3q+2.
\]

In conjunction with established closed-window support at \(3q+2\), a nonzero \(F_q\) gives an RC witness at \(3q+3\) by adding an unused exterior generator. Conversely, \(F_q\equiv0\) only proves unavoidable endpoint cohomology in the odd dimension. It does **not** by itself disprove RC in either dimension: the odd endpoint is exempt, and a general extension \(C_0+eA\) can remove it.

## Generic stabilizer

[Garibaldi–Guralnick, Theorem 4.1, Table 4, and Corollary 4.4](https://arxiv.org/pdf/2105.09486) give a useful limitation on a symmetry-based obstruction. For odd \(q\ge5\) and \(N\ge3q+2\), the faithful representation

\[
SL_N/\mu_{\gcd(N,q)}
\curvearrowright
\Lambda^q\mathbb C^N
\]

has trivial generic stabilizer and closed generic orbit. Indeed, its dimension exceeds that of the group, and the characteristic-zero exterior-power exceptions in their table are the fourth exterior power in dimension eight and the third exterior power in dimension nine.

For \(M=3q+2\), the actual generic \(SL_M\)-stabilizer is trivial. Therefore determinant injects the generic \(GL_M\)-stabilizer into \(\mathbb C^\times\). Closed generic \(SL_M\)-orbits give a nonconstant homogeneous invariant that does not vanish at the chosen generic form. As a \(GL_M\) relative invariant, it forces the determinant of a stabilizing element to be a root of unity. Thus the generic \(GL_M\)-stabilizer is finite cyclic and contains the scalar subgroup \(\mu_q\).

This excludes a nonabelian stabilizer mechanism that would force cohomology to come in irreducible representations of dimension greater than one. It does not determine the cyclic stabilizer's order, establish the existence of an invariant of the particular character of \(F_q\), or prove \(F_q\ne0\). The centralizer mechanism behind exceptional low-dimensional trivector phenomena therefore does not directly extend to this unresolved endpoint.

## Status and gap

The parity calculation rules out the two immediate universal parity mechanisms as RC counterexamples.

The mapping-cone description and relative-invariant construction are complete algebraic reductions. They provide no proof that \(F_q\) is nonzero or identically zero for general \(q\), and no proof that an endpoint module forces singularity for all induced \((q-1)\)-form actions. The candidate invariant has very high degree, so proving merely that some invariant of its character exists would not establish that this particular invariant is nonzero.

The exploration has found no generic off-window syzygy. The next useful obstruction evidence would be either an explicit universal cycle outside the boundary with a proof that it remains nonzero over the coefficient fraction field, or a theorem that forces failure of the extension action for generic odd-dimensional input.
