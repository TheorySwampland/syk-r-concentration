# A cubic-septic product with a perfect quadratic pairing

Date: 2026-10-06. Author: Lacia (`generic_obstruction`). Status: analytic proof submitted for a fresh whole-source review. No modular probe, matrix-rank computation, or earlier certificate replay was used.

## Statement

Let \(X\) be a fourteen-dimensional complex vector space. There exist actual forms

\[
\Psi\in\Lambda^3X,\qquad \sigma\in\Lambda^7X
\]

such that

\[
\boxed{(\Psi\sigma)\wedge-:\Lambda^2X\longrightarrow\Lambda^{12}X
\text{ is an isomorphism}.}
\tag{1}
\]

Both spaces have dimension \(\binom{14}{2}=91\). More precisely, a fifth power of a nondegenerate symplectic bivector admits such a factorization:

\[
\Psi\sigma=\omega^5.
\tag{2}
\]

Consequently the pairs satisfying (1) form a nonempty Zariski-open subset of the full irreducible affine space \(\Lambda^3X\times\Lambda^7X\). This open can be intersected with any independently established nonempty coefficient opens for \(\Psi\) and \(\sigma\), including their separate generic concentration opens. The particular factorization (2) need not already satisfy a requested generic condition on \(\sigma\); the intersection argument takes place in the full pair space.

The proof uses the accepted all-dimensional cubic concentration theorem and ordinary symplectic Lefschetz decomposition. It does not itself establish the remaining auxiliary conditions or a new nonic RC range.

## Generic primitive cubic

For \(\Psi\in\Lambda^3X\), define

\[
c_\Psi:\Lambda^2X^*\longrightarrow X,
\qquad \pi\longmapsto\iota_\pi\Psi,
\]

where \(\iota_{\alpha\wedge\beta}=\iota_\beta\iota_\alpha\). Its dual map, under the usual exterior pairing, is

\[
c_\Psi^*:X^*\longrightarrow\Lambda^2X,
\qquad \ell\longmapsto\iota_\ell\Psi.
\tag{3}
\]

The sign in (3) is positive: moving the one contraction past the other two contributes two sign changes. Thus \(c_\Psi\) is surjective precisely when the latter contraction map is injective. We call such a cubic concise.

Choose a decomposition \(X=E\oplus F\) with bases \(e_1,\ldots,e_7\) and \(f_1,\ldots,f_7\). Set

\[
\pi_0=\sum_{i=1}^7e_i^*f_i^*,
\qquad
\Psi_0=e_{123}+e_{345}+e_{567}+f_{123}+f_{345}+f_{567}.
\tag{4}
\]

Here \(e_{ijk}=e_ie_je_k\), and likewise for \(f\). The two-form \(\pi_0\) is nondegenerate, and \(\iota_{\pi_0}\Psi_0=0\), because every monomial in \(\Psi_0\) uses only \(E\) or only \(F\).

The seven contractions of the \(E\)-part by its coordinate covectors are

\[
e_{23},\ -e_{13},\ e_{12}+e_{45},\ -e_{35},\
e_{34}+e_{67},\ -e_{57},\ e_{56}.
\]

They are independent by their distinct displayed coordinate coefficients. The analogous seven contractions in \(F\) are independent in the disjoint summand \(\Lambda^2F\). Therefore \(\Psi_0\) is concise and \(c_{\Psi_0}\) is surjective.

It follows that a nonempty open set of cubics admits a nondegenerate \(\pi\) with \(\iota_\pi\Psi=0\). Here is an explicit algebraic argument for that genericity statement. Choose fourteen columns of the matrix of \(c_{\Psi_0}\) giving an invertible minor, and use the corresponding decomposition

\[
\Lambda^2X^*=A\oplus B,\qquad \dim A=14.
\]

Write \(\pi_0=a_0+b_0\). On the open where \(c_\Psi|_A\) is invertible, define

\[
\pi(\Psi)=b_0-(c_\Psi|_A)^{-1}c_\Psi(b_0).
\tag{5}
\]

This rational section satisfies \(c_\Psi(\pi(\Psi))=0\) and \(\pi(\Psi_0)=\pi_0\). Nondegeneracy is the nonvanishing of the Pfaffian, so it holds on a nonempty further open containing \(\Psi_0\). This proves the claim without assuming that a fixed primitive subspace meets a generic cubic open.

Equivalently, the incidence \(\iota_\pi\Psi=0\) is smooth at (4) because its derivative in \(\pi\) is surjective, and its projection to the cubic space is dominant: every variation of \(\Psi\) is absorbed by a variation of \(\pi\). Formula (5) supplies the required local section directly.

## Cubic exactness produces the factor

The accepted [all-dimensional cubic theorem](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/output/cubic-concentration-all-dimensions.tex), Theorem 1, supplies a nonempty open of cubics on every dimension \(N\) with

\[
H_\Psi^d=0\qquad\text{if }|2d-N|>3,
\]

where

\[
H_\Psi^d=
\ker(\Psi\wedge-:\Lambda^dX\to\Lambda^{d+3}X)
\big/\operatorname{im}(\Psi\wedge-:\Lambda^{d-3}X\to\Lambda^dX).
\]

At \(N=14,d=10\), the numerical condition is \(|20-14|=6>3\). Intersect that accepted open with the nonempty open constructed in (5). Choose \(\Psi\) in the intersection and a nondegenerate \(\pi\) with \(\iota_\pi\Psi=0\).

Let \(\omega\in\Lambda^2X\) be the symplectic bivector paired with \(\pi\), normalized so that wedge multiplication \(L=\omega\wedge-\) and contraction \(\Lambda=\iota_\pi\) have the standard Lefschetz relation. For example, the displayed \(\pi_0\) is paired with \(\omega_0=\sum_i e_if_i\). The equation \(\Lambda\Psi=0\) means that \(\Psi\) is primitive of degree three. In symplectic dimension fourteen, primitive Lefschetz gives

\[
L^{7-3+1}\Psi=L^5\Psi=0.
\tag{6}
\]

Since \(\omega^5\) has even degree, (6) says \(\Psi\omega^5=0\). It is therefore a degree-ten cubic cycle. The vanishing of \(H_\Psi^{10}\) makes this cycle a boundary, so there is \(\sigma\in\Lambda^7X\) with

\[
\omega^5=\Psi\sigma.
\]

Finally, symplectic Lefschetz is exactly the isomorphism

\[
L^{7-2}=L^5:\Lambda^2X\xrightarrow{\sim}\Lambda^{12}X.
\tag{7}
\]

Equations (6) and (7) are different uses of the same symplectic power: it kills the primitive cubic and is invertible on the quadratic source. Together they prove (1)–(2).

Every nondegenerate alternating form over \(\mathbb C\) has a symplectic basis. A simultaneous linear change of variables therefore permits \(\omega\) in (2) to be any fixed standard nondegenerate symplectic bivector, if desired. Neither an explicit solution for \(\sigma\) nor a determinant evaluation is required for this existence theorem.

## Open intersection and field

In fixed exterior bases, the matrix entries of (1) are bilinear polynomials in the coefficients of \(\Psi,\sigma\). Its determinant is a polynomial on \(\Lambda^3X\times\Lambda^7X\). The proved existence makes this polynomial nonzero, hence its nonvanishing locus is a nonempty open in the full pair space.

Let \(U_3\subset\Lambda^3X\) and \(U_7\subset\Lambda^7X\) be any already established nonempty opens, for example the generic cubic and septic concentration loci. Then

\[
\{\det m_{\Psi\sigma}^2\ne0\}\cap(U_3\times U_7)\ne\varnothing
\tag{8}
\]

by irreducibility. This justifies imposing the two concentration conditions on the same actual pair used in the product theorem, without claiming that the special boundary solution above was already generic in both factors.

The determinant polynomial has integer coefficients. Nonvanishing over \(\mathbb C\) therefore also supplies rational pairs, and clearing denominators supplies integer pairs with the same nonvanishing property. This is an existence statement over \(\mathbb Q\) and \(\mathbb Z\), not an assertion that a particular integer coefficient list has been computed. The proof uses the characteristic-zero cubic theorem; no statement in a prescribed positive characteristic follows without a separate reduction argument.

## Uniform version

The same mechanism yields the following uniform statement. Let \(X\) have even dimension \(N=2m\), let \(p\in\{1,2\}\), and assume

\[
N>4p+3.
\]

Then there exist \(\Psi\in\Lambda^3X\) and \(\sigma\in\Lambda^{N-2p-3}X\) with

\[
\boxed{\Psi\sigma=\omega^{m-p},\qquad
(\Psi\sigma)\wedge-:\Lambda^pX\xrightarrow{\sim}\Lambda^{N-p}X.}
\tag{9}
\]

The corresponding determinant open in the full pair space is nonempty. Thus the quadratic-source assertion holds for every even \(N\ge12\), with second factor degree \(N-7\); the linear-source assertion holds for every even \(N\ge8\), with second factor degree \(N-5\).

For completeness, concise primitive cubics exist in every symplectic half-dimension \(m\ge3\), so the genericity step does not hide a small-dimensional exception. On a symplectic basis \(e_i,f_i\), use the following blocks:

\[
\begin{aligned}
m=3:&\quad e_{123}+f_{123},\\
m=4:&\quad e_{123}+f_{123}+e_1e_4f_2+f_1f_4e_2,\\
m=5:&\quad e_{123}+e_{145}+f_{123}+f_{145}.
\end{aligned}
\tag{10}
\]

No monomial contains both \(e_i\) and \(f_i\), so contraction with \(\sum e_i^*f_i^*\) kills each block. The first and third blocks have independent contractions within the pure \(E\) and pure \(F\) parts. For the middle block, the contractions by \(e_1^*,e_2^*,f_1^*,f_2^*,e_3^*,f_3^*,e_4^*,f_4^*\) are distinguished respectively by the coordinate pairs

\[
e_2e_3,\ e_1e_3,\ f_2f_3,\ f_1f_3,\
e_1e_2,\ f_1f_2,\ e_1f_2,\ e_2f_1.
\]

Each pair appears in only its indicated contraction, with a nonzero coefficient. This proves conciseness in all three cases. Orthogonal symplectic direct sums preserve primitivity and conciseness. Every integer \(m\ge3\) is a sum of elements of \(\{3,4,5\}\), so (10) covers the claimed range. Applying the rational section argument (5) gives a nonempty full-space open of cubics admitting a symplectic form for which they are primitive.

For \(p=2\), primitive Lefschetz gives \(\Psi\omega^{m-2}=0\). Cubic concentration in degree \(d=N-4\) gives \(H_\Psi^{N-4}=0\) because \(2d-N=N-8>3\). Hence \(\omega^{m-2}=\Psi\sigma_{N-7}\), and ordinary Lefschetz proves (9).

For \(p=1\), primitivity is unnecessary: \(\Psi\omega^{m-1}=0\) already holds by degree, since its degree is \(N+1\). Cubic concentration in degree \(d=N-2\) gives \(H_\Psi^{N-2}=0\) when \(N-4>3\), yielding the factorization and the Lefschetz isomorphism directly.

This mechanism cannot extend injectivity to a source degree at least three: any nonzero product with an odd cubic factor has \(\Psi\) itself as an annihilator, and it can be extended to a nonzero annihilator in any larger source degree within the exterior range. The uniform result claims only the two stated source degrees and their stated sufficient dimension range.

## Upstream comparison and scope

A targeted search for cubic-septic products, degree-two products on fourteen variables, and primitive-cubic incidence did not identify this factorization statement in the upstream archive. The nearby [fourteen-variable sextic witness](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/even-sextic-fourth-injectivity-fourteen-witness.md) constructs a square-zero even sextic with a different fourth-degree isomorphism; it neither has the factors in (1) nor supplies the needed product theorem. The [complementary-kernel product identity](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/uniform-quadratic-complement-kernel-product.md) concerns common linear annihilators, and [the split-product determinant source](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/mixed-ample-products.md) concerns a commutative squarefree quotient. Those files were read to distinguish the nearby results. This is a bounded duplication check, not a claim of literature novelty.

The only concentration input used for the factorization is the accepted all-dimensional cubic theorem. The separate septic open is used only when applying (8). The common-quadratic nonic construction still requires its own complete auxiliary-map and depth assembly; no unrestricted generic RC conclusion is inferred from (1) alone.
