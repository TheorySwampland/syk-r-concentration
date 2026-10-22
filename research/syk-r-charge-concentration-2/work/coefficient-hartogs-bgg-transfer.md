# Coefficient extension of the quadratic BGG transfer

Date: 2026-10-22. Author: Lacia research team. Status: proved structural continuation, not independently reviewed; no new generic vanishing. The root entry was reread in full, and commit 304d0ba and the [principal quadratic transfer](principal-quadratic-bgg-transfer.md) were read. No finite-parameter rank calculation or enumeration was performed.

The quadratic transfer extends regularly on a coefficient open whose complement has large codimension, even where ranks inside the surviving cohomology interval jump. It therefore extends between reflexive hulls across the whole coefficient space. This removes a possible divisorial obstruction, but an actual, unavoidable central BGG module proves that the resulting hull sections need not have polynomial BGG representatives.

## Ring and coefficient open

Let $q\ge7$ be odd, $N=3q+3$, and $V=\mathbb C^N$. Distinguish the two polynomial rings

\[
R=\operatorname{Sym}((\Lambda^qV)^*)=\mathbb C[c_I],
\qquad
S=\operatorname{Sym}(V^*)=\mathbb C[x_1,\ldots,x_N].
\]

The variables $c_I$ are physical coefficients, and the variables $x_i$ belong to the auxiliary linear differential

\[
\mathcal C=\sum_Ic_Ie_I,\qquad
\ell=\sum_i x_i e_i.
\]

Write $\mathcal H^j$ for universal $\mathcal C$-cohomology over $R$. Define the coefficient modules of forward BGG homology by

\[
\mathcal B^j_m=
\frac{\ker\bigl[S_m\otimes\mathcal H^j
\xrightarrow{\ell}S_{m+1}\otimes\mathcal H^{j+1}\bigr]}
{\operatorname{im}\bigl[S_{m-1}\otimes\mathcal H^{j-1}
\xrightarrow{\ell}S_m\otimes\mathcal H^j\bigr]}.
\tag{1}
\]

All tensor products here are over $\mathbb C$. The subscript $m$ is the auxiliary $x$-degree; each module in (1) retains its independent coefficient grading. Coefficient shifts use $M(a)_d=M_{d+a}$. Double duals and torsion below are taken over $R$.

Let $Z$ be the closed full lower-gap bad locus

\[
Z=\{C:H_C^j\ne0\text{ for some }0\le j\le q\},
\qquad U=\operatorname{Spec}R\setminus Z.
\]

The [accepted uniform gap](upstream-synthesis.md) already holds in dimension $3q+1$. The conormal-shadow growth bound recorded in the [universal lower-gap theorem](../../syk-r-charge-concentration/msg/universal-lower-gap-bootstrap.md) therefore gives

\[
\operatorname{codim}Z\ge
L:=\binom{q+2}{q}.
\tag{2}
\]

Thus $U$ contains every height-one and height-two point of coefficient space.

At every point of $U$, specialized principal cohomology is supported in

\[
[q+1,2q+2].
\tag{3}
\]

Lower vanishing is the definition of $U$, and upper vanishing follows by specialized top-wedge duality. These pointwise exact positions of the finite free complex are locally split exact: adjacent ranks sum to the free-module dimension, and nonvanishing minors make both ranks constant locally. Consequently the universal cohomology sheaves themselves vanish outside (3) on $U$. No constancy of the ranks inside (3) is being assumed.

## Regular transfer on the open

Over $\mathcal O_U\otimes S$, consider

\[
D=\ell\wedge-+\mathcal C\wedge-.
\]

The finite conjugacy in the principal-transfer note is valid over $R$ itself:

\[
D=e^{A_{\mathcal C}}(\ell\wedge-)e^{-A_{\mathcal C}},
\qquad
A_{\mathcal C}=\frac1q\sum_i
(\iota_i\mathcal C)\wedge-\;\frac{\partial}{\partial x_i}.
\tag{4}
\]

Hence total homology is $R\otimes\det V$, annihilated by all $x_i$ and represented by the volume form.

Give an exterior generator weight one and each $x_i$ weight $q-1$, leaving coefficients of weight zero. Both summands of $D$ have weight $q$. Filtering by auxiliary polynomial degree is bounded at each fixed weight, and gives a spectral sequence of coherent $\mathcal O_U$-modules. Its first page is universal principal cohomology, and its next page is (1) restricted to $U$. This construction does not require a contraction onto locally free cohomology modules.

The differential on page $r$ has auxiliary degree $r$ and exterior-degree change

\[
q-r(q-1).
\tag{5}
\]

The support interval (3) therefore rules out every $r\ge3$ differential. The same weight argument as in the fixed-coefficient theorem leaves the unique final position

\[
(j,m)=(q+5,2).
\tag{6}
\]

In particular the intrinsic second differential gives the regular isomorphism

\[
\boxed{\quad
\mathcal H^{2q+2}|_U
\xrightarrow[\deg_c=-1]{\ \sim\ }
\mathcal B^{q+4}_2|_U.
\quad}
\tag{7}
\]

The source really is $\mathcal H^{2q+2}$: the outgoing linear differential lands in the universally zero upper module on $U$, while its auxiliary-degree-zero incoming term is absent.

Thus the rational operation from a generic contraction has a regular interpretation on all of $U$, including its internal rank-jump loci. Every ideal $J(z)$ in the principal-transfer note is locally the unit ideal at height one. Polynomial primitives can still fail globally, because their remaining obstruction may be supported inside $Z$.

## Reflexive hull and top pairing

Set

\[
M=\mathcal H^{q+1},\qquad B=\mathcal B^{q+4}_2.
\]

Taking reflexive hulls in (7) gives

\[
B^{**}\cong(\mathcal H^{2q+2})^{**}(1).
\tag{8}
\]

This isomorphism extends uniquely across $Z$: reflexive modules on the normal affine coefficient space are determined by their restrictions outside a subset of codimension at least two.

Top-wedge pairing further identifies

\[
(\mathcal H^{2q+2})^{**}
\cong M^*\otimes\det V.
\tag{9}
\]

For a direct justification, localize the universal free complex at any height-one prime of $R$. The local ring is a DVR. Smith reduction decomposes the complex into zero-differential free summands and two-term multiplication blocks. Duality pairs the free homology summands perfectly; nonunit multiplication blocks contribute only torsion on the appropriate side. Thus the top pairing identifies the torsion-free top cohomology with the dual of bottom cohomology over every such DVR. Both sides of (9) are reflexive, so the codimension-one identification extends over $R$.

Combining (8) and (9) yields the canonical relation

\[
\boxed{\qquad
B^{**}\cong M^*\otimes\det V\,(1).
\qquad}
\tag{10}
\]

Equation (10) concerns a reflexive hull, not the actual polynomial module $B$. For example, if a hypothetical rank-one reflexive defect had $M=R(-a)$ with $a>0$, then $B^{**}=R(a+1)$ up to its determinant character. Its generator has coefficient degree $-a-1$, whereas $B$ has no negative coefficient degree. In that situation $B$ necessarily would fail to be reflexive; regularity of (7) would not give a contradiction.

## A forced nonreflexive module

There is an unconditional example of this failure within the same actual universal exterior differential. Put

\[
K=\mathcal B^{q+5}_2.
\]

Besides the weight used above, retain

\[
t=\deg_c+\deg_x.
\tag{11}
\]

Both $\mathcal C$ and $\ell$ raise $t$ by one, and the conjugating operator in (4) preserves it. The total homology generator, represented by the volume form, has $t=0$. In the unique final position (6), auxiliary degree is two. Its coefficient degree is therefore $-2$. Multiplication by coefficients then gives

\[
K|_U\cong\mathcal O_U(2)\otimes\det V,
\qquad
\boxed{\quad K^{**}\cong R(2)\otimes\det V.\quad}
\tag{12}
\]

This shift is in the coefficient variables, not the auxiliary variables. The original fixed-coefficient statement places the residue field in auxiliary degree two; retaining (11) determines the additional coefficient shift.

The actual polynomial module $K$ has no negative coefficient degrees. Its hull in (12) has a nonzero generator in degree $-2$. Consequently $K$ is necessarily nonreflexive, independently of whether $M$ vanishes.

More precisely, the regular identification on $U$ extends to a map

\[
K\longrightarrow R(2)\otimes\det V.
\]

Its kernel is coefficient torsion and its image has the form $I(2)\otimes\det V$, where $I$ is a nonzero homogeneous ideal. Hence

\[
\boxed{\quad
K/\operatorname{tors}_R K
\cong I(2)\otimes\det V,\qquad
I\subsetneq R,\qquad
V(I)\subseteq Z.
\quad}
\tag{13}
\]

The image is nonzero because the map is an isomorphism on $U$. It is proper because of its missing negative-degree generator. The last containment follows because the image ideal becomes the unit ideal everywhere on $U$.

## Coefficient delay of the ideal

The ideal in (13) has the stronger property

\[
\boxed{\qquad I\subseteq\mathfrak m_c^{\,q+1},\qquad
\mathfrak m_c=(c_I).\qquad}
\tag{14}
\]

Here the imported coefficient bound is used only in its established general range. The [stable Veronese bridge](../../syk-r-charge-concentration/work/veronese-bridge.md) identifies universal cohomology at coefficient degree $d$ and physical degree $j$ with transposed constituents of

\[
\widetilde H_{d-1}
\bigl(\mathsf M_q(qd+N-j);\mathbb C\bigr).
\]

[Raicu, Theorem 2.2, pp. 1209–1210](https://ems.press/content/serial-article-files/32122) gives vanishing when

\[
qd+N-j\ge d(q+1)+q,
\quad\text{equivalently}\quad d\le N-j-q.
\]

This theorem requires no strict-lower-window hypothesis. At $j=q+5$ and $N=3q+3$, it gives

\[
\mathcal H_d^{q+5}=0\qquad(0\le d\le q-2).
\tag{15}
\]

Since $K_d$ is a subquotient of $S_2\otimes\mathcal H_d^{q+5}$, it also vanishes in that range. Under (13), $K_d$ maps to $I_{d+2}$, so $I$ has no nonzero homogeneous component below degree $q+1$. This proves (14).

Thus $I$ is a nonzero proper ideal, generated only in degrees at least $q+1$, whose zero set has codimension at least $L$. Its reflexive hull is nevertheless $R$. This is the concrete coefficient-saturation obstruction: extending sections across a high-codimension set fills degrees that no polynomial BGG representative occupies.

At a minimal prime of $V(I)$, the localized quotient $R/I$ is nonzero and zero-dimensional. The depth lemma then gives depth one for the localized ideal $I$, because the ambient regular local ring has dimension at least $L>1$. The failure of reflexivity is therefore an actual depth defect in high codimension.

## Reflexive terms do not suffice

The terms in the complex defining $K$ can themselves be reflexive. In fact every universal module $\mathcal H^j$ with $j\le2q$ is reflexive at the present dimension.

To see this, every outgoing multiplication map in degrees at most $q$ has its generic exactness rank, and its rank-drop locus is contained in $Z$. For $q\le j<2q$, the incoming quotient at degree $j$ has a length-one free resolution whose nonfree locus has codimension at least $L\ge3$. At $j=2q$, its resolution is

\[
0\longrightarrow R(-2)
\longrightarrow R(-1)\otimes\Lambda^qV
\longrightarrow R\otimes\Lambda^{2q}V.
\]

The first rank-drop locus is the coefficient origin, and the second has codimension at least $L$. The same local cancellation and depth argument as in the universal lower-gap theorem proves that these incoming quotients are reflexive. Taking the kernel of their induced outgoing maps into a free module preserves reflexivity.

For $q\ge7$, all three cohomology modules in

\[
S_1\otimes\mathcal H^{q+4}
\longrightarrow S_2\otimes\mathcal H^{q+5}
\longrightarrow S_3\otimes\mathcal H^{q+6}
\]

fall in this range. Nevertheless their middle homology $K$ is nonreflexive by (12)–(14).

This does not prove that the paired target $B=\mathcal B^{q+4}_2$ is nonreflexive in every parameter. The forced central module is a counterexample to the blanket inference from reflexive terms, large-open exactness, and high-codimension exceptional support. Any proof that $B$ equals its hull must use an additional property distinguishing it from $K$.

## Remaining target

The [upper-torsion image calculation](upper-torsion-image.md) studies the actual classes $[e_i z]$ that obstruct polynomial primitives. It complements (7): the obstruction can be genuine even though its divisorial part has disappeared.

The strengthened conclusion here is the regular large-open transfer (7) and the global hull identity (10). The forced ideal (13)–(14) explains precisely why those statements do not provide coefficient-degree descent inside polynomial BGG homology. Actual generic vanishing of $B$, or an additional saturation theorem specific to that paired module, remains unproved. No new RC case or generic counterexample follows.
