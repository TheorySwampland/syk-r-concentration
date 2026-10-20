# Nonic singleton incidence

Status: new deduction with a complete argument below, not independently reviewed. This removes the one-active-cubic part of the second ideal layer in the three surviving four-block nonic constructions and the two remaining five-block constructions. Together with the elementary result in the companion census, every surviving block architecture has its singleton strata removed. This does not determine the rank of the full physical coefficient or prove a new RC parameter.

## Result

Let

$$
V=V_1\oplus V_2\oplus V_3\oplus V_4,\qquad
(n_1,n_2,n_3,n_4)\in
\{(7,7,7,10),(7,7,8,9),(7,8,8,8)\},
$$

where \(n_i=\dim V_i\), so \(\dim V=31\). Write \(E=\Lambda V\). Choose local cubics \(a_i\in\Lambda^3V_i\), and put

$$
J=(a_1,a_2,a_3,a_4),\qquad
A=\bigcap_{i=1}^4\ker(a_i:E\longrightarrow E).
$$

There is a nonempty Zariski-open set of local cubic tuples with the following property. For a general actual coefficient

$$
C=\sum_{i=1}^4a_i b_i\in J^9,\qquad b_i\in E^6,
$$

multiplication by \(C:E^{11}\to E^{20}\) is injective on each of the four fixed spaces

$$
L_i=(J^2)^{11}\cap\bigcap_{j\ne i}\ker(a_j:E^{11}\to E^{14}).
\tag{1}
$$

The dimensions are:

| Block dimension | \(\dim(J^2)^{11}\) | \((\dim L_1,\dim L_2,\dim L_3,\dim L_4)\) |
| --- | ---: | --- |
| \(7,7,7,10\) | \(931677\) | \(18528,18528,18528,24765\) |
| \(7,7,8,9\) | \(929598\) | \(19221,19221,19221,24765\) |
| \(7,8,8,8\) | \(912966\) | \(24765,24765,24765,24765\) |

The incidence argument uses the uniform bound

$$
\operatorname{rank}(\eta:E^6\to E^{20})\ge27248
\qquad
 \bigl(0\ne\eta\in(J^3\cap A)^{14}\bigr).
\tag{2}
$$

Thus the largest projective source dimension is \(24764<27248\). The elementary nonzero-form bound is only \(\binom{17}{6}=12376\), and the bound obtained from nonsimplicity alone is only \(18382\); neither would prove this result.

## Local open

Require each local cubic multiplication map to have its generic rank profile in the small dimensions under consideration. In particular, multiplication is injective in degrees zero, one, and two. The outgoing rank polynomials are

$$
\begin{aligned}
f_7(t)&=1+7t+21t^2+7t^3+t^4,\\
f_8(t)&=1+8t+28t^2+28t^3+8t^4+t^5,\\
f_9(t)&=1+9t+36t^2+80t^3+36t^4+9t^5+t^6,\\
f_{10}(t)&=1+10t+45t^2+119t^3+119t^4+45t^5+10t^6+t^7.
\end{aligned}
\tag{3}
$$

The existing [local cubic certificate](coupled-cubic-local-certificate.py) supplies actual rational coefficients in dimensions seven, nine, and ten. Its seven-variable coefficient with one spectator has rank polynomial \((1+t)f_7=f_8\); these eight-variable ranks attain the source-or-target dimension bound in every degree. The nine-variable profile also uses the previously recorded exceptional cubic rank theorem, as explained in the [coupled-cubic route](coupled-cubic-ideal-route.md). The [companion census](nonic-coupled-census.py) records the arithmetic used here.

Impose one additional geometric condition:

$$
a_i v\text{ is nonzero and nondecomposable for every }0\ne v\in V_i.
\tag{4}
$$

This condition holds on a nonempty open for every \(7\le n_i\le10\). Indeed, for a fixed line \([v]\), the projection

$$
\Lambda^3 V_i\longrightarrow\Lambda^3(V_i/\mathbb Cv)
$$

has kernel dimension \(\binom{n_i-1}{2}\). The form \(a_i v\) is decomposable or zero precisely when the projected cubic is decomposable or zero. The cone of decomposable cubics in the quotient has dimension \(3(n_i-4)+1\). Allowing \([v]\) to vary, the bad incidence has dimension at most

$$
\binom{n_i-1}{2}+4n_i-12,
$$

which is respectively \(31,41,52,64\), strictly less than the cubic-space dimensions \(35,56,84,120\).

The bad set is closed after projection from the projective space of lines: decomposability, including the zero form, is a closed homogeneous condition. Its complement is therefore a nonempty open. It intersects the generic-rank open because the local coefficient space is irreducible. In particular, the local cubics themselves are nondecomposable. The stored rational sample is not asserted to satisfy this additional geometric open.

## Projection of a cubic component

We need a separation fact about three-plane projections. If \(a,h\in\Lambda^3 W\), with \(a\ne0\) and \(h\notin\mathbb Ca\), there is a surjective linear map \(\pi:W\to U\), \(\dim U=3\), such that

$$
\Lambda^3\pi(a)=0,\qquad \Lambda^3\pi(h)\ne0.
\tag{5}
$$

Here is an elementary proof over \(\mathbb C\). Regard \(a\) as the alternating trilinear polynomial

$$
\mathcal A(x,y,z)=(x\wedge y\wedge z)(a)
$$

on three copies of \(W^*\). This nonzero polynomial is irreducible. Any factorization can be taken multihomogeneous, and its multidegree \((1,1,1)\) forces some nonconstant factor to depend linearly on just one of the three vector groups. A factor depending only on \(x\), for example, would imply that the contraction of \(a\) by every \(x\) in a fixed codimension-one subspace of \(W^*\) vanishes. Then \(a\) would belong to the third exterior power of a one-dimensional space, contradicting \(a\ne0\).

If every decomposable three-functional annihilating \(a\) also annihilated \(h\), the polynomial \(\mathcal H(x,y,z)=(x\wedge y\wedge z)(h)\) would vanish on the zero set of \(\mathcal A\). Irreducibility and the Nullstellensatz would give \(\mathcal A\mid\mathcal H\). Their equal degree would force \(h\in\mathbb Ca\), a contradiction. Thus some triple satisfies \(\mathcal A=0\), \(\mathcal H\ne0\). Its three functionals are independent, and define the required projection.

The same assertion separates a tensor component. If

$$
\eta\in\Lambda^3W\otimes T,\qquad
\eta\notin\mathbb Ca\otimes T,
$$

first contract its \(T\) factor to obtain an \(h\notin\mathbb Ca\), and then use (5). Consequently one can kill the \(a\)-component while keeping the projected tensor nonzero.

## Two independent nonsimple factors

For each block, split the local cubic complex as a graded vector space:

$$
E_i=F_i\oplus I_i\oplus H_i,\qquad
I_i=a_iF_i,\qquad
\ker(a_i:E_i\to E_i)=I_i\oplus H_i.
\tag{6}
$$

Tensoring these decompositions, the ideal power \(J^3\) is the sum of states with at least three \(I\) factors. Its intersection with \(A\) forbids every \(F\) factor. Therefore every element of \(J^3\cap A\) has at most one \(H\) factor.

Take \(0\ne\eta\in(J^3\cap A)^{14}\). A generic one-parameter subgroup scaling the four blocks degenerates \(\eta\), up to a common scalar, to a nonzero single block-multidegree component \(\eta_0\). Both \(J^3\) and \(A\) are graded by those block degrees, so \(\eta_0\) stays in their intersection. Local cubic injectivity below degree three shows that its four degrees are all at least three. After permuting blocks, they therefore have one of the forms

$$
(5,3,3,3)\quad\text{or}\quad(4,4,3,3).
\tag{7}
$$

In local degree three, \(I_i^3=\mathbb Ca_i\). If every degree-three block component of \(\eta_0\) lies in this line, then \(\eta_0\) already has at least two local cubic factors on disjoint blocks. Project the remaining block components to suitable spaces of their respective exterior degrees, retaining a nonzero coefficient. This leaves a product of those two nonsimple cubics and a decomposable form on the remaining blocks.

Otherwise some degree-three block has a component outside \(\mathbb Ca_i\). Apply (5) in that block. The resulting tensor is nonzero and kills every summand whose \(i\)th factor lies in \(I_i\). Since at most one \(H\) factor was allowed, all three other factors of the surviving tensor lie in their respective image spaces \(I_j\).

For multidegree \((5,3,3,3)\), the other blocks include two degree-three image factors. Both are fixed cubic lines. Projecting the degree-five factor to a five-dimensional space leaves two nonsimple local cubics times a decomposable form.

For multidegree \((4,4,3,3)\), the other degree-three factor is a fixed cubic line, and the two degree-four factors form a nonzero tensor in

$$
I_j^4\otimes I_k^4=(a_jV_j)\otimes(a_kV_k).
$$

Decomposable four-functionals span the full dual exterior power. Thus projecting the \(j\)th block to a suitable four-dimensional space leaves a nonzero vector in \(a_kV_k\). Condition (4) makes this remaining four-form nonsimple. We again obtain two nonsimple factors on disjoint blocks, together with a decomposable form.

Each projection used above is a limit of invertible linear maps on the original \(V\). Multiplication rank cannot increase under it. Block scaling and common nonzero scalar rescaling likewise preserve rank before taking the limit. We have proved that \(\eta\) degenerates to a product

$$
\omega\,\alpha\,\beta,
\tag{8}
$$

where \(\omega\) is decomposable, \(\alpha,\beta\) are nonsimple, and their three supporting spaces are disjoint.

## Multiplication rank

A nonsimple \(k\)-form degenerates to

$$
e_1\cdots e_{k-2}(uv+xy).
\tag{9}
$$

For completeness, first choose a nonzero top coefficient on a \(k\)-plane \(U\). A shear of \(U\) removes all terms with exactly one complementary factor. If all higher complementary terms vanish, the original form was simple; otherwise let \(r\ge2\) be the smallest nonzero complementary degree. Choose a nonzero term with complementary vectors \(x_1,\ldots,x_r\) and \(r\) missing \(U\)-vectors. Keep \(x_1,x_2\) independent, project \(x_3,\ldots,x_r\) onto distinct missing \(U\)-vectors, and project all other complementary vectors to zero.

The projected form on a \((k+2)\)-space has a nonzero top coefficient, zero one-complement part, and a nonzero two-complement part. The chosen coefficient survives because the remaining \(U\)-indices determine its original term uniquely. Higher complementary degree cannot survive this projection, and lower positive complementary degrees were zero. A decomposable form in the nonzero-top-coefficient chart has its two-complement coordinates equal to quadratic expressions in its one-complement coordinates, so the projection is nonsimple.

Top-wedge duality on that \((k+2)\)-space identifies this nonsimple form with a skew two-tensor of rank at least four. The elementary normal form of a skew tensor allows degeneration to rank four, which gives (9). This is also the degeneration underlying the [earlier nonsimple-form bound](coupled-cubic-singleton-stratum.md).

Apply this degeneration separately to \(\alpha\) and \(\beta\) in (8). The resulting fourteen-form has ten common volume factors and two disjoint factors of the form \(uv+xy\). Multiplication by \(uv+xy\) on its four-dimensional support has outgoing ranks \(1,4,1\) in degrees zero, one, and two. There are \(31-10-8=13\) spectator variables. Consequently the multiplication-rank polynomial of the resulting form is

$$
(1+4t+t^2)^2(1+t)^{13}.
$$

Its degree-six coefficient is

$$
\begin{aligned}
[t^6](1+4t+t^2)^2(1+t)^{13}
&=\binom{13}{6}+8\binom{13}{5}
  +18\binom{13}{4}+8\binom{13}{3}+\binom{13}{2}\\
&=27248.
\end{aligned}
\tag{10}
$$

All preceding operations were rank-decreasing degenerations, proving (2).

## Source dimension

Let \(F(t)=\prod_i f_{n_i}(t)\) and \(h_i(t)=(1+t)^{n_i}-(1+t^3)f_{n_i}(t)\). Put

$$
B_i=[t^5]\left(h_i(t)\prod_{j\ne i}f_{n_j}(t)\right).
$$

Every \(h_i\) starts in degree at least three. In physical degree eleven, the third ideal power can therefore have exactly three image factors and no homology factor:

$$
\dim(J^3)^{11}=4[t^2]F(t)=4\binom{31}{2}=1860.
\tag{11}
$$

The second power has either two or three image factors, and at most one homology factor:

$$
\dim(J^2)^{11}=6[t^5]F(t)+4[t^2]F(t)+3\sum_i B_i.
\tag{12}
$$

Since each local annihilator starts in degree three, \(A^{11}=0\). In \(L_i\), the three positions other than \(i\) must be image or homology positions. A nonzero contribution in degree eleven must have \(F_i\) at position \(i\). It then has either three image factors, or two image factors and one homology factor. Hence

$$
\dim L_i=\binom{31}{2}+\sum_{j\ne i}B_j.
\tag{13}
$$

The required coefficient values are:

| Block dimension | \([t^5]F\) | \((B_1,B_2,B_3,B_4)\) |
| --- | ---: | --- |
| \(7,7,7,10\) | \(141888\) | \(8100,8100,8100,1863\) |
| \(7,7,8,9\) | \(141195\) | \(8100,8100,8100,2556\) |
| \(7,8,8,8\) | \(135651\) | \(8100,8100,8100,8100\) |

Substitution into (12) and (13) gives the result table. These are small polynomial coefficient calculations; no physical exterior multiplication matrix is constructed.

## Coefficient incidence

Fix local cubics in the open above, and take \(0\ne\alpha\in L_i\). Every \(a_j\alpha\) with \(j\ne i\) vanishes. Because \(A^{11}=0\), the form

$$
\eta=a_i\alpha
$$

is nonzero. It lies in \((J^3\cap A)^{14}\): membership in \(J^3\) follows from \(\alpha\in J^2\), and all four annihilator conditions follow from those defining \(L_i\) and from \(a_i^2=0\).

Varying the actual multiplier tuple in \(B=(E^6)^4\), the evaluation map

$$
B\longrightarrow E^{20},\qquad
(b_1,\ldots,b_4)\longmapsto
\left(\sum_j a_jb_j\right)\alpha
$$

is, up to a constant sign, multiplication of \(b_i\) by \(\eta\). Equation (2) makes its rank at least \(27248\). The incidence of tuples killing some nonzero vector in \(L_i\) therefore has dimension at most

$$
\dim B-27248+\dim\mathbb P(L_i)
\le \dim B-27248+24764<\dim B.
$$

Its image in \(B\) is closed because \(\mathbb P(L_i)\) is projective. Thus the complement is a nonempty open. Intersect these four opens, one for each \(i\). The surjection \(B\to J^9\) sends a multiplier tuple to the actual coefficient \(C=\sum_i a_i b_i\); the injectivity property depends only on \(C\), and is itself an open rank condition on \(J^9\). We obtain the claimed nonempty coefficient open.

For comparison, the third ideal layer can already be handled with the elementary rank bound. For \(0\ne\alpha\in(J^3)^{11}\), some \(a_i\alpha\ne0\) because \(A^{11}=0\), and its multiplication on \(E^6\) has rank at least \(12376>1859=\dim\mathbb P((J^3)^{11})\). Therefore the singleton open can be intersected with the previously available third-layer injection open.

## Five-block continuation

The same conclusion holds for

$$
(n_1,n_2,n_3,n_4,n_5)=(3,6,7,7,8)
\quad\text{or}\quad
(4,6,7,7,7).
\tag{14}
$$

Use the generic local rank profiles in the [companion census](nonic-coupled-census.md), and impose (4) on each seven- or eight-dimensional block. These conditions have a nonempty intersection by the preceding local-open argument. The census gives

$$
A^{11}=0,\qquad
(\dim L_1,\ldots,\dim L_5)
=(738,5676,12408,12408,12408),
\tag{15}
$$

where (1) now has five local annihilator conditions.

For these partitions,

$$
(J^3\cap A)^{14}
\text{ contains no nonzero decomposable form}.
\tag{16}
$$

Suppose instead that \(\eta\) were such a form. Scale the blocks by a generic one-parameter subgroup and take a nonzero single-multidegree initial form \(\eta_0\). The decomposable cone is closed, so \(\eta_0\) is still decomposable. Its support plane is invariant under the block torus and hence decomposes into its intersections with the five blocks. Thus

$$
\eta_0=\sigma_1\sigma_2\sigma_3\sigma_4\sigma_5,
$$

where each \(\sigma_i\) is a nonzero decomposable local form. The common-annihilator condition puts \(\sigma_i\) in the local kernel \(K_i=I_i\oplus H_i\). The starting local kernel degrees give the lower bounds

$$
(\deg\sigma_1,\ldots,\deg\sigma_5)
\ge(1,2,3,3,3).
\tag{17}
$$

Their sum is twelve, leaving only two degrees beyond this minimum.

Membership of the pure tensor \(\eta_0\) in \(J^3\) forces at least three of the \(\sigma_i\) themselves to lie in \(I_i\). To see this, decompose each local kernel as \(I_i\oplus H_i\). If exactly \(r\) factors lie in \(I_i\), project every other factor to its nonzero \(H_i\)-component. This gives a nonzero tensor-state component with exactly \(r\) image positions. The description of \(J^3\) by image-position count therefore forces \(r\ge3\).

A factor in the first image space has degree at least three, costing at least two additional degrees relative to (17). A factor in the six-dimensional image space has degree at least three, costing at least one. In each seven- or eight-dimensional block, a decomposable image factor has degree at least five: degree three is the nonsimple cubic line, and degree four consists of the forms \(a_i v\) excluded by (4). Each such factor costs at least two additional degrees.

The cheapest three image factors therefore require at least \(1+2+2=5\) additional degrees. Only two are available. This contradiction proves (16).

The single-nonsimple-factor degeneration (9) gives, for any nonzero \(\eta\) in (16),

$$
\begin{aligned}
\operatorname{rank}(\eta:E^6\to E^{20})
&\ge[t^6](1+4t+t^2)(1+t)^{15}\\
&=\binom{17}{6}+2\binom{15}{5}\\
&=18382.
\end{aligned}
\tag{18}
$$

For \(0\ne\alpha\in L_i\), its only active cubic image \(a_i\alpha\) is a nonzero element of the space in (16), by the same argument as before. Varying the actual \(i\)th multiplier therefore imposes at least \(18382\) independent coefficient conditions. Since

$$
\dim\mathbb P(L_i)\le12407<18382,
$$

the coefficient incidence proves simultaneous injection on all five \(L_i\) on a nonempty open in the actual coefficient space \(J^9\). This open can be intersected with the incoming-injection and third-layer-injection opens in the companion census.

The remaining three architectures, \(3+7+7+7+7\), \(3+3+3+7+7+8\), and \(3+3+4+7+7+7\), already have every singleton dimension below the elementary bound \(12376\), as proved in the companion census. Equations (2) and (18) therefore finish the singleton incidence argument for all eight architectures surviving its common-kernel test.

## Remaining scope

The three four-block partitions satisfy the same singleton incidence inequality. The \(7+8+8+8\) partition minimizes the complete second-layer dimension among all eight surviving architectures, while the \(7+7+7+10\) partition has the smallest three individual singleton spaces among the four-block choices. The largest singleton dimensions of the three four-block choices coincide.

The sum of the \(L_i\) is not automatically covered: a vector in that sum can have several active cubic actions whose multiplier images cancel. The proof above also does not control the rest of \((J^2)^{11}\), the first ideal layer, or \(E^{11}/J^{11}\). The full nonic wall rank and RC at the next uncovered dimension remain unresolved.
