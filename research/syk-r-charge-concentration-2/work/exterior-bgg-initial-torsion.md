# BGG initial torsion and a structural obstruction

Date: 2026-10-22. Status: proved linear-presentation theorem and explicit obstruction to a structural sheaf argument; no new RC vanishing. This continues the [second-syzygy reduction](exterior-syzygy-gap-route.md) and [line-fiber calculation](exterior-bgg-line-fiber.md). The root entry and the input question were read in full. No finite-instance multiplication matrix or rank certificate was computed.

For odd \(q\ge5\), the BGG module at the first missing degree has a much shorter description than the original Cartan strand. If \(H_C^p=0\) for \(p\le q\), then
\[
\boxed{
M_C(2q+1)
\cong
\operatorname{coker}\!\left[
S(-1)\otimes(H_C^{q+2})^*
\longrightarrow
S\otimes(H_C^{q+1})^*
\right].
}
\tag{1}
\]
The arrow is the transpose of the actual multiplication \(V\otimes H_C^{q+1}\to H_C^{q+2}\), with polynomial coefficients. Thus the whole target module, including its irrelevant torsion, is the first linear presentation attached to the cohomology module.

The last part of this note constructs, for every odd \(q\ge5\), an abstract exterior module with the same lower gap, duality, residue Euler indices, and contraction-annihilator identities, but for which the module on the right of (1) is \(\mathbb C\) in degree zero. Its sheaf is zero. This model is not asserted to arise from an actual coefficient \(C\). It proves that those structural properties, even taken together, cannot close the BGG route.

## Convention

Let \(E=\Lambda V\), \(\dim V=N\), \(S=\operatorname{Sym}(V^*)\), and \(C\in E_q\). Put
\[
A=E/(C),\qquad I=(C),\qquad K=\operatorname{Ann}_E(C),\qquad H=K/I.
\]
The exterior grading is positive, and \(B(-a)_p=B_{p-a}\). For a graded exterior module \(B\), write
\[
\mathcal L(B)^{-p}=S(-p)\otimes B_p^*,
\]
with differential the transpose of exterior multiplication. This is an exact contravariant functor from exterior modules to complexes, and
\[
\mathcal L(B(-a))=\mathcal L(B)[a](-a).
\tag{2}
\]
The Koszul complex \(\mathcal L(E)\) has only the homology \(\mathbb C\) in cohomological degree zero. The Cartan/BGG identification used here is
\[
H^{-p}(\mathcal L(A))_j
\cong\operatorname{Tor}_{j-p}^E(A,\mathbb C)_j^*.
\tag{3}
\]
This convention is the explicit dual Cartan version of [Eisenbud–Fløystad–Schreyer, Proposition 2.3](https://arxiv.org/pdf/math/0104203). The argument below uses elementary exact sequences and proves the additional statements directly.

Assume
\[
H_p=0\quad(p\le q).
\tag{4}
\]
Then \(K_p=0\) for \(p<q\), \(K_q=\mathbb C C\), and \(C\ne0\). The accepted generic lower-gap theorem supplies (4) for \(N>3q\).

## A gap in the minimal resolution

The beginning of a minimal exterior resolution of \(A\) is
\[
F_0=E,\qquad F_1=E(-q),\qquad
F_2=E(-2q)\oplus
\bigoplus_{p\ge q+1} E(-p-q)^{\mu_p(H)}.
\tag{5}
\]
The first summand of \(F_2\) is the relation \(C^2=0\). Minimality means every entry of every later differential has positive exterior degree. Consequently
\[
\beta^E_{i,j}(A)=0
\qquad(i\ge2,\ j<2q+i-2).
\tag{6}
\]
In the BGG complex, this yields the entire homology gap
\[
H^{-p}(\mathcal L(A))=0
\qquad(q\le p\le2q-3).
\tag{7}
\]
Indeed, the terms with homological degree at least two in (3) have \(j-(j-p)=p\ge2q-2\), while \(\operatorname{Tor}_0\) and \(\operatorname{Tor}_1\) occur only on diagonals zero and \(q-1\).

This argument also identifies actual finite-length homology in the principal quotient:
\[
H^{1-q}(\mathcal L(A))=\mathbb C(-q),
\qquad
H^{2-2q}(\mathcal L(A))=\mathbb C(-2q).
\tag{8}
\]
For the second equality, there is one generator at \(\beta_{2,2q}\). A minimal relation in degree \(2q+1\) among the generators in (5) could only use a linear coefficient on this forced summand: constant coefficients on the other minimal generators are forbidden. Its image is \(vC\). The lower gap gives \(K_1=0\), so \(vC=0\) forces \(v=0\). Thus \(\beta_{3,2q+1}=0\), and minimality propagates this exclusion along the same diagonal for all later terms. The isolated graded piece in (8) is killed by \(S_{>0}\).

In particular, finite-length BGG homology is present in positive homological degree for the actual principal quotients under consideration. A general claim that exterior syzygies or nonfreeness excludes such torsion would be false here.

## The linear presentation theorem

Set \(B=E/K\). Multiplication by \(C\) gives \(I\cong B(-q)\), up to the harmless standard grading sign. The exact sequence
\[
0\longrightarrow I\longrightarrow E\longrightarrow A\longrightarrow0
\]
and (2) give, away from the sole Koszul homology position,
\[
H^i(\mathcal L(A))
\cong H^{i+q-1}(\mathcal L(B))(-q).
\tag{9}
\]
For \(i=1-2q\), this reads
\[
M_C:=H^{1-2q}(\mathcal L(A))
\cong H^{-q}(\mathcal L(B))(-q).
\tag{10}
\]

Next use
\[
0\longrightarrow H\longrightarrow A\longrightarrow B\longrightarrow0.
\]
Contravariance supplies the exact sequence of complexes
\[
0\longrightarrow\mathcal L(B)
\longrightarrow\mathcal L(A)
\longrightarrow\mathcal L(H)\longrightarrow0.
\]
For \(q\ge5\), both \(p=q\) and \(p=q+1\) lie in the gap (7). The resulting connecting map is therefore an isomorphism
\[
H^{-q-1}(\mathcal L(H))
\xrightarrow{\ \sim\ }
H^{-q}(\mathcal L(B)).
\tag{11}
\]
Since \(H\) vanishes below degree \(q+1\), its BGG complex ends at \(-q-1\). Its top homology is the cokernel
\[
H^{-q-1}(\mathcal L(H))
=\operatorname{coker}\!\left[
S(-q-2)\otimes H_{q+2}^*
\longrightarrow S(-q-1)\otimes H_{q+1}^*
\right].
\tag{12}
\]
Combining (10)–(12) proves (1). All sequences use the same actual coefficient \(C\). No extension to independent matrix entries occurs.

The exclusion of \(q=3\) from this full-module statement has a concrete reason: \(q+1=2q-2\), so the second module in (8) occupies one of the positions used in (11). It can contribute a finite-length correction. The initial-degree identification with \((H_C^{q+1})^*\) remains valid, as already proved in the earlier note; this note does not need a full-module cubic assertion.

## Fiber and generation

Write \(U=H_C^{q+1}\), \(W=H_C^{q+2}\), and \(T_C=M_C(2q+1)\). Formula (1) has two immediate consequences:
\[
(T_C)_0=U^*,\qquad T_C\text{ is generated in degree zero}.
\tag{13}
\]
At a line \(L=\mathbb C\ell\subset V\), cokernel base change gives
\[
\widetilde T_C\otimes k(L)
\cong
\ker(\ell:U\longrightarrow W)^*.
\tag{14}
\]
This uses a presentation of the module, so it needs no general base-change assumption for homology sheaves. It agrees with the earlier quotient-form description at \(N=3q+3\). In particular, the critical quotient locus is also the locus of linear forms that kill a nonzero class in \(H_C^{q+1}\).

The sheaf \(\widetilde T_C\) is globally generated. Hence
\[
H^0(\mathbb P(V),\widetilde T_C)=0
\quad\Longleftrightarrow\quad
\widetilde T_C=0.
\tag{15}
\]
The implication from left to right follows because the generating sections in (1) would all vanish. Thus, at the initial twist relevant to RC, the earlier global-section requirement is exactly emptiness of the critical locus. It is not an additional independent geometric condition. The remaining distinction is entirely the finite-length part:
\[
\widetilde T_C=0\quad\Longrightarrow\quad
(T_C)_0=H^0_{\mathfrak m_S}(T_C)_0.
\tag{16}
\]
Equation (16) does not assert that this vector space vanishes.

## An Euler-compatible obstruction

Here is an explicit abstract model showing why (16) cannot be completed from the existing formal structures alone. Set \(N=3q+3\), \(a=q+1\), and let \(\mathfrak m_E=E_{>0}\). Define
\[
P=(E/\mathfrak m_E^2)(-a),\qquad
P^\dagger_j=(P_{N-j})^*,\qquad
Q=P\oplus P^\dagger,
\tag{17}
\]
where the dual has the usual graded transpose exterior action. The evaluation pairing makes \(Q\) a self-dual exterior module, with complementary degrees summing to \(N\).

Its only nonzero graded pieces have dimensions
\[
\dim Q_{q+1}=1,\quad
\dim Q_{q+2}=N,\quad
\dim Q_{2q+1}=N,\quad
\dim Q_{2q+2}=1.
\tag{18}
\]
Moreover, \(\mathfrak m_E^2Q=0\), and the first multiplication map
\[
V\otimes Q_{q+1}\longrightarrow Q_{q+2}
\]
is an isomorphism. Its normalized top BGG module is consequently
\[
\operatorname{coker}[S(-1)\otimes V^*\longrightarrow S]
=\mathbb C.
\tag{19}
\]
Every nonzero \(\ell\) acts injectively on \(Q_{q+1}\), so all the fibers (14) are zero. The entire initial class is irrelevant torsion.

One can additionally impose every residue Euler index from the RC problem. Let \(R\) be the semisimple exterior module with the RC-prescribed dimensions at the unique central degrees and zero elsewhere; positive-degree exterior elements act as zero. Its dimensions are nonnegative without assuming the missing RC case. Indeed, the accepted lower gap and duality already leave only the interval \([q+1,2q+2]\); all residues except the two occurring twice in that interval have their unique dimensions fixed by the actual cohomology. For the remaining two residues, positivity follows from the explicit bound below. Top-wedge symmetry gives \(R\) a graded perfect pairing. In the two central degrees \(q+2\) and \(2q+1\), their common dimension is
\[
d_q=\binom N{q+2}-\binom N{q+1}-\binom N2+N.
\tag{20}
\]
There are enough copies in these two degrees to remove \(N-1\) of each. Indeed,
\[
\binom N{q+2}-\binom N{q+1}
=\frac q{q+2}\binom N{q+1}
\ge\frac35\binom N3
=\frac{N-2}{5}\binom N2
\ge2\binom N2,
\]
because \(q\ge3\), \(N\ge12\), and \(3\le q+1\le N/2\). Thus \(d_q\ge\binom N2+N>N-1\).

Let \(R'\) denote the module after this symmetric removal and put
\[
\widehat H=R'\oplus Q.
\tag{21}
\]
Relative to the RC profile, \(\widehat H\) has exactly one additional dimension in each of
\[
q+1,\quad q+2,\quad2q+1,\quad2q+2.
\tag{22}
\]
The pairs \((q+1,2q+1)\) and \((q+2,2q+2)\) differ by \(q\), so their contributions cancel in each residue Euler characteristic. Therefore \(\widehat H\) has precisely the prescribed \(\chi_a(N,q)\) for every residue.

This single construction satisfies all of the following simultaneously:

* It vanishes in degrees \(p\le q\) and, by duality, in degrees \(p\ge2q+3\).
* It has a perfect graded exterior-equivariant pairing in complementary degrees.
* It has exactly the required residue Euler indices.
* Every exterior element of degree at least two annihilates it. In particular, both \(C\) and every degree-\((q-1)\) contraction \(\iota_\varphi C\) act as zero for every \(q\ge3\).
* Its first linear presentation is \(\mathbb C\), so its initial-degree class is nonzero while its corresponding BGG sheaf and every linear-annihilator fiber are zero.

The contraction-annihilator property is included because actual cohomology satisfies it: the identity obtained by contracting \(Cx=0\) expresses \((\iota_\varphi C)x\) as a multiple of \(C\). Thus even adding that differential identity to duality and the index does not invalidate the abstract model.

The model is not a counterexample to RC. No coefficient realizing \(\widehat H\) has been constructed, and realizability as \(\operatorname{Ann}(C)/(C)\) is a substantive extra condition. The result instead isolates a genuine limitation of the proposed method: a proof must use more of that principal-annihilator structure, or full-coefficient genericity, than the window, duality, index, contraction annihilation, and pointwise quotient geometry.

## Higher action

The elementary model above kills every higher exterior action, whereas actual generic cohomology satisfies stronger higher-form action bounds. That particular feature is unnecessary for the obstruction. The following variation retains a large degree-\((q-1)\) action while keeping the target module equal to \(\mathbb C\).

Fix any \(C\in E_q\), and let
\[
J_C=(\iota_\varphi C:\varphi\in V^*),\qquad
B=E/(J_C+\mathfrak m_E^{q+1}),\qquad
P=B(-q-1),\qquad Q=P\oplus P^\dagger.
\tag{23}
\]
Euler contraction gives \(C\in J_C\). The module \(Q\) is self-dual, is annihilated by every contraction of \(C\), and has the same support interval as before. For \(q\ge5\), its initial multiplication \(V\otimes Q_{q+1}\to Q_{q+2}\) is still injective, because \(B_0=\mathbb C\) and \(B_1=V\). Its initial BGG module is again exactly \(\mathbb C\). On its unique initial generator, multiplication by \(E_{q-1}\) has rank
\[
\dim B_{q-1}\ge\binom N{q-1}-N.
\tag{24}
\]
Thus initial torsion in this model coexists with a large higher-form action. Formula (24) follows because \(J_C\) has at most \(N\) generators in degree \(q-1\), and the truncation starts only in degree \(q+1\).

The same Euler correction remains possible. At a central degree \(p=q+1+r\), \(1\le r\le q\), write \(d_p=\dim R_p\). Then
\[
\dim Q_p\le\binom Nr+\binom N{q+1-r}\le\binom Nq+N,
\]
whereas
\[
d_p\ge\binom N{q+2}-\binom N{q+1}-\binom N2.
\tag{25}
\]
For (25), the central binomial coefficient is at least \(\binom N{q+2}\), the two adjacent negative coefficients have sum at most \(\binom N{q+1}+\binom N2\), and any further Euler terms are positive. Both fixed-sum upper bounds follow from convexity of \(k\mapsto\binom Nk\) on \(1\le k\le q+1\). One can see this directly from \(\binom N{k+1}/\binom Nk>2\) for \(k\le q\), which makes the successive differences strictly increasing.

There is uniformly enough room, since
\[
\begin{aligned}
\binom N{q+2}-\binom N{q+1}-\binom Nq
&=\frac{q^2-2}{(q+1)(q+2)}\binom Nq\\
&\ge\frac12\binom Nq
\ge\frac12\binom N3
>\binom N2+N
\end{aligned}
\tag{26}
\]
for \(q\ge5\), \(N=3q+3\ge18\). The last inequality is equivalent to \((N-8)(N-1)>12\). Equations (25)–(26) give \(d_p>\dim Q_p\) in every central degree.

Remove \(\dim Q_p\) trivial summands from \(R_p\) at each central degree, except remove only \(\dim Q_p-1\) at \(p=q+2,2q+1\), and then add \(Q\). This yields the same four extra dimensions (22), preserving every Euler index and perfect duality. Its first BGG module remains \(\mathbb C\), all contractions of the chosen \(C\) act as zero, and (24) holds for every nonzero initial class. This is still an abstract module construction, not a principal-annihilator realization. It shows that excluding the elementary square-zero model by a higher-action lower bound alone does not dispose of the initial-torsion issue.

## Consequence for continuation

The geometric target is now simpler and sharper. At \(N=3q+3\), proving that all quotient critical loci disappear proves \(\widetilde T_C=0\), and global sections at the relevant initial twist then vanish automatically. It still leaves exactly the degree-zero torsion of the explicit linear presentation (1). Equations (17)–(22) prove that the presently available abstract structures permit that torsion even with the correct Euler indices.

A continuation must exclude this behavior for the actual cohomology of a generic single odd form. An appropriate new input would constrain the first two cohomology degrees as an exterior module in a way unavailable to \(\widehat H\), or directly control the principal-annihilator realization. Neither an empty set-theoretic support nor a general appeal to BGG equivalence establishes that input.

The subsequent [principal quadratic transfer](principal-quadratic-bgg-transfer.md) supplies such an additional realizability restriction for odd \(q\ge7\). It excludes both abstract models above because their central semisimple summand violates a forced BGG residue-field module. It also proves \(T_C(-2)\cong\mathcal B_C^{q+4}\), so any actual initial torsion must have a quadratic BGG partner. This is a precise cancellation mechanism, not a proof that every torsion model is impossible. The [continuation record](continuation-20261022-principal.md) states the remaining generic vanishing and coefficient-denominator questions.
