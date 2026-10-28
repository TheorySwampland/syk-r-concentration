# A determinant-depth constraint on the normalized slice

Date: 2026-10-28. Status: the exact transfer and constituent restriction below have complete algebraic derivations; independent review is pending. The result is an additional all-coefficient-degree necessary condition at the first wall. It does not eliminate every stable ray or prove RC.

The unit [entry](../ENTRY.md) and [specified proposition](../input/39-syk-r-charge-concentration.md) were reread in full. This note continues the completed [highest-vector division theorem](matching-ray-threshold.md), without changing that theorem. No finite parameter enumeration or numerical rank calculation is used.

## Statement

Let q be odd with $q\ge3$, and set

$$
N=3q+3,\qquad p=q+1,\qquad r=N-p=2q+2.
$$

For the universal coefficient complex, let $h_{m,\lambda}$ be the matching multiplicity defined by

$$
(\mathcal H_m^{q+1})^*\otimes\det V
=\bigoplus_{\lambda_1\le N}
\mathbb S_{\lambda'}V^{\oplus h_{m,\lambda}},
\qquad |\lambda|=qm+r.
\tag{1}
$$

**Theorem.** Every nonzero constituent in (1) satisfies

$$
\boxed{\ell(\lambda)\le m-3.}
\tag{2}
$$

Equivalently, if $\nu=\lambda'$ and $\delta_q=m+1-\nu_1$, then a surviving constituent has $\delta_q\ge4$. The integer $\delta_q$ is constant when one inserts a length-q row into $\lambda$ and increases m by one. Thus (2) excludes complete growing-degree rays; it is not a bound on m alone.

For odd $q\ge5$, it combines with the established tail theorem to give

$$
\tau_q(\lambda)\ge7q+2,
\qquad
\ell(\lambda)\le m-3.
\tag{3}
$$

Neither condition is claimed to be sufficient for nonvanishing. Larger determinant-depth cores remain unresolved.

## Normal coordinate and Levi action

Use $V=W\oplus U$, where U consists of the last q basis vectors and $\dim W=2q+3$. Write $\omega$ for the ordered volume of U. The exact shear chart from the [division theorem](matching-ray-threshold.md) identifies the principal open $t=c_U\ne0$ with coordinates

$$
(t,Y,Z_2,\ldots,Z_q),
\qquad
C=t\,g_Y\left(\omega+\sum_{j=2}^qZ_j\right),
\tag{4}
$$

where $Y:U\to W$, $g_Y(u)=u+Y(u)$, and

$$
Z_j\in\Lambda^{q-j}U\otimes\Lambda^jW.
$$

Let R be the polynomial ring in the independent coordinates of all $Z_j$. On the normalized slice, the differential is

$$
d=(\omega+Z_2+\cdots+Z_q)\wedge-.
\tag{5}
$$

The Levi group $L=\mathrm{GL}(U)\times\mathrm{GL}(W)$ acts on normalized points by

$$
g\mathbin{\star}Z_j
=(\det g_U)^{-1}(\Lambda^{q-j}g_U\otimes\Lambda^jg_W)Z_j.
$$

Consequently its action on the coordinate space of $Z_j$ is

$$
\det U\otimes(\Lambda^{q-j}U)^*\otimes(\Lambda^jW)^*
\cong\Lambda^jU\otimes\Lambda^jW^*.
\tag{6}
$$

Every normal coordinate representation is therefore polynomial on the U side. In particular, the pure-W coordinate space for $Z_q$ carries one factor of $\det U$.

Let $\alpha\in S_m\otimes\Lambda^pV$ be a highest cycle representing a highest cohomology class of matching type $\nu=\lambda'$. Such a representative exists by finite-dimensional reductivity. Its restriction

$$
\beta(Z)=\alpha\left(\omega+\sum_{j=2}^qZ_j\right)
\tag{7}
$$

is a highest vector for the Levi group. The original U weight is $(1-\nu_q,\ldots,1-\nu_1)$. Normalization in (7) adds $m\det U$ to the weight, so the slice U highest weight is the partition

$$
\delta=(m+1-\nu_q,\ldots,m+1-\nu_1).
\tag{8}
$$

For clarity, with the covariant action $(g\cdot F)(Z)=gF(g^{\star-1}Z)$, homogeneity gives $g\cdot\beta=(\det g_U)^m$ times the original highest character. This proves the shift in (8).

If $\delta_q<0$, no such nonzero polynomial slice vector exists. Otherwise, in the entire U-isotypic component of highest weight $\delta$, the polynomial degree a in the coordinates of $Z_q$ obeys

$$
\boxed{a\le\delta_q.}
\tag{9}
$$

Indeed, the degree-a part in those coordinates is $\det(U)^a$ tensored with a representation polynomial in U; all other coordinate factors and all physical exterior U factors are polynomial. Every U highest weight occurring there therefore has all q parts at least a. This controls the whole isotypic component, not one coefficient channel. Fixed U weight also makes the relevant polynomial space finite-dimensional: a normal variable of type j has U scalar weight j, and every j is at least two.

## Exact cancellation of the volume pivot

Write $d_0=\omega\wedge-$ and $\Delta=\sum_{j=2}^qZ_j\wedge-$. The cohomology of $d_0$ is represented by

$$
K=R\otimes\bigoplus_{u=1}^{q-1}\Lambda^uU\otimes\Lambda^\bullet W.
\tag{10}
$$

Let i be its inclusion and $\pi$ the projection dropping U degrees zero and q. Let h invert $d_0$ from U degree q to U degree zero and vanish on every other U degree. With the exterior factors ordered consistently,

$$
d_0h+hd_0=1-i\pi,\qquad h^2=0,\qquad hi=0,\qquad\pi h=0.
$$

There is an exact termination identity

$$
h\Delta h=0.
\tag{11}
$$

The first h outputs U degree zero, and multiplication by any $Z_j$ then has U degree $q-j\le q-2$, on which the next h vanishes. Hence the usual finite cancellation, or direct substitution into the contraction identities, gives the transferred differential

$$
\boxed{
D=\pi\Delta i-\pi\Delta h\Delta i.}
\tag{12}
$$

The accompanying inclusion and projection are $i-h\Delta i$ and $\pi-\pi\Delta h$, with homotopy h. They give a polynomial chain equivalence between (5) and (12); no infinite formal series or further localization is used.

Set $\eta=Z_q$. The quadratic summand in (12) contains no $\eta$. If its right multiplier is $\eta$, it preserves an input U degree between one and $q-1$, so h kills the result. If its left multiplier is $\eta$, h has produced U degree zero, and $\pi$ kills the result. It follows that

$$
\boxed{D=\eta\wedge-+D_{\mathrm{other}},}
\tag{13}
$$

where $D_{\mathrm{other}}$ is independent of every coordinate of $\eta$ and is polynomial of degree at most two in the remaining normal coordinates. The inclusion and projection likewise have no $\eta$ dependence.

The normalized differential has Levi character $\det U$, whereas h has character $(\det U)^{-1}$. Thus $h\Delta$ and $\Delta h$ are Levi equivariant. The transfer preserves the U type $\delta$ of cycles and the bound (9). A primitive of a cycle of type $\delta$ has type $\delta-(1^q)$; differential (13) restores the determinant twist.

More explicitly, a quadratic term can act on source U degree u only when its right multiplier is $Z_u$, since h requires U degree q. Thus the quadratic term vanishes on U degree one: $Z_1$ was removed by the shear. This records where the exact absence of first normal degree enters the reduced complex.

## Pure-W division through degree three

Consider a D-cycle of physical degree $p=q+1$ in K. Its U degree satisfies $1\le u\le q-1$, so its W degree is

$$
b=q+1-u\le q.
\tag{14}
$$

Let a be its maximal polynomial degree in the coordinates of $\eta=Z_q$. Since $D_{\mathrm{other}}$ does not change that degree, the leading coefficient is an $\eta\wedge-$ cycle on W. All other normal variables may be treated as auxiliary polynomial coefficients.

The required base exactness is supplied by the inherited [buffer division theorem](../../syk-r-charge-concentration-2/work/buffer-universal-cycle-division.md), not by the strict-lower coefficient theorem. The physical degree $b=q$ on W is central when $q>3$.

At $b=q$, the buffer theorem has residual degree zero. For $1\le a\le3$, its hypotheses are

$$
\dim W=2q+3
\ge\max(2q+a,\ q+2a-2).
\tag{15}
$$

They hold for every $q\ge3$. Thus every such cycle has a unique primitive of W degree zero and $\eta$ coefficient degree $a-1$. At $a=0$, a constant cycle is zero: each exterior basis coefficient can be tested against a disjoint q-set because $\dim W\ge2q$.

For $b<q$ and $0\le a\le3$, the support lemma in the same source applies because

$$
2q+3\ge b+q+a.
\tag{16}
$$

A cycle coefficient would require a q-subset contained in a physical support of size $b<q$, which is impossible. Hence these cycles are zero.

Both assertions remain true coefficientwise in the other normal variables. The buffer primitive at $b=q$ is unique, so its construction preserves the Levi type with the determinant twist required above.

## Descent in the pure-W coefficient degree

Assume a D-cycle x of physical degree $q+1$ has maximal $\eta$ coefficient degree $a\le3$. If $a=0$, the coefficient of degree one in $Dx$ is $\eta x$, and the preceding base vanishing makes x zero.

If $a\ge1$, its leading term $x_a$ is an $\eta$ cycle. Equations (15)--(16) show that only U degree one can contribute, and that

$$
x_a=\eta y_{a-1},
$$

where $y_{a-1}$ has U degree one, W degree zero, physical degree one, and $\eta$ coefficient degree $a-1$. Subtract the genuine transferred boundary $Dy_{a-1}$. Its $\eta$ term cancels $x_a$, and its remaining term has $\eta$ degree at most $a-1$. The difference remains a cycle. Repeating this finite descent expresses x as a D-boundary.

We have proved exactness in physical degree $q+1$ throughout every slice U type with

$$
\delta_q\le3.
\tag{17}
$$

This is an exact argument for the full transferred differential, including all quadratic terms. It is not an assertion that the pure-W complex alone is exact in all coefficient degrees.

To return to the original universal complex, the chain equivalence gives a polynomial slice primitive whenever (17) holds. Equation (4) then reconstructs a primitive on $t\ne0$: if $\beta=(\omega+\sum Z_j)\gamma$, then

$$
\alpha(C)=C\wedge\bigl(t^{m-1}g_Y\gamma(Z)\bigr).
$$

The universal module $\mathcal H^{q+1}$ is torsion-free by the established [incoming-support theorem](universal-determinantal-support.md), valid for $N\ge2q$. Its localization at t is therefore injective. A global nonzero class cannot have a slice primitive. Thus (17) is impossible for a surviving matching constituent, proving (2).

## Actual obstruction beyond the determinant cutoff

Degree four is the first $\eta$ coefficient degree not controlled by (15) at $\dim W=2q+3$: the first buffer inequality would require $2q+4$ dimensions. This failure alone is not a nonvanishing theorem in degree four.

There is, however, a genuine base-homology obstruction to extending this proof by claiming pure-W exactness in every coefficient degree. For every odd $q\ge5$ and every nonzero q-form $\eta$ on W,

$$
\begin{aligned}
\dim H_\eta^q(W)
&\ge\binom{2q+3}{q}-\binom{2q+3}{2q}-1\\
&=\binom{2q+3}{q}-\binom{2q+3}{3}-1
>0.
\end{aligned}
\tag{18}
$$

The outgoing rank is bounded by its target dimension, and the incoming image is the line spanned by $\eta$. The final inequality follows from strict growth of the binomial coefficients from degree three to degree q, which is below the midpoint of $2q+3$ for $q\ge5$.

Consequently the universal pure-W module in physical degree q has positive generic rank. Clearing denominators supplies nonzero polynomial classes in some coefficient degree at least four, despite its vanishing through degree three. No claim is made that the first nonzero degree is exactly four.

These actual central classes are the next obstruction in the $\eta$-degree filtration. For determinant depth $\delta_q\ge4$, exactness of the complete normalized slice would require the remaining linear and quadratic normal terms to remove them, or require additional Levi highest conditions to exclude the relevant combinations. The finite transfer (12) retains those operations explicitly, but the present descent does not calculate their action on the surviving pure-W homology. This is the precise missing obligation; neither the tail bound nor the determinant-depth bound resolves it.

## Induced central block

The following continuation records the actual normal action and an all-degree common-annihilator constraint. It leaves the theorem (2) unchanged.

Fix $\eta$ and write $H^b=H_\eta^b(W)$. The source of the first induced normal action is, without any support hypothesis,

$$
\mathsf A=\bigoplus_{u=1}^{q-1}\mathsf A_u,
\qquad
\mathsf A_u=\Lambda^uU\otimes H^{q+1-u}.
\tag{19}
$$

The dual of its target is conveniently indexed as

$$
\mathsf B=\bigoplus_{v=0}^{q-2}\mathsf B_v,
\qquad
\mathsf B_v=\Lambda^{v+1}U\otimes H^{q+1-v}.
\tag{20}
$$

Indeed, the physical target has degree $2q+1$, whose top-wedge dual degree in V is $q+2$. Top-wedge duality on W supplies the cohomology pairing used in (20).

Let $L=\pi\Delta' i$ and $Q=-\pi\Delta'h\Delta'i$, where $\Delta'=\sum_{j=2}^{q-1}Z_j\wedge-$. Since h anticommutes with the pure-W odd multiplier $\eta$, L and Q separately anticommute with $\eta\wedge-$. They therefore induce maps on $\eta$ cohomology. The $(u,v)$ block of the pairing $\mathsf A\times\mathsf B\to R$ uses exactly

$$
\boxed{
\text{linear coefficient }Z_{u+v+1},
\qquad
\text{quadratic coefficient }-Z_{v+1}hZ_u.}
\tag{21}
$$

An index outside $2,\ldots,q-1$ means the corresponding normal coefficient is absent. In the linear case, U degrees add to q only if $u+(q-j)+(v+1)=q$, giving $j=u+v+1$. In the quadratic case, the right multiplier must be $Z_u$ to reach U degree q before h; after h the left multiplier must be $Z_{v+1}$ to pair with U degree $v+1$. The wedge order and the minus sign are inherited from (12), so (21) includes the actual quadratic correction rather than an independent matrix with the same block size.

In particular Q vanishes on $\mathsf A_1$ and in every block paired with $\mathsf B_0$. For the first source layer,

$$
Z_j:\quad U\otimes H^q
\longrightarrow\Lambda^{q+1-j}U\otimes H^{q+j}.
\tag{22}
$$

For $j=3$, duality identifies $H^{q+3}$ with $(H^q)^*$ up to the volume line of W. For $\beta\in\Lambda^3W$, the corresponding bilinear form is

$$
B_\beta([x],[y])=\operatorname{top}_W(\beta xy).
\tag{23}
$$

It is well-defined because $\eta x=\eta y=0$, and it is alternating because q is odd. Under $\Lambda^{q-3}U\cong\det U\otimes\Lambda^3U^*$, the complete $Z_3$ coefficient tensor belongs to

$$
\det U\otimes\Lambda^3U^*\otimes\Lambda^3W,
$$

and acts by the associated contraction on U together with (23). A single $B_\beta$ may be singular; no scalar nondegeneracy is assumed.

Passing to $\eta$ cohomology is the first obstruction in a filtration, not an additional chain equivalence. Higher lifting conditions involving $\eta$, L, and Q remain necessary for a full cycle. In particular, a statement about the kernel of an induced block must not be substituted for exactness of (5).

## Socle control from low exterior injectivity

The module $H_\eta^\bullet(W)$ carries the natural exterior action. Its socle in degree d means the classes annihilated by multiplication by every vector of W.

**Socle lemma.** Suppose multiplication by $\eta$ is injective on $\Lambda^{s+2}W$, where $s\ge-1$, and $q+s<\dim W$. Then

$$
\operatorname{Soc}H_\eta^{q+s}(W)=0.
\tag{24}
$$

**Proof.** Let x be a cycle representing a socle class. For every $v\in W$, choose a linear lift $y(v)\in\Lambda^{s+1}W$ such that

$$
vx=\eta y(v).
$$

A linear choice exists because the multiplication map has a linear right inverse on its image. Multiplying by v and using $v^2=0$ gives $\eta\,v y(v)=0$. Injectivity in degree $s+2$ implies

$$
v y(v)=0\qquad\text{for every }v.
$$

The degree-one Koszul identity gives $y(v)=va$ for some constant $a\in\Lambda^sW$. For $s=-1$, it instead says $y=0$. One explicit proof for $s\ge0$ uses the universal vector $\kappa=\sum t_ie_i$ and contraction $\partial=\sum\partial_{t_i}\iota_{e_i^*}$. On coefficient degree one and exterior degree $s+1$,

$$
\kappa\partial+\partial\kappa=(\dim W-s)I,
$$

so $a=(\dim W-s)^{-1}\partial y$ has the required property. Since q is odd, $vx=\eta va=-v\eta a$. Hence every vector annihilates $x+\eta a$ literally. Its degree is below $\dim W$, so $x=-\eta a$ and the class is zero. The $s=-1$ case concludes in the same way with $x=0$. $\square$

In degrees below $q-1$, the socle is automatically zero: multiplication by a vector cannot yet be a nonzero $\eta$ boundary, and the full vector family has no literal annihilator below top degree. Consequently, injectivity of $\eta$ through exterior degree k gives

$$
\operatorname{Soc}H_\eta^d(W)=0
\qquad(d\le q+k-2).
\tag{25}
$$

Iterating vector multiplication yields a useful all-degree consequence. If the socle vanishes in degrees $b,b+1,\ldots,b+j-1$, then

$$
\bigcap_{\beta\in\Lambda^jW}
\ker\bigl(\beta:H^b\to H^{b+j}\bigr)=0.
\tag{26}
$$

To see this, an element killed by every j-fold product has all its $(j-1)$-fold products in the socle; they vanish. Repeat downward to the original element.

The accepted [upstream closed-window theorem](../../syk-r-charge-concentration-2/work/upstream-synthesis.md) applies in dimension $\dim W=2q+3\le3q+2$. On its generic open, $\eta$ is injective below physical degree $(q+3)/2$. Hence it is injective through degree three for every odd $q\ge5$, and through degree four for every odd $q\ge7$. These are lower-window statements, so no endpoint selector is imported.

It follows that the complete three-form family (23) has zero common radical for every odd $q\ge7$:

$$
\boxed{\bigcap_{\beta\in\Lambda^3W}\ker B_\beta=0.}
\tag{27}
$$

At $q=5$, the same conclusion would follow from injectivity of $\eta:\Lambda^4W\to\Lambda^9W$, but that is an endpoint statement and is not assumed here. The complete two-form family already jointly separates $H^q$ for every odd $q\ge5$, by (25)--(26) with k three and j two.

## Joint separation of the full linear source

In fact, the complete linear normal family L has zero common kernel on (19) for every odd $q\ge5$, on the inherited generic $\eta$ open:

$$
\boxed{\bigcap_{Z_2,\ldots,Z_{q-1}}\ker L(Z)=0.}
\tag{28}
$$

For a fixed source index $1\le u\le q-2$, choose $j=u+1$. The W component of its source is $H^{q+1-u}$. Every degree from $q+1-u$ through q+1 is socle-free by (25) with k three. Equation (26) therefore says that the full $\Lambda^{u+1}W$ multiplier family jointly separates this source component.

The accompanying U maps

$$
\Lambda^uU\longrightarrow\Lambda^{q-1}U,
\qquad a\longmapsto\rho a,
\qquad\rho\in\Lambda^{q-u-1}U,
$$

also jointly separate $\Lambda^uU$: a nonzero exterior coefficient can be paired with a complementary exterior monomial leaving one U direction unused. Tensoring these two separating linear maps proves joint separation on $\mathsf A_u$. For fixed j, distinct source U degrees land in distinct target U degrees, so they cannot cancel when all normal coefficients are varied. The remaining summand $u=q-1$ has $H^2=0$ on the same generic open. This proves (28).

Statements (27)--(28) hold in every $\eta$ coefficient degree after localization at the inherited generic open. They are genuine annihilator constraints on the actual exterior action, beyond the determinant cutoff (2). They exclude a nonzero source vector independent of the other normal coefficients that survives every linear normal perturbation.

They do not exclude a source vector depending polynomially on those same coefficients. A polynomial section may solve the one evaluated equation $L(Z)x(Z)=0$ by cancellations between coefficient monomials even though no fixed vector lies in all kernels. It must also satisfy the quadratic and subsequent $\eta$ lifting conditions. The separate polynomial-kernel investigation therefore retains a substantive obligation after (28); no generic scalar injection is claimed here.

For the three-form family this distinction can be expressed directly in exterior terms. Put $M=H^q$ and $K_q=\ker(\eta:\Lambda^qW\to\Lambda^{2q}W)$. Equation (27) is equivalent to

$$
\{x\in K_q:xK_q=0\}=\mathbb C\eta.
\tag{29}
$$

Indeed, all three-forms separate $\Lambda^{2q}W$, and changing a representative by a multiple of $\eta$ does not change its product with a cycle. More generally, for $X\subset M$ and $\mathcal S=\{B_\beta\}$,

$$
(\mathcal S X)^\perp
=\{y\in M:xy=0\text{ for every }x\in X\}.
\tag{30}
$$

Thus any further matrix-space expansion theorem must control cross-annihilating subspaces X and Y, not merely the common radical. The possible inequality $\dim X+\dim Y>\dim M$ for such a pair is not excluded by (27). This identifies the stronger algebraic input that a tensor amplification or polynomial-kernel argument would need.
