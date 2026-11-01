# A coefficient derivative links constant and linear pencil kernels

Date: 2026-11-01. Status: the actual tangent-image theorem, linear-kernel identification, and uniform repair criterion below have complete derivations; independent review is pending. They do not bound the unrestricted odd endpoint rank and do not prove all-dimension RC.

The [entry](../ENTRY.md) was reread in full for this batch. The [quotient-pencil construction](global-obstruction.md), the accepted [two-degree generation and collective faithfulness theorem](../../syk-r-charge-concentration-3/work/cohomological-column.md), and the [full two-variable secondary map](all-dimension-secondary.md) are inputs. No finite physical parameters or numerical ranks are examined.

## The actual generic pencil

At a possible first failure write

\[
N=2p+q+1,\qquad p\ge q+1,\qquad q\ge3\text{ odd}.
\]

Fix a full generic concentrated coefficient \(C_0\in\Lambda^qW\), with \(\dim W=N-2\). Its cohomology H is supported in degrees p through p+q−1 and is generated in its bottom two degrees. Put

\[
U=H^p,\qquad J=H^{p+1},\qquad
H^{p+q-1}=U^*,\qquad H^{p+q-2}=J^*.
\tag{1}
\]

All dual identifications use the actual top-wedge pairing. The even coefficient space \(\mathcal B=\Lambda^{q-1}W\) acts by actual \((-1)^p\)-symmetric maps \(\overline B:U\to U^*\).

Choose a generic pair \(B_0,B_1\in\mathcal B\). Require simultaneously the generic ranks of each map and of their stacked map. Define

\[
R_i=\ker\overline B_i,\qquad
K=R_0\cap R_1,
\qquad
P_0=\bigcap_{B\in\mathcal B}\ker\overline B.
\tag{2}
\]

Thus \(P_0\subseteq K\), and K is exactly the constant kernel of the actual pencil. Its full kernel bundle is

\[
\mathcal F_{01}=\ker\bigl[
s\overline B_0+t\overline B_1:
U\otimes\mathcal O_{\mathbb P^1}\to U^*\otimes\mathcal O_{\mathbb P^1}(1)
\bigr].
\]

By the quotient-pencil result, write

\[
\mathcal F_{01}\simeq\bigoplus_{i=1}^{r}\mathcal O(-a_i),
\qquad a_i\ge0.
\tag{3}
\]

Let \(k=\#\{i:a_i=0\}=\dim K\) and \(\ell=\#\{i:a_i=1\}\). The indices in (3) refer to the entire actual kernel bundle, including the regular pencil's rank jumps in its cokernel. They are not the kernel of a selected coordinate submatrix.

## The common response fits inside the linear-kernel space

Define the actual intersection in the common target

\[
I=\overline B_0(R_1)\cap\overline B_1(R_0)\subseteq U^*.
\tag{4}
\]

**Tangent-image theorem.** At the generic pair,

\[
\boxed{\mathcal B K\subseteq I.}
\tag{5}
\]

To prove this, regard the stacked matrix \((\overline B_0,\overline B_1):U\to U^*\oplus U^*\) as a matrix linear in the two actual coefficient forms. It has maximal rank on the chosen open. For \(a\in K\) and any actual direction \(D\in\mathcal B\), a local kernel section along \((B_0+\varepsilon D,B_1)\) has the form \(a+\varepsilon a'+\cdots\). Differentiation gives

\[
\overline B_0a'=-\overline Da,\qquad
\overline B_1a'=0.
\]

Hence \(\overline Da\in\overline B_0(R_1)\). Varying the second coefficient instead gives membership in \(\overline B_1(R_0)\). This proves (5), simultaneously for every a and every D.

The local section exists because the actual stacked kernel is a vector bundle on its constant-rank open. This derivative is taken in the fixed cohomology U of \(C_0\); it does not differentiate an exterior cycle into a cohomology class or assume a nonexistent connection on universal principal cohomology.

There is an exact intrinsic interpretation of I. A linear polynomial pencil kernel is a pair \((a_0,a_1)\in U^{\oplus2}\) with

\[
\overline B_0a_0=0,\qquad
\overline B_0a_1+\overline B_1a_0=0,\qquad
\overline B_1a_1=0.
\tag{6}
\]

Send it to \(\overline B_0a_1=-\overline B_1a_0\in I\). Conversely every element of I has such preimages. The kernel consists exactly of \(a_0,a_1\in K\). Thus

\[
\boxed{
0\longrightarrow K\otimes H^0(\mathcal O(1))
\longrightarrow H^0(\mathcal F_{01}(1))
\longrightarrow I\longrightarrow0.}
\tag{7}
\]

Splitting (3) gives \(h^0(\mathcal F_{01}(1))=2k+\ell\), and therefore

\[
\boxed{\dim I=\ell,\qquad
\dim(\mathcal B K)\le\ell.}
\tag{8}
\]

This identifies the common response with a specific part of the actual pencil's linear kernel, rather than an independently chosen space of dimension \(r-k\). In particular, for every nonzero \(a\in K\), its actual even-action rank satisfies

\[
\operatorname{rank}(\mathcal B\to U^*,\ B\mapsto\overline Ba)\le\ell.
\tag{9}
\]

Under a change of binary-pencil basis, the map in (7) changes by the corresponding determinant scalar. Its image and dimension are consequently intrinsic to the pencil.

## Literal product consequence

Let \(I^\perp\subset U\) be the annihilator of (4) under top duality. Then

\[
\boxed{K\,I^\perp=0\quad\text{literally in }\Lambda^{2p}W.}
\tag{10}
\]

Indeed (5) says that \(\int_W B a b=0\) for every \(B\in\Lambda^{q-1}W\), \(a\in K\), and \(b\in I^\perp\). Since \(\dim W=2p+q-1\), the ambient exterior pairing is perfect, so the product ab itself is zero. The product of cycle representatives is unchanged by either incoming boundary, because both factors are \(C_0\)-cycles.

The annihilator in (10) has codimension \(\ell\), not merely a bound expressed in the unknown endpoint corank. When \(\ell=1\), for example, every product of K with U factors through one actual functional on U. No persistence or fixed-envelope theorem for that functional as the pencil varies is asserted here.

## A repair criterion without a bound on endpoint rank

If the generic pencil has no index equal to one, (5) and (8) give \(\mathcal B K=0\). Together with \(P_0\subseteq K\), this proves the exact equality

\[
\boxed{\ell=0\quad\Longrightarrow\quad K=P_0.}
\tag{11}
\]

Thus a constant pencil kernel outside the full common radical requires a linear polynomial kernel as well. A generic pencil cannot have only constant kernels and indices at least two unless all of its constant kernels are already in \(P_0\).

Retain the full coefficient

\[
C=C_0+xB_0+yB_1+xyE,
\qquad E\in\mathcal E=\Lambda^{q-2}W.
\tag{12}
\]

The exact secondary result identifies its bottom cohomology with

\[
H_C^p\simeq
\ker\bigl[\delta_{B_0,B_1}+\overline E:K\to J^*\bigr].
\tag{13}
\]

Both actual primitive terms in \(\delta\) and the independent E term are retained.

**Uniform repair criterion.** Suppose the generic pencil has \(\ell=0\), and the actual degree-(q−2) coefficient family is generically injective on \(P_0\). Then the full two-variable extension (12) is generically concentrated. In particular this holds if

\[
\boxed{\ell=0,\qquad \dim P_0\le1,}
\tag{14}
\]

with no upper bound assumed on r.

For the first assertion, use (11) and choose an actual \(E_0\) that injects \(P_0\). On \(P_0\), the affine family \(\delta+t\overline E_0\) has an injective leading coefficient. A maximal minor has a nonzero leading term, so it is injective for generic t and therefore for generic full E. Equation (13) gives bottom vanishing. The filtration by the two added exterior directions confines all cohomology to \([p,p+q+1]\); top duality removes the upper endpoint together with the lower one. The remainder lies in the required even-dimensional window \([p+1,p+q]\).

For (14), collective faithfulness of the degree-(q−2) family follows from the accepted two-degree generator theorem. Explicitly, if all E kill a bottom class a, then all degree-(q−1) actions also kill it. The top generator identity

\[
H^{p+q-1}=\Lambda^{q-1}W\,U+\Lambda^{q-2}W\,J
\]

and perfect top duality force a to be zero. Therefore some E is nonzero on any prescribed nonzero line in \(P_0\), which is the required injection when its dimension is at most one.

Consequently a genuine first failure must satisfy the alternative

\[
\boxed{\#\{i:a_i=1\}>0\quad\text{or}\quad\dim P_0\ge2.}
\tag{15}
\]

This criterion handles arbitrarily large r when its nonconstant kernel indices skip degree one and the common radical is small. It is different from the [joint incidence threshold](all-dimension-secondary.md), which repairs every actual radical of dimension at most q+1 under \(\dim P_0\le1\) for odd q at least five, without requiring \(\ell=0\). The earlier common-variable threshold was already q by [the accepted stronger action-rank theorem](../../syk-r-charge-concentration-3/work/radical-action-stratum.md#consequence-for-the-full-actual-radical); it is not claimed as new here.

## The full secondary map gives a quantitative kernel budget

The generic full secondary defect satisfies a useful sharper inequality in terms of the constant-kernel count k. Let

\[
h=\dim\ker(\delta_{B_0,B_1}+\overline E:K\to J^*)
\]

at generic E, so h is the actual new bottom cohomology dimension. For \(q\ge5\), the accepted [action-rank theorem](../../syk-r-charge-concentration-3/work/radical-action-stratum.md) gives

\[
\operatorname{rank}(\mathcal E\to J^*,\ E'\mapsto E'a)\ge q
\qquad(a\notin P_0).
\tag{16}
\]

This is stronger than the elementary q−1 shadow floor. It uses the actual lower-gap and two-degree-generation constraints to exclude the smallest decomposable-product equality case.

Assume \(\dim P_0\le1\). The affine family \(\delta+\overline E\) is generically injective on \(P_0\), by the same leading-minor argument used after (13). Thus its generic kernel has no nonzero vector in \(P_0\). At a coefficient E where this map has its maximum rank \(\rho=k-h\), the actual tangent equation gives

\[
\mathcal E a\subseteq\operatorname{im}(\delta+\overline E)
\quad\text{for every }a\in\ker(\delta+\overline E).
\tag{17}
\]

Indeed differentiate a local kernel section along \(E+tE'\); this is an ordinary constant-source affine matrix family. If h is positive, choose a nonzero kernel class. Equations (16)–(17) force \(\rho\ge q\). Therefore

\[
\boxed{q\ge5,\quad\dim P_0\le1
\quad\Longrightarrow\quad h\le\max\{0,k-q\}.}
\tag{18}
\]

Together with (15), every genuine first failure under this common-radical hypothesis satisfies

\[
\boxed{k\ge h+q,\qquad\ell\ge1,\qquad r\ge h+q+1.}
\tag{19}
\]

The quotient-divisor identity from [the global construction](global-obstruction.md) is

\[
D-\delta=r+2\sum_i a_i
=k+3\ell+\sum_{a_i\ge2}(2a_i+1).
\tag{20}
\]

Consequently

\[
\boxed{h\le\max\{0,D-\delta-q-3\},}
\tag{21}
\]

and in particular \(D-\delta\le q+3\), together with \(\dim P_0\le1\), excludes a first failure. A positive defect requires \(D-\delta\ge q+4\). This is a bound on the full nonregular kernel-degree budget of the actual pencil, rather than a hypothesis bounding r alone. No bound on the divisor degree itself has been obtained.

## The cubic budget retains its stronger predecessor input

For q=3, the accepted [cubic action-stratum theorem](../../syk-r-charge-concentration-3/work/radical-annihilator-incidence.md#uniform-cubic-consequence) is stronger than (16). On its generic \(C_0\) open, with p at least four, every projective stratum of vector-action rank below p+5 has dimension strictly less than that rank. All other nonzero classes have vector-action rank at least p+5. The small-rank strata are retained for p=4,5; they are not silently replaced by the uniform floor valid later.

These same strata are avoided by a generic **affine** secondary kernel. For fixed \([a]\in\mathbb P(K)\), the equation \(\delta(a)+Ea=0\) is empty or has E-coefficient codimension equal to its vector-action rank. The inherited strict dimension bounds therefore remove every small-rank stratum from the generic kernel, independently of the dimension of K. At a generic maximum-rank E, (17) then gives

\[
\boxed{q=3,\quad p\ge4
\quad\Longrightarrow\quad h\le\max\{0,k-p-5\}.}
\tag{22}
\]

No condition on \(P_0\) is needed for (22). If, in addition, \(\dim P_0\le p+5\), the same accepted stratum theorem makes the affine secondary map injective on \(P_0\). Equation (11) now excludes \(\ell=0\), so a positive defect requires

\[
\boxed{k\ge h+p+5,\qquad\ell\ge1,\qquad
r\ge h+p+6,\qquad D-\delta\ge h+p+8.}
\tag{23}
\]

Two concrete repair criteria follow:

\[
\boxed{q=3,\ p\ge4,\ \dim P_0\le p+5:
\quad r\le p+6\ \text{or}\ D-\delta\le p+8
\quad\Longrightarrow\quad h=0.}
\tag{24}
\]

The r-threshold in (24) improves the saved one-multiplier source threshold p+5 by one. It uses the additional primary multiplier and the index-one tangent mechanism, while preserving the full primitive correction. The earlier p+5 result remains the stronger input on \(P_0\); collective faithfulness alone would not justify that larger primitive subspace.

All inequalities concern the generic actual coefficient families on their common opens. Their use as vanishing criteria still requires the indicated endpoint data or common-radical bound. They do not furnish those unknown bounds uniformly.

## A cubic bound on the primitive common radical

There is also a direct necessary inequality for \(P_0\) itself. In the cubic predecessor put

\[
b=\dim P_0,\qquad G_1=J/(WU),\qquad g=\dim G_1.
\]

The accepted [linked primitive module](../../syk-r-charge-concentration-3/work/radical-primitive-defect.md) identifies \(W P_0\) with a subspace of the actual primitive target \(G_1^*\). Thus the vector action gives an injective linear embedding

\[
P_0\longrightarrow\operatorname{Hom}(W,G_1^*),
\qquad a\longmapsto(v\mapsto va).
\tag{25}
\]

Injectivity follows from the positive vector-action floor. For p at least six, every nonzero matrix in (25) has rank at least p+5. Projective determinantal avoidance therefore proves

\[
\boxed{p\ge6:\quad
b>0\Longrightarrow
\bigl[g\ge p+5\ \text{and}\ b\le(p-2)(g-p-4)\bigr].}
\tag{26}
\]

Indeed \(\dim W=2p+2\), and the variety of matrices of rank at most p+4 has codimension

\[
\bigl((2p+2)-(p+4)\bigr)\bigl(g-(p+4)\bigr)
=(p-2)(g-p-4)
\]

in the full matrix space. A projective linear space of dimension b−1 disjoint from this determinantal variety must have b at most that codimension. If g is smaller than p+5, no nonzero matrix of the required rank exists.

The exceptional low-rank strata at p=4,5 can be retained to obtain a uniform small-target statement for every p at least four:

\[
\boxed{g\le p+5\quad\Longrightarrow\quad
b\le g\quad\text{and}\quad b\le p+4.}
\tag{27}
\]

Here are the details, without replacing those strata by an unavailable floor. The two accepted projective low-rank dimension bounds are

\[
d_0(p)=\frac{p(p+2)(5-p)}6\le4,
\qquad
d_2(p)=\frac{-p^3-3p^2+40p-18}{6}\le5
\quad(p\ge4).
\]

The intermediate rank p+3 is absent. Hence the entire locus of rank below p+5 has dimension at most five. If \(g\le p+4\), all of \(\mathbb P(P_0)\) lies there, so \(b\le6\). A nonzero \(P_0\) also requires \(g\ge p+2\) by the unconditional lower-gap floor, giving \(b\le g\) and \(b\le p+4\).

If \(g=p+5\), use the nonsurjective determinantal variety in (25), of codimension p−2. If the whole \(\mathbb P(P_0)\) is nonsurjective, again \(b\le6\). Otherwise its intersection with that variety has dimension at least \(b-1-(p-2)\), whenever nonempty, and dimension at most five by the accepted low-rank bounds. Thus \(b\le p+4\). If the intersection is empty, determinantal avoidance gives the stronger \(b\le p-2\). This proves (27).

Consequently the cubic repair conditions (24) apply whenever \(g\le p+5\), without separately assuming a bound on b. This closes a small-target range of the primitive dimension inequality \(b\le g\); the unrestricted inequality and a uniform bound on g remain open.

## Exact remaining obstruction

The new proved input is (5)–(8): coefficient variation forces every even response of the constant common kernel into the actual linear-kernel image. Combining it with the retained full secondary map yields the quantitative inequalities (18)–(24). It does not prove that \(\ell=0\), that \(P_0\) is small, or that the omitted E map injects an unrestricted higher-dimensional common radical.

When \(\ell>0\), the literal product constraint (10) must still be combined with the actual secondary map in (13). When \(\dim P_0\ge2\), collective faithfulness alone does not imply generic injection on that whole subspace. Neither case is removed by the argument above. The all-dimension objective therefore remains open.
