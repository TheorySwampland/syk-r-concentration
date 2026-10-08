# A stable Veronese and matching-complex reformulation

Date: 2026-10-06.

Status: complete derivation submitted for fresh review. This note proves a reformulation and a finite reduction; it does not prove a new instance of RC. The construction arose from the root agent's universal-complex observation and was independently checked at the map level by two agents. The finite coefficient-degree reduction is included below for review.

The unit's full entry, input guide, and frozen conjecture were read. The accepted cubic all-dimension theorem and uniform injection below degree \(q\) are treated as inputs, without replaying their certificates. All vector spaces are over \(\mathbb C\), and \(q\ge3\) is odd.

## Universal complex

Fix \(V=\mathbb C^N\), let \(A=\Lambda^qV\), and put

\[
S=\operatorname{Sym}(A^*),\qquad M=\dim A=\binom Nq.
\]

Choose a basis \(a_I=e_I\) of \(A\) with coordinate functions \(c_I\), and write the universal form as

\[
\mathcal C=\sum_I c_Ia_I\in S_1\otimes A.
\]

The universal differential is multiplication by \(\mathcal C\). It has coefficient degree one and physical degree \(q\):

\[
\delta:S_d\otimes\Lambda^pV
\longrightarrow S_{d+1}\otimes\Lambda^{p+q}V.
\]

Its square is zero because \(q\) is odd. Define its coefficient-degree piece of cohomology by

\[
\mathcal H_{d,p}=
\frac{\ker(\delta:S_d\otimes\Lambda^pV\to
S_{d+1}\otimes\Lambda^{p+q}V)}
{\delta(S_{d-1}\otimes\Lambda^{p-q}V)}.
\]

Negative coefficient degrees and exterior degrees outside \(0,\ldots,N\) mean zero. For fixed \(p\), the direct sum \(\mathcal H_p=\bigoplus_{d\ge0}\mathcal H_{d,p}\) is a finitely generated graded \(S\)-module: it is a quotient of a submodule of the finite free module \(S\otimes\Lambda^pV\).

Let \(F=\operatorname{Frac}(S)\). Localization is exact, so \(\mathcal H_p\otimes_SF\) is the cohomology of the exterior complex at the generic coefficient point. Thus

\[
h_{\mathrm{gen}}^p=\operatorname{rank}_S\mathcal H_p,
\tag{1}
\]

and generic vanishing is equivalent to \(\mathcal H_p\) being torsion.

This last condition is not ordinarily equivalent to \(\mathcal H_{d,p}=0\) for all \(d\), or even for large \(d\). A torsion module such as \(S/(c_1)\) can have nonzero homogeneous components of arbitrarily large degree.

## Duality and the actual differential

Put \(s=N-p\). Dualize the three-term complex defining \(\mathcal H_{d,p}\), and tensor with \(\det V\). The perfect wedge pairing gives

\[
(\Lambda^pV)^*\otimes\det V\cong\Lambda^{N-p}V.
\]

In characteristic zero, the dual of \(S_d\) identifies naturally with \(\operatorname{Sym}^dA\); equivalently one can use divided powers and then apply the usual factorial normalization. The resulting three terms are

\[
\operatorname{Sym}^{d+1}A\otimes\Lambda^{s-q}V
\longrightarrow
\operatorname{Sym}^dA\otimes\Lambda^sV
\longrightarrow
\operatorname{Sym}^{d-1}A\otimes\Lambda^{s+q}V.
\tag{2}
\]

After nonzero rescaling of terms, the differential on this complex is

\[
\partial(a_1\cdots a_d\otimes b)
=\sum_{i=1}^d
a_1\cdots\widehat{a_i}\cdots a_d
\otimes(a_i\wedge b).
\tag{3}
\]

This is a statement about the actual maps. To check the exterior sign, identify a complementary vector \(b\) with the functional \(\alpha\mapsto[\alpha\wedge b]_{\mathrm{top}}\). The adjoint of \(\alpha\mapsto C\wedge\alpha\), with \(\alpha\) of physical degree \(p\), takes \(b\) to \((-1)^{qp}C\wedge b\), since

\[
[C\wedge\alpha\wedge b]_{\mathrm{top}}
=(-1)^{qp}[\alpha\wedge C\wedge b]_{\mathrm{top}}.
\]

These signs depend only on the chain term and can be removed by termwise multiplication by \(\pm1\). Likewise the factorial choices in dualizing symmetric powers give only nonzero scalar normalizations. Formula (3) squares to zero because its two contributions for indices \(i,j\) cancel using \(a_i\wedge a_j=-a_j\wedge a_i\).

In particular, the homology of (2) is

\[
\mathcal H_{d,p}^*\otimes\det V.
\tag{4}
\]

Its total polynomial degree in \(V\) is

\[
L=qd+s=qd+N-p,
\]

which is constant along (2).

## Stable transposition

For \(d,s\ge0\), define a stable polynomial functor \(\mathcal K_{d,s}^{(q)}\) as the homology at the middle of

\[
\Lambda^{d+1}(\operatorname{Sym}^qW)\otimes
\operatorname{Sym}^{s-q}W
\longrightarrow
\Lambda^d(\operatorname{Sym}^qW)\otimes
\operatorname{Sym}^{s}W
\longrightarrow
\Lambda^{d-1}(\operatorname{Sym}^qW)\otimes
\operatorname{Sym}^{s+q}W.
\tag{5}
\]

Here negative symmetric exponents give zero. The maps are ordinary Koszul differentials formed from multiplication in \(\operatorname{Sym}W\). All terms have total polynomial degree \(L=qd+s\).

One can regard (5) as a complex of polynomial functors, or evaluate it on an auxiliary space \(W\) of dimension at least \(L\), where every degree-\(L\) Schur functor is detected. This is the stable sense used throughout this note.

Write

\[
\mathcal K_{d,s}^{(q)}
\cong\bigoplus_{\mu\vdash L}
\mathbf S_\mu^{\oplus m_\mu(d,s,q)}.
\tag{6}
\]

**Theorem.** The multiplicities in (6) determine universal exterior cohomology by

\[
\mathcal H_{d,p}^*\otimes\det V
\cong
\bigoplus_{\substack{\mu\vdash qd+N-p\\\mu_1\le N}}
\bigl(\mathbf S_{\mu'}V\bigr)^{\oplus m_\mu(d,N-p,q)}.
\tag{7}
\]

Here \(\mu'\) is the transposed partition. Thus vanishing of \(\mathcal H_{d,p}\) is exactly the absence in \(\mathcal K_{d,N-p}^{(q)}\) of partitions of width at most \(N\).

**Proof through purely odd evaluation.** In the symmetric monoidal category of super vector spaces, evaluate the ordinary polynomial-functor complex (5) on the purely odd vector space \(\Pi V\). Symmetric powers of a purely odd space become ordinary exterior powers:

\[
\operatorname{Sym}^a(\Pi V)\cong\Pi^a\Lambda^aV.
\]

Since \(q\) is odd, \(\operatorname{Sym}^q(\Pi V)\) is itself purely odd with underlying vector space \(A\). Its super exterior power of order \(d\) has underlying vector space \(\operatorname{Sym}^dA\). Consequently every term of (5), after forgetting the common total parity \(L\), becomes the corresponding term of (2).

For the differential, the ordinary omission sign \((-1)^{i-1}\) in Koszul comultiplication is canceled by moving the odd \(i\)-th \(q\)-block past the preceding \(i-1\) odd blocks. The remaining coefficient-factor sum has all positive signs. Multiplication on \(\operatorname{Sym}(\Pi V)\) becomes exterior multiplication on \(\Lambda V\). Hence the actual map becomes (3), with the same harmless normalization conventions as above.

At total degree \(L\), polynomial functors in characteristic zero are described by representations of the finite symmetric group \(\mathfrak S_L\). Purely odd evaluation tensors the corresponding representation by the sign character, which sends the irreducible indexed by \(\mu\) to the irreducible indexed by \(\mu'\). Thus the evaluated Schur functor is \(\Pi^L\mathbf S_{\mu'}V\). Exactness is preserved: the finite group algebra is semisimple, so taking the multiplicity representation, tensoring by sign, and evaluating on \(V\) all commute with homology. Finally \(\mathbf S_{\mu'}V\) vanishes precisely when \(\ell(\mu')=\mu_1>N\). This gives (7).

For a direct check of the block permutation sign, the polarized term \(\operatorname{Sym}^d(\Lambda^q)\otimes\Lambda^s\) comes from the subgroup \((\mathfrak S_q\wr\mathfrak S_d)\times\mathfrak S_s\), with sign characters inside the \(q\)-blocks, a trivial block-permutation character, and a sign character on the final \(s\)-block. Tensoring by the ambient sign cancels the internal and final signs. Swapping two \(q\)-blocks contributes \((-1)^{q^2}=-1\), so the block-permutation character becomes the sign character of \(\mathfrak S_d\). This is exactly \(\Lambda^d(\operatorname{Sym}^q)\otimes\operatorname{Sym}^s\). Merging a chosen block into the final block then gives the Koszul omission sign. This checks the map-level argument without relying only on a plethysm identity.

**Finite-dimension warning.** Evaluating (5) on \(W=\mathbb C^N\) before applying transposition is incorrect. It imposes the additional cutoff \(\ell(\mu)\le N\), whereas the physical exterior problem imposes only \(\mu_1\le N\). For example, \(\operatorname{Sym}^d(\Lambda^3\mathbb C^3)=\det^d\) is nonzero for every \(d\); its stable transpose has partition \((3^d)\), whose width is three but whose length is unbounded.

Also, transposition preserves multiplicity spaces and vanishing, not dimensions evaluated on different spaces. Taking dimensions in (7) gives the exact formula

\[
\dim\mathcal H_{d,p}
=\sum_{\substack{\mu\vdash qd+N-p\\\mu_1\le N}}
m_\mu(d,N-p,q)\,
\dim\mathbf S_{\mu'}\mathbb C^N.
\tag{8}
\]

## Generic rank and the torsion distinction

For any finitely generated graded module over a polynomial ring in \(M\) variables, its Hilbert function has leading term equal to its rank times that of the ring; a torsion module contributes lower growth. Combining this fact with (1) and (8) gives

\[
h_{\mathrm{gen}}^p
=\lim_{d\to\infty}
\frac{
\displaystyle\sum_{\substack{\mu\vdash qd+N-p\\\mu_1\le N}}
m_\mu(d,N-p,q)\dim\mathbf S_{\mu'}\mathbb C^N}
{\displaystyle\binom{d+M-1}{M-1}}.
\tag{9}
\]

The limit exists. For \(M=1\), interpret this in the usual way: torsion graded modules have zero components in sufficiently large degree. Formula (9), rather than mere nonvanishing of a Koszul class, expresses the generic cohomology rank in the general physical degree.

For \(p<q\), there is no incoming boundary, so \(\mathcal H_p\) is a submodule of a free module and is torsion-free. Generic vanishing then forces every \(\mathcal H_{d,p}\) to vanish. Consequently the accepted generic injection theorem for \(p<q\) gives exact stable width exclusions in (7), at every coefficient degree \(d\), in its proven parameter range.

## Saturation at the first boundary

The same torsion-free conclusion holds at physical degree \(p=q\), provided \(N>q\).

**Lemma.** For \(N>q\), the submodule \(S\mathcal C\subset S\otimes A\) is saturated. Hence

\[
\mathcal H_q=
\ker(\mathcal C\wedge-:S\otimes A\to S\otimes\Lambda^{2q}V)
\,/\,S\mathcal C
\]

is torsion-free.

**Proof.** There are at least two coefficient variables, and the coordinates \(c_I\) of \(\mathcal C\) have greatest common divisor one in the unique factorization domain \(S\). If \(z=f\mathcal C\in S\otimes A\) for \(f\in F\), write \(f=a/b\) with coprime \(a,b\in S\). Polynomiality of every coordinate \(ac_I/b\) forces \(b\) to divide every \(c_I\), so \(b\) is a unit. Thus

\[
F\mathcal C\cap(S\otimes A)=S\mathcal C.
\]

This says that \((S\otimes A)/S\mathcal C\) is torsion-free. Its submodule \(\mathcal H_q\) is therefore torsion-free as well.

The exception \(N=q\) matters: then there is only one variable, \(S\mathcal C=cS\otimes\det V\), and the quotient is torsion. No first-boundary application below uses that case.

It follows that, for \(N>q\),

\[
h_{\mathrm{gen}}^q=0
\quad\Longleftrightarrow\quad
\mathcal H_{d,q}=0\ \hbox{for every }d\ge0.
\tag{10}
\]

At \(N=3q+1\), the only lower degree beyond the accepted injection theorem is \(p=q\). Indeed the strict lower window condition is \(p<q+\tfrac12\). All \(p<q\) are covered by that theorem, and exterior duality gives the upper half. This dimension is even, so fixed RC and GCW coincide. Thus

\[
\mathrm{RC}_{3q+1,q}
\Longleftrightarrow
\mathrm{GCW}_{3q+1,q}
\Longleftrightarrow
\left[
m_\mu(d,2q+1,q)=0
\text{ for every }d\ge0\text{ and every }\mu_1\le3q+1
\right].
\tag{11}
\]

Equation (11) is an exact uniform reformulation of the first boundary. No width-vanishing theorem establishing its right-hand side is asserted here.

## A finite coefficient-degree reduction

The infinite quantifier over coefficient degree in (10) can be replaced by one finite, generally enormous degree.

**Proposition.** Assume \(N>q\), and put

\[
D=\binom Nq-2=M-2.
\]

Then

\[
h_{\mathrm{gen}}^q=0
\quad\Longleftrightarrow\quad
\mathcal H_{D,q}=0.
\tag{12}
\]

**Proof.** The forward implication is (10). Suppose conversely that generic cohomology at \(q\) is nonzero. The matrix \(L_{\mathcal C}:F\otimes A\to F\otimes\Lambda^{2q}V\) has kernel dimension at least two, because it contains \(F\mathcal C\) and at least one additional direction. Its rank \(r\) therefore satisfies \(r\le M-2=D\).

Choose a nonzero \(r\times r\) pivot minor. Cramer's rule gives a basis of the rational kernel whose denominators are that determinant. Multiplying the basis vectors by the determinant gives homogeneous polynomial kernel vectors of coefficient degree \(r\): the free coordinate is the degree-\(r\) determinant, and the pivot coordinates are adjugate-times-column entries of the same degree. The chosen independent rows span the full row space over \(F\), so these vectors solve the entire matrix equation, not merely the pivot-row subsystem.

Since they span a kernel of dimension at least two over \(F\), at least one vector \(z\) is not in \(F\mathcal C\). Its class in \(\mathcal H_{r,q}\) is nonzero. Multiplying by any nonzero homogeneous polynomial of degree \(D-r\) preserves its nonzero class, because \(\mathcal H_q\) is torsion-free. Thus \(\mathcal H_{D,q}\ne0\). The case \(r=0\) uses the empty minor of determinant one and constant kernel vectors, with the same conclusion.

Combining (7), (11), and (12), the first boundary is equivalent to absence of partitions of width at most \(3q+1\) in just

\[
\mathcal K^{(q)}_{D,\,2q+1},
\qquad D=\binom{3q+1}{q}-2.
\tag{13}
\]

This is finite but not computationally small. It supplies a precise representation-theoretic target, not an efficient certificate or a proof of its vanishing.

## Matching-complex interpretation

Let \(\mathsf M_q(L)\) be the matching complex of the complete \(q\)-uniform hypergraph on \(L\) vertices: its vertices are the \(q\)-subsets of \([L]\), and a simplex is a collection of pairwise disjoint such subsets.

For \(L=qd+s\), the multiplicity \(m_\mu(d,s,q)\) is the multiplicity of the Specht representation \([\mu]\) in

\[
\widetilde H_{d-1}(\mathsf M_q(L);\mathbb C).
\tag{14}
\]

Here is the direct chain identification. Evaluate (5) on \(W=\mathbb C^L\), and take the multilinear weight \((1,\ldots,1)\). A basis vector consists of \(d\) disjoint squarefree monomials of degree \(q\), together with the monomial on their complement. The exterior order of the \(d\) monomials orients a simplex of dimension \(d-1\). The Koszul differential removes one monomial from the exterior part and multiplies it into the complementary factor, exactly the augmented simplicial boundary with its usual sign. Thus multilinear homology is (14). In degree \(L\), the multilinear weight of \(\mathbf S_\mu(\mathbb C^L)\), with basis-permutation action, is \([\mu]\). This proves the multiplicity statement.

This is the one-factor specialization of Raicu's [Theorem 2.1 and its proof, pp. 1208–1209](https://ems.press/content/serial-article-files/32122?nt=1), which attributes the correspondence to Karaguezian–Reiner–Wachs, Theorem 5.3. Its ordinary Koszul maps and the multilinear chain argument were read in full for this use.

The same source's Theorem 2.2 gives vanishing when \(L\ge d(q+1)+q\). With \(L=qd+s\), this becomes only \(d\le s-q\). At the first boundary \(s=2q+1\), it controls \(d\le q+1\). It does not cover all coefficient degrees or the degree \(D\) in (13), and it makes no width-specific assertion that would close that gap.

Consequently (11) can equally be stated as a width exclusion for the representations in the homology of complete uniform matching complexes. This is a different use of a matching complex from acyclic matching on the raw exterior multiplication matrix: the latter's sharp obstruction is recorded separately in [matching-probe.md](../msg/matching-probe.md).

## Prior-work scope and open step

A targeted text search over the local upstream work and output for Veronese, supervector, transpose near syzygy, and matching complex found several uses of Veronese cycles and surfaces in the adjacent Laughlin construction. The [older endpoint literature scope](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/endpoint-resonance-literature-scope.md) also lists an unsuccessful search on exterior Veronese algebras. The inspected matches did not contain the universal-coefficient duality, stable Schur transposition, or exact first-boundary equivalence proved here. This is a bounded comparison with the local snapshot, not a literature novelty claim.

The missing step is specific: prove the width exclusion in (11), or its finite form (13), for all odd \(q\). More generally, a full universal RC proof by this bridge must control the weighted growth in (9) at every lower physical degree; the saturation argument at \(p=q\) does not automatically extend to \(p>q\). Neither ordinary Veronese nonvanishing nor unrestricted matching homology answers that question.
