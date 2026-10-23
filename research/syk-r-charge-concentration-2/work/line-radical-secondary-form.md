# A secondary form for the line-kernel radical

Date: 2026-10-23. Author: Lacia research team. Status: a uniform necessary condition and a further row-incidence reduction, awaiting independent review. The unit entry was reread in full. No finite exterior instance, numerical rank, or parameter enumeration was used. The Markdown style skill was applied.

For a product-radical vector in an actual line-quotient kernel, there is a canonical symmetric secondary form on the coefficient space. Its image lies in the conormal space of every smooth stratum along which the radical persists. Consequently the form has rank at most the codimension of that stratum. Combining this with the existing scalar row-action estimate shows that any common-line row obstruction surviving generic unrestricted multipliers requires a nonzero radical vector whose secondary form vanishes identically. This last vector need not be one of the original row components.

## Actual secondary form

Let $q\ge5$ be odd and put

$$
p=q-1,\qquad n=3p+1=3q-2,\qquad
\dim R=n,\qquad E=\Lambda^pR,\qquad
A=\Lambda^{p+1}R.
$$

Fix a nonzero top-wedge functional on $R$. It identifies $\Lambda^{2p+1}R$ with $E^*$ and $\Lambda^{2p}R$ with $A^*$. For $\gamma\in A$, write

$$
B_\gamma:E\longrightarrow E^*,\qquad
u\longmapsto\gamma u,
\qquad Z=\ker B_\gamma,
\qquad \mathcal R=\{z\in Z:zZ=0\}.
\tag{1}
$$

The form $B_\gamma$ is symmetric because $p$ is even. All products in (1) are literal exterior products.

For $z\in\mathcal R$, the [radical criterion](line-row-product-radical.md#socle-interpretation-of-the-radical) gives

$$
\eta z\in\gamma E\qquad(\eta\in A).
\tag{2}
$$

Choose a primitive $P_z(\eta)\in E$ satisfying

$$
\gamma P_z(\eta)=\eta z.
$$

Two choices differ by an element of $Z$, which is annihilated by $z$. Thus

$$
\boxed{\qquad
H_z:A\longrightarrow A^*,\qquad
H_z(\eta)=zP_z(\eta)
\qquad}
\tag{3}
$$

is well-defined. Choosing a linear splitting of $B_\gamma$ on its image proves linearity in $\eta$. The result is independent of that splitting. It uses the actual coefficient $\gamma$ and its actual boundary image $\gamma E$.

The map is symmetric. For any $\eta,\theta\in A$,

$$
\begin{aligned}
\operatorname{top}\bigl(\eta H_z(\theta)\bigr)
&=\operatorname{top}\bigl(\eta zP_z(\theta)\bigr)\\
&=\operatorname{top}\bigl(\gamma P_z(\eta)P_z(\theta)\bigr)\\
&=\operatorname{top}\bigl(\theta H_z(\eta)\bigr).
\end{aligned}
\tag{4}
$$

For fixed $\gamma$, the dependence on $z\in\mathcal R$ is quadratic. Its polarization is

$$
H_{z,w}(\eta)=\frac12\bigl(zP_w(\eta)+wP_z(\eta)\bigr),
\qquad z,w\in\mathcal R.
\tag{5}
$$

Each term is independent of the primitive choice, since both $z$ and $w$ annihilate $Z$. The map $H_{z,w}$ is symmetric as a map $A\to A^*$, bilinear in $z,w$, and $H_{z,z}=H_z$.

Changing the top functional changes only the dual-space identifications. Equations (2), (3), and (5) are exterior-algebra constructions before those identifications. In particular, their ranks, vanishing, and image subspaces in $\Lambda^{2p}R$ are intrinsic. Scaling the coefficient by a nonzero scalar scales $H_z$ by the inverse scalar and does not change these properties.

## Conormal containment

Let $X\subset A$ be a smooth locally closed coefficient stratum on which both $Z_\gamma$ and $\mathcal R_\gamma$ form vector bundles. Put $c=\operatorname{codim}_A X$. At every $\gamma\in X$,

$$
\boxed{\qquad
Z_\gamma^2+
\sum_{z,w\in\mathcal R_\gamma}\operatorname{im}H_{z,w}
\ \subseteq\ (T_\gamma X)^\perp
\subset A^*.
\qquad}
\tag{6}
$$

The first summand is the established actual product conormal: differentiate $\gamma u=0$ for local kernel sections and pair with another kernel section.

For the secondary summand, extend $z,w$ locally as sections of $\mathcal R$. In a tangent direction $\eta\in T_\gamma X$, denote their derivatives by $\dot z,\dot w$. Differentiating their cycle equations gives

$$
\gamma\dot z=-\eta z,\qquad
\gamma\dot w=-\eta w.
$$

Thus $-\dot z$ and $-\dot w$ may be used as the primitives in (5). The identity $zw=0$ holds along $X$, so its derivative gives

$$
\dot z\,w+z\dot w=0.
$$

Consequently $H_{z,w}(\eta)=0$ for every tangent direction. Symmetry then puts the entire image in $(T_\gamma X)^\perp$, proving (6).

Let $S_\gamma$ denote the left side of (6). In particular,

$$
\boxed{\qquad
\dim S_\gamma\le c,
\qquad \operatorname{rank}H_z\le c
\quad(z\in\mathcal R_\gamma).
\qquad}
\tag{7}
$$

A finite smooth stratification with the stated bundle properties exists: first stratify by the rank of $B_\gamma$, then by the rank of the multiplication map $Z_\gamma\to\operatorname{Hom}(Z_\gamma,\Lambda^{2p}R)$, and refine by smooth loci. The maps (3)--(5) are regular on these strata by their quotient construction; further constant-rank refinements may be made when needed.

## Every moving line

Now let $\dim W=n+1=3q-1$ and let $\beta\in\Lambda^qW$. For a line $L\subset W$, set

$$
R=W/L,\qquad \gamma=\beta\bmod L.
$$

There is one nonempty full coefficient open on which every line quotient belongs to a stratum of coefficient codimension at most $n$. Indeed, restriction to the coefficient space on any fixed quotient is surjective. A codimension-$c$ stratum gives an incidence of pairs $(\beta,L)$ of dimension at most

$$
\dim\Lambda^qW+n-c.
$$

For $c>n$ its coefficient image has positive codimension. Remove the closures of these finitely many images. Quotient-coordinate changes preserve the exterior constructions above; equivalently, the count can be made on finitely many line-space trivializations.

Intersect with the established lower-gap and essential-support opens. Then every line quotient has the actual lower gap through degree $q-2$, every nonzero element of $Z_L$ has essential support at least $2q$ for $q\ge7$, and

$$
\boxed{\qquad
\dim S_L\le n=3q-2,
\qquad \operatorname{rank}H_z\le n
\quad(z\in\mathcal R_L).
\qquad}
\tag{8}
$$

This does not assume transversality to a general symmetric-matrix rank stratum. It uses the codimension of each actual exterior coefficient stratum.

## Multiplication-rank barrier

Put

$$
e=\dim E=\binom{3q-2}{q-1},\qquad
k=\dim Z,\qquad
r(z)=\operatorname{rank}
\bigl[z:E\longrightarrow\Lambda^{2p}R\bigr].
$$

For every radical vector, without a genericity hypothesis,

$$
\boxed{\qquad
\operatorname{rank}H_z\ge 2r(z)-e+k.
\qquad}
\tag{9}
$$

To prove this, let $\overline E=E/Z$, of dimension $d=e-k$. The symmetric form $B_\gamma$ induces a nondegenerate form $\overline B$ on $\overline E$. Since $zZ=0$, multiplication by $z$ induces a rank-$r(z)$ map

$$
N_z:\overline E\longrightarrow A^*.
$$

Under the top pairings, multiplication $\eta\mapsto\eta z$ is its transpose. Consequently the primitive definition is exactly

$$
H_z=N_z\,\overline B^{-1}N_z^{\mathsf T}.
\tag{10}
$$

The image of $\overline B^{-1}N_z^{\mathsf T}$ has dimension $r(z)$, while $\ker N_z$ has dimension $d-r(z)$. Their intersection therefore has dimension at most $d-r(z)$, which proves (9).

Combining (7)--(9), every radical vector in a stratum accessible to generic $\beta$ obeys

$$
\boxed{\qquad
2r(z)\le e-k+c\le e-k+n.
\qquad}
\tag{11}
$$

Thus such a radical vector must have middle multiplication rank at most approximately half of $e$, in addition to being square-zero and having large essential support. No converse is asserted.

## Vanishing secondary form

The common conormal space in (6) makes a stronger row reduction possible. Since $H_z$ is symmetric and has image in $S_\gamma$, it is a member of $\operatorname{Sym}^2S_\gamma$. Therefore

$$
z\longmapsto H_z
\quad\text{is a homogeneous quadratic map}\quad
\mathcal R_\gamma\longrightarrow\operatorname{Sym}^2S_\gamma.
$$

If $\ell=\dim\mathcal R_\gamma$ and $s=\dim S_\gamma$, then

$$
\boxed{\qquad
\ell>\frac{s(s+1)}2
\quad\Longrightarrow\quad
\text{some }0\ne z\in\mathcal R_\gamma\text{ satisfies }H_z=0.
\qquad}
\tag{12}
$$

Over $\mathbb C$, at most $s(s+1)/2$ homogeneous quadratic equations in $\ell$ variables have a nonzero common zero when $\ell$ exceeds that number. For example, this follows from the height bound on an ideal generated by that many elements; its radical cannot be the irrelevant maximal ideal of height $\ell$.

The vanishing in (12) has the exact principal-ideal formulation

$$
\boxed{\qquad
H_z=0
\quad\Longleftrightarrow\quad
z\Lambda^{p+1}R\subseteq
\gamma\operatorname{Ann}(z)^p.
\qquad}
\tag{13}
$$

The radical condition already supplies the primitives in (2). Equation (3) says that they all annihilate $z$ precisely when $H_z=0$; changing a primitive by $Z$ does not alter this assertion. In particular, (9) becomes the sharper necessary inequality

$$
2r(z)\le e-k
\qquad\text{when }H_z=0.
\tag{14}
$$

## Consequence for the row incidence

For every odd $q\ge11$, there is a nonempty joint open of $\beta$ and four unrestricted multipliers $D_i\in\Lambda^{q-3}W$ with the following implication:

$$
\boxed{\begin{gathered}
\text{a nonzero common-line row tuple exists}\\
\Longrightarrow\quad
\text{for that line, some }0\ne z\in\mathcal R_L
\text{ has }H_z=0.
\end{gathered}}
\tag{15}
$$

Here the tuple consists of actual cycles $h_i=xz_i$ satisfying

$$
\sum_{i=1}^4D_i h_i\in\beta\Lambda^{q-3}W.
$$

First intersect with the [product-radical row open](line-row-product-radical.md). It makes every $z_i$ belong to $\mathcal R_L$. The scalar row-action theorem in [row action and a common line carrier](row-action-and-line-carrier.md#scalar-row-rank), with its parameter $r=4$, gives the uniform scalar rank

$$
R_4=\binom{q+6}{4}.
$$

This parameter is admissible for all $q\ge11$. On a carrier stratum with $\dim\mathcal R_L=\ell$, the projective tuple fiber has dimension $4\ell-1$, the line parameter costs at most $n$, and every nonzero tuple imposes at least $R_4$ multiplier conditions. Thus a generic multiplier tuple excludes that stratum whenever

$$
R_4-n-4\ell+1>0.
\tag{16}
$$

For every $q\ge11$,

$$
\binom{q+6}{4}>2n^2+3n-1.
\tag{17}
$$

Indeed, multiplying the difference by $24$ and setting $u=q-11\ge0$ gives

$$
u^4+62u^3+1007u^2+5674u+8784>0.
$$

Consequently (16) excludes every carrier with $\ell\le n(n+1)/2$. The same finite-stratum incidence argument as before gives one joint coefficient-and-multiplier open. Any surviving carrier therefore has

$$
\ell>\frac{n(n+1)}2\ge\frac{\dim S_L(\dim S_L+1)}2.
$$

Equation (12) supplies the nonzero $z$ required in (15). It also has essential support at least $2q$ by the coefficient open already imposed. The argument does not identify this auxiliary vector with any specified row component.

## Annihilator-complex interpretation

There is an exact homological meaning for the secondary image. Put $\mathcal A_z=\operatorname{Ann}(z)\subset\Lambda R$. Multiplication by the same odd coefficient $\gamma$ makes this ideal a subcomplex of $(\Lambda R,\gamma\wedge-)$. For $z\in\mathcal R$, the primitive construction induces a canonical isomorphism

$$
\boxed{\qquad
\operatorname{im}H_z
\cong
\frac{z\Lambda^qR}
{z\Lambda^qR\cap\gamma\mathcal A_z^{q-1}}.
\qquad}
\tag{18}
$$

Indeed, send $v=\eta z$ to $zP$ for any $\gamma P=v$. This is independent of $P$ because $zZ=0$, and independent of the presentation of $v$. Its kernel consists exactly of the $v$ admitting a primitive in $\mathcal A_z^{q-1}$.

Every $v\in z\Lambda^qR$ lies in $\mathcal A_z^{2q-1}$ and is a $\gamma$-cycle, since $z^2=0$ and $\gamma z=0$. Thus (18) is precisely the image of $z\Lambda^qR$ in

$$
H_\gamma^{2q-1}(\mathcal A_z).
$$

All these classes already vanish in the ordinary ambient cohomology: equation (2) supplies an ambient primitive. The obstruction is whether that primitive also annihilates $z$. Ambient lower-gap vanishing therefore does not itself eliminate this subcomplex homology or prove $H_z=0$.

## Lift using the actual transverse coefficient

Retain the actual splitting $W=R\oplus\mathbb Ct$ and write

$$
\beta=\gamma+t c,\qquad c\in\Lambda^{q-1}R.
$$

Suppose $0\ne z\in\mathcal R$ has $H_z=0$. Choose once and for all a linear right inverse to multiplication by $\gamma$ on its image, and for $x\in R$ set

$$
P_x=P_z(xc),\qquad
\gamma P_x=xc z,\qquad zP_x=0,
\qquad a_x=xz+tP_x\in\Lambda^qW.
\tag{19}
$$

The choice makes $P_x$ linear in $x$ and ensures $P_x=0$ whenever $xz=0$. The actual exterior identities give

$$
\boxed{\qquad
\beta a_x=0,\qquad a_xa_y=0
\quad(x,y\in R).
\qquad}
\tag{20}
$$

For the first identity, the terms without $t$ vanish by $\gamma z=0$, and the remaining terms are $-t\gamma P_x+t xc z=0$. In the second identity, the term without $t$ contains $z^2$, each cross term contains $zP_x$ or $zP_y$, and the remaining term contains $t^2$.

Assume the inherited lower gap for $\gamma$ in degree one. The linear map

$$
R\longrightarrow H_\beta^q,
\qquad x\longmapsto[a_x]
$$

has kernel exactly $\operatorname{Ann}(z)^1$. To see this, a degree-$q$ boundary has the form $\lambda\beta$. If $a_x=\lambda\beta$, projection to $R$ gives $xz=\lambda\gamma$. A nonzero $\lambda$ would make $\gamma$ divisible by $x$, contradicting its degree-one injection. Hence $\lambda=0$ and $xz=0$. Conversely, $xz=0$ gives $P_x=0$ by the chosen linear splitting and thus $a_x=0$.

Consequently the lifted cohomology space has dimension

$$
\boxed{\qquad
\dim\langle[a_x]:x\in R\rangle
=n-\dim\operatorname{Ann}(z)^1
\ge2q-1.
\qquad}
\tag{21}
$$

The elementary bound $\dim\operatorname{Ann}(z)^1\le q-1$ follows by splitting off all common linear factors of the nonzero $(q-1)$-form $z$.

On the generic line frontier of (15), the essential support bound strengthens this. If a nonzero $p$-form has at least $p-1$ independent linear annihilators, factoring their volume leaves degree at most one, so the form is decomposable. Such a form has support dimension $p=q-1$, contrary to $\dim\operatorname{supp}(z)\ge2q$. Therefore

$$
\dim\operatorname{Ann}(z)^1\le p-2=q-3,
\qquad
\dim\langle[a_x]:x\in R\rangle\ge2q+1.
$$

Finally, $\beta$ is independent of the literal span of the $a_x$, by the same boundary argument. Since $\beta a_x=0$ and $\beta^2=0$, adjoining it gives an actual pairwise zero-product subspace

$$
\boxed{\qquad
\mathbb C\beta+\langle a_x:x\in R\rangle
\subset\operatorname{Ann}(\beta)^q,
\qquad\dim\ge2q+2
\qquad}
\tag{22}
$$

under the generic essential-support hypothesis. Without that hypothesis, the same construction gives dimension at least $2q$. This uses the actual transverse coefficient $c$ of $\beta$. It produces an additional necessary structure for a surviving obstruction; it does not exclude that structure.

## Remaining issue

The common-line row problem is now reduced to actual exterior data satisfying

$$
\gamma z=0,\qquad zZ=0,\qquad
z\Lambda^qR\subseteq\gamma\operatorname{Ann}(z)^{q-1},
\qquad \dim\operatorname{supp}(z)\ge2q,
$$

on coefficient strata of codimension at most $3q-2$, with the inherited lower gap and the actual transverse coefficient from $\beta$. Neither vanishing of such vectors nor avoidance of their incidence on every moving line is proved here. The lower-gap condition alone has not been shown to force an arbitrary degree-minus-one nullhomotopy to be a first-order contraction.

The [abstract module obstruction](radical-module-flattening-obstruction.md) explains why transverse multiplication injectivity and high-degree annihilation by themselves cannot supply the required collective four-column rank. Equations (3), (6), and (13) retain additional principal-exterior structure that those abstract examples do not realize.

All row multipliers in (15) remain unrestricted forms. This note does not prove that four prescribed symplectic powers meet the resulting good open, and it does not establish the full RC proposition.
