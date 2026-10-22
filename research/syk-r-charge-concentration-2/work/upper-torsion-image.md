# Top cycles generate the upper coefficient torsion

Date: 2026-10-22. Status: proved image-specific obstruction, collective annihilator theorem, and principal hook factorization for actual universal coefficients; no new RC vanishing. The root entry was reread in full. No finite-instance rank calculation or enumeration was performed.

The denominator ideal \(J(z)\) in [the quadratic BGG transfer note](principal-quadratic-bgg-transfer.md) measures whether the products of a universal top cycle by vectors have polynomial principal primitives. The obstruction is genuinely present in the actual family. On the open set where multiplication by \(C\) is injective in degrees one and two, those products generate the entire upper torsion module. Consequently their common annihilator is exactly the annihilator of that module on this open set.

This does not establish an obstruction for every minimal-degree class representing nonzero generic cohomology. The source also contains coefficient-torsion classes, and changing a polynomial representative by such a class can change \(J(z)\). The theorem isolates this remaining distinction rather than assuming that all top cycles behave the same way.

## Universal module and open set

Fix odd \(q\ge3\), set \(N=3q+3\), and let
\[
R=\operatorname{Sym}((\Lambda^qV)^*),\qquad
\mathcal C=\sum_I c_Ie_I,\qquad
F_j=R\otimes\Lambda^jV.
\]
Write \(D_j=\mathcal C\wedge-:F_j\to F_{j+q}\), and let \(\mathcal H^j\) be its universal cohomology. Coefficient-grading shifts in these maps are suppressed; each \(D_j\) has coefficient degree one.

Put
\[
b=2q+2=N-q-1,
\qquad
\mathcal T=\mathcal H^b,
\qquad
\mathcal Q=\mathcal H^{b+1}=\mathcal H^{N-q}.
\tag{1}
\]
Let \(U_2\) be the coefficient open defined by injectivity of
\[
C:\Lambda^1V\to\Lambda^{q+1}V,
\qquad
C:\Lambda^2V\to\Lambda^{q+2}V.
\tag{2}
\]
This open is larger than the full lower-gap open used in the quadratic-transfer theorem. In particular, \(H_C^q\) need not vanish on \(U_2\).

The inherited Koszul-module description is useful for specifying the target. With \(W=\Lambda^qV\), top-wedge duality identifies the last map
\[
D_{N-q}:F_{N-q}\longrightarrow F_N
\]
with the coefficient row \((c_I)\). Thus
\[
\mathcal Q=
\frac{\ker[(c_I):R\otimes W^*\longrightarrow R]}
{\operatorname{im}[D_{q+3}:F_{q+3}\longrightarrow F_{N-q}]}.
\tag{3}
\]
The incoming coefficient-linear Koszul syzygies are the image of the dual exterior multiplication map
\[
(\Lambda^{2q}V)^*\longrightarrow\Lambda^2W^*.
\]
This presentation and its nonzero-coefficient support interpretation were already established in [the earlier resonance note](../../syk-r-charge-concentration/msg/first-boundary-new-mechanism.md). They are not new claims of this note. The new result concerns the actual image in (3) of products of top cycles.

## A low-degree socle lemma

Suppose a coefficient \(C\) satisfies (2). Then
\[
\boxed{
H_C^q\longrightarrow V^*\otimes H_C^{q+1},
\qquad [\eta]\longmapsto(v\longmapsto[v\eta]),
\quad\text{is injective}.
}
\tag{4}
\]
Equivalently, \(H_C^q\) has no nonzero element annihilated by every vector in \(V\).

Indeed, suppose \(C\eta=0\) and \(v\eta\in CV\) for every \(v\in V\). Injectivity in degree one gives a unique linear map \(F:V\to V\) satisfying
\[
v\eta=CF(v).
\tag{5}
\]
For \(v,w\in V\), multiply the two instances of (5) by \(w\) and \(v\). Since \(q\) is odd, comparison gives
\[
C\bigl(wF(v)+vF(w)\bigr)=0.
\]
Degree-two injection now implies \(wF(v)+vF(w)=0\). Setting \(w=v\) gives \(vF(v)=0\), so \(F(v)\) is proportional to \(v\) for every nonzero \(v\). Linearity, applied to sums of two independent vectors, forces \(F=\lambda\,\operatorname{id}_V\).

Equation (5) becomes \(v(\eta+\lambda C)=0\) for every \(v\). No nonzero form of degree \(q<N\) is annihilated by every vector: a nonzero coordinate coefficient can be wedged with a coordinate vector outside its support. Hence \(\eta=-\lambda C\), and its class is zero. This proves (4).

## Surjectivity of the actual obstruction map

Exterior multiplication defines an \(R\)-linear map
\[
\Phi:V\otimes\mathcal T\longrightarrow\mathcal Q,
\qquad v\otimes[z]\longmapsto[vz].
\tag{6}
\]
It is well-defined because multiplication by a vector takes cycles to cycles and boundaries to boundaries, with the usual sign from oddness of \(q\).

The key conclusion is
\[
\boxed{\qquad \Phi|_{U_2}\text{ is surjective}.\qquad}
\tag{7}
\]
Here \(\mathcal T\) and \(\mathcal Q\) denote the associated coherent sheaves when restricted to the coefficient open.

Both relevant cohomology modules commute with taking fibers on \(U_2\). For \(\mathcal Q\), the outgoing coefficient row is surjective at every nonzero \(C\), so its kernel is a vector bundle and the remaining cohomology is a cokernel. For \(\mathcal T\), its outgoing map is dual under the top exterior pairing to
\[
C:V\longrightarrow\Lambda^{q+1}V.
\]
It is therefore surjective on \(U_2\), again giving a kernel vector bundle followed by a cokernel. No base-change assertion for arbitrary homology sheaves is used.

Thus the fiber of (6) is the actual map
\[
V\otimes H_C^{N-q-1}\longrightarrow H_C^{N-q}.
\]
Top-wedge duality identifies its dual with (4), up to an overall grading sign. It is surjective at every point of \(U_2\). Its coherent cokernel has zero residue-field fiber at every such point, so Nakayama's lemma gives (7).

In particular, the obstruction classes \([e_i z]\) are not an unrelated part of the upper module. On \(U_2\), they generate all of it.

## The target remains nonzero on this open

There is a uniform actual coefficient showing
\[
\mathcal Q|_{U_2}\ne0.
\tag{8}
\]
Split
\[
V=U_1\oplus U_2'\oplus U_3\oplus S,
\qquad
\dim U_i=q,\quad\dim S=3,
\]
where \(U_2'\) is a vector-space summand, unrelated to the coefficient open \(U_2\). Take
\[
C=\operatorname{vol}_{U_1}
+\operatorname{vol}_{U_2'}
+\operatorname{vol}_{U_3}.
\tag{9}
\]
The three volume complexes and the spectator factor give, by the tensor-product decomposition over \(\mathbb C\),
\[
H_C=
\left(\bigoplus_{j=1}^{q-1}\Lambda^jU_1\right)
\otimes
\left(\bigoplus_{j=1}^{q-1}\Lambda^jU_2'\right)
\otimes
\left(\bigoplus_{j=1}^{q-1}\Lambda^jU_3\right)
\otimes\Lambda S.
\tag{10}
\]
Its minimum degree is three, so degree-one and degree-two multiplication by \(C\) are injective. But its degree-\(q\) cohomology is nonzero: choose degrees \(1,1,q-2\) in the three nontrivial factors and degree zero in the spectator factor. Thus (9) lies in \(U_2\) and has \(H_C^q\ne0\).

The fiber of \(\mathcal Q\) there is dual to \(H_C^q\), so it is nonzero. Together with (7), this proves that some homogeneous polynomial top cycle \(z\) has a nonzero class \([e_i z]\) in the actual universal upper module. To justify the polynomial formulation, take homogeneous generators of the universal top-cycle module; their localizations generate every top-cycle fiber on \(U_2\), and at least one image must be nonzero by (7)–(8).

This is a construction valid for every odd \(q\ge3\), not a finite-instance rank computation. It is a special coefficient, so it does not refute generic RC. Its purpose is to show that universal polynomial primitive obstructions persist even after excluding linear and quadratic annihilators.

## Collective annihilator

Let \(Z^b=\ker D_b\) be the universal top-cycle module. For \(z\in Z^b\), define
\[
J(z)=\bigcap_i\operatorname{Ann}_R[e_i z],
\qquad
J_{\mathrm{all}}=\bigcap_{z\in Z^b}J(z).
\tag{11}
\]
The intersection can be computed using any finite set of \(R\)-module generators of \(Z^b\), since all the maps are \(R\)-linear. It is the annihilator of \(\operatorname{im}\Phi\). Hence (7) gives the exact equality of ideal sheaves
\[
\boxed{
J_{\mathrm{all}}\mathcal O_{U_2}
=\operatorname{Ann}_{\mathcal O_{U_2}}(\mathcal Q|_{U_2}).
}
\tag{12}
\]
This ideal is proper somewhere on \(U_2\), by (8). The accepted generic degree-\(q\) vanishing says that \(\mathcal Q\) is coefficient torsion, so it has a nonzero annihilator. Equation (12) therefore identifies a genuine nonzero obstruction ideal, rather than a generic-rank failure.

One can also detect the whole support using a single sufficiently high-degree homogeneous top cycle. More precisely, for all sufficiently large common coefficient degrees, a general homogeneous linear combination of suitably homogenized generators of \(Z^b\) satisfies
\[
\boxed{
\sqrt{J(z)\mathcal O_{U_2}}
=\sqrt{\operatorname{Ann}(\mathcal Q|_{U_2})}.
}
\tag{13}
\]

To prove this, consider the finitely many minimal primes of \(\operatorname{Supp}\mathcal Q\) whose generic points lie in \(U_2\). At each one, surjectivity of (6) implies that some top-cycle generator has nonzero image under the tuple map \(z\mapsto(e_i z)_i\). Choose one coefficient linear form \(g\) outside all these primes; this is possible because none is the coefficient-origin maximal ideal. If the homogeneous generators have degrees \(d_j\), replace them by \(g^{D-d_j}z_j\), with \(D\ge\max d_j\). They retain the required nonzero images at those generic points.

For each minimal prime, the constant linear combinations whose tuple image vanishes there form a proper complex linear subspace of the finite coefficient space of combinations. Avoiding their finite union gives a homogeneous cycle with a nonzero tuple at every minimal support prime. Its generated submodule is contained in \(\mathcal Q\) and has every irreducible support component of \(\mathcal Q|_{U_2}\). Their supports, and therefore their radical annihilator ideals, agree. This proves (13).

No numerical value of the required coefficient degree \(D\) is asserted. In particular, (13) is not a statement about minimal-degree generators of a generic defect module.

## Local torsion-source criterion

There is a precise local criterion for whether coefficient-torsion top classes already generate \(\mathcal Q\) under the aggregate map (6). Fix a prime \(\mathfrak p\) whose generic point lies in \(U_2\), and set
\[
A=R_{\mathfrak p},\qquad k=\kappa(\mathfrak p),\qquad
M=\mathcal T_{\mathfrak p},\qquad
T=\operatorname{tors}_A M,\qquad L=M/T.
\]
For a minimal support prime of \(\mathcal Q\), the localized upper module has finite length over \(A\).

The local torsion module here has the expected actual-complex description. On \(U_2\), divide the incoming vector boundaries out of \(F_{q+1}\) and let \(A_1\) be the induced multiplication map to \(F_{2q+1}\), with cokernel \(P_1\) and kernel \(H_{\mathrm{lo}}\). Dualizing this two-term vector-bundle map gives
\[
0\longrightarrow\operatorname{Ext}_A^1(P_1,A)
\longrightarrow M\longrightarrow H_{\mathrm{lo}}^*
\longrightarrow\operatorname{Ext}_A^2(P_1,A)
\longrightarrow0.
\tag{14}
\]
The image in \(H_{\mathrm{lo}}^*\) is torsion-free, and the positive Ext module is torsion. Thus \(T=\operatorname{Ext}_A^1(P_1,A)\), while \(L\) is its indicated torsion-free quotient. This does not assert that \(L\) is locally free.

The surjection \(M\otimes_Ak\to L\otimes_Ak\), dualized and combined with physical top-wedge duality, defines a particular subspace
\[
E_{\mathfrak p}:=(L\otimes_Ak)^*
\hookrightarrow H_{C_{\mathfrak p}}^{q+1}.
\tag{15}
\]
It is the annihilator of the image of \(T\otimes_Ak\) in \(M\otimes_Ak\). Base change for \(M\) and \(\mathcal Q\) is the justified one used in proving (7).

Nakayama's lemma and the dual of the aggregate multiplication map give
\[
\boxed{
V\otimes T\longrightarrow\mathcal Q_{\mathfrak p}
\text{ is surjective}
\iff
\{[\eta]\in H_{C_{\mathfrak p}}^q:
V[\eta]\subset E_{\mathfrak p}\}=0.
}
\tag{16}
\]
Indeed, the dual of its residue-field map sends \([\eta]\) to the functionals obtained by restricting each \([v\eta]\) to the specialized torsion-source image. These restrictions all vanish exactly when \(V[\eta]\subset E_{\mathfrak p}\).

A concrete sufficient condition follows from the stronger version of the socle lemma:
\[
\dim_k(V[\eta])\ge N-q=2q+3
\qquad(0\ne[\eta]\in H_{C_{\mathfrak p}}^q).
\tag{17}
\]
To prove (17), let \(K_\eta\subset V\) be the kernel of \(v\mapsto[v\eta]\). As in (5), degree-one injection supplies a linear map \(F:K_\eta\to V\) with \(v\eta=CF(v)\). Degree-two injection gives \(vF(v)=0\), and comparison of two independent vectors in \(K_\eta\) shows that \(F=\lambda\operatorname{id}\) there, with one scalar \(\lambda\). Therefore every vector of \(K_\eta\) annihilates \(\eta+\lambda C\). This is a nonzero degree-\(q\) form, since \([\eta]\ne0\). A space of vector annihilators of such a form has dimension at most \(q\): in a basis adapted to that space, each nonzero monomial must contain every one of its basis vectors. Thus \(\dim K_\eta\le q\), proving (17).

It follows that the aggregate torsion-source map is surjective whenever
\[
\dim_kE_{\mathfrak p}<2q+3.
\tag{18}
\]
In particular this holds if \(L\) is locally free of rank less than \(2q+3\) at \(\mathfrak p\). Its generic rank alone is insufficient: \(L\otimes_Ak\) can have dimension larger than that rank when \(L\) is not locally free. The currently accepted reflexivity statements do not establish the required local-freeness or fiber-dimension bound at these higher-codimension primes.

## Simultaneous representative adjustment

Aggregate surjectivity in (16) must be distinguished from changing one representative \(z\) so that every product \(e_i z\) vanishes. Define the tuple map
\[
\Psi:M\longrightarrow V^*\otimes\mathcal Q_{\mathfrak p},
\qquad \Psi(z)=(e_i z)_i.
\]
A chosen class admits a correction by one coefficient-torsion top class precisely when \(\Psi(z)\in\Psi(T)\). Every class admits such a correction precisely when
\[
\Psi(M)=\Psi(T).
\tag{19}
\]
Surjectivity of \(V\otimes T\to\mathcal Q_{\mathfrak p}\) only represents individual upper-module elements as sums of products; it does not imply (19).

At the level of the actual residue-field maps, equality of the two tuple images is equivalent by duality to
\[
E_{\mathfrak p}\cap
\bigl(V\cdot H_{C_{\mathfrak p}}^q\bigr)=0.
\tag{20}
\]
This is a necessary condition for (19). It is stronger than the condition in (16), which only prohibits an entire descendant space \(V[\eta]\) from lying in \(E_{\mathfrak p}\). Furthermore, (20) does not by itself prove (19): taking the image of the tuple map need not commute with residue-field base change, and a higher local-ideal filtration layer can remain invisible in the fiber. No such base-change or saturation hypothesis is supplied here.

## Principal hook factorization

The simultaneous obstruction has a more intrinsic description on the open where all specialized cohomology in degrees \(j<q\) vanishes. Assume \(q\ge5\), let \(\mathfrak p\) belong to this open, and retain \(A,M,T,L\) above. Write \(Q=\mathcal Q_{\mathfrak p}\) and \(H_{\mathrm{lo}}=\mathcal H^{q+1}_{\mathfrak p}\). A choice of volume form identifies the determinant factors in the dualities below with \(A\). The accepted universal vanishing \(\mathcal H^q=0\) is used here; specialized degree-\(q\) cohomology at \(\mathfrak p\) is allowed to be nonzero.

Define the exterior hook module and its principal differential by
\[
K_j=\ker\bigl[V\otimes\Lambda^jV\longrightarrow\Lambda^{j+1}V\bigr],
\qquad d_K=1\otimes(C\wedge-),
\qquad E=H^{2q}(K_\bullet\otimes A,d_K).
\tag{21}
\]
Oddness of \(q\) makes the wedge map anticommute with \(d_K\), so its kernel is a subcomplex. Thus \(E\) is cohomology of an actual principal exterior-module complex.

There is a canonical exact sequence
\[
0\longrightarrow H_{\mathrm{lo}}
\xrightarrow{\ h_C\ }E
\longrightarrow V\otimes P_0
\longrightarrow P_1\longrightarrow0,
\qquad
P_0=\mathcal H^{2q}_{\mathfrak p},\quad
P_1=\mathcal H^{2q+1}_{\mathfrak p},
\tag{22}
\]
and \(E\) has projective dimension at most one over \(A\). Dualizing the underlying two-term free complexes gives
\[
\begin{split}
0\longrightarrow P_1^*
\longrightarrow V^*\otimes P_0^*
\longrightarrow E^*
\longrightarrow M
\xrightarrow{\ \Psi\ }V^*\otimes Q
\longrightarrow\operatorname{Ext}_A^1(E,A)
\longrightarrow0.
\end{split}
\tag{23}
\]
Consequently the precise simultaneous adjustment criterion becomes
\[
\boxed{
\Psi(M)=\Psi(T)
\quad\Longleftrightarrow\quad
\operatorname{im}\bigl[h_C^*:E^*\longrightarrow H_{\mathrm{lo}}^*\bigr]=L.
}
\tag{24}
\]
This is an extension problem for the specified principal hook module, with no arbitrary replacement complex.

Here is a construction of the free complexes in (22)–(23). Localize the \(F_j\) from above at \(\mathfrak p\), and put
\[
U_0=F_q/AC,\qquad U_1=F_{q+1}/CV,
\qquad
Z_0=\ker D_{2q},\qquad Z_1=\ker D_{2q+1}.
\tag{25}
\]
These four modules are free. The first two assertions use injectivity of \(D_0,D_1\); the last two use surjectivity of \(D_{2q},D_{2q+1}\), dual to injectivity of \(D_3,D_2\). The reduced principal maps are
\[
A_0:U_0\longrightarrow Z_0,
\qquad
A_1:U_1\longrightarrow Z_1.
\]
The first is injective by universal degree-\(q\) vanishing, while the second has kernel \(H_{\mathrm{lo}}\). Their cokernels are \(P_0,P_1\). Duality gives \(Q=\operatorname{Ext}_A^1(P_0,A)\) and \(M=\operatorname{coker}A_1^*\).

Vector multiplication gives a termwise surjective map
\[
V\otimes[U_0\xrightarrow{A_0}Z_0]
\longrightarrow[U_1\xrightarrow{A_1}Z_1],
\tag{26}
\]
with the sign on its second component chosen to make it a chain map. Surjectivity in the \(U\)-term follows directly from exterior multiplication. For the \(Z\)-term, its fiber dual is
\[
\Lambda^{q+2}V/(C\Lambda^2V)
\longrightarrow
V^*\otimes\bigl(\Lambda^{q+3}V/(C\Lambda^3V)\bigr),
\quad [\eta]\longmapsto(v\mapsto[v\eta]).
\tag{27}
\]
This map is injective because \(D_3,D_4\) are injective. Indeed, if \(v\eta=Cw_v\), the primitives \(w_v\in\Lambda^3V\) are unique and satisfy \(v w_u+u w_v=0\). The elementary exterior Koszul identity then gives \(w_v=v a\) for one \(a\in\Lambda^2V\), and hence \(\eta=-Ca\). One direct proof of that identity is to sum contractions in the displayed relation, giving
\[
w_v=v a,\qquad
a=\frac{1}{N-2}\sum_i\iota_i w_{e_i}.
\]
The coherent cokernel in (26) therefore vanishes by Nakayama's lemma.

The kernel of (26) is a two-term complex of free modules \(B_-\to B_+\). Its first term identifies canonically with \(K_q\otimes A\): the vector boundary submodule \(V\otimes AC\) maps isomorphically onto \(CV\subset F_{q+1}\), so each class in the kernel has a unique lift with wedge sum zero. Its second term is
\[
B_+=\ker\bigl[d_K:K_{2q}\otimes A\longrightarrow K_{3q}\otimes A\bigr].
\]
The map \(B_-\to B_+\) is injective because \(A_0\) is. Its cokernel is \(E\), proving the claimed projective-dimension bound. The cohomology sequence of (26) is (22), and the cohomology sequence of its dual is (23).

The inclusion in (22) also has a choice-free contraction formula. For \(C\eta=0\), set
\[
h_C([\eta])
=\left[\frac1{q+1}\sum_i e_i\otimes(\iota_i C)\eta\right].
\tag{28}
\]
Indeed, the Euler splitting \(s(\eta)=(q+1)^{-1}\sum_i e_i\otimes\iota_i\eta\) satisfies \(\sum_i e_i\iota_i\eta=(q+1)\eta\), and
\[
C\iota_i\eta=(\iota_iC)\eta
\]
follows by contracting \(C\eta=0\). The wedge sum in (28) is \(qC\eta=0\). If \(\eta=Cv\), the expression is the \(d_K\)-boundary of \(s(Cv)+v\otimes C\in K_q\otimes A\). Thus (28) is the connecting map on actual cohomology.

By (23), \(\operatorname{im}(E^*\to M)=\ker\Psi\). Its composite with \(M\to H_{\mathrm{lo}}^*\) is restriction along \(h_C\). Since the image of \(M\to H_{\mathrm{lo}}^*\) is \(L=M/T\), condition (24) is exactly \(M=T+\ker\Psi\).

The Euler formula does not itself produce the required extension. If a representative \(z\) already has simultaneous primitives \(Cw_i=e_i z\), contractions give
\[
(q+1)z
=\sum_i(\iota_i C)w_i-C\sum_i\iota_iw_i.
\tag{29}
\]
The functional \(\alpha_z((t_i))=\sum_i t_iw_i\) on \(B_+\subset V\otimes F_{2q}\) vanishes on \(d_K(K_q\otimes A)\) and therefore belongs to \(E^*\); equation (29) gives \(\alpha_z(h_C\eta)=\eta z\). Conversely, an element of \(E^*\) extends from the free direct summand \(B_+\subset V\otimes F_{2q}\), producing a tuple \(w_i\); vanishing on \(d_K(K_q\otimes A)\) says that \((Cw_i)_i\) lies in the dual wedge image \((e_i z)_i\). Its representative \(z\) is a principal cycle, since every \(e_iCz\) vanishes and \(\deg(Cz)=N-1\). Thus the contraction formula encodes the same simultaneous-primitive condition.

At a minimal support prime of \(Q\), \(Q\) has finite length, and (23) identifies \((V^*\otimes Q)/\Psi(M)\) with \(\operatorname{Ext}_A^1(E,A)\). Neither the length-one resolution of \(E\) nor the assumed lower exactness has yet proved the restriction surjectivity in (24). In particular, no vanishing of this obstruction or new RC range follows from the factorization alone.

## Consequence and limit

The accepted lower-gap support estimate puts \(\operatorname{Supp}\mathcal Q\) in coefficient codimension at least \(\binom{q+2}{q}\). Thus these obstruction ideals are units at every height-one point. Equations (7), (12), and (13) show why that does not make them the unit ideal globally: the obstruction is genuine higher-codimension saturation, and actual top cycles detect it. The complementary [coefficient Hartogs analysis](coefficient-hartogs-bgg-transfer.md) constructs the regular quadratic pairing on the smaller full lower-gap open and tracks its reflexive hull; it separately exhibits nonreflexivity of the forced central module. The source open \(U_2\) here is larger, and the present argument concerns the actual image on the intervening rank-drop locus.

For a cycle \(z\) and a homogeneous \(f\in J(z)\), polynomial primitives for \(f e_i z\) have coefficient degree \(\deg_c z+\deg_c f-1\). The theorem rules out a blanket argument that all these products already have polynomial primitives, even on \(U_2\). It gives no positive lower bound on \(\deg_c f\) for every generic-defect representative.

That last qualification is essential. The source \(\mathcal T\) can contain coefficient torsion, and (6) can be nonzero on it. Two polynomial top cycles representing the same class after coefficient localization can therefore have different obstruction ideals. The local criterion (16) and sufficient bound (18) constrain the aggregate torsion-source question, but the required local hypotheses have not been proved at every minimal upper-support prime. The stronger simultaneous adjustment problem remains (19), with the necessary fiber restriction (20); on the lower-gap open through degree \(q-1\), (24) identifies it with restriction from the actual principal hook module. No generic first-defect class is constructed or excluded here.

The subsequent [supported-coefficient analysis](supported-coefficient-descendant.md) gives an exact local criterion retaining higher coefficient layers, a physical action bound by the upper module's first Betti number, and a Tor kernel measuring the excess over ordinary descendants. These identities preserve the unresolved simultaneous correction condition.
