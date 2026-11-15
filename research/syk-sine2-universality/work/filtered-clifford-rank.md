# A closed low-grade Clifford frame at twenty-four Majoranas

Date: 2026-11-15. Status: exact all-state identities in the real \(24\)-Majorana form and their actual \(N=26\) consequence are derived, pending independent review. No stabilizer-code assumption is used. The unrestricted large-\(N\) critical-state problem remains open.

## Result

For the quartic pencil on either parity sector of \(24\) Majoranas, **every simple critical zero has eigenvalue Hessian rank exactly \(1495\)** in its full real quartic coefficient space. The inverse-tangent radical consists exactly of the Spin tangent, so there is no residual radical after the Spin quotient.

Consequently every such simple critical zero has a local \(O(\varepsilon)\) spectral-mass bound. This is an all-state assertion for that real parity-sector pencil, not a statement only about the Golay state.

For the actual target \(N=26\), let the state be a product of a real quartic-flat \(24\)-Majorana spinor and a final parity eigenstate. Then its complete real quartic annihilator is supported on the \(24\)-Majorana core. At every globally simple zero in that annihilator, the full target-model Hessian has rank at least \(5495\). Neither assertion assumes a binary code or a prescribed stabilizer.

## Real form and low-grade error spaces

For \(n\equiv0\pmod8\), use the common real Clifford form proved in [quotient moment identity](quotient-moment-identity.md). The Majoranas are real symmetric, each parity sector has a real form of dimension
\[
d_n=2^{n/2-1},
\]
and every real-coefficient quartic Hamiltonian is real symmetric there.

Let \(\psi\) be a real unit spinor of definite parity satisfying
\[
\langle\psi,Q_A\psi\rangle=0
\qquad(|A|=4).
\tag{1}
\]
Write raw ordered Majorana products as \(\gamma_A\), and define real error spaces
\[
U_2=\operatorname{span}_{\mathbb R}\{\gamma_i\gamma_j\psi:i<j\},
\qquad
U_4=\operatorname{span}_{\mathbb R}\{Q_A\psi:|A|=4\}.
\]

The quadratic error vectors are orthonormal. Products of two distinct quadratic errors have grade two or four: a real grade-two monomial is skew-symmetric, while grade four has zero expectation by (1).

Furthermore,
\[
U_2\perp_{\mathbb R}U_4.
\tag{2}
\]
The relevant product has grade two, four, or six. Grades two and six are real skew-symmetric and therefore have zero quadratic form on a real vector; grade four again uses (1).

Thus
\[
\dim U_2=\binom n2,
\qquad
\mathbb R\psi\perp U_2\perp U_4.
\tag{3}
\]

For any fixed index \(i\), the quartic errors containing \(i\) are orthonormal. Distinct such supports intersect in one, two, or three indices. Their product has grade six, four, or two, respectively, and the same argument applies. Consequently
\[
\dim U_4\ge\binom{n-1}{3}.
\tag{4}
\]

These statements concern arbitrary real quartic-flat spinors. They use no syndrome enumeration.

## Exact saturation at \(n=24\)

At twenty-four Majoranas,
\[
1+\binom{24}{2}+\binom{23}{3}
=1+276+1771=2048=d_{24}.
\tag{5}
\]

The orthogonal families in (3)–(4) therefore fill the entire real parity sector. In particular,

\[
\boxed{\quad
\psi^\perp_{\mathbb R}=U_2\oplus U_4,
\qquad \dim U_2=276,\quad\dim U_4=1771.
\quad}
\tag{6}
\]

Every quartic error, not only the selected star, lies in the same \(1771\)-dimensional space, because it is orthogonal to \(\psi\) and \(U_2\).

There is a second saturated frame in the opposite parity sector. The single errors \(\gamma_i\psi\) and the triple errors \(\gamma_A\psi\), \(|A|=3\), are mutually orthonormal real vectors. Within or between these families, every nonidentity product has grade two, four, or six; skew-symmetry or (1) again makes its expectation vanish. Since
\[
24+\binom{24}{3}=24+2024=2048,
\]
the opposite real parity space is

\[
\boxed{\quad
\mathcal H_{\mathrm{opp},\mathbb R}=U_1\oplus U_3,
\qquad \dim U_1=24,\quad\dim U_3=2024.
\quad}
\tag{7}
\]

Equations (6)–(7) are the needed closure of the low-grade filtered module.

## Exact Hessian rank for every simple critical zero

Let \(h\) be a real quartic Hamiltonian with \(h\psi=0\), simple in the parity sector of \(\psi\). For a quadratic skew-Hermitian generator \(X=\gamma_i\gamma_j\),
\[
hX\psi=[h,X]\psi\in U_4,
\tag{8}
\]
because the commutator is quartic. Thus \(hU_2\subset U_4\).

Remove the zero line and write \(R=(h|_{\psi^\perp})^{-1}\). The compression of \(R\) to \(U_4\) has kernel exactly
\[
\ker(P_{U_4}R|_{U_4})=hU_2.
\tag{9}
\]
Indeed, if its compression kills \(w\in U_4\), then \(Rw\in U_2\) by (6), so \(w=h(Rw)\in hU_2\). The converse follows from (8). Simplicity makes \(h\) injective on \(U_2\), so the kernel in (9) has dimension \(276\).

The coefficient-to-error map surjects onto \(U_4\), and the eigenvalue Hessian is the pullback of \(-2R|_{U_4}\). Therefore

\[
\boxed{\quad
\operatorname{rank}\operatorname{Hess}\lambda
=1771-276=1495.
\quad}
\tag{10}
\]

Its inverse-tangent radical is
\[
R(hU_2)=U_2.
\]
This is exactly the Spin tangent. The quotient radical in [balanced critical averaging](balanced-critical-average.md) is zero in this model.

Every simple zero eigenvector of a real symmetric quartic Hamiltonian can be chosen real. If that eigenvalue is critical in the full quartic coefficient space, condition (1) follows from Hellmann–Feynman. Thus (10) applies to every simple critical zero of the \(24\)-Majorana parity-sector pencil, without an extra state hypothesis.

The coefficient chart by annihilator parameters and Spin rotations has a nondegenerate \(1495\)-dimensional transverse Hessian. Parameter-dependent Morse splitting gives local \(O(\varepsilon)\) mass in \(|\lambda|\le\varepsilon\). Multiple zeros are not covered by this argument.

## Local rigidity of real quartic-flat spinors

There is a state-space consequence of the same saturation. On the real unit sphere, the derivative of the quartic expectation map is
\[
D\mu_4(\psi)[v]
=2\bigl(\langle v,Q_A\psi\rangle\bigr)_A.
\]
Its rank is \(1771\), and its kernel in the sphere tangent is exactly \(U_2\), of dimension \(276\). The Spin orbit has this same tangent space and dimension, because the quadratic error vectors are linearly independent.

Choose \(1771\) expectation components with independent differentials. Their common zero set is locally a \(276\)-dimensional manifold. The Spin orbit lies in it and has full tangent dimension, so it fills a neighborhood in that manifold. All quartic expectations vanish on the orbit. Hence the full real quartic-flat locus is locally exactly a Spin orbit.

The flat locus is compact, and each orbit is open in it by the preceding argument. A finite subcover by such disjoint open orbits shows that the locus is a finite union of Spin orbits. This does not identify the number of orbits or assert that every one is the Golay orbit.

## The actual \(N=26\) extension

Append a parity-fixed Majorana pair to a real quartic-flat core spinor \(\psi\). This product state is flat for every target-model quartic:

* core quartics use (1);
* terms containing both final indices reduce to a core Hermitian quadratic, whose expectation vanishes by reality;
* terms containing one final index change core and pair parity and have zero product-state expectation.

Under the positive-total-parity identification with the full core spinor space, the real quartic error image is the orthogonal sum

\[
W_{26}
=U_4\oplus iU_2\oplus U_3\oplus iU_3.
\tag{11}
\]

The terms with both final indices give \(iU_2\). The two choices of a single final index give the real and imaginary copies of the triple frame \(U_3\). Equations (6)–(7) show that those \(276+4048\) mixed directions are real-linearly independent and real-orthogonal to all core quartic errors.

Therefore every real quartic Hamiltonian annihilating this state has zero coefficients on all terms involving the final pair. Its complete annihilator consists only of core quartic Hamiltonians. This conclusion uses the low-grade frames, not a stabilizer-code description.

If the target \(N=26\) zero is globally simple, the core Hamiltonian has no zero in the opposite parity sector. Since
\[
hU_1=[h,\gamma_i]\psi\subset U_3,
\]
the argument of (9), now using (7), gives inverse-compression rank
\[
\operatorname{rank}(R|_{U_3})=2024-24=2000.
\]
Its real and imaginary copies contribute \(4000\) Hessian rank.

For the remaining \(iU_2\) directions, put
\[
C=P_{U_4}hP_{U_4},
\qquad \nu=\dim_{\mathbb R}\ker C.
\]
The complementary-compression identity gives
\(\operatorname{rank}(R|_{U_2})=276-\nu\).
Invertibility of \(h|_{\psi^\perp}\) implies \(0\le\nu\le276\). Reality and parity make the four Hessian blocks in (11) orthogonal. Consequently the full target-model rank is exactly

\[
\boxed{\quad
\operatorname{rank}\operatorname{Hess}\lambda_{26}
=1495+(276-\nu)+4000
=5771-\nu\ge5495.
\quad}
\tag{12}
\]

The Spin radical has real dimension \(276+2(24)=324\), while the residual inverse-tangent quotient has dimension \(\nu\). It is represented by \(i\ker C\). Even at its largest allowed size, the Hessian rank in (12) is far above the low-rank regimes.

This is an actual full-\(q=4\), \(N=26\) state class with no code assumption. It does not assert that every quartic-flat \(N=26\) state factorizes with a parity pair or has a real core.

## Product extension without a stabilizer assumption

The block-annihilator splitting also extends beyond codes. Take a product of definite-parity real quartic-flat spinors on blocks whose sizes are multiples of eight, and append a parity pair. For two distinct global quartic supports, factor their error-vector inner product over the blocks.

An odd local symmetric difference has zero expectation by parity. A local difference of grade two or six has zero expectation by real skew-symmetry, and grade four has zero expectation by quartic flatness. A nonzero real off-diagonal Gram entry can therefore occur only from grade eight in one block. Since the two global supports each have size four, both supports must then lie wholly in that block.

If the only difference is the final pair, the inner product is purely imaginary and contributes zero to the real Gram matrix. Hence all cross-block quartic errors form an identity real Gram summand, orthogonal to the within-block summands. The complete real annihilator splits into local block Hamiltonians, exactly as in the code case.

Global simplicity forces local simplicity. Each real \(24\)-Majorana block supplies the rank \(5495\) invariant slice proved above, and different block-excitation slices are orthogonal. Thus a product with \(a\) real quartic-flat \(24\)-Majorana blocks has full Hessian rank at least \(5495a\), regardless of whether the other real quartic-flat blocks are stabilizer states. Existence of a simple zero for an arbitrary choice of those block states is not asserted.

## The general filtered formula

The same setup yields a precise identity at any \(n\equiv0\pmod8\), without assuming low-grade saturation. Let
\[
p=\binom n2,\qquad r=\dim U_4,\qquad
Z=(\mathbb R\psi\oplus U_2\oplus U_4)^\perp.
\]
For a simple-zero quartic \(h\), relation (8) makes its compression to \(U_4^\perp\cap\psi^\perp\) equal to
\[
0_{U_2}\oplus C_Z,
\qquad C_Z=P_ZhP_Z.
\]

The kernel of the inverse compression to \(U_4\) is isomorphic, under multiplication by \(h\), to the kernel of this complementary compression. Therefore

\[
\boxed{\quad
\operatorname{rank}\operatorname{Hess}\lambda
=r-p-\dim\ker C_Z,
\qquad
E/E_{\mathrm{spin}}\simeq\ker C_Z.
\quad}
\tag{13}
\]

The quotient radical is thus a kernel in the residual filtered module, rather than an undifferentiated subspace of the exponentially large Hilbert space.

The next commutator relation is
\[
hU_4\subset U_2+U_6,
\]
where \(U_6\) is the real span of raw grade-six errors. It constrains the coupling of \(U_4\) to \(Z\), but it does not currently bound the kernel of \(C_Z\). At \(n=24\), \(Z=0\) and (13) closes completely. For larger blocks, low-grade orthogonality alone does not make \(Z\) vanish or make \(C_Z\) invertible.

## Global gap

The target parity block at general \(N\equiv2\pmod8\) has no common real structure for all quartic operators. The extension above requires an actual real-core or real-block factorization of the critical state. General entangled, nonreal critical eigenstates need not have it.

Accordingly, the filtered identities settle a broader actual family of simple critical neighborhoods and identify exactly what remains in larger real blocks. They do not exclude Hessian rank zero or one for every target-model state, and they do not control multiple-zero strata or the global central-density limit.
