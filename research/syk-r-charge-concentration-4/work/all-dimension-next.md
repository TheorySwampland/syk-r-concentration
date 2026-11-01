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

This criterion handles arbitrarily large r when its nonconstant kernel indices skip degree one and the common radical is small. It is different from the [joint incidence threshold](all-dimension-secondary.md), which repairs every actual radical of dimension at most q under \(\dim P_0\le1\), without requiring \(\ell=0\).

## Exact remaining obstruction

The new proved input is (5)–(8): coefficient variation forces every even response of the constant common kernel into the actual linear-kernel image. This can be used together with product-shadow lower bounds or with a geometric classification of low-dimensional product images. It does not prove that \(\ell=0\), that \(P_0\) is small, or that the omitted E map injects a higher-dimensional common radical.

When \(\ell>0\), the literal product constraint (10) must still be combined with the actual secondary map in (13). When \(\dim P_0\ge2\), collective faithfulness alone does not imply generic injection on that whole subspace. Neither case is removed by the argument above. The all-dimension objective therefore remains open.
