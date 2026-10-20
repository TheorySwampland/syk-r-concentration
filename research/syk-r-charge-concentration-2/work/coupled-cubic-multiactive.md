# Multi-active reduction for the coupled cubic coefficient

Date: 2026-10-20. Author: Lacia research team. Status: exploratory analytic proof, not independently reviewed. The unit entry was read in full. No unchanged certificate was replayed.

## Result

The [four-cubic construction](coupled-cubic-ideal-route.md) uses

$$
V=V_1\oplus V_2\oplus V_3\oplus V_4,\qquad
(\dim V_i)=(7,9,9,10),\qquad
C=\sum_{i=1}^4 a_i b_i,\quad b_i\in\Lambda^8V.
$$

The actual cubics lie in the nonempty local open of the [singleton-stratum proof](coupled-cubic-singleton-stratum.md). Put $J=(a_1,a_2,a_3,a_4)$ and $R=\operatorname{Ann}(J)^{12}$. Two extensions now go beyond the coordinate singleton cases:

* The [action-stratum argument](coupled-cubic-action-stratum.md) removes every additional cycle in $(J^2)^{12}$ with $\dim\operatorname{span}\{a_i\alpha\}=1$, including arbitrary noncoordinate proportional actions.
* The [associated graded torsion argument](coupled-cubic-graded-torsion.md), completed by the uniform multiplication bound proved here, removes all $597348$ directions in the one-local-cohomology part of the second associated graded layer.

Intersecting these coefficient opens with the established third-layer and incoming-separation opens is legitimate. In particular, a generic actual coefficient in this family satisfies

$$
\operatorname{rank}\left(C:(J^2)^{12}\longrightarrow E^{23}\right)
\ge623380,
\qquad
\dim\ker(C|_{(J^2)^{12}})\le8386621.
\tag{1}
$$

The $205$-dimensional fixed part of $R$ in $(J^2)^{12}$ is retained. The unresolved part of this graded approach is the free coefficient module of dimension $8386416$, described below. Thus (1) is a genuine partial upper bound for an entire ideal layer, but remains insufficient for the raw wall target $595$.

The subsequent [quadratic Jordan certificate](coupled-quadratic-jordan.md) supplies rank at least $7810232$ on that free quotient. Combining it with the filtration proved here and in the torsion note improves the generic-family bound to

$$
\boxed{
\operatorname{rank}(C|_{(J^2)^{12}})\ge8433612,
\qquad
\dim\ker(C|_{(J^2)^{12}})\le576389.
}
\tag{1a}
$$

The transfer is justified below. It uses a nonempty open in the joint space of local cubics and actual multipliers; it does not assert the combined bound for the precise stored cubic sample, whose additional local geometric conditions have not been checked.

## The remaining three-block action

The only one-local-cohomology contribution not covered by the initial elementary incidence occurs when a nine-dimensional block contributes a degree-three cohomology class. Its remaining physical space is

$$
W=U_7\oplus U_9\oplus U_{10},\qquad \dim W=26.
$$

Write

$$
A=a_7a_9a_{10},\qquad
D=\Lambda W/\operatorname{Ann}(A)
 =D_7\otimes D_9\otimes D_{10},
\quad
D_n=\Lambda U_n/\operatorname{Ann}(a_n).
$$

Multiplication by the actual $A$ embeds $D$, with a degree-nine shift, in $\Lambda W$. The local Hilbert polynomials of $D_n$ are the known cubic multiplication-rank polynomials

$$
\begin{aligned}
f_7(t)&=1+7t+21t^2+7t^3+t^4,\\
f_9(t)&=1+9t+36t^2+80t^3+36t^4+9t^5+t^6,\\
f_{10}(t)&=1+10t+45t^2+119t^3+119t^4+45t^5+10t^6+t^7.
\end{aligned}
\tag{2}
$$

In particular $\dim D^3=2567$. The new uniform bound is

$$
\boxed{\quad
\operatorname{rank}\left(
\Lambda^8W\longrightarrow\Lambda^{20}W,\quad
b\longmapsto A\beta b
\right)\ge8613
\quad\text{for every }0\ne\beta\in D^3.
\quad}
\tag{3}
$$

Since this map factors through $D^8$ and its image is the actual copy of $D^{11}$ inside $\Lambda^{20}W$, it is also the rank of multiplication by $\beta:D^8\to D^{11}$. Every multiplication in (3) uses the same fixed three cubics.

It follows that three generic actual eight-form multipliers induce an injective map

$$
(D^3)^3\longrightarrow D^{11},
\qquad
(\beta_1,\beta_2,\beta_3)\longmapsto
b_1\beta_1+b_2\beta_2+b_3\beta_3.
\tag{4}
$$

Indeed, a nonzero tuple has at least one nonzero entry. Varying its corresponding multiplier gives coefficient-action rank at least $8613$, whereas the projective source of such tuples has dimension

$$
3\cdot2567-1=7700<8613.
$$

The projective coefficient incidence has proper image. This is an actual multiplier-space incidence, not an assertion about a generic matrix with independent entries. Tensoring (4) with the three-dimensional local $H_9^3$ removes all $23103$ source directions contributed by either nine-dimensional block. The two blocks account for the additional $46206$ directions used in (1).

## A coefficient-extraction compression

This linear algebra fact handles arbitrary mixed tensors in the last case of (3).

Let $a\in\Lambda^3U$, with $\dim U=n$, and consider the linear pencil

$$
L_p(v):\Lambda^pU\longrightarrow\Lambda^{p+4}U,
\qquad x\longmapsto avx.
$$

For any nonzero $\ell\in U^*$, this pencil admits a row and column compression of the form

$$
L_p(v)\longmapsto \ell(v)I_d
\tag{5}
$$

whenever

$$
d\le
\operatorname{rank}(a:\Lambda^{p+1}U\to\Lambda^{p+4}U)
-\binom{n-1}{p+1}
$$

and the right side is positive. To prove this, choose $v_0$ with $\ell(v_0)=1$ and write $U=\mathbb Cv_0\oplus U'$, where $U'=\ker\ell$. Restrict the source to $\Lambda^pU'$, and quotient the target by $a\Lambda^{p+1}U'$. Every $v\in U'$ acts by zero after this quotient. The remaining $v_0$-map has image dimension

$$
\begin{aligned}
&\dim\left(
a\Lambda^{p+1}U/
a\Lambda^{p+1}U'
\right)\\
&\hspace{1cm}\ge
\operatorname{rank}(a:\Lambda^{p+1}U\to\Lambda^{p+4}U)
-\binom{n-1}{p+1}.
\end{aligned}
$$

Restricting and quotienting once more puts a $d$-dimensional part of this map into the identity form. This gives (5) for every $v$ simultaneously.

Exterior duality identifies the pencil in source degree $p$ with the transpose pencil in source degree $n-4-p$, up to a fixed sign. Hence every compression size is available in the complementary degree as well.

Applying the known local ranks in (2) gives the following coefficient-extraction polynomials:

$$
\begin{aligned}
g_7(t)&=1+6t+6t^2+t^3,\\
g_9(t)&=1+8t+24t^2+24t^3+8t^4+t^5,\\
g_{10}(t)&=1+9t+35t^2+35t^4+9t^5+t^6.
\end{aligned}
\tag{6}
$$

For example, the degree-two compression sizes on the nine- and ten-dimensional blocks are

$$
80-\binom83=24,\qquad
119-\binom93=35.
$$

The zero degree-three coefficient in $g_{10}$ records that this particular compression estimate gives no block there. No positive middle compression is assumed.

Suppose now that $0\ne\beta\in U_7\otimes U_9\otimes U_{10}$. Choose local functionals $\ell_7,\ell_9,\ell_{10}$ for which their tensor product evaluates $\beta$ nontrivially. In any source multidegree $(p_7,p_9,p_{10})$, tensor the three simultaneous compressions (5). Applied to the actual operator of multiplication by $A\beta$, the result is

$$
(\ell_7\otimes\ell_9\otimes\ell_{10})(\beta)
\,I_{g_7[p_7]g_9[p_9]g_{10}[p_{10}]}.
\tag{7}
$$

This works even when $\beta$ is not a pure tensor. It is an explicit compression of a tensor of linear pencils; it does not assume multiplicativity of minimum ranks of arbitrary matrix spaces. Different source multidegrees have different target multidegrees. Summing their ranks at total source degree eight proves

$$
\operatorname{rank}(A\beta:\Lambda^8W\to\Lambda^{20}W)
\ge[t^8]g_7(t)g_9(t)g_{10}(t)=15528.
\tag{8}
$$

## Proof of the uniform bound

Scale the three physical blocks by a one-parameter subgroup. Each cubic changes by a scalar, so this preserves the fixed apolar quotients and only selects a nonzero block-homogeneous component of $A\beta$. Rank cannot increase in the limit. The selected $\beta$-component has one of the degree patterns $(3,0,0)$, $(2,1,0)$, or $(1,1,1)$, up to block ordering.

For degree pattern $(3,0,0)$, one local product $a_n\beta$ is a nonzero six-form and the other two factors are unchanged cubics. The elementary exterior multiplication bound for that six-form, tensoring with the exact ranks (2) of the other cubics, gives:

| Block carrying degree three | Lower bound in source degree eight |
| ---: | ---: |
| $7$ | $[t^8](1+t)f_9f_{10}=25299$ |
| $9$ | $[t^8](1+t)^3f_7f_{10}=21363$ |
| $10$ | $[t^8](1+t)^4f_7f_9=20952$ |

For degree pattern $(2,1,0)$, combine the two occupied blocks into a single space. Their product is a nonzero nine-form, while the remaining block contributes one fixed cubic. If the constant cubic has dimension $n=9$ or $10$, the elementary nine-form multiplication bound suffices:

$$
[t^8](1+t)^{17-n}f_n(t)
=
\begin{cases}
8613,&n=9,\\
8781,&n=10.
\end{cases}
\tag{9}
$$

If the constant cubic has dimension seven, the nonconstant nine-form $\eta$ lies in $(a_9)\otimes(a_{10})$ on the remaining nineteen variables. It is not decomposable. Indeed, a block-torus initial form of a decomposable element in this tensor product would be a product of two local decomposable forms, each belonging to its respective cubic ideal. The local degree-three and degree-four ideal pieces contain no such form on the chosen singleton open. Each local degree must therefore be at least five, contradicting total degree nine.

The nonsimple-form multiplication bound proved in the singleton note improves the nine-form rank polynomial to

$$
(1+t)^{10}+2t(1+t)^8.
$$

After tensoring with $f_7$, this gives

$$
[t^8]f_7(t)\bigl((1+t)^{10}+2t(1+t)^8\bigr)=11121.
\tag{10}
$$

Finally, degree pattern $(1,1,1)$ is handled by the exact coefficient compression (8), giving $15528$. Every case is at least $8613$, proving (3).

The [arithmetic script](coupled-cubic-multiactive-census.py) and [saved output](coupled-cubic-multiactive-census.json) reproduce these small coefficient counts.

## Actual ideal layer and free remainder

The exact graded construction and the passage from the graded map to the actual map are supplied in the companion [torsion proof](coupled-cubic-graded-torsion.md). Its relevant dimensions are

$$
\begin{aligned}
\dim (J^2)^{12}&=9010001,\\
\dim (J^3)^{12}&=26066,\\
\dim (J^3)^{23}&=532661476,\\
\dim (J^4)^{23}&=78344714.
\end{aligned}
\tag{11}
$$

Thus the leading map has target dimension

$$
\dim(J^3/J^4)^{23}=454316762.
$$

There is no dimension deficit in this rectangular block. The isotropic identity

$$
C(J^2)(J^2)\subseteq J^5=0
$$

concerns the symmetric full wall pairing, but does not force an extra kernel on the map from $(J^2)^{12}$ into $(J^3)^{23}$.

After the full one-cohomology elimination, the only movable associated graded source left is

$$
\Lambda^2\mathbb C^4\otimes D_{\mathrm{all}}^6,
\qquad
D_{\mathrm{all}}
=\bigotimes_{i=1}^4
\Lambda V_i/\operatorname{Ann}(a_i),
\qquad
\dim D_{\mathrm{all}}^6=1397736.
$$

Its dimension is $6\cdot1397736=8386416$. The actual leading map is

$$
\Lambda^2\mathbb C^4\otimes D_{\mathrm{all}}^6
\longrightarrow
\Lambda^3\mathbb C^4\otimes D_{\mathrm{all}}^{14},
\qquad
u\longmapsto
\left(\sum_i t_i\overline b_i\right)u.
\tag{12}
$$

It is a four-generator Koszul map with eight-form coefficients in a fixed exterior apolar algebra, not an arbitrary rectangular matrix. Its preceding Koszul position has coefficient degree $-2$, so no incoming Koszul term forces a kernel at this step. Nevertheless, injectivity of (12) remains unproved.

If (12) were shown injective for one actual multiplier tuple, the established torsion and third-layer opens would imply

$$
\ker(C|_{(J^2)^{12}})=R\cap(J^2)^{12},
\qquad \dim=205
$$

on a nonempty actual coefficient open. Even that result would leave the rest of the full degree-twelve source to be controlled before obtaining the wall witness. The current work does not claim either of these remaining implications has been completed.

## Transfer of a free quotient rank

Let $\rho$ be a lower bound for the rank of the free differential (12) on a nonempty coefficient open. The local-cohomology filtration is decreasing and is preserved by the leading differential

$$
d_2:(J^2/J^3)^{12}\longrightarrow(J^3/J^4)^{23}.
$$

In bases adapted to this filtration, the matrix is block triangular. Its diagonal blocks include the free quotient map of rank at least $\rho$ and the injective one-cohomology map of rank $597348$. Consequently

$$
\operatorname{rank}d_2\ge\rho+597348.
$$

The source of $d_2$ has dimension $8983935$. Its remaining two-cohomology piece has dimension $171$. Thus

$$
\dim\ker d_2\le(8386416-\rho)+171.
$$

Projection of an actual $C$-cycle to this leading source has kernel exactly $\ker(C|_{(J^3)^{12}})$, whose dimension is $34$ on the established third-layer open. It follows that

$$
\dim\ker(C|_{(J^2)^{12}})
\le(8386416-\rho)+171+34
=(8386416-\rho)+205.
\tag{13}
$$

This also follows directly from the injection of actual cycles modulo the fixed common annihilator into the free Koszul kernel, proved in the [torsion note](coupled-cubic-graded-torsion.md).

For the [Jordan certificate](coupled-quadratic-jordan.md), $\rho=7810232$, so the right side of (13) is $576184+205=576389$. Subtracting from $\dim(J^2)^{12}=9010001$ gives rank $8433612$, proving (1a).

There is one parameter-space point to retain. The Jordan certificate uses the stored rational cubics, which have the required rank profiles; the additional geometric conditions used in the singleton and compression arguments were proved on a nonempty open, but were not checked for that stored sample. Let $B$ be the irreducible open of local cubic tuples with the specified rank profiles. The local kernels, quotients $M_i$, and their fixed-degree tensor products are vector bundles on $B$. Multiplication by actual eight-forms induces a morphism between these bundles over

$$
B\times(\Lambda^8V)^4.
$$

The condition that its free quotient have rank at least $\rho$ is open and is nonempty by the certificate. The extra local geometric open is dense in $B$, and the one-cohomology and third-layer rank conditions give nonempty opens over it. All these opens intersect in the irreducible joint parameter space. This proves the combined bound for a nonempty open of actual coupled coefficients without requiring the quartic-in-local-quadratics subfamily itself to meet every other rank open.

The passage from the certified free rank to (1a) has therefore been independently checked at the filtration level. The numerical rank certificate is used as recorded; no unchanged calculation was replayed.
