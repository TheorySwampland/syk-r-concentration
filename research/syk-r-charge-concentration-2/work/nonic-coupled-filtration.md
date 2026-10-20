# Nonic coupled filtration

Status: proved by the exact filtration argument and physical finite-field certificates below, with an independent review of the filtration, signs, and symmetry transport. A generic actual torus-invariant coefficient \(C=\sum_i a_i b_i\) is injective on the full \(912966\)-dimensional second ideal layer in degree eleven. Its incoming map \(C:E^2\to E^{11}\) is also injective. No full wall-kernel upper bound or new RC parameter follows yet.

## Result

For the fixed local cubics and rank-nine torus specified below, let \(B^T\) be the vector space of four torus-invariant physical six-forms. There is a nonempty Zariski-open subset of \(B^T\) such that

$$
\ker\!\left(C:E^{11}\to E^{20}\right)\cap(J^2)^{11}=0,
\qquad
\operatorname{rank}\!\left(C:E^2\to E^{11}\right)=465.
\tag{0}
$$

The same conclusions therefore hold on a nonempty open in the unrestricted coefficient space \((E^6)^4\).

The proof uses \(100\) canonical weight and filtration cases, of which \(35\) have nonzero source. Every nonzero-source matrix has full column rank over \(\mathbb F_{32003}\), using the same four actual six-forms at seed \(202610213109\).

| Component | Canonical case | Nonzero source | Physical source dimension |
| --- | ---: | ---: | ---: |
| Four-active part of \(\operatorname{gr}_J^2E^{11}\) | 30 | 20 | 813906 |
| Three-active part, filtered by homology degree | 40 | 9 | 97200 |
| Third ideal layer | 30 | 6 | 1860 |
| Total | 100 | 35 | 912966 |

The largest certificate matrix has \(4916\) rows and \(2094\) columns. The [certificate guide](nonic-torus-certificate.md) documents construction and reproduction; the complete certificate is the [weight probe](nonic-torus-weight-probe.py) and its [record](nonic-torus-weight-probe.json). The [coefficient record](nonic-torus-quotient-probe.json) retains every actual monomial coefficient. A maximal minor and digest are stored for every nonzero-source case. Symmetry and a finite intersection inside \(B^T\) establish generic simultaneous injection; the stored seed is not asserted to give full rank at every untested signed weight.

## Setup

Let

$$
V=W_1\oplus W_2\oplus W_3\oplus W_4\oplus Z,
\qquad \dim W_i=7,\quad \dim Z=3.
$$

In each seven-dimensional block, use coordinates \(z,x_1,y_1,x_2,y_2,x_3,y_3\) and the actual cubic

$$
\phi=z(x_1y_1+x_2y_2+x_3y_3)+x_1x_2x_3+y_1y_2y_3.
$$

Write \(a_i\) for its copy in \(W_i\), \(E=\Lambda V\), \(J=(a_1,a_2,a_3,a_4)\), and

$$
C=\sum_{i=1}^4a_i b_i,\qquad b_i\in E^6.
$$

The intended map is actual multiplication \(C:E^{11}\to E^{20}\). All quotient operators below are induced by these same four physical six-forms.

For the local exterior algebra \(E_i=\Lambda W_i\), put

$$
I_i=(a_i),\qquad
F_i=E_i/\operatorname{Ann}(a_i),\qquad
H_i=\operatorname{Ann}(a_i)/I_i.
$$

Here \(F_i\) is a quotient algebra, \(H_i\) is a module over \(E_i\), and \(I_i\cong F_i[3]\). A choice of graded sections gives a vector-space decomposition

$$
E_i=\widetilde F_i\oplus\widetilde H_i\oplus I_i.
$$

The local Hilbert series are

$$
f(t)=1+7t+21t^2+7t^3+t^4,\qquad
h(t)=27t^3+27t^4.
$$

These follow from the multiplication ranks \(1,7,21,7,1\) of the displayed cubic. Its zero-weight quotient products are checked directly against exterior multiplication in the [constructor](nonic-torus-quotient-constructor.py); the full local rank profile can also be checked in dimensions at most \(35\).

## Ideal filtration

Under the tensor decomposition, \(J^p\) is exactly the sum of states with at least \(p\) factors of type \(I\). Thus \(\operatorname{gr}_J^pE=J^p/J^{p+1}\) consists of states with exactly \(p\) such factors.

Multiplication by an arbitrary local exterior form has the following triangular possibilities:

$$
\widetilde F_i\longrightarrow
\widetilde F_i\oplus\widetilde H_i\oplus I_i,
\qquad
\widetilde H_i\longrightarrow\widetilde H_i\oplus I_i,
\qquad
I_i\longrightarrow I_i.
$$

Indeed, both \(\operatorname{Ann}(a_i)\) and \(I_i\) are ideals. The local operator \(a_i\) sends \(\widetilde F_i\) isomorphically to \(I_i\) with a shift of three, and annihilates the other two types.

Consequently \(C\) induces

$$
\overline C_p:\operatorname{gr}_J^pE\longrightarrow
\operatorname{gr}_J^{p+1}E[9].
$$

In this leading map, the multiplier \(b_i\) cannot contribute a transition \(\widetilde F_j\to I_j\) or \(\widetilde H_j\to I_j\): together with the factor \(a_i\), such a term increases the ideal order by at least two and vanishes in the target quotient. The only possible change in the set of local free factors is \(\widetilde F_j\to\widetilde H_j\).

Call a block active if its local type is \(\widetilde F_i\) or \(I_i\). Filtering \(\operatorname{gr}_J^pE\) by the number of active blocks therefore makes \(\overline C_p\) triangular. For a fixed active set \(S\subseteq\{1,2,3,4\}\), its diagonal block is the Koszul map

$$
\Lambda^p\mathbb C^S\otimes M_S^{\,k-3p}
\longrightarrow
\Lambda^{p+1}\mathbb C^S\otimes M_S^{\,k+9-3(p+1)},
\tag{1}
$$

where

$$
M_S=
\bigotimes_{i\in S}F_i
\otimes
\bigotimes_{j\notin S}H_j
\otimes\Lambda Z.
$$

The coefficients in (1) are the induced multiplication operators of the actual \(b_i\), \(i\in S\). To check signs, represent a tensor by the physical product \(a_Pm\), putting all ordered cubic factors at the front. Since every \(b_i\) has even total degree six,

$$
C(a_Pm)=\sum_i a_i a_P(b_i m).
$$

Reordering \(a_i\) among the odd cubic factors gives exactly the usual Koszul sign; the graded tensor product supplies the signs in \(b_i m\). Changing section or ordering conventions only conjugates this description by invertible triangular changes of basis.

The \(H_i\)-action does not generally factor through \(F_i\): this distinction is retained in the module construction. For the particular torus-invariant coefficient basis used below, every local \(H_i\)-action of degree at least two is zero because \(H_i\) is supported only in degrees three and four.

## Degree-eleven reduction

For \(p=2\) and \(k=11\), (1) becomes

$$
\Lambda^2\mathbb C^S\otimes M_S^5
\longrightarrow
\Lambda^3\mathbb C^S\otimes M_S^{11}.
\tag{2}
$$

If \(|S|\le2\), the two inactive homology factors already have degree at least six; hence \(M_S^5=0\). Exactly two types remain:

* Four active factors: \(\Lambda^2\mathbb C^4\otimes F^5\to\Lambda^3\mathbb C^4\otimes F^{11}\), where \(F=\bigotimes_iF_i\otimes\Lambda Z\).
* Three active factors, with one local homology module: \(\Lambda^2\mathbb C^3\otimes M^5\to M^{11}\).

If every such diagonal block is injective, then \(\overline C_2\) is injective. An actual cycle in \((J^2)^{11}\) must then belong to \((J^3)^{11}\). Thus

$$
\overline C_2\text{ injective}
\quad\text{and}\quad
C|_{(J^3)^{11}}\text{ injective}
\quad\Longrightarrow\quad
C|_{(J^2)^{11}}\text{ injective}.
\tag{3}
$$

The existing [census and incidence argument](nonic-coupled-census.md) proves generic injectivity on \((J^3)^{11}\) for unrestricted actual \(b_i\). Its dimension is \(1860\). The certificates here additionally prove this third-layer injection in the torus-invariant family, so no intersection with an unrestricted-only third-layer open is needed for (0).

For the three-active case, filter further by degree in the unique homology factor. This degree is three or four, and multiplication cannot decrease it. The diagonal acts by the part of \(b_i\) having degree zero in that inactive block. Set

$$
R=\bigotimes_{i\in S}F_i\otimes\Lambda Z,\qquad |S|=3,
$$

and let \(b_i^{(0)}\) denote that degree-zero restriction. It suffices to prove the two multiplication injections

$$
(R^2)^3\longrightarrow R^8,\qquad
(R^1)^3\longrightarrow R^7,\qquad
(v_i)\longmapsto\sum_{i\in S}\pm b_i^{(0)}v_i.
\tag{4}
$$

The fixed Koszul signs can be absorbed into the three source summands. Each local homology weight merely repeats one of these maps by its multiplicity. The action of local \(z\) only contributes the off-diagonal degree-three-to-degree-four transition, so it cannot destroy injection once both diagonal maps inject. The [exact homology module](nonic-torus-homology-module.py) independently verifies the degree support and the local action.

For the third ideal layer, the analogous diagonal map is

$$
(F^2)^4\longrightarrow F^8.
\tag{5}
$$

There are no homology factors in its source, because their minimum degree is three. Also \((J^4)^{11}=0\). Thus full injection in (5), with all weights retained, directly proves actual third-layer injection inside the restricted torus family.

The three physical dimensions in the result table can be checked directly from the local Hilbert series:

$$
\begin{aligned}
\dim(\operatorname{gr}_J^2E^{11})_{\mathrm{four\ active}}
&=6[t^5]\,f(t)^4(1+t)^3=813906,\\
\dim(\operatorname{gr}_J^2E^{11})_{\mathrm{three\ active}}
&=12[t^5]\,h(t)f(t)^3(1+t)^3=97200,\\
\dim(J^3)^{11}
&=4[t^2]\,f(t)^4(1+t)^3=1860.
\end{aligned}
$$

Their sum is \(912966\).

## Torus and finite certificate

Use the rank-two torus preserving \(\phi\) in each local block, with weights

$$
\mathrm{wt}(z)=0,\quad
\mathrm{wt}(x_1)=\alpha,\quad
\mathrm{wt}(x_2)=\beta,\quad
\mathrm{wt}(x_3)=-\alpha-\beta,\quad
\mathrm{wt}(y_i)=-\mathrm{wt}(x_i).
$$

On \(Z=\langle x,y,z_0\rangle\), give \(x,y\) opposite weights and \(z_0\) weight zero. This defines a rank-nine torus. The local zero-weight quotient algebra has basis

$$
1,\ z,\ p_1=x_1y_1,\ p_2=x_2y_2,\ p_3=x_3y_3,\
u=y_1y_2y_3,\ \tau=p_1p_2
$$

in degrees \(0,1,2,2,2,3,4\). Its nontrivial products between positive-degree basis elements are

$$
p_ip_j=\tau\quad(i\ne j),\qquad zu=\tau,\qquad uz=-\tau.
$$

All other positive-degree products vanish. Every displayed basis element is the class of a literal physical exterior monomial. The constructor verifies all \(49\) products after multiplication by the displayed \(\phi\).

For the zero-weight four-active block, the coefficient, source, and target quotient dimensions are

$$
\dim F_0^6=623,\qquad
\dim F_0^5=349,\qquad
\dim F_0^{11}=1229.
$$

The [probe](nonic-torus-quotient-probe.py) uses four actual six-forms built from these \(623\) monomial lifts, with prime \(32003\) and fixed seed \(202610213109\). The same coefficient of \(b_i\) is reused in every occurrence of that multiplier. It obtains

$$
\operatorname{rank}
\left(\overline C_{2,0}^{\,|S|=4}\right)
=2094
=6\cdot349
$$

for a \(4916\times2094\) matrix with \(218232\) nonzero entries. The [record](nonic-torus-quotient-probe.json) preserves the physical coefficients, source and target bases, matrix digest, and a maximal minor.

A nonzero minor modulo the prime proves the corresponding characteristic-zero minor is nonzero. In the general weight constructor, local quotient coordinates are obtained by inverting a physical local minor that is itself nonzero modulo the prime; thus this reduction takes place over the localization of \(\mathbb Z\) away from the prime and is valid for the same conclusion.

The [weight probe](nonic-torus-weight-probe.py) subsequently checked all one hundred canonical cases at the same physical coefficient tuple. Twenty four-active second-layer cases, nine three-active homology-degree cases, and six third-layer cases have nonzero source. Every one is injective. Its [record](nonic-torus-weight-probe.json) preserves one maximal minor and matrix digest for each such case. The other sixty-five cases have zero source.

## Symmetry transport

The normalizer of each local torus in the stabilizer of \(\phi\) permutes weights by the \(G_2\) Weyl group. This can be seen without a classification theorem: simultaneously permute the three \(x_i,y_i\) pairs and rescale by

$$
x_i\longmapsto s_i x_{\sigma(i)},\qquad
y_i\longmapsto s_i^{-1} y_{\sigma(i)},\qquad
\prod_i s_i=\operatorname{sgn}(\sigma),
$$

fixing \(z\); also use \(x_i\leftrightarrow y_i,\ z\mapsto-z\). Both transformations preserve the displayed cubic. They act transitively on each applicable weight type \(0\), \(\pm w_i\), \(w_i-w_j\), and \(\pm2w_i\), where \(w_1+w_2+w_3=0\). Permuting the four blocks also preserves the family, and interchanging the spectator pair exchanges its two nonzero weights.

Let \(B^T\) be the full vector space of torus-invariant physical multiplier tuples. Every certificate above lies in \(B^T\). For each weight-type representative, its full-rank minor defines a nonempty open in \(B^T\). The stated normalizers preserve \(B^T\), so transporting this open gives a nonempty open for every weight in its orbit. Their finite intersection is nonempty because \(B^T\) is irreducible. At a point of this intersection, different weights have different target weight spaces and hence cannot cancel; all required diagonal maps are injective simultaneously.

The intersection must be taken inside \(B^T\) before passing to unrestricted coefficient space. Individual weight-restriction injections in unrestricted coefficient space would not suffice, because their images could mix and cancel. Once full injection has been established at a torus-invariant point, its full-map minor defines the desired nonempty open in unrestricted coefficient space.

This argument proves generic simultaneous rank when every required representative succeeds. It does not assert that the single recorded seed has full rank on every signed weight.

All required representatives have succeeded. The resulting simultaneous injections in (2) and (5), followed by (3), prove the first assertion of (0).

## Incoming injection

The second assertion of (0) follows from the first without another rank test.

Multiplication by \(a_1a_2:E^2\to E^8\) is injective. Indeed, each local cubic is injective in degrees zero, one, and two, and the two-block degree shift preserves distinct block multidegrees.

Suppose \(0\ne\gamma\in E^2\) and \(C\gamma=0\). Then \(\eta=a_1a_2\gamma\ne0\). A nonzero degree-eight exterior form has a nonzero product with some decomposable \(\theta\in E^3\): choose three coordinate variables outside a nonzero degree-eight monomial of \(\eta\), whose coefficient remains nonzero in the product. Thus

$$
0\ne\theta\eta=\theta a_1a_2\gamma\in(J^2)^{11}.
$$

But \(C(\theta\eta)=0\), since \(C\gamma=0\), contradicting second-layer injection. Therefore \(C:E^2\to E^{11}\) is injective and has rank \(\binom{31}{2}=465\).

In particular, the incoming boundary space has zero intersection with \((J^2)^{11}\): every incoming boundary is a cycle because \(C^2=0\), whereas the second ideal layer contains no nonzero cycles.

## Remaining scope

The source \(E^{11}\) has dimension \(84672315\). The theorem controls its entire second ideal layer and the incoming boundary space, but it does not control cycles outside \(J^2\), or give the required total raw-kernel upper bound of \(920\). No full \(E^{11}\to E^{20}\) matrix was constructed.

For independent local verification and the elementary symmetry proof, see the [homology module note](nonic-torus-homology-module.md), [constructor](nonic-torus-homology-module.py), and [exact record](nonic-torus-homology-module.json). The initial zero-weight physical quotient check is in the [quotient constructor](nonic-torus-quotient-constructor.py) and [probe](nonic-torus-quotient-probe.py). The distinction from the earlier formal free-exterior Koszul result is discussed in [even multiplication](even-multiplication-route.md): the certificates here use the actual annihilator quotients induced by the displayed cubics.
