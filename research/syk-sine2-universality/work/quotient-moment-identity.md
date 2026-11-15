# Real-form rank on the certified block-code family

Date: 2026-11-15. Status: a uniform Hessian-rank theorem for an actual family of quartic-flat states is derived, pending independent review. This removes the rank-zero and rank-one applicability question for that family; it does not settle the quotient-definiteness condition at an arbitrary critical state.

## Result

Let the quartic-flat positive-parity state be built from \(a\) extended Golay \(24\)-Majorana blocks, \(b\) Reed–Muller \(32\)-Majorana blocks, and a final parity pair:

\[
C_N=G_{24}^{\oplus a}\oplus\mathrm{RM}(2,5)^{\oplus b}
\oplus\{00,11\},
\qquad N=24a+32b+2.
\]

Let \(\psi\) be any corresponding prescribed stabilizer-sign state, and let \(H_0\) be **any** member of its complete real quartic annihilator that has a globally simple zero at \(\psi\). Then the full coefficient eigenvalue Hessian satisfies

\[
\boxed{\quad
\operatorname{rank}_{\mathbb R}\operatorname{Hess}\lambda(H_0)
\ge5495\,a+2263\,b.
\quad}
\tag{1}
\]

This is a pointwise bound at every simple-zero member of these complete fixed-state annihilators. The earlier [protected-family theorem](graded-stratum.md) already supplied a uniform bound of \(4000\) whenever a Golay block is present. The new real-form calculation strengthens the Golay contribution, supplies a uniform bound for a Reed–Muller block without a Golay block, and makes the block contributions additive. It is stronger than exhibiting a remote high-rank member or proving generic rank.

The [Golay certificate](stabilizer-rank-witness.md) and [Reed–Muller lift](rm32-rank-lift.md) prove that the simple-zero sets in question are nonempty. Every \(k\ge6\) can be written \(k=3a+4b\), so the family occurs at every target \(N=8k+2\) with \(k\ge6\). The assertion also transports to their Spin orbits.

In particular, Hessian rank zero or one never occurs at a simple zero in this family. The definite-compression test in [balanced critical averaging](balanced-critical-average.md) is therefore not needed there.

## A common real form on each block

For a block of \(n=8m\) Majoranas, choose the standard complex Clifford representation with the odd-indexed generators real and the even-indexed ones purely imaginary. Put

\[
U=\gamma_2\gamma_4\cdots\gamma_n,
\qquad T=U\mathcal K,
\]

where \(\mathcal K\) is ordinary complex conjugation. The number \(n/2=4m\) of factors is a multiple of four. Consequently

\[
\overline U=U,\qquad U^2=I,\qquad T^2=I.
\]

Conjugation by \(U\) fixes the real generators and negates the imaginary ones; the extra conjugation in \(T\) therefore makes \(T\) commute with every Majorana. In a \(T\)-real orthonormal basis all Majoranas are real symmetric matrices.

The parity operator is real and commutes with \(T\), because
\((-i)^{n/2}=1\).
Every Hermitian Clifford monomial of degree divisible by four is real symmetric in this basis. In particular:

* every real quartic Hamiltonian is real symmetric on either parity sector;
* the stabilizers of either doubly-even block code are real;
* the unique prescribed block stabilizer state can be chosen real;
* all quartic error vectors \(Q_A\psi\) are real.

This real structure is specific to the \(24\)- and \(32\)-Majorana blocks and their degree-four operators. It is not asserted for an arbitrary \(N\equiv2\pmod8\) parity block.

## Real tangent ranks

For a real quartic-flat block state, put

\[
U_4=\operatorname{span}_{\mathbb R}
\{Q_A\psi:|A|=4,\ A\text{ inside the block}\}.
\]

All these vectors are orthogonal to \(\psi\) and remain in its block parity sector. For a self-dual stabilizer code of minimum weight eight, two tetrad errors have the same stabilizer syndrome only when their supports are equal or are disjoint halves of a code octad. In the latter case their vectors differ by a real sign. Distinct syndromes are orthogonal. Therefore the real dimension of \(U_4\) is the number of tetrad syndrome classes.

### Golay block

The exact Golay syndrome calculation already recorded in [density upper bound](density-upper-bound.md) gives \(1771\) classes, each containing six disjoint tetrads. Thus

\[
\dim_{\mathbb R}U_4=1771.
\tag{2}
\]

This uses the existing exact sextet enumeration; no new numerical rank computation is required.

### Reed–Muller block

For \(C_{32}=\mathrm{RM}(2,5)\), the weight-eight words are exactly affine three-dimensional flats in \(\mathbb F_2^5\). Here is an elementary way to identify them. A quadratic Boolean function has alternating polar rank \(0,2,\) or \(4\). If its linear part is nonzero on the polar radical, its weight is \(16\). Otherwise its weight is
\[
16\pm2^{4-r/2}
\]
for polar rank \(r\). Weight eight therefore requires rank two, and an affine change of variables makes the function the product of two independent affine linear forms. Its support is the intersection of two affine hyperplanes, an affine three-flat. Conversely every affine three-flat has such an indicator.

A four-subset of \(\mathbb F_2^5\) has affine span of dimension two or three.

If it is an affine two-plane, its complements in containing affine three-flats are exactly the other seven parallel two-planes. These eight planes form one tetrad syndrome class. There are
\[
\binom52_2
=\frac{(32-1)(32-2)}{(4-1)(4-2)}
=155
\]
linear two-planes, hence \(1240\) affine two-planes and \(155\) such classes.

Every other tetrad spans a unique affine three-flat. The only distinct tetrad with the same syndrome is its complement in that flat. These classes have size two. Consequently

\[
\dim_{\mathbb R}U_4
=155+\frac{\binom{32}{4}-1240}{2}
=155+17360=17515.
\tag{3}
\]

The argument is exact affine geometry, not an estimate of a floating-point Gram rank.

## Uniform local inverse-form rank

Let \(h\) be any real quartic block Hamiltonian with a simple zero at its prescribed block state. Restrict to that state's parity sector and remove the zero line. In the real form above, the inverse

\[
R_h=(h|_{\psi^\perp})^{-1}
\]

is a nondegenerate real symmetric form on a real vector space of dimension

\[
L_n=2^{n/2-1}-1.
\]

If a nondegenerate real bilinear form on an \(L\)-dimensional space is restricted to an \(r\)-dimensional subspace, its radical has dimension at most \(L-r\). Thus the restriction has rank at least \(2r-L\).

The eigenvalue Hessian on the within-block quartic directions is the pullback of
\(-2R_h|_{U_4}\).
The coefficient-to-error-vector map surjects onto \(U_4\), so pullback preserves this rank. Equations (2)–(3) give

\[
\begin{aligned}
n=24:\quad&
2(1771)-(2048-1)=1495,\\
n=32:\quad&
2(17515)-(32768-1)=2263.
\end{aligned}
\tag{4}
\]

These inequalities hold for every such \(h\). The use of the real parity-sector dimension, rather than its doubled realification, is essential.

### Additional Golay directions of the opposite parity

For a Golay block, retain the final parity pair as in the existing \(26\)-Majorana slice argument. Quartics containing one final-pair index and three Golay indices send the prescribed local state to the opposite Golay parity sector.

There are \(\binom{24}{3}=2024\) distinct triple-error syndrome lines: two different triples could agree only through a nonzero Golay codeword of weight at most six, which does not exist. The two choices of final-pair index give relative phases differing by \(i\), so these directions span a real subspace of dimension \(4048\).

The opposite local parity sector has complex dimension \(2048\), or real dimension \(4096\). Since the local Hamiltonian has no zero there, its inverse form is nondegenerate. The same dimension argument gives rank at least
\[
2(4048)-4096=4000.
\tag{5}
\]

This opposite-parity block is orthogonal to the same-parity real quartic-error block used in (4), and the inverse preserves local parity. Their Hessian ranks therefore add:
\[
1495+4000=5495
\]
for every globally simple Golay block zero. The remaining directions involving both final-pair indices are not needed for this lower bound.

## Why the complete global annihilator splits by blocks

The [complete stabilizer annihilator description](full-quartic-critical.md) writes every real quartic annihilator as a real span of same-phase tetrad differences associated with code octads:

\[
Q_A(I-S_c),\qquad |c|=8,\quad A\subset c,\quad |A|=4.
\tag{6}
\]

For the direct-sum codes here, every weight-eight word lies entirely in one \(24\)- or \(32\)-Majorana block. Each nonzero block word has weight at least eight. The final pair has weight two and cannot combine with a weight-six block word, since none exists.

Hence every generator in (6) is supported inside one block, and the complete real annihilator is the direct sum of the local block annihilators. This conclusion does not merely restrict \(H_0\) to a chosen block-sum subfamily.

One can also see why the final pair creates no missing real relation: tetrads with symmetric difference equal to that weight-two word differ by an imaginary phase when acting on the stabilizer state. Their real coefficients cannot cancel each other. Same-phase real relations require the weight-eight differences already included in (6).

Thus every \(H_0\) in the complete annihilator has the form

\[
H_0=\sum_j h_j,
\qquad h_j\psi_j=0.
\tag{7}
\]

Locking the final pair parity identifies the full positive-parity space with the tensor product of the full block spinor spaces. If a local \(h_j\) had any additional zero vector, tensoring it with the prescribed zero states of the other blocks would give an additional global zero. Global simplicity therefore forces each local block to have a unique zero on its full spinor space.

## Hessian ranks add

For block \(j\), allow its spinor to vary and adjust the final pair parity to keep the total state positive, while fixing every other block in its prescribed state. After removing the common zero line, this gives the excitation space
\[
\mathcal H_j^{\mathrm{exc}}
=\psi_1\otimes\cdots\otimes
(\psi_j^\perp\text{ in its full block spinor space})
\otimes\cdots\otimes\psi_{a+b}.
\]
The displayed notation suppresses the uniquely determined final-pair parity. These excitation subspaces are mutually orthogonal and invariant under \(H_0\). On \(\mathcal H_j^{\mathrm{exc}}\), the global reduced inverse equals the local inverse of \(h_j\), because all other blocks annihilate their prescribed states.

Use within-block quartics for every block, and also the one-final-index/three-Golay-index directions for each Golay block. These are distinct actual coefficient directions for different blocks, even though the final parity pair is shared. Their error images lie in the respective orthogonal excitation spaces. Therefore the Hessian restriction is block diagonal. Equations (4)–(5) apply independently and their ranks add, proving (1).

## Relation to the quotient-definiteness question

The Spin tangent remains in the Hessian radical, as established in [balanced critical averaging](balanced-critical-average.md). The present result does not manufacture a positive-definite annihilator compression on the quotient \(E/E_{\mathrm{spin}}\), nor does it prove a universal positive-semidefinite dual certificate there.

Instead it gives a concrete applicability conclusion for an actual unbounded family: every globally simple zero in these complete fixed-state annihilators already has Hessian rank at least three. Its local spectral mass is therefore \(O(\varepsilon)\) by Morse splitting, without invoking the rank-zero or rank-one quotient criterion.

The conclusion is unchanged by stabilizer-sign choices and Spin conjugation. It does not cover a general quartic-flat nonproduct state, a state not equivalent to these block-code families, or a multiple-zero configuration. Neighborhood constants can still deteriorate near loss of simplicity. Those are genuine remaining gaps in a global finite-density proof.
