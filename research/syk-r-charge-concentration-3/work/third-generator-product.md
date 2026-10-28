# A limitation of the third-generator product criterion

Date: 2026-10-28. Status: the construction and its generic cycle obstruction below are proved; independent review is pending. This is a failed-sufficiency result for specified product constraints. The constructed module is not $H_C$, and it is not a generic counterexample to RC.

The unit [entry](../ENTRY.md) was read in full on resumption from checkpoint 28623f0. The saved [generator-gap theorem](generic-generator-gap.md), [principal resolution](generic-generator-resolution.md), and [central Tate product matrix](generic-generator-bgg.md) are inputs. No finite parameter enumeration or numerical rank calculation is used.

## The condition that remains missing

Set $N=3q+3$ for odd $q\ge3$. An actual first-wall defect has bottom degree $q+1$ and exact generator gap two. Its bottom and late cycle representatives have degrees

$$
\alpha\in\operatorname{Ann}(C)^{q+1},
\qquad
\gamma\in\operatorname{Ann}(C)^{q+3},
$$

and their nonzero product block lies in

$$
\eta=\alpha\gamma\in E^{2q+4}=E^{N-q+1},
\qquad E=\Lambda V.
\tag{1}
$$

The actual cycle equations $C\alpha=C\gamma=0$ must be retained. The result here shows that the following weaker package does not eliminate a gap-two module, even over the full generic coefficient field:

* Perfect compatible top-degree duality and annihilation by $E^{\ge q}$.
* Annihilation by the actual first derivatives $\iota_fC$, for all $f\in V^*$.
* A nonzero central product matrix with a genuine factorization through one free copy of E.
* A product entry of the form $\eta=C\zeta$ for the same generic C.

The construction satisfies all four conditions. On a nonempty open of full coefficients, however, its bottom factor is provably not a C-cycle. It does not assert the binomial Euler profile or a realization as $\operatorname{Ann}(C)/(C)$.

## The active critical socle

For the actual generic H, write

$$
A=H^{q+1},\qquad U_2=G(H)^{q+3},
\qquad S_{\mathrm{act}}=E^{q-1}A\subseteq\operatorname{Soc}(H)^{2q}.
\tag{2}
$$

The socle inclusion follows from $E^{\ge q}H=0$. The established generator bound leaves only generator degrees $q+1,q+2,q+3$. Its top degree $2q+2$ is therefore generated entirely by the last degree:

$$
H^{2q+2}=E^{q-1}U_2.
\tag{3}
$$

The two earlier generator degrees would require actions of degrees at least q, which vanish. If a class $a\in A$ is killed by every $(q-1)$-form, it pairs trivially with (3), hence is zero by perfect top-wedge duality. Consequently

$$
\boxed{
E^{q-1}\text{ acts collectively faithfully on }A,
\qquad S_{\mathrm{act}}=0\Longleftrightarrow A=0.
}
\tag{4}
$$

This collective statement does not assert that one form acts injectively. The active subspace is exactly the part detected by the bottom-to-late product (1). It must be distinguished from the entire socle $\operatorname{Soc}(H)^{2q}\simeq U_2^*$: that whole socle can be nonzero when the actual bottom is $q+2$, a situation compatible with RC. Eliminating all degree-$2q$ socle classes would be stronger than eliminating the defect.

## An actual constraint on the desired product

For actual cycles $\alpha,\gamma$, exterior contraction gives

$$
(\iota_fC)\alpha=C\,\iota_f\alpha.
$$

Multiplying by $\gamma$ yields

$$
\boxed{(\iota_fC)\eta=0\qquad(f\in V^*).}
\tag{5}
$$

This is nontrivial at the degree in (1): its left side has degree N. After choosing a volume form, let $\theta\in\Lambda^{q-1}V^*$ be the dual of $\eta$. Equation (5) is equivalent, up to a fixed contraction sign, to

$$
\iota_\theta C=0\in V.
\tag{6}
$$

Thus the product block lies in the annihilator of the actual contraction space $\{\iota_fC\}$. The construction below satisfies this exact C-dependent constraint, rather than replacing it by a free matrix parameter.

## A decomposable solution depending on the full coefficient

Fix independent covectors $\ell_1,\ldots,\ell_{q-2}$ and put

$$
L=\ell_1\wedge\cdots\wedge\ell_{q-2},
\qquad W=\bigcap_i\ker\ell_i,
\qquad \Omega=\iota_LC\in\Lambda^2W.
\tag{7}
$$

The dimension of W is $2q+5$, which is odd. The skew map

$$
\Omega:W^*\longrightarrow W,\qquad f\longmapsto\iota_f\Omega
$$

therefore has a nonzero kernel. Choose $0\ne f\in W^*$ in that kernel and extend it to $V^*$. Then

$$
\theta=L\wedge f\ne0,
\qquad \iota_\theta C=0.
\tag{8}
$$

The choice of extension does not affect $L\wedge f$. This proves that every C admits a nonzero decomposable solution of (6).

The same construction is available over the full generic coefficient field. The linear map $C\mapsto\iota_LC$ is onto $\Lambda^2W$: choose vectors dual to the $\ell_i$ and wedge their volume with any prescribed bivector on W. Consequently $\Omega$ has rank $2q+4$ on a nonempty Zariski-open dense subset of the full C space. Its one-dimensional kernel has a rational generator on a suitable nonzero-minor chart. Thus f and $\theta$ may be chosen rationally in the full coefficients, without restricting C to a sparse family.

Fix a volume form on V and put

$$
\eta=\iota_\theta\operatorname{vol}_V\in\Lambda^{2q+4}V,
\qquad U=\bigcap_i\ker\ell_i\cap\ker f.
\tag{9}
$$

Then $\dim U=2q+4$, and $\eta$ is a nonzero decomposable volume on U. Choose a splitting

$$
U=U_0\oplus U_2,\qquad \dim U_0=q+1,\qquad \dim U_2=q+3,
$$

with volumes $\alpha$ and $\gamma$ normalized so that

$$
\alpha\gamma=\eta,\qquad \alpha^2=\gamma^2=0.
\tag{10}
$$

Both factors have even degree. Bases and this splitting may also be chosen over the same rational chart. These are actual exterior products, not formal matrix entries. Equation (8) and the top pairing imply

$$
(\iota_hC)\eta=0\qquad(h\in V^*).
\tag{11}
$$

At this stage the factors in (10) are not claimed to be C-cycles. They cannot supply the required bottom cycle on the generic chart, as proved below.

## A gap-two module with these products

Let

$$
R=E/(U)\simeq\Lambda(V/U),\qquad d_0=q+1,\qquad d_2=q+3,
$$

and define

$$
\boxed{\mathcal M_C=R(-d_0)\oplus R(-d_2).}
\tag{12}
$$

Here the notation records its C-dependent choice of U; it does not identify the module with $H_C$. It has exactly two minimal generators, in degrees $q+1$ and $q+3$. Its generator gap is exactly two, and $E^{\ge q}$ kills it because $\dim(V/U)=q-1$.

The top pairing on R has degree q−1. Pair the two summands in (12) with each other and set each summand's self-pairing to zero. This gives a perfect compatible pairing of degree

$$
d_0+d_2+(q-1)=3q+3=N.
\tag{13}
$$

Since both generator shifts are even, the ordinary graded exterior signs give the required graded symmetry. Its support extends from $q+1$ to $2q+2$. Its active critical socle is nonzero: the top element of R applied to the degree-$(q+1)$ generator gives a nonzero degree-$2q$ class. The collective action on its one-dimensional bottom is faithful. Thus the distinction in (4) is retained; the model does not merely introduce an unrelated late-generator socle class.

Moreover,

$$
\operatorname{Ann}_E(\eta)=(U).
$$

Equation (11) therefore says that every actual $\iota_hC$ belongs to $(U)$. The ideal generated by those derivatives annihilates $\mathcal M_C$. This retains the C-dependent derivative constraint, not only annihilation by degree-q forms.

There is an explicit central Tate matrix. Take

$$
P_0=E(-d_0)\oplus E(-d_2),\qquad
J_0=E(d_0)\oplus E(d_2),
$$

and set

$$
\boxed{
\mathsf D=
\begin{pmatrix}0&\eta\\ \eta&0\end{pmatrix}
:P_0\longrightarrow J_0.
}
\tag{14}
$$

The map is homogeneous of degree zero. Its image is (12), with the target summands in the opposite order. Each image ideal $E\eta$ has annihilator $(U)$ and meets the full socle of its target summand. Hence $P_0$ is the minimal projective cover of the image, and $J_0$ is its minimal injective hull. Splicing their resolutions gives the normalized central Tate realization used in the input note.

Equation (10) gives a genuine factorization through one E:

$$
P_0\xrightarrow{a}E\xrightarrow{b}J_0,
\qquad a=(\alpha\ \gamma),\qquad
b=\begin{pmatrix}\alpha\\\gamma\end{pmatrix},
\qquad ba=\mathsf D.
\tag{15}
$$

The zero diagonal entries follow from actual repeated exterior factors, while the off-diagonal entries are the same nonzero product. Thus retaining this factorization, rather than merely its automatic minors, does not remove the model.

## The product is also a C-boundary generically

On the established first-wall lower-gap open, multiplication by C is injective in physical degree q−1. Top-wedge duality then makes

$$
C:E^{q+4}\longrightarrow E^{2q+4}
\tag{16}
$$

surjective: it is the adjoint of $C:E^{q-1}\to E^{2q-1}$. The constructed product therefore also satisfies

$$
\boxed{\eta=C\zeta\quad\text{for some }\zeta\in E^{q+4}.}
\tag{17}
$$

A rational choice is available on a full-rank chart of (16). Adding the requirement that the product entry be a boundary for the same generic C still does not eliminate the model.

Equation (17) concerns the product entry in the injective hull. It does not manufacture cycle representatives of the two generators and does not imply the missing equations $C\alpha=C\gamma=0$.

## The missing cycle equation fails on a generic open

Return to the open where $\Omega$ in (7) has maximal rank $2q+4$. Its kernel is the line spanned by f, and $\Omega$ is a nondegenerate bivector on U. Put $m=q+2$, so $\dim U=2m$.

The symplectic exterior Lefschetz map

$$
\Omega\wedge-:\Lambda^{m-1}U\longrightarrow\Lambda^{m+1}U
\tag{18}
$$

is an isomorphism. This is the elementary exterior $\mathfrak{sl}_2$ identity: multiplication by $\Omega$, contraction by its inverse, and their degree operator decompose $\Lambda U$ into finite strings, with multiplication injective below degree m. The two dimensions in (18) agree.

For any $\alpha'\in\Lambda^{q+1}U=\Lambda^{m-1}U$, all contractions by the $\ell_i$ kill $\alpha'$. Therefore

$$
\iota_L(C\alpha')=\pm\Omega\alpha'.
\tag{19}
$$

If $C\alpha'=0$, equations (18)--(19) force $\alpha'=0$. Thus

$$
\boxed{
\Lambda^{q+1}U\cap\operatorname{Ann}(C)=0
\quad\text{on the maximal-contraction open.}
}
\tag{20}
$$

In particular, the nonzero bottom factor $\alpha$ in (10) is provably not a C-cycle. This pinpoints why the model cannot be promoted to the actual principal cohomology; it is not merely an unchecked equation.

The maximal-contraction open and the inherited lower-gap open are nonempty opens in the irreducible full coefficient space. All generic statements above therefore hold simultaneously after intersection. The construction is a rational family over full generic coefficients, with a precise failure of the principal cycle condition.

## Consequence for the product route

The actual derivative constraint (5) is a useful restriction on a genuine bottom-to-late product. It is nevertheless compatible, over full generic C, with a nonzero decomposable product, an exterior factorization through one E, a selfdual gap-two module with active critical socle, and boundary status of the product. Equation (20) shows that none of these retained conditions substitutes for the common-cycle equations on its factors.

This result does not match the model's Hilbert function to the fixed binomial Euler indices and does not place $\mathcal M_C$ inside the actual quotient $E/(C)$. It establishes insufficiency of the stated product package, not insufficiency of every principal-resolution argument.

A successful continuation must use $C\alpha=C\gamma=0$ simultaneously with the product and minimal-generator conditions, or extract a further consequence excluding (1) for actual cycles. Those equations remain exactly what the construction violates. No third-generator elimination or generic concentration defect is proved here.
