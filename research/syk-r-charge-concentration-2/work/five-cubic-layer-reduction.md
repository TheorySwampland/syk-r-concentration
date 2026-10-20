# Five-cubic ideal layer reduction

Date: 2026-10-20. Author: Lacia research team. Status: direct algebraic proof and exact small coefficient census, not independently reviewed. The research entry was read in full. This note studies unrestricted actual eight-form multipliers. It gives no full wall-kernel bound and no qualifying wall witness.

## Result

Let

\[
V=\bigoplus_{i=1}^{5}V_i,\qquad \dim V_i=7,\qquad E=\Lambda V,
\]

and place the stable cubic

\[
\phi=z(x_1y_1+x_2y_2+x_3y_3)+x_1x_2x_3+y_1y_2y_3
\tag{1}
\]

on every block. Write \(a_i\) for its copy, \(J=(a_1,\ldots,a_5)\), and

\[
C=\sum_{i=1}^{5}a_i b_i,\qquad b_i\in E^8.
\tag{2}
\]

All generic statements below hold in the same irreducible space of actual multiplier tuples \(B=(E^8)^5\), and descend to the coefficient space \(J\cap E^{11}\).

Put

\[
T=(J^3)^{12}+\bigl(J^2\cap\operatorname{Ann}(J^2)\bigr)^{12}.
\tag{3}
\]

There is a nonempty Zariski-open subset of \(B\) on which:

* \(C:E^1\to E^{12}\) is injective, so the actual incoming image has dimension \(35\).
* \(C:T\to E^{23}\) is injective, where \(\dim T=86\,465\). In particular, \(C\) is injective on the entire \(64\,595\)-dimensional third ideal power, and \(CV\cap T=0\).
* The one-local-cohomology part of the second ideal layer has injective diagonal maps. Its total source dimension is \(2\,869\,020\).
* Projection to the free part of the second ideal layer gives an injection

\[
\ker\bigl(C:(J^2)^{12}\to E^{23}\bigr)
\hookrightarrow
\ker\!\left(
\delta_\beta:
\Lambda^2\mathbb C^5\otimes D^6
\longrightarrow
\Lambda^3\mathbb C^5\otimes D^{14}
\right),
\tag{4}
\]

where

\[
F_i=\Lambda V_i/\operatorname{Ann}(a_i),\qquad
D=\bigotimes_{i=1}^{5}F_i,\qquad
\beta_i=[b_i]\in D^8,
\]

and \(\delta_\beta=\sum_i e_i\wedge(\beta_i\cdot)\). The classes \(\beta_i\) come from the same five physical multipliers in (2). Both sides of the map inside (4) have dimension \(11\,051\,250\).

Thus the entire \(2\,890\,890\)-dimensional local-cohomology portion of the second associated layer is removed from the kernel problem; the two-cohomology portion is included in \(T\). A proof that the actual free Koszul map in (4) is injective would prove injection on all \((J^2)^{12}\), whose dimension is \(14\,006\,735\). It would still not control cycles outside that ideal power or prove the desired absolute wall bound.

## Local module

Let \(I_i=(a_i)\) and \(H_i=\operatorname{Ann}(a_i)/I_i\). The displayed cubic has multiplication ranks

\[
1,7,21,7,1,
\]

so its local quotient and cohomology Hilbert polynomials are

\[
f(t)=1+7t+21t^2+7t^3+t^4,\qquad
h(t)=27t^3+27t^4.
\tag{5}
\]

These are the same literal cubic and local modules used in the [nonic filtration construction](nonic-coupled-filtration.md) and its [local quotient constructor](nonic-torus-quotient-constructor.py).

Choose graded vector-space sections, giving

\[
\Lambda V_i=\widetilde F_i\oplus\widetilde H_i\oplus I_i,
\qquad I_i\simeq F_i[3].
\tag{6}
\]

For counting, a tensor with \(p\) factors of type \(I\), \(h\) factors of type \(H\), and \(5-p-h\) lower free factors has degree-\(d\) dimension

\[
\binom5h\binom{5-h}{p}
[t^{\,d-3p}]\,f(t)^{5-h}h(t)^h.
\tag{7}
\]

The \(p\)-th ideal power consists of tensors with at least \(p\) upper free positions. A tensor is annihilated by \(J^k\) exactly when it has fewer than \(k\) lower free positions. This follows from the standard exterior-generator module on its \(5-h\) active factors.

Every local \(\operatorname{Ann}(a_i)\) starts in degree three. Hence

\[
\operatorname{Ann}(J)^{12}
=\left(\bigotimes_i\operatorname{Ann}(a_i)\right)^{12}
=0.
\tag{8}
\]

The degree-twelve census is:

| Exact ideal layer | No \(H\) factor | One \(H\) factor | Two \(H\) factors | Three \(H\) factors | Four \(H\) factors |
| --- | ---: | ---: | ---: | ---: | ---: |
| \(0\) | \(8\,008\,080\) | \(120\,319\,155\) | \(313\,397\,100\) | \(122\,821\,920\) | \(2\,657\,205\) |
| \(1\) | \(68\,019\,175\) | \(147\,934\,080\) | \(36\,894\,690\) | \(393\,660\) | \(0\) |
| \(2\) | \(11\,051\,250\) | \(2\,869\,020\) | \(21\,870\) | \(0\) | \(0\) |
| \(3\) | \(64\,050\) | \(540\) | \(0\) | \(0\) | \(0\) |
| \(4\) | \(5\) | \(0\) | \(0\) | \(0\) | \(0\) |

In particular,

\[
\begin{aligned}
\dim(J^3)^{12}&=64\,595,\\
\dim(J^2\cap\operatorname{Ann}(J^2))^{12}&=22\,415,\\
\dim(J^3\cap\operatorname{Ann}(J^2))^{12}&=545,
\end{aligned}
\]

and therefore \(\dim T=64\,595+22\,415-545=86\,465\). Modulo \(J^3\), the last summand in (3) is precisely the two-\(H\) portion of the second layer.

The [census script](five-cubic-layer-census.py) and [exact record](five-cubic-layer-census.json) reproduce all dimensions and numerical inequalities here. They allocate no exterior multiplication matrix.

## Actual injection on the high layer

For any \(0\ne\alpha\in T\), equation (8) gives an \(i\) with \(a_i\alpha\ne0\). This is a nonzero fifteen-form. The diagonal monomial minor for multiplication by a nonzero \(d\)-form in \(n\) variables gives

\[
\operatorname{rank}\left(
E^8\longrightarrow E^{23},
\quad b_i\longmapsto a_i\alpha b_i
\right)
\ge \binom{35-15}{8}
=125\,970.
\tag{9}
\]

For completeness, choose any nonzero exterior-monomial coefficient with support \(S\) in the fifteen-form. Restrict the input to eight-subsets of \(V\setminus S\), and the output to their unions with \(S\). A different fifteen-subset cannot contribute to such a diagonal entry or an off-diagonal entry among these chosen rows and columns, because the input has no coordinate in \(S\). The resulting square minor is that nonzero coefficient times the identity, up to exterior signs.

The actual evaluation map

\[
B\longrightarrow E^{23},\qquad
(b_1,\ldots,b_5)\longmapsto C\alpha
\]

has at least the same rank. The incidence of multiplier tuples killing some nonzero vector of \(T\) therefore has dimension at most

\[
\dim B-125\,970+\dim\mathbb P(T)
=\dim B-39\,506<\dim B.
\tag{10}
\]

The incidence projection is closed because \(\mathbb P(T)\) is projective. Its complement is a nonempty open on which \(C|_T\) is injective.

The incoming injectivity open is also nonempty. Take \(C=a_5L^4\), with \(L\) a nondegenerate quadratic form on the other twenty-eight variables. Multiplication by \(L^4\) is injective on their degree-one space: after putting a nonzero vector first in a symplectic basis, a product of four other symplectic pairs gives a nonzero term. Multiplication by \(a_5\) is injective in local degree one, and the two types of incoming image have different block degrees. Thus \(C:E^1\to E^{12}\) has rank \(28+7=35\). This coefficient only proves nonemptiness of the incoming open; it is not asserted to inject \(T\).

Both opens intersect in \(B\). Since \(C\) has odd degree, \(C^2=0\). Thus any incoming vector lying in \(T\) is a \(C\)-cycle there and must vanish.

## Uniform multiplication bound

The local algebra \(F=E_7/\operatorname{Ann}(\phi)\) is a graded Gorenstein algebra with socle degree four. Its perfect pairings follow directly from exterior duality after multiplication by \(\phi\). In particular, \(F^1=V_7\) and \(F^2=\Lambda^2V_7\).

Record the ranks of multiplication by a homogeneous local element using source degree as exponent.

* For \(0\ne v\in F^1\), the image-rank polynomial is exactly

\[
g_1(t)=1+6t+6t^2+t^3.
\tag{11}
\]

Indeed, \(v:F^1\to F^2\) is ordinary exterior multiplication and has rank six. The opposite degree map has the same rank by the perfect pairing, and the two endpoint ranks are one.

* For \(0\ne u\in F^2\), the image-rank polynomial is coefficientwise at least

\[
g_2(t)=1+2t+t^2.
\tag{12}
\]

The middle map \(u:F^1\to F^3\) is represented, under duality, by the alternating bilinear form \((x,y)\mapsto[uxy]_{\mathrm{socle}}\). It is nonzero: otherwise \(u\) would pair to zero with all of \(F^2\), since products of two degree-one classes span \(F^2\). A nonzero alternating matrix has rank at least two. The endpoint ranks are one.

* For \(0\ne w\in F^3\), the image-rank polynomial is exactly

\[
g_3(t)=1+t.
\tag{13}
\]

Let \(R=F^{\otimes4}\). We claim

\[
\begin{aligned}
\operatorname{rank}(\eta:R^8\to R^{11})&\ge12\,330
&&\text{for every }0\ne\eta\in R^3,\\
\operatorname{rank}(\eta:R^8\to R^{10})&\ge42\,990
&&\text{for every }0\ne\eta\in R^2.
\end{aligned}
\tag{14}
\]

To prove this, first scale the four physical blocks independently and take a nonzero initial component of \(\eta\) of one block multidegree. These scalings preserve the local quotient algebras. Rank cannot increase in the limit.

For total degree three, the remaining patterns are \(3\), \(2+1\), and \(1+1+1\). In the second pattern, apply the explicit two-dimensional torus preserving (1) to the degree-one factor. The seven degree-one weights are

\[
0,\quad\pm(1,0),\quad\pm(0,1),\quad\pm(1,1),
\]

and every weight space is one-dimensional. A generic one-parameter subgroup therefore selects a nonzero pure tensor \(u\otimes v\). For pattern \(1+1+1\), independent such tori on the three degree-one factors select a nonzero pure tensor. This does not assert any general tensor-space minimum-rank theorem.

For a pure tensor, separate input block degrees give separate output block degrees, so total rank is the coefficient of the product of the local image-rank polynomials. The three lower bounds are

\[
\begin{array}{c|r}
\text{Initial degree pattern}&\text{Rank lower bound}\\ \hline
3 &[t^8]g_3f^3=15\,921\\
2+1 &[t^8]g_2g_1f^2=12\,330\\
1+1+1 &[t^8]g_1^3f=16\,371.
\end{array}
\tag{15}
\]

For total degree two, the same argument gives

\[
\begin{array}{c|r}
2 &[t^8]g_2f^3=42\,990\\
1+1 &[t^8]g_1^2f^2=57\,084.
\end{array}
\tag{16}
\]

This proves (14). The torus is used only to degenerate the tested vector and estimate multiplication rank in an invariant algebra. The coefficient parameters in (2) remain unrestricted.

## One-cohomology incidence

Fix the inactive block, so the active set \(S\) has four elements. Filter further by degree three or four in its \(H\)-factor. The diagonal coefficient is the component of \(b_i\) of degree zero in the inactive physical block, followed by its quotient class in \(R^8\). This restriction from physical eight-forms onto \(R^8\) is surjective.

For \(r=3\) and \(r=2\), respectively, the required map on one \(H\)-basis vector is

\[
\Delta_r:
\Lambda^2\mathbb C^4\otimes R^r
\longrightarrow
\Lambda^3\mathbb C^4\otimes R^{r+8},
\qquad
\alpha\longmapsto\sum_{i\in S}e_i\wedge(\beta_i\alpha).
\tag{17}
\]

Its source dimensions are

\[
6[t^3]f^4=18\,984,\qquad
6[t^2]f^4=2\,268.
\tag{18}
\]

Write a nonzero source vector as

\[
\alpha=\sum_{\lvert P\rvert=2}e_P\otimes\eta_P,
\]

and choose \(P\) with \(\eta_P\ne0\). Let \(j,k\) be the two active indices outside \(P\). Vary only the two actual quotient multipliers \(\beta_j,\beta_k\), and project the target onto the components indexed by \(P\cup\{j\}\) and \(P\cup\{k\}\). The resulting evaluation map is block diagonal:

\[
(\beta_j,\beta_k)
\longmapsto
\bigl(\pm\beta_j\eta_P,\ \pm\beta_k\eta_P\bigr).
\tag{19}
\]

There is no cross contribution: \(k\) is absent from \(P\cup\{j\}\), and \(j\) is absent from \(P\cup\{k\}\). Other pair coefficients of \(\alpha\) cannot occur in these two selected components when only the indicated multiplier is varied.

Consequently the full actual coefficient evaluation has ranks at least

\[
2(12\,330)=24\,660>18\,983
\quad\text{and}\quad
2(42\,990)=85\,980>2\,267
\tag{20}
\]

for \(r=3\) and \(r=2\). The same projective incidence argument as in (10) proves that each \(\Delta_r\) is injective on a nonempty open of the actual coefficient space.

The diagonal is the identity on the relevant \(27\)-dimensional \(H\)-space, tensored with \(\Delta_r\). It therefore suffices to prove (17) once, rather than perform incidence in the entire tensor product with \(H\). Intersect the two opens for all five inactive positions. Multiplication cannot decrease homology degree, so the possible degree-three-to-degree-four transition is off diagonal and cannot destroy injection of both diagonal maps.

The total one-\(H\) dimension is

\[
5\cdot27(18\,984+2\,268)=2\,869\,020.
\tag{21}
\]

## Passage to the actual second layer

Both \(\operatorname{Ann}(a_i)\) and \(I_i\) are local ideals, so multiplication has the triangular transitions

\[
\widetilde F_i\longrightarrow
\widetilde F_i\oplus\widetilde H_i\oplus I_i,\qquad
\widetilde H_i\longrightarrow\widetilde H_i\oplus I_i,\qquad
I_i\longrightarrow I_i.
\]

Since \(C\in J\), its leading map sends \(\operatorname{gr}_J^2E\) to \(\operatorname{gr}_J^3E[11]\). Any multiplier transition into an additional \(I\)-factor increases ideal order by at least two after the cubic generator is inserted and therefore disappears from this leading map. The number of \(H\)-factors cannot decrease. Its diagonal on a fixed active set is the Koszul map of the same actual multiplier classes.

In the all-free part this gives exactly the square map in (4), with

\[
\dim D^6=\dim D^{14}=[t^6]f^5=1\,105\,125.
\tag{22}
\]

Let \(\alpha\in(J^2)^{12}\) be an actual \(C\)-cycle with zero projection to the all-free part of \(\operatorname{gr}_J^2E^{12}\). The one-\(H\) injection just proved forces its leading class into the two-\(H\) part. By the description after (8), that class lifts to \((J^2\cap\operatorname{Ann}(J^2))^{12}\). Hence \(\alpha\in T\). On the open where \(C|_T\) is injective, \(\alpha=0\).

For every actual cycle, its free projection is killed by the free leading map. This proves both the injection in (4) and

\[
\dim\ker(C|_{(J^2)^{12}})
\le\operatorname{nullity}\delta_\beta.
\tag{23}
\]

Every open used above lies in the same affine space \(B\); their finite intersection is nonempty. The projection and right side of (23) depend on the actual coefficient \(C\): the free leading differential is induced by its action, so syzygies among presentations \(C=\sum_i a_i b_i\) do not change it. The proof never substitutes independent generic matrices for the repeated \(\beta_i\).

## Remaining limitation

The free matrix in (4) has not been ranked or proved injective. The low ideal layers also remain uncontrolled. The available incidence estimate is sufficient for \(T\) and the one-\(H\) diagonal; it does not establish a wall-corank bound for all \(834\,451\,800\) degree-twelve source vectors.

The separate [second-annihilator proof](five-cubic-layer-annihilator-proof.md) establishes generic actual injection on \(\operatorname{Ann}(J^2)^{12}\), of dimension \(3\,073\,280\), using one exact \(729\times729\) local certificate and a representation-theoretic incidence bound. Its coefficient open can be intersected with the opens here, but injection on the sum of the two controlled source subspaces does not follow automatically.

The subsequent [third-annihilator reduction](five-cubic-third-annihilator-reduction.md) supplies the additional argument needed for a sum: it proves injection on \(S_2+(S_3\cap J^2)\), of dimension \(6\,006\,350\), and extends the actual kernel reduction to \(S_2+(J^2)^{12}\), of dimension \(17\,057\,600\).

As a separate negative check, the census examines every natural ideal-annihilator grid subspace

\[
(J^r\cap\operatorname{Ann}(J^p))^{12}
\longrightarrow
(J^{r+1}\cap\operatorname{Ann}(J^{p-1}))^{23},
\qquad 0\le r\le4,\quad1\le p\le6.
\]

Each source dimension is at most its indicated target dimension. Thus this particular grid of support dimensions supplies no positive universal kernel bound for unrestricted coefficients. This statement is limited to these subspaces; it is not a claim that all structural obstructions have been exhausted.
