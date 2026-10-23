# Quadratic BGG transfer for an actual principal differential

Date: 2026-10-22. Status: proved structural theorem and explicit cancellation mechanism for actual coefficients; no new RC vanishing. The root entry was reread in full. No finite-parameter rank calculation or enumeration was performed.

The [initial-torsion note](exterior-bgg-initial-torsion.md) identifies the first missing cohomology with the generators of a linear BGG module, but abstract exterior modules do not capture all conditions imposed by an actual principal differential. This note supplies an additional condition: the linear BGG complex of \(H_C\) admits a quadratic differential, determined up to homotopy by the same coefficient \(C\), whose total homology is one copy of the residue field.

Prior local work already records the weighted Koszul construction, finite transfer, the degree shifts of its higher terms, and quadratic pairing of the two high and low fiber positions at a first failure: see [BGG structure and the exterior Jacobian obstruction, “What BGG retains”](../../syk-r-charge-concentration/msg/bgg-global-structure.md). Those mechanisms are inherited here. The additional results of this note are the exact global four-module pairings, the forced central residue-field module, the explicit all-layer exceptions, and their application to the initial-torsion module and earlier obstruction models.

At the first wall, this quadratic operation gives an exact pairing of the target BGG module with another linear-homology module. Thus principal realizability does not, by itself, make initial torsion disappear: it supplies a precise quadratic operation through which that torsion can cancel. All statements below concern actual \(H_C=\operatorname{Ann}(C)/(C)\), not auxiliary module models.

## Statement

Let \(q\ge7\) be odd, let \(N=3q+3\), and let \(C\in\Lambda^qV\), \(\dim V=N\), satisfy the accepted lower-gap condition
\[
H_C^p=0\qquad(p\le q).
\tag{1}
\]
Top-wedge duality then gives
\[
H_C^p=0\qquad(p\notin[q+1,2q+2]).
\tag{2}
\]
The generic lower-gap theorem supplies a nonempty full-coefficient open on which these hypotheses hold.

Set \(S=\operatorname{Sym}(V^*)\), with coordinates \(x_1,\ldots,x_N\), and write
\[
\ell=\sum_i x_i e_i.
\]
Use the forward linear BGG complex on the actual exterior module \(H_C\). Its homology in exterior degree \(p\) and polynomial degree \(m\) is
\[
\mathcal B_C^{p}{}_m
=
\frac{\ker[\ell:S_m\otimes H_C^p
\longrightarrow S_{m+1}\otimes H_C^{p+1}]}
{\operatorname{im}[\ell:S_{m-1}\otimes H_C^{p-1}
\longrightarrow S_m\otimes H_C^p]}.
\tag{3}
\]
Polynomial pieces with negative degree are zero. Each \(\mathcal B_C^p\) is an \(S\)-module.

There is an induced quadratic operation
\[
\Delta_C:\mathcal B_C^p{}_m
\longrightarrow
\mathcal B_C^{p-q+2}{}_{m+2},
\tag{4}
\]
independent of the choices used to construct a contraction of the principal complex. It gives isomorphisms
\[
\boxed{
\mathcal B_C^{p}(-2)
\xrightarrow{\ \sim\ }
\mathcal B_C^{p-q+2},
\qquad 2q-1\le p\le2q+2.
}
\tag{5}
\]
Among the remaining exterior degrees, the only nonzero module is
\[
\boxed{
\mathcal B_C^{q+5}=\mathbb C(-2),
\qquad
\mathcal B_C^p=0
\quad(q+5<p\le2q-2).
}
\tag{6}
\]
There are no modules outside the interval (2). At \(q=7\), the range following the equality in (6) is empty.

Here and below \(M(-2)_m=M_{m-2}\). Thus (5) says that a class of polynomial degree \(m\) on the high side maps to degree \(m+2\) on the low side. The residue field in (6) is annihilated by all positive-degree elements of \(S\).

## Perturbed Koszul homology

Consider the square-zero operator
\[
D_C=\ell\wedge-+C\wedge-
\tag{7}
\]
on \(S\otimes\Lambda V\). Both summands have odd exterior parity, so they anticommute and \(D_C^2=0\).

Give each \(x_i\) weight \(q-1\), and exterior degree-one vectors weight one. Then \(D_C\) has weight \(q\). The homology of (7), as a weighted \(S\)-module, is
\[
H(S\otimes\Lambda V,D_C)\cong\mathbb C
\quad\text{in weight }N.
\tag{8}
\]
This follows from an explicit conjugacy, without any assumption on \(C\).

Let \(\iota_i\) denote contraction by the dual basis vector and define the even operator
\[
A_C=\frac1q\sum_i
\bigl((\iota_iC)\wedge-\bigr)\frac{\partial}{\partial x_i}.
\tag{9}
\]
It is nilpotent because it raises exterior degree by \(q-1\). It has weight zero. Since \(q-1\) is even, direct computation and the exterior Euler identity give
\[
[A_C,\ell\wedge-]=C\wedge-,
\qquad
[A_C,C\wedge-]=0.
\]
Consequently the finite exponentials satisfy
\[
D_C=e^{A_C}(\ell\wedge-)e^{-A_C}.
\tag{10}
\]
The ordinary cochain Koszul differential \(\ell\wedge-\) has homology \(\mathbb C\), represented by a volume form in exterior degree \(N\). Conjugacy preserves its weight and fixes that representative.

The conjugating operators are \(\mathbb C\)-linear, not \(S\)-linear. This distinction does not affect (8): the homology is one-dimensional, and every \(x_i\) acts as zero. Explicitly, \(x_i\) times the volume form is already the \(D_C\)-boundary of the complementary degree-\((N-1)\) monomial, because its additional product with \(C\) vanishes by exterior degree. Thus the resulting \(S\)-module is exactly the residue field, not a module supported at another point.

## Finite transfer

Choose a homogeneous splitting of the finite-dimensional principal complex \((\Lambda V,C\wedge-)\) into its homology and contractible pairs. Write
\[
i:H_C\longrightarrow\Lambda V,
\qquad
\pi:\Lambda V\longrightarrow H_C,
\qquad
h:\Lambda V\longrightarrow\Lambda V,
\]
where \(h\) has exterior degree \(-q\), and choose the usual contraction identities
\[
\pi i=1,\qquad
Ch+hC=1-i\pi,
\qquad h^2=hi=\pi h=0.
\tag{11}
\]
Here \(C\) denotes its multiplication operator. Extend the maps \(S\)-linearly and put \(\delta=\ell\wedge-\).

Eliminating the same contractible pairs after adding \(\delta\) gives the transferred differential
\[
\partial_C
=\sum_{j\ge1}(-1)^{j-1}
\pi\delta(h\delta)^{j-1}i
=\partial_1+\partial_2+\cdots
\tag{12}
\]
on \(S\otimes H_C\). The sum is finite: \(h\delta\) lowers exterior degree by \(q-1\). Formula (12) can equivalently be obtained by expanding \((1+h\delta)^{-1}\) in the ordinary contraction identities. The corrected inclusion and projection are \((1+h\delta)^{-1}i\) and \(\pi(1+\delta h)^{-1}\); these identities give a homotopy equivalence to (7). In particular, \(\partial_C^2=0\) and its homology is (8).

The first term is exactly the induced exterior action,
\[
\partial_1=\ell:H_C^p\longrightarrow S_1\otimes H_C^{p+1}.
\]
The \(j\)-th term has polynomial degree \(j\) and exterior-degree shift
\[
q-j(q-1).
\tag{13}
\]
At the support interval (2), every \(j\ge3\) term vanishes: its largest possible target degree is at most
\[
2q+2+(3-2q)=5<q+1.
\]
Therefore the actual transferred differential is just
\[
\boxed{
\partial_C=\partial_1+\partial_2,
\qquad
\partial_2=-\pi\delta h\delta i.
}
\tag{14}
\]
The operation \(\partial_2\) has polynomial degree two and lowers exterior degree by \(q-2\). Comparing polynomial degrees in \(\partial_C^2=0\) gives
\[
\partial_1^2=0,
\qquad
\partial_1\partial_2+\partial_2\partial_1=0,
\qquad
\partial_2^2=0.
\]
It thus induces the map \(\Delta_C\) in (4) on linear BGG homology. Changing the contraction changes the transferred differential by the usual filtered change of coordinates; its induced map on this homology is the intrinsic second differential of the filtration by polynomial degree.

This is a condition on the actual principal origin of \(H_C\). An arbitrary exterior module with the same dimensions and duality need not admit a quadratic operation (14) whose total homology is (8).

## Exact pairing of linear homology

Filter the transferred module by polynomial degree. The first differential is \(\partial_1\), so the next page is (3), with second differential \(\Delta_C\). The filtration is bounded in every fixed weight, since polynomial variables have positive weight. It therefore converges to the homology (8).

A possible differential on page \(j\) changes polynomial degree by \(j\). Since the total differential changes weight by \(q\), it changes exterior degree by the amount (13). All differentials with \(j\ge3\) consequently vanish for the same support reason used above, whether or not a chosen transferred formula already lacks those terms. The page after \(\Delta_C\) is the final page.

At weight \(N=3q+3\), the only pair \((p,m)\) with \(p\in[q+1,2q+2]\), \(m\ge0\), and
\[
p+(q-1)m=N
\]
is
\[
(p,m)=(q+5,2),
\tag{15}
\]
for \(q\ge7\). Thus the final page is one copy of \(\mathbb C\) at (15), and zero everywhere else.

Within the interval (2), the only possible second differentials go from
\[
p=2q-1,2q,2q+1,2q+2
\quad\text{to}\quad
p-q+2=q+1,q+2,q+3,q+4.
\]
There is no incoming second differential on the high side and no outgoing one on the low side. Neither side contains (15). Every one of these four maps must therefore be injective and surjective, proving (5). The middle degrees admit no second differential at all, giving exactly (6).

The central residue-field module in (6) is forced even if the desired first-gap vanishing holds. It is separate from the optional high-low pairs detecting a first-gap defect.

## Initial torsion has a quadratic partner

Let \(a=q+1\), \(b=2q+2=N-a\). Choosing a volume form identifies \(H_C^b\) with \((H_C^a)^*\), compatibly with the transpose exterior action up to the standard harmless grading sign. Since \(H_C^{b+1}=0\), the top linear-homology module is
\[
\mathcal B_C^b
=\operatorname{coker}\!\left[
S(-1)\otimes(H_C^{q+2})^*
\longrightarrow S\otimes(H_C^{q+1})^*
\right].
\tag{16}
\]
It is exactly \(T_C=M_C(2q+1)\) from the initial-torsion note, after this choice of volume form. Equation (5) gives
\[
\boxed{
T_C(-2)\xrightarrow{\ \sim\ }\mathcal B_C^{q+4}.
}
\tag{17}
\]
In particular,
\[
(H_C^{q+1})^*
\xrightarrow{\ \sim\ }
\mathcal B_C^{q+4}{}_2,
\qquad
H^0_{\mathfrak m_S}(T_C)(-2)
\xrightarrow{\ \sim\ }
H^0_{\mathfrak m_S}(\mathcal B_C^{q+4}).
\tag{18}
\]
The low-side module is generated by these degree-two classes, because \(T_C\) is generated in degree zero.

There is an explicit representative. Take a cycle \(z\in\Lambda^{2q+2}V\) for a top cohomology class. Since \(H_C^{2q+3}=0\), there is a linear-in-\(x\) primitive
\[
u(x)\in S_1\otimes\Lambda^{q+3}V,
\qquad Cu(x)=\ell z.
\tag{19}
\]
Then \(\ell u(x)\) is a \(C\)-cycle of degree \(q+4\), quadratic in \(x\), and its cohomology class is a linear-BGG cycle. Up to the sign in (14), its BGG homology class is \(\Delta_C[z]\). Changing the primitive changes this class by a linear-BGG boundary. Equations (17)–(18) prove that it is nonzero whenever the initial class is nonzero.

Thus every hypothetical first-wall defect forces a nonzero, explicitly lifted quadratic BGG class for the same actual \(C\). It cannot be dismissed by sheafifying the high module: if the initial class is irrelevant torsion, its quadratic partner is irrelevant torsion as well.

## Every later possible even-dimensional defect

The mechanism extends beyond the first wall. Let \(q\ge7\) be odd, let \(a\ge0\), and set
\[
N=2a+q+1.
\]
Suppose an actual coefficient has
\[
H_C^j=0\quad(j<a),
\qquad\text{hence}\qquad
\operatorname{Supp}H_C\subset[a,a+q+1]
\tag{20}
\]
by top-wedge duality. This is the general situation in which \(a\) is the next possible lower degree outside the proposed closed window.

Every transferred term of order at least three still vanishes: its largest possible target is \(a+4-q<a\). The same degree calculation rules out every higher spectral-sequence differential, not merely the terms absent from a chosen transferred formula. The second differential pairs
\[
a+q-2,\ldots,a+q+1
\quad\text{with}\quad
a,\ldots,a+3,
\tag{21}
\]
and the middle range \(a+4,\ldots,a+q-3\) has no possible incoming or outgoing second differential. The only surviving homology of all these pairs and middle modules is the residue field at total weight \(N\).

In particular, put
\[
T_{C,a}=\mathcal B_C^{a+q+1}
=\operatorname{coker}\!\left[
S(-1)\otimes(H_C^{a+1})^*
\longrightarrow S\otimes(H_C^a)^*
\right],
\]
again choosing a volume form for the identification. The quadratic map
\[
T_{C,a}(-2)\longrightarrow\mathcal B_C^{a+3}
\tag{22}
\]
has at most a one-dimensional kernel and cokernel in total. More precisely, a nonzero kernel can occur only on an unshifted source piece
\[
(T_{C,a})_m,\qquad m=\frac a{q-1},
\tag{23}
\]
and a nonzero cokernel can occur only on a target piece
\[
(\mathcal B_C^{a+3})_n,\qquad
n=\frac{a+q-2}{q-1}.
\tag{24}
\]
Nonintegral or negative indices mean that the corresponding exception is impossible. These restrictions follow simply by equating the source or target weight to \(N\). Since each member of (21) has only one possible second-differential partner, its kernel or cokernel is already part of the final page. The two exceptions cannot both occur: the final homology has dimension one. Any exception is annihilated by the irrelevant ideal of \(S\).

Therefore (22) is an isomorphism of whole modules whenever
\[
a\not\equiv0,1\pmod{q-1}.
\]
Regardless of these residues, if \(a>q\), neither exception can affect source degree zero or target degree two. Thus
\[
\boxed{
(H_C^a)^*
\xrightarrow{\ \sim\ }
\mathcal B_C^{a+3}{}_2
\qquad(a>q).
}
\tag{25}
\]
This is an actual-principal statement for every later even-dimensional first-defect layer satisfying (20). The first wall is \(a=q+1\), whose residue is two, so its stronger whole-module isomorphism (17) follows as a special case.

## The earlier obstruction models are excluded

The new condition does distinguish actual principal cohomology from the formal obstruction models already recorded in the initial-torsion note. This does not require another model construction.

In the strengthened model there, \(\widehat H=R'\oplus Q\), where \(R'\) is semisimple as an exterior module. The strict room bound in that construction gives
\[
\dim R'_{q+5}>0.
\]
This degree lies strictly inside the central interval for \(q\ge7\) and is unaffected by either exceptional endpoint correction. Every such semisimple direct summand contributes a free \(S\)-summand to the forward BGG homology \(\mathcal B^{q+5}\), because all its exterior multiplication maps are zero. But (6) requires
\[
\mathcal B_C^{q+5}=\mathbb C(-2),
\]
which has no nonzero free \(S\)-summand. Therefore that strengthened model cannot be \(H_C\) for any coefficient satisfying (1), even though it has the correct duality, Euler indices, contraction annihilation, and large higher-form action. The elementary square-zero model is excluded by the same untouched central semisimple summand.

This proves a genuine additional principal-realizability restriction. It does not prove that every module with nonzero initial torsion violates it: the actual pairing (17) leaves room for a torsion module and its quadratic partner to cancel together.

## Coefficient variation and remaining gap

The two polynomial rings in this discussion must be distinguished. The variables \(x_i\) parameterize the auxiliary linear differential on \(V\); they are not the coefficient variables of the universal \(q\)-form. In particular, the quadratic class (19) does not contradict a theorem excluding universal cycles of low polynomial degree in the coefficients of \(C\).

On a coefficient open where the principal multiplication ranks are constant, the splitting in (11) can be chosen rationally in \(C\). The construction then varies rationally in the full coefficient space and uses no sparse coefficient family. Under \(C\mapsto\lambda C\), one can choose \(h\mapsto\lambda^{-1}h\), so the quadratic operation has coefficient homogeneity \(-1\). Its induced map is intrinsic, but the construction does not supply a polynomial extension across the rank-drop locus or a denominator bound. Clearing denominators may increase coefficient degree; differentiating a polynomial cycle still need not give a cycle.

The universal version locates this obstruction exactly. Write \(R=\mathbb C[c_I]\), let \(\mathcal C\) be the universal form, and let \(\mathcal H^j\) denote its cohomology over \(R\). A universal quadratic spectral differential, when defined on a polynomial representative, has tridegree
\[
(\text{coefficient degree},\text{\(x\)-degree},\text{exterior degree})
=(-1,2,2-q).
\tag{26}
\]
But a generic top class need not already be a cycle for the first linear differential over \(R\). For a polynomial \(\mathcal C\)-cycle \(z\) of exterior degree \(2q+2\) and coefficient degree \(e\), its classes
\[
[e_i z]\in\mathcal H^{2q+3}
\]
vanish after coefficient localization, but may be nonzero \(R\)-torsion. Define
\[
J(z)=\bigcap_i\operatorname{Ann}_R[e_i z].
\tag{27}
\]
This is a nonzero homogeneous ideal, because each displayed class is torsion. For a nonzero homogeneous \(f\in J(z)\), polynomial primitives exist with
\[
\mathcal C u_i=f e_i z,
\qquad
\deg_cu_i=e+\deg_cf-1.
\]
The same lifting formula produces a quadratic BGG cycle of coefficient degree \(e+\deg_cf-1\). Thus the expected coefficient-degree descent is offset by the denominator-clearing degree. It is a genuine descent from \(e\) only when the classes \([e_i z]\) already vanish universally, so one can take \(f\) constant. Reflexivity of the first lower cohomology module alone does not assert vanishing of these different upper-degree torsion classes.

This also explains why the generic support interval cannot simply be imposed on the entire universal spectral sequence. Its additional cohomology outside that interval is coefficient torsion and can contribute differentials before localization. The fixed-coefficient quadratic theorem uses the actual support hypothesis (2) or (20); it does not discard those universal torsion modules.

The new exact mechanism is (17): actual principal realizability pairs the initial obstruction with a quadratic linear-homology class, and the pair cancels in the perturbed Koszul complex. The fact that this total complex always has homology \(\mathbb C\) therefore does not force the initial obstruction to vanish. To deduce RC from this construction, one still needs a reason that the paired quadratic module \(\mathcal B_C^{q+4}\) vanishes generically, or a coefficient-variation theorem forbidding the corresponding rational quadratic operation on a nonzero first-defect module. Neither follows from the transfer itself.

The subsequent [coefficient extension](coefficient-hartogs-bgg-transfer.md) proves that the quadratic map is regular on the full lower-gap open and extends between coefficient reflexive hulls. It also exhibits an unavoidable central BGG module whose hull sections lack polynomial representatives. The [upper-torsion image theorem](upper-torsion-image.md) shows that actual top-cycle products generate the upper obstruction module on the degree-one/two injection open, while preserving the unresolved simultaneous representative-adjustment problem. These strengthen the description of the gap without establishing RC.

## Endomorphism invariant

Added 2026-10-23. The same actual principal differential has an exact invariant stronger than contraction annihilation on \(H_C\): its homotopy annihilator is the kernel of the exterior gradient algebra. This imposes a further constraint on the transferred complex, but does not yet bound the first defect.

For this calculation, let \(q\ge3\) be odd and \(N\) arbitrary, over a field of characteristic zero. Retain the weights \(\deg x_i=q-1\), \(\deg e_i=1\), and write \(\lambda_a\) for wedge multiplication by \(a\). On the graded algebra of \(S\)-linear endomorphisms, take the differential
\[
d_{\mathrm{End}}(F)=[D_C,F]
=D_CF-(-1)^{\deg F}FD_C.
\]
Wedge multiplication induces an isomorphism of graded algebras
\[
\boxed{
\Lambda V\xrightarrow{\ \sim\ }
H\bigl(\operatorname{End}_S(S\otimes\Lambda V),d_{\mathrm{End}}\bigr).
}
\tag{28}
\]

Here is a finite contraction proof, which also verifies multiplicativity. Normally order endomorphisms in the basis \(\lambda_{e_I}\iota_J\). For \(C=0\), the commutator differential satisfies
\[
[\lambda_\ell,\lambda_{e_i}]=0,
\qquad [\lambda_\ell,\iota_i]=x_i.
\]
It is the ordinary Koszul differential on the \((x_i,\iota_i)\) factor, with the usual sign from the left \(\Lambda(e)\) factor. Its homology is \(\Lambda(e)\), represented by wedge operators. The standard Koszul contraction onto these representatives has homotopy \(h_0\) lowering
\[
\nu(\lambda_{e_I}\iota_J)=|I|-|J|
\]
by one: the homotopy differentiates in an \(x_i\) and inserts an \(\iota_i\), with the usual Euler normalization on positive Koszul degree. The perturbation \(\epsilon=[\lambda_C,-]\) raises \(\nu\) by \(q\). Indeed, a normal-ordering term contracting \(k\) factors has \(q-k\) additional wedge factors and \(k\) fewer contraction factors. Thus \(h_0\epsilon\) raises \(\nu\) by \(q-1>0\), while \(-N\le\nu\le N\); the perturbation series is finite. Moreover, \(\epsilon\lambda_a=0\) for every \(a\in\Lambda V\). The corrected inclusion is therefore still \(a\mapsto\lambda_a\), and the transferred differential is zero. This proves that the wedge inclusion is a quasi-isomorphism. It is already an algebra map, proving (28) as an algebra statement.

Put \(B_i=\iota_iC\). These are commuting even exterior elements, and
\[
[D_C,\iota_i]=x_i+\lambda_{B_i}.
\]
Consequently the central \(S\)-action on (28) is \(x_i\mapsto-B_i\), and
\[
\boxed{
\{f\in S:f\,\mathrm{Id}\text{ is null-homotopic on }D_C\}
=\ker\bigl[S\longrightarrow\Lambda V,\ x_i\longmapsto-\iota_iC\bigr].
}
\tag{29}
\]
Necessity follows from the injectivity in (28). Sufficiency has an explicit formula: factor
\[
f(x)-f(-B)=\sum_i(x_i+B_i)g_i(x,B)
\]
in the commutative algebra generated by the even \(x_i,B_i\). If \(f(-B)=0\), then
\[
H_f=\sum_i\iota_i\circ\lambda_{g_i(x,B)}
\quad\text{satisfies}\quad
[D_C,H_f]=f(x)\,\mathrm{Id}.
\]
Thus (29) computes the annihilator of the identity in endomorphism homology, not merely the annihilator of ordinary cohomology.

There is a uniform consequence including the endpoint \(q=7\). For a covector \(v\), let \(B_v=\iota_vC\) and \(L_v=\sum_i v_i x_i\). Since \(B_v\in\Lambda^{q-1}(\ker v)\), one has \(B_v^r=0\) whenever \(r(q-1)\ge N\). Polarization, valid in characteristic zero, then gives
\[
\mathfrak m_S^{\lceil N/(q-1)\rceil}
\subseteq\operatorname{Ann}_{\mathrm{homotopy}}(D_C).
\]
At \(N=3q+3\), \(q\ge7\), this becomes
\[
\boxed{\mathfrak m_S^4\subseteq\operatorname{Ann}_{\mathrm{homotopy}}(D_C).}
\tag{30}
\]
An explicit homotopy for a fourth power is
\[
H_v=\iota_v\circ
\lambda_{L_v^3-L_v^2B_v+L_vB_v^2-B_v^3},
\qquad [D_C,H_v]=L_v^4\,\mathrm{Id}.
\]
The exponent is generically sharp. Choose three disjoint decomposable \((q-1)\)-forms \(A_1,A_2,A_3\), and a further vector \(e_0\), and set \(C=e_0(A_1+A_2+A_3)\). This uses \(3(q-1)+1\le N\) vectors and gives \((\iota_0C)^3=6A_1A_2A_3\ne0\). Therefore nonvanishing of a cubic gradient product holds on a nonempty coefficient open. By (29), \(\mathfrak m_S^3\) does not annihilate the identity generically, also after intersecting with the nonempty lower-gap open.

Finally impose the first-wall support (2), and use the transferred differential \(\partial_1+\partial_2\) from (14). Transfer a null-homotopy for any quartic \(f\in S_4\) along the same \(S\)-linear homotopy equivalence. It has weight \(4(q-1)-q=3q-4\). The support interval forces it to split as \(H_2+H_3+H_4\), where the subscripts are polynomial degrees and the corresponding exterior-degree shifts are \(q-2,-1,-q\). Comparing polynomial degrees in its homotopy identity gives
\[
\partial_1H_2+H_2\partial_1=0,
\qquad
f\,\mathrm{Id}
=\partial_1H_3+H_3\partial_1+\partial_2H_2+H_2\partial_2.
\]
Hence \(H_2\) induces a quadratic reverse operation on linear BGG homology. For the top module \(T_C=\mathcal B_C^{2q+2}\), the identity reads
\[
\boxed{f\,\mathrm{Id}_{T_C}=[H_2]\,\Delta_C.}
\tag{31}
\]
Equation (31) does not say \(\mathfrak m_S^4T_C=0\): the scalar action factors through the quadratic partner \(\mathcal B_C^{q+4}\). The existence of the chain-level lift \(H_2\) is an additional constraint from the actual principal differential. After forgetting that lift, the displayed factorization is compatible with the isomorphism (17) and supplies no new vanishing or upper bound on \(h_C^{q+1}\).
