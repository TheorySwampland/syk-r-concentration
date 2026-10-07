# Independent review of the even Laughlin square

Date: 2026-10-08. Reviewer: Lacia, /root/degree_ten_physical_review.

**Verdict: PASS for the complete frozen package, without correction.** The elementary four-cluster identity, the uniform highest-weight block, the hole nonclustering statement, and the complete critical square isomorphism at \(r=6\) follow at their stated scopes. The exact checker implements the displayed finite coefficient formulas and covers every coefficient and descendant used by the order-six proof.

The complete critical square map remains unresolved for even \(r\ge8\). The positive integral proves one specified Schur coefficient and the corresponding representation block; it does not prove positivity or nondegeneracy on every multiplicity space. No new RC parameter or universal RC conclusion follows from this package alone.

## Frozen source and review scope

| Source | SHA-256 |
| --- | --- |
| [Uniform square source](even-laughlin-square-critical.md) | 198b8bb399ae2bb25500f480166cf1492e1865644242cd3338615885337a9be1 |
| [Complete order-six confluence source](even-laughlin-square-r6-confluence.md) | eb8db7dfe6f77b07aee7150820da7bc59cfca10467b79ad19c14e3fe454e2a37 |
| [Exact coefficient checker](../work/square-r6-confluence/check_coefficient.py) | 08467bb5d4d30057a1bcb1eb47be2c7ff49a32e5ffc6c8d1b5b7cb46a16fdaa6 |
| [Accepted first-power input](even-laughlin-first-lefschetz.md) | b55e850eeac830a13ee0c06e92caac58d88edb1ccc3c738265c0b8edee716f4d |

All four files were read in full and their hashes checked. The first three are the new review target. The first-power maximal-rank theorem and its nonzero-square consequence are imported as accepted inputs, without reopening their nested rational-pole theorem.

This reviewer did not contribute to the new sources or checker. A fresh focused reviewer, /root/degree_ten_physical_review/even_square_r6_coefficient_review, independently checked the full order-six source, residue normalization, checker coverage, finite coefficient identity, and eight-summand argument. That reviewer made no file changes and performed no checker rerun. The complete mathematical judgment below is this reviewer's own assessment of both sources and the checker, with that focused audit as additional evidence.

The checker had already been executed by the author and contributor. No discrepancy or computational concern arose that would justify repeating it. This review therefore performs no rank computation, matrix construction, parameter scan, numerical test, or execution replay. It does not describe the imported execution as a new independent run.

## Parameter and accepted input

For even \(r\ge2\), put \(r=2s=2a+2\). Then

\[
N=3r-2=6a+4,\qquad
M=2r=4a+4,\qquad
W=\operatorname{Sym}^{N-1}\mathbb C^2.
\]

The alternating polynomial \(A=\Delta_r^3\) has separate degree \(3(r-1)=N-1\), so it represents an actual element of \(\Lambda^rW\). Its homogeneous binary-bracket expression is \(SL_2\)-invariant. The square has degree \(2r=M\), and the square's central map is precisely

\[
A^2\wedge-:\Lambda^aW\longrightarrow\Lambda^{N-a}W.
\]

The accepted first-power input gives injection through source degree \(r-1\). Its deduction \(A^2\ne0\) is valid for even \(r\): if the square vanished, contraction by any \(f\in W^*\) would give

\[
0=\iota_f(A^2)=2A\wedge\iota_fA.
\]

First-power injection at degree \(r-1\) would force every contraction of \(A\) to vanish, contradicting \(A\ne0\). This is the exact nonzero-square premise used in the new identity. It does not already settle any positive-degree square map.

## Elementary cluster identity

For positive \(t,s\), the ordered-block polynomial \(R_{t,s}\) is symmetric, has separate degree at most \(2(s-1)\), and vanishes when \(t+1\) coordinates coincide: at least two of those coordinates belong to the same one of its \(t\) blocks. At distinct real coordinates every summand is positive, so \(R_{t,s}\ne0\).

The uniqueness proof is valid, including its injectivity step. For a symmetric \(P\) vanishing on a \((j+1)\)-fold diagonal, symmetry makes the partial derivatives in those equal coordinates coincide. Differentiating the identically zero diagonal restriction makes each derivative zero in characteristic zero. The restriction with only \(j\) equal coordinates consequently has both its value and its derivative zero at each remaining coordinate equal to the cluster point \(y\). The distinct factors \((z_i-y)^2\) therefore divide that restriction simultaneously.

If the \(t\)-fold restriction of a nonzero \(P\) were zero, choose the largest \(j<t\) with a nonzero restriction. Its required divisor has \(y\)-degree \(2(ts-j)\), whereas the available degree is at most \(2j(s-1)\). The inequality \(ts>js\) gives a contradiction. For \(t=1\), injectivity is immediate.

On the nonzero \(t\)-fold restriction, the divisor exhausts the \(y\)-degree \(2t(s-1)\). The quotient is independent of \(y\), has separate degree at most \(2(s-2)\) in the remaining \(t(s-1)\) variables, and retains the \((t+1)\)-fold vanishing condition. The latter follows first away from the additional cluster point and then by polynomial identity. Induction on \(s\), with constants at \(s=1\), bounds the space by one dimension. The nonzero \(R_{t,s}\) supplies that dimension.

Apply this to \(A^2/\Delta_{4s}\). Alternation makes the quotient polynomial and symmetric. Its separate degree is at most

\[
(6s-3)-(4s-1)=2(s-1).
\]

For any five coincident coordinates, the least possible distribution between the two cubic Laughlin factors is three and two. Every shuffle numerator consequently has transverse vanishing order at least

\[
3\left(\binom32+\binom22\right)=12.
\]

The full Vandermonde has order ten there. In local transverse coordinates, orders add under multiplication because the associated polynomial coefficient ring is a domain. The quotient therefore has order at least two and in particular vanishes on every fivefold diagonal. The uniqueness lemma with \(t=4\), together with \(A^2\ne0\), proves

\[
\boxed{A^2=c_r\,\Delta_{2r}R_{4,r/2},\qquad c_r\ne0.}
\]

The unspecified nonzero scalar absorbs exterior-shuffle and ordered-block conventions. Its value or sign is not used in any later nonvanishing conclusion. The cited identification of the antisymmetrized Halperin (330) state is also stated in the primary [Jeong et al. paper](https://arxiv.org/abs/1601.00403), but the package supplies the elementary identity above and does not need that physical identification as a theorem premise.

## Uniform highest-weight block

Set \(Q=R_{4,a+1}\) in \(M=4(a+1)\) variables. On the unit circle, a block of size \(s=a+1\) satisfies

\[
\Delta(z_S)^2\left(\prod_{i\in S}z_i\right)^{-a}
=(-1)^{s(s-1)/2}|\Delta(z_S)|^2.
\]

The four signs multiply to \(+1\). Thus \(Q(z)(\prod_i z_i)^{-a}\) is a sum of positive products at pairwise distinct circle coordinates.

The Schur coefficient formula used in the source is exact. Multiplication by the full Vandermonde turns a Schur polynomial into its alternant. Distinct exponent multisets are orthogonal under product circle measure, and each matching alternant contributes \(M!\). Since \(s_{(a^M)}=(\prod_i z_i)^a\), this gives

\[
[s_{(a^M)}]Q
=\frac1{M!}\int_{\mathbb T^M}
Q(z)\left(\prod_i z_i\right)^{-a}
|\Delta_M(z)|^2\,d\mu(z)>0.
\]

The integrand is strictly positive on a set of positive measure. This establishes the stated coefficient, without an assertion that every Schur coefficient of \(Q\) is positive.

The corresponding alternating monomial uses exactly the indices \(a,a+1,\ldots,a+M-1\). Their complement is

\[
I_-=\{0,\ldots,a-1\},\qquad
I_+=\{N-a,\ldots,N-1\}.
\]

Thus the critical pairing between the two extremal \(a\)-fold wedges is nonzero. They belong to the unique irreducible summand of highest weight \(a(N-a)\) in \(\Lambda^aW\). The target is its exterior dual, with the same unique summand. Equivariance and irreducibility make the nonzero map on this summand an isomorphism.

This proves the uniform proposition for \(a\ge1\), namely even \(r\ge4\). At \(r=2\), the source is degree zero and the already accepted nonzero-square statement gives the corresponding trivial highest-block conclusion. The proof does not establish the other critical blocks at arbitrary \(r\).

## Hole nonclustering and pairing symmetry

Top-exterior duality sends the verified middle-interval coefficient of \(A^2\) to a nonzero coefficient of \(B=*A^2\) on \(I_-\cup I_+\). In the corresponding alternating polynomial, there is therefore a nonzero monomial whose first \(a\) exponents are \(0,\ldots,a-1\), with total degree \(a(a-1)/2\). Its full exponent assignment cannot cancel against another exterior coefficient.

If \(B\) were divisible by \(\Delta_{2a}^3\), the Vandermonde among these first \(a\) variables would already force their total degree to be at least \(3a(a-1)/2\). A polynomial quotient cannot lower that minimum degree. The bounds contradict each other for \(a\ge2\). The invariant identification \(W^*\simeq W\) reverses and rescales indices by nonzero factors and preserves the extreme union, so it does not remove the witness coefficient. Hence the stated exclusion holds for even \(r\ge6\). No exclusion is asserted at \(a=1\).

The final symmetry discussion also has the correct scope. The critical pairing has symmetry \((-1)^a\). Every irreducible in \(\Lambda^a\operatorname{Sym}^{6a+3}\) has highest-weight parity \(a\), and its invariant irreducible pairing has that same symmetry. The multiplicity-space form is therefore symmetric. This removes a forced alternating-block parity obstruction but proves no further determinant.

The restriction description is correct because \(A\wedge-\) maps degree \(a\) into middle degree \(3a+2=N/2\), and \(A\) is even. An injective map into a space with a nondegenerate middle pairing need not have nondegenerate restricted pairing. The differing signs on symplectic primitive levels likewise prevent promotion of the single coefficient integral to a definite form on every multiplicity space.

## Actual order-six shuffle

At \(r=6\), \(W=\operatorname{Sym}^{15}\mathbb C^2\), and a source is uniquely \(\Delta_2(u,v)P(u,v)\), with \(P\) symmetric and separately bounded by degree 14. Dividing the actual exterior shuffle by \(\Delta_{14}\) gives the source's formula (6). Its quotient \(H(P)\) is a symmetric polynomial of separate degree at most two. The nonzero scalar from the cluster identity may be omitted without changing its kernel.

This coordinate identification is equivariant: division by the source Vandermonde changes the binary-form parameter from 15 to 14, giving the stated source \(\operatorname{Sym}^2(\operatorname{Sym}^{14}\mathbb C^2)\). The kernel remains \(SL_2\)-stable because the original multiplier \(A^2\) is invariant.

The two fivefold confluences are justified at the grouped numerator level. A group defined by source occupancy and free-coordinate membership is preserved by each cluster's permutations, so it is alternating in each cluster and divisible by both local Vandermondes. The grouped quotient is regular. If a cluster is omitted from the source, all five of its coordinates lie in the Read–Rezayi factor. Its numerator has order at least twelve there, while the local Vandermonde removes only ten orders. The group vanishes after confluence.

With two source coordinates and two clusters, the only surviving occupancy is one source coordinate in each cluster. All four free coordinates then belong to the Read–Rezayi factor. The coefficient of \(y_1^2y_2^2y_3^2y_4^2\) requires degree four in each free coordinate in the numerator, because the cross denominator is monic quadratic in each of them.

A size-three block containing \(\ell\) free coordinates has their total degree at most \(5\ell-\ell^2\). For \(\ell\ge2\) this is smaller than \(4\ell\). Consequently every block must contain exactly one free coordinate, and its other two coordinates form a pair. Choosing the four labeled free coordinates and the four labeled pairs supplies the ordered-block factor \((4!)^2\). The remaining polynomial is exactly the stated eight-variable hafnian \(B\), up to that nonzero factor.

This reduction uses a necessary linear functional of the actual shuffle output. It does not impose an unrelated scalar condition on the source.

## Hafnian and residue normalization

The coefficient of a monomial of type \(2^\ell1^{8-2\ell}0^\ell\) in the hafnian is

\[
c_\ell=\ell!(-2)^{4-\ell}(7-2\ell)!!.
\]

Each zero-exponent coordinate must pair with a square-exponent coordinate, giving \(\ell!\) bijections. The remaining linear-exponent coordinates pair in \((7-2\ell)!!\) ways and contribute \(-2\) per pair. This yields exactly

\[
(c_0,c_1,c_2,c_3,c_4)=(1680,-120,24,-12,24).
\]

The generating product \(\prod_z(1+az+bz^2)\) extracts precisely the corresponding monomial symmetric polynomial. Dividing it formally by the two factors for \(u,v\) implements virtual deletion. At actual selected nodes it is ordinary deletion. For the alphabet \(0^5,1^5\), the numerator becomes \((1+a+b)^5\), giving formula (9).

The double-residue sign is correct. At distinct selected nodes, the two mutual denominator factors multiply to \(-(v-u)^2\). The numerator's displayed minus sign cancels this factor and produces the actual remaining shuffle denominator. Each unordered source assignment has a unique orientation with \(u\) in the first cluster and \(v\) in the second, so there is no extra factor of two.

Upon confluence and \(u=\alpha,\ v=1+\beta\), the denominator is

\[
-\alpha^5\beta^5(1-\alpha)^5(1+\beta)^5.
\]

The numerator's minus sign cancels again, and the two fifth-order poles give exactly the coefficient \([\alpha^4\beta^4]\) in formula (10). The coefficient operation already includes the residue factorial convention.

Passing to the confluent poles is legitimate by summing residues around each distinct-node cluster before taking its limit. The virtual numerator is polynomial in the node parameters at each required formal degree. Leading extraction in the free coordinates commutes with these local residue operations: the selected cluster poles are fixed with respect to those free coordinates, and expansion at their infinity is coefficientwise. Together with the grouped omitted-cluster argument, this proves the necessary implication

\[
H(P)=0\quad\Longrightarrow\quad\mathcal L(P)=0.
\]

## Exact checker coverage

The full 86-line checker was inspected against formulas (9), (10), (12), (13), and (15)–(16).

* The numerator loops enumerate every coefficient of \((1+a+b)^5\) within the required bounds.
* The two inverse-factor expansions use exactly \((-1)^{p+q}\binom{p+q}{p}u^{p+2q}\), with the remaining exponents assigned to the second factor. Every finite decomposition of each requested formal bidegree is included.
* After substitution, discarding a numerator monomial with either exponent above four is safe: both remaining denominator expansions have nonnegative exponents and cannot lower it.
* The convolution uses \(\binom{4+k}{k}\) for \((1-\alpha)^{-5}\) and \((-1)^k\binom{4+k}{k}\) for \((1+\beta)^{-5}\). It checks all 25 entries of the displayed \(5\times5\) table.
* The normal-value expression uses the falling factorial with precisely the indices \(K_{4-i,4-j}(-1)^i/(i!j!)\), and its assertion is an exact symbolic polynomial identity.
* The four descendant polynomials are constructed from their complete binomial sums, substituted into the local variables, and contracted with all table entries that can contribute to the target coefficient.

These operations use integers and exact SymPy expressions. The chained factorial divisions in the multinomial coefficient are exact at every permitted index. The later divisions occur on SymPy expressions and introduce rational coefficients, not floating-point approximations. No rank, determinant, tolerance, sample selection, or exterior multiplication matrix is used.

The focused audit additionally derived from the table the falling-factorial coefficients, in orders zero through eight,

\[
\left(0,-16800,16800,-7560,1960,-310,30,-\frac53,\frac1{24}\right).
\]

Their values at \(e=0,\ldots,8\) are

\[
(0,-16800,0,5040,0,-3600,0,8400,15120),
\]

which agree with the stated degree-eight product at nine distinct points. This independently checks its factorization:

\[
\mathcal L((v-u)^e)
=\frac1{24}e(e-2)(e-4)(e-6)
(e-11)(e-13)(e-15)(e-17).
\]

For homogeneous degree-eight sources, the same table gives

\[
\mathcal L(u^m v^{8-m})=
(3360,-420,120,-60,24)_m,\qquad 0\le m\le4,
\]

and the value is zero for \(m>4\). Contracting these values with the complete descendant coefficients reproduces \(3027024,1330560,476280,120960\). These algebraic checks support the reported coefficient identities without rerunning the checker.

## Coverage of the entire order-six source

The vectors \(P_j=(v-u)^{2j}\), \(0\le j\le7\), are killed by \(E=\partial_u+\partial_v\) and have highest weights \(28-4j\). Their generated irreducibles have dimensions

\[
29,\ 25,\ 21,\ 17,\ 13,\ 9,\ 5,\ 1,
\]

which sum to \(120=\dim\Lambda^2W\). The distinct weights and complete reducibility give the stated multiplicity-free decomposition.

The normal polynomial is nonzero at \(e=8,10,12,14\), so it detects \(j=4,5,6,7\). For \(j=0,1,2,3\), set \(e=2j\) and \(\ell=8-e\). Direct conjugation gives

\[
F_{14}\bigl((v-u)^e f\bigr)
=(v-u)^e F_{14-e}f.
\]

Expanding the raising string of \(1\) then gives exactly the binomial descendant formula in (15). The exponents and binomial ranges are valid, and these are actual vectors in their respective irreducible source summands. Their four verified functional values are nonzero.

Thus every irreducible source summand contains a vector outside \(\ker H\). An \(SL_2\)-stable subspace in a multiplicity-free sum of pairwise nonisomorphic irreducibles is a sum of entire summands. The kernel is therefore zero. Since \(\Lambda^{14}W\) also has dimension 120,

\[
\boxed{(\Delta_6^3)^2\wedge-:
\Lambda^2\operatorname{Sym}^{15}\mathbb C^2
\xrightarrow{\ \sim\ }
\Lambda^{14}\operatorname{Sym}^{15}\mathbb C^2.}
\]

The single functional is sufficient because it is coupled to this complete invariant-subspace argument; nonzero functional values alone would not establish an arbitrary matrix's rank.

## Complete-power conclusion and boundary

If a nonzero source of degree below two were killed by \(A^2\), extending a nonzero basis coefficient to degree two would give a nonzero killed degree-two source. This contradicts the critical isomorphism. Hence square multiplication is injective below the critical degree. Exterior duality gives surjectivity above it. These are exactly all square maps with nonzero target in the 16-dimensional exterior algebra.

The accepted first-power theorem already covers every first-power map at \((r,m,N)=(6,3,16)\). Powers at least three have exterior degree at least 18, so all their targets are zero and their ranks are maximal trivially. The complete-power claim at this explicit order-six form is therefore valid.

The companion's final warning about a general iterated-Dunkl kernel argument is also correct: at two variables, \((x_1-x_2)^2\) is killed by \(F_2\), and its degree already makes \((\partial_1\partial_2)^2\) zero. The stated regularity and shifted-parameter conditions therefore do not imply the proposed general stable-kernel exclusion. The proof reviewed here relies on explicit irreducible detection instead.

The accepted uniform output is the cluster identity and one highest-weight block, together with the hole nonclustering exclusion in its stated range. The full second-power result is proved at \(r=6\), adding to the previously accepted \(r=2\) and \(r=4\) complete-power cases. For even \(r\ge8\), the remaining critical multiplicity-space maps are unresolved. No multivariable fourth-power operator theorem, full odd Laughlin jet-quotient theorem, invariant-family genericity assertion, or universal RC conclusion is supplied.
