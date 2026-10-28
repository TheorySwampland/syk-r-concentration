# Actual cycle products and their transverse contraction space

Date: 2026-10-28. Status: the linked-ideal description, transverse contraction identity, and uniform independence theorem below are proved; independent review is pending. They impose a new restriction on products with minimal joint support. They do not show that every active product has that form, eliminate every remaining contraction space, or decide RC.

The unit [entry](../ENTRY.md) was read in full. The [generic generator bound](generic-generator-gap.md), [active quadratic criterion](third-generator-koszul.md#the-active-subspace-detects-the-defect), and [first-wall support exclusion](exterior-geometry.md#first-wall-consequence) are inputs, not re-reviewed. No finite parameter enumeration or numerical rank calculation is used.

## Actual product and its boundary quotient

Let $q\ge3$ be odd, $N=3q+3$, and let C have full generic coefficients on the established lower-gap and generator open. Write

$$
E=\Lambda V,\quad Z=\operatorname{Ann}_E(C),\quad I=(C),\quad H=Z/I,
\qquad p=q+1.
\tag{1}
$$

Only generator degrees $p,p+1,p+2$ are possible. Put

$$
A=H^p,\qquad U_2=G(H)^{p+2}.
$$

The active product is the literal exterior tensor

$$
\Pi_C:A\otimes U_2\longrightarrow E^{2q+4},
\qquad [\alpha]\otimes[\gamma]\longmapsto\alpha\gamma.
\tag{2}
$$

It retains the simultaneous equations

$$
C\alpha=C\gamma=0,\qquad
\deg\alpha=q+1,\quad\deg\gamma=q+3.
\tag{3}
$$

The product is independent of C-boundaries: every boundary multiplied by a cycle is zero. It also descends through the late-generator quotient. The generic coefficient identity gives literal zero products of cycles when their degrees sum to at most $N-q=2q+3$. Thus $\alpha Z^{p}=0$ and $\alpha Z^{p+1}=0$, and multiplying those identities by vectors shows that changing $\gamma$ by an exterior multiple of an earlier generator does not change (2).

The established Tate-product and active-socle criterion says that (2) vanishes identically if and only if $A=0$. The point of the present note is to impose a condition using both equations in (3), which the relaxed product construction did not satisfy.

## The late head as an actual linked ideal quotient

Define ideals using the full literal cycle spaces:

$$
K=I+E(Z^p+Z^{p+1}),\qquad L=\operatorname{Ann}_E(K),
\qquad Q=Z/K,\qquad M=L/I.
\tag{4}
$$

Since $I\subseteq K\subseteq Z$, the Frobenius double-annihilator identity gives $I\subseteq L\subseteq Z$. There is a perfect pairing

$$
Q^d\times M^{N-d}\longrightarrow\mathbb C,
\qquad ([x],[y])\longmapsto\operatorname{vol}(xy).
\tag{5}
$$

It descends because $yK=0$ and $xI=0$; nondegeneracy follows by taking orthogonal complements of the actual ideal inclusions.

The three-degree generator bound implies that Q is generated in its single degree $p+2=q+3$, with

$$
Q^{q+3}=U_2.
\tag{6}
$$

Consequently its dual M has socle only in degree $2q$, and

$$
M^{2q}=\operatorname{Soc}(M)^{2q}=U_2^*,
\qquad M^r=0\quad(r>2q).
\tag{7}
$$

The generic zero-product identities preceding (4) give $M^p=A$. Moreover, the two lower generator degrees cannot contribute to $H^{2q+2}$: they would require multipliers of degree at least q, which annihilate H. Hence

$$
Q^{2q+2}=H^{2q+2}=A^*.
\tag{8}
$$

This identifies the exact late-head linked module: M is an actual submodule of H, starts with A, and is dual to the quotient by both earlier generator degrees. It is not the old-even common-radical module.

For every nonzero $a\in A$, the submodule $Ea\subseteq M$ has nonzero socle. By (7), that socle must occur in degree $2q$. Therefore

$$
E^{q-1}a\ne0.
\tag{9}
$$

This recovers collective faithfulness of the active action. It does not say that one fixed $(q-1)$-form injects all of A. The product (2) pairs precisely this active socle with the generating degree (6). Equivalently, because the earlier products are already zero,

$$
\boxed{
Z^p Z^{p+2}=0
\quad\Longleftrightarrow\quad
Z^p Z=0
\quad\Longleftrightarrow\quad
Z^p\subseteq I.
}
\tag{10}
$$

The final equivalence uses $\operatorname{Ann}_E(Z)=I$. Thus all the actual annihilator obstruction is concentrated in the one late product.

## Products with minimal joint support

The essential support of an exterior form is the smallest vector subspace containing it in its exterior algebra. Consider an actual pair (3) with

$$
\eta=\alpha\gamma\ne0,\qquad
U=\operatorname{supp}\alpha+\operatorname{supp}\gamma,
\qquad \dim U=2q+4.
\tag{11}
$$

The dimension in (11) is the smallest possible because $\deg\eta=2q+4$. In particular, $\eta$ is a nonzero volume on U, and both factors belong to $\Lambda U$.

This is a genuine restriction on the pair. A decomposable product alone does not imply that its factors lie in its support: terms in one factor can disappear after multiplication by the other. Changing a representative by a C-boundary preserves the product but can change the factors' joint support. The theorem below applies when the actual product admits cycle representatives satisfying (11); it does not silently impose that condition on every element of (2).

Put $r=q-1$, choose a complement $V=U\oplus T$, and decompose C by U degree:

$$
C=C_1+C_2+\cdots,\qquad
C_j\in\Lambda^jU\otimes\Lambda^{q-j}T.
\tag{12}
$$

There is no $C_0$ because $\dim T=q-1$. The first component has the form $C_1=v\wedge\operatorname{vol}_T$ for some $v\in U$.

The two cycle equations force

$$
v\alpha=v\gamma=0.
$$

Indeed these are their distinct highest-T-degree components, so they cannot be cancelled by other terms of C. If $v\ne0$, the elementary exterior identity $\ker(v\wedge-)=v\wedge E$ makes both factors divisible by v, contradicting $\alpha\gamma\ne0$. Therefore

$$
\boxed{C_1=0.}
\tag{13}
$$

This is where simultaneous use of both cycle equations first enters.

## The actual transverse contraction space

Once (13) holds, the map

$$
\Phi_{C,U}:\Lambda^{q-2}(V/U)^*
\longrightarrow\Lambda^2U,
\qquad
\lambda\longmapsto\Omega_\lambda=\iota_\lambda C
\tag{14}
$$

is intrinsic. Covectors on $V/U$ are interpreted as covectors annihilating U. Only $C_2$ contributes to this contraction; $C_1=0$ removes the possible mixed term. Because every such covector kills both factors, the actual cycle equations give

$$
\boxed{
\Omega_\lambda\alpha=\Omega_\lambda\gamma=0
\quad\text{for every }\lambda.
}
\tag{15}
$$

No independently chosen bivectors replace this space.

The following elementary Lefschetz fact controls its possible ranks. Let $\Omega$ have rank $2s$ on an arbitrary vector space, and let $0\ne a\in\Lambda^dV$ satisfy $\Omega a=0$. Split the space into the symplectic support S of $\Omega$ and its complement. On the summand with k complement vectors, multiplication is the symplectic Lefschetz map in degree $d-k$. It is injective below s. Hence

$$
\begin{aligned}
d<s&\quad\Longrightarrow\quad\text{no such nonzero a},\\
d=s&\quad\Longrightarrow\quad a\in\Lambda^sS.
\end{aligned}
\tag{16}
$$

The second assertion follows because every component with $k>0$ is below the symplectic middle degree.

Apply (16) to $\alpha$ of degree $q+1$. A transverse bivector of rank $2q+4$ would force $\alpha=0$. A bivector of rank $2q+2$ would force

$$
\operatorname{supp}\alpha\subseteq\operatorname{im}\Omega,
\qquad \dim\operatorname{supp}\alpha\le2q+2.
\tag{17}
$$

For odd $q\ge5$, the accepted first-wall support theorem excludes (17), simultaneously for every nonzero literal cycle and every supporting subspace on one full-coefficient open. Therefore:

**Theorem.** For odd $q\ge5$ and full generic C, every actual pair satisfying (3) and (11) has

$$
\boxed{\operatorname{rank}\Omega_\lambda\le2q
\quad\text{for every }\lambda\in\Lambda^{q-2}(V/U)^*.}
\tag{18}
$$

Thus the entire transverse contraction space has corank at least four on U. For $q=3$, the same pointwise argument excludes rank $2q+4$; the strengthened bound (18) is stated only in the range of the supplied support theorem.

There is an explicit shared-coefficient polynomial consequence:

$$
\boxed{
(\iota_\lambda C)^{q+1}=0\in\Lambda^{2q+2}U
\quad\text{for every }\lambda.
}
\tag{19}
$$

Since these bivectors have even degree, polarization gives

$$
(\iota_{\lambda_1}C)\cdots(\iota_{\lambda_{q+1}}C)=0
\quad\text{for arbitrary }\lambda_1,\ldots,\lambda_{q+1}.
\tag{20}
$$

The degree $2q+2$ is below $\dim U=2q+4$. These are not automatic high-degree products of central Tate entries. They are Pfaffian rank restrictions on actual contractions of the common coefficient, forced by the common cycle factors.

For fixed U subject to (13), the $C_2$ coefficient block is arbitrary. In particular, a symplectic member can occur. Hence (19) cuts a proper locus of that fixed-U coefficient space; it is absent from the relaxed product model with a maximal-rank transverse contraction.

## Independence uniformly over the moving support

A further coefficient-incidence argument rules out a vacuous or dependent contraction space, simultaneously over every U.

Let $u=2q+4$, $r=q-1$, and $M_2=\binom u2$. For a fixed U, condition (13) imposes u independent linear conditions on C. Inside that linear space, the map (14) is a completely free coefficient block

$$
\operatorname{Hom}(\mathbb C^r,\mathbb C^{M_2}),
$$

because $C_2\in\Lambda^2U\otimes\Lambda^{q-2}T$ and $\dim\Lambda^{q-2}T=r$.

The locus of maps of rank at most $r-1$ has codimension $M_2-r+1$. This follows directly by parameterizing a rank-$(r-1)$ image and the map into it, or by the standard rank-stratum dimension formula. The joint bad condition for fixed U consequently has codimension

$$
u+M_2-r+1.
\tag{21}
$$

The moving support belongs to $\operatorname{Gr}(u,V)$, of dimension $ur$. Subtraction gives

$$
u+M_2-r+1-ur=6q+16>0.
\tag{22}
$$

The incidence is closed over the Grassmannian and projects properly to coefficient space. Its image therefore has codimension at least $6q+16$. We obtain the following uniform statement for every odd $q\ge3$:

$$
\boxed{
\text{For full generic C and every }U\in\operatorname{Gr}(2q+4,V),
\quad C_1=0\Longrightarrow\Phi_{C,U}\text{ is injective}.
}
\tag{23}
$$

The zero condition $C_1=0$ is intrinsic, and (14) becomes intrinsic on that locus, so the incidence calculation does not depend on the chosen complements.

Intersecting this open with the support-exclusion open gives the sharpened actual restriction for odd $q\ge5$:

$$
\boxed{
\dim\operatorname{im}\Phi_{C,U}=q-1,
\qquad
\operatorname{rank}\Omega\le2q
\quad(\Omega\in\operatorname{im}\Phi_{C,U}),
}
\tag{24}
$$

whenever an actual pair has minimal joint support U. Every member annihilates both of its actual cycle factors by (15). Thus the unresolved configuration is a genuine $(q-1)$-dimensional space of bounded-rank bivectors with one common bottom cycle and one complementary late cycle. It is neither a zero pencil nor a family with freely assigned maps.

## No fixed support of codimension two

The same independent coefficient blocks exclude a fixed small support for the entire transverse family. This is a restriction on the actual C-dependent spaces, uniformly over all flags.

Fix $S\subset U\subset V$ with

$$
\dim U=u=2q+4,\qquad\dim S=u-2=2q+2.
$$

For this fixed flag, the joint conditions

$$
C_1=0,\qquad\operatorname{im}\Phi_{C,U}\subseteq\Lambda^2S
\tag{25}
$$

impose exactly

$$
u+r\left[\binom u2-\binom{u-2}2\right]
=u+r(2u-3)
\tag{26}
$$

independent linear conditions on C. The first term concerns $C_1$; the remaining conditions constrain each independent column of $C_2$. The flag space has dimension

$$
ur+2(u-2).
$$

The projected incidence consequently has codimension at least

$$
\boxed{
u+r(2u-3)-ur-2(u-2)
=2q^2-3q-1>0.
}
\tag{27}
$$

Positivity holds uniformly for $q\ge3$, since the polynomial equals $2(q-3)^2+9(q-3)+8$. The incidence is closed over the projective flag variety, so its coefficient image is closed. Any smaller collective support can be extended to an S of the displayed dimension and is excluded as well.

For a space of bivectors, its collective support is the span of all their images as maps $U^*\to U$. Its annihilator is their common radical. Thus there is a nonempty full-coefficient open, simultaneous for every U, on which

$$
\boxed{
C_1=0\quad\Longrightarrow\quad
\dim\operatorname{supp}(\operatorname{im}\Phi_{C,U})\ge2q+3,
\qquad
\dim\bigcap_{\Omega\in\operatorname{im}\Phi_{C,U}}\ker\Omega\le1.
}
\tag{28}
$$

Intersecting the established opens gives the final restriction on an actual minimally supported product for odd $q\ge5$: the transverse family has dimension q−1, each member has rank at most $2q$, but its collective support has dimension at least $2q+3$. Its individual radicals therefore cannot all be one fixed subspace of dimension at least two. In particular, fixed four-dimensional radical compressions are excluded.

A rank-two common-vector family is already excluded by (28): if an injective r-dimensional image has the form $v\wedge W_0$ with $\dim W_0=r$, its collective support has dimension at most $r+1=q$. No separate incidence estimate for that redundant subcase is needed.

## Exact scope and remaining geometry

Equations (18)--(24) exclude the whole minimal-joint-support product class whenever its actual transverse contraction space contains a bivector of rank at least $2q+2$. They retain simultaneous cycle equations and full coefficient dependence. They are stronger than the derivative annihilation and rank-one exterior factorization satisfied by the relaxed model.

Two issues remain before this could eliminate the full active product map:

* A nonzero active product need not admit cycle representatives inside its own support. Products whose factors have larger joint support are not covered by (11).
* Even under (11), no theorem is proved here excluding every moving support whose actual transverse space satisfies (24) and (28). Properness for one fixed U does not prove that the union over all U is proper. The uniform calculations (22) and (27) exclude dependence and fixed small collective support, but leave bounded-rank spaces whose radicals vary and have common intersection of dimension at most one.

The linked pair (4) identifies the actual late quotient and its active dual; the new transverse restriction identifies a concrete coefficient geometry that any minimally supported active product must satisfy. Neither gives $A=0$ or $\mathcal Q_C^{\mathrm{act}}=0$ at present. No generic defect or full RC theorem is claimed.
