# Rank-five relation parallelism

Date: 2026-10-23. Author: Lacia research team. Status: proved persistence of the actual rank-five relation along its compatibility directions, awaiting independent review. The unit entry and [product continuation](continuation-20261023-product.md) were read in full. No finite exterior instance, numerical rank computation, or enumeration was used. This does not exclude rank five or prove the physical source lift.

The subsequent [four-column theorem](paired-cube-column-reduction.md) excludes every generic nonzero common-column source, including rank five, for all odd $q\ge5$. The parallelism proof below records an intermediate structural result under its original hypotheses.

## Statement

Fix a generic quartet $L=\langle Q_1,Q_2,Q_3,Q_4\rangle$, with $Q_1=\omega$ symplectic, and write

$$
q=2s+3\ge5,\qquad \dim W=3q-1,\qquad
E=\Lambda W,\qquad H=\omega^{s-1}.
\tag{1}
$$

There is a nonempty coefficient open $B\subset E^q$ on which the earlier compatibility criteria, the [actual product identity](actual-compatibility-product-identity.md), and the [zero-compatibility exclusion](paired-cube-zero-compatibility-witness.md) hold. Shrink this open as in the proof below. For $\beta\in B$, take an actual rank-five source

$$
\beta a=0,\qquad c=Ha,\qquad
\beta b_i=Q_i c,
\qquad
\mathcal K_a=\operatorname{span}\{k_{ij}\},
\quad k_{ij}=Q_i b_j-Q_j b_i.
\tag{2}
$$

Let $[\nu]\in\mathbb P(\Lambda^2\mathbb C^4)$ be its unique relation line. Thus $\nu$ is nondegenerate and $\dim\mathcal K_a=5$.

**Theorem.** The actual relation branch through $(\beta,[\nu])$ remains equal to $[\nu]$ along the coefficient plane

$$
T_a=(\beta+\mathcal K_a)\cap B.
\tag{3}
$$

More precisely, the constant-relation section $\beta'\mapsto(\beta',[\nu])$ over $T_a$ belongs to the actual rank-five relation cover. In particular, every $\beta'\in T_a$ has an actual rank-five source with relation $[\nu]$. For a local relation branch this gives

$$
\boxed{\qquad d[\nu]_\beta(z)=0
\quad\text{for every }z\in\mathcal K_a.\qquad}
\tag{4}
$$

The source supplied at $\beta'$ need not have the original primitives $b_i$ or compatibility image $\mathcal K_a$.

## Finite relation cover

We need both the actual source space and an auxiliary ambient source space. At each coefficient put

$$
A_\beta=\{(c,b_1,\ldots,b_4):
\beta c=0,\ \beta b_i=Q_i c\},
\quad c\in E^{2q-4},\quad b_i\in E^{q-2}.
\tag{5}
$$

The ambient compatibility map is still $(c,b)\mapsto(k_{ij})$. Its kernel is denoted $A_{\beta,0}$. On a constant-rank open, the spaces $A_\beta$, $A_{\beta,0}$, and $\overline A_\beta=A_\beta/A_{\beta,0}$ form vector bundles. Actual solution tuples similarly form a kernel bundle; quotienting their boundary tuples gives the actual source bundle $M$. The zero-compatibility theorem says that $M_0=0$ on the chosen open. Sending $a$ to $c=Ha$ therefore embeds $M$ into $\overline A$ through the compatibility map.

The one-zero-pair argument applies to (5) without requiring $c=Ha$. Indeed, if $P b_R-Rb_P=0$, pair exactness gives $b_P=Ph$, $b_R=Rh$. Choose $P$ symplectic, put $r=c-\beta h$, and set $b'_Q=b_Q-Qh$. Then

$$
Pr=0,\qquad \beta b'_Q=Qr,
\qquad \beta P b'_Q=0.
$$

Uniform injectivity of $\beta P$ on $E^{q-2}$ forces every $b'_Q=0$. Thus all compatibility vanishes. Ideal avoidance identifies cohomological and literal relations, exactly as in the [high-rank criterion](high-rank-compatibility-criterion.md). Every nonzero element of $\overline A_\beta$ consequently has rank five or six, and every rank-five relation is nondegenerate.

Apply the projective incidence argument of [constant relation](rank-five-constant-relation.md) to $\mathbb P(\overline A)$ and to $\mathbb P(M)$. Let

$$
Y_{\rm amb},Y_{\rm act}\ \subset\ B\times\mathbb P(\Lambda^2\mathbb C^4)
\tag{6}
$$

be the respective **reduced images** of the relation incidences. Each image is closed and proper over $B$. Each fiber is finite: it is projective and avoids the Klein quadric, whose complement is affine. Therefore both projections in (6) are finite. The standard proper/quasi-finite implication is recorded in the [Stacks Project, Lemma 30.21.2](https://stacks.math.columbia.edu/tag/02OH). The incidences themselves can have positive-dimensional source fibers; it is their relation images that are finite.

Discard components whose images do not dominate $B$. After another nonempty shrink, both reduced finite maps are étale: their generic field extensions are separable in characteristic zero, and one can remove the nonflat and ramification loci. The closed inclusion

$$
Y_{\rm act}\subseteq Y_{\rm amb}
\tag{7}
$$

is then an inclusion of finite étale covers, so the actual cover is open and closed in the ambient cover. Locally, the latter is a disjoint union of sheets over $B$, and the former consists of a union of those sheets. One may shrink once more to keep the source dimension on each actual relation sheet constant. Thus every rank-five source on this final open belongs to a persistent relation sheet.

## Constant section along the ambient flow

For the source (2), the actual product theorem supplies a well-defined linear map

$$
P_a:\mathcal K_a\longrightarrow E^{2q-4},
\qquad P_a(k_{ij})=p_{ij}=b_i b_j.
\tag{8}
$$

It is well-defined because every relation among the $k_{ij}$ holds among the $p_{ij}$. In the rank-five symplectic normal form, $p_{12}+p_{34}=0$, which forces every triple product of the odd forms $b_i$ to vanish. For $z\in\mathcal K_a$, put

$$
\beta_z=\beta+z,\qquad c_z=c-P_a(z).
\tag{9}
$$

The same primitives satisfy, exactly,

$$
\beta_z b_i=Q_i c_z,\qquad \beta_z c_z=0.
\tag{10}
$$

For the first equation, use $z b_i=-Q_iP_a(z)$. For the second, the four terms are zero separately: $\beta c=0$, $\beta P_a(z)=0$, $zc=Ha z=0$, and $zP_a(z)=0$. The last follows from the triple-product vanishing. The compatibility representatives computed from the unchanged $b_i$ are still the original $k_{ij}$. They retain rank five and the same relation $[\nu]$.

Thus (9) defines the constant-relation section

$$
T_a\longrightarrow Y_{\rm amb},
\qquad \beta_z\longmapsto(\beta_z,[\nu]).
\tag{11}
$$

Its inverse image of $Y_{\rm act}$ is open and closed in $T_a$, and it contains $\beta$. The set $T_a$ is a nonempty open subset of the affine space $\beta+\mathcal K_a$, hence irreducible and connected. Therefore the entire section (11) lies in $Y_{\rm act}$. This proves the theorem and its differential form (4).

## Derivative in the fixed relation

Choose a local actual source section on the relation sheet through $a$. For a fixed $z\in\mathcal K_a$, denote its derivatives by $\dot a_z,\dot b_{i,z}$. The product identities give $za=0$ and $zb_i=-Q_iP_a(z)$, while parallelism gives $\dot\nu_z=0$ in a local normalization of the relation line. Differentiating the actual equations therefore yields

$$
\beta\dot a_z=0,\qquad
\beta\dot b_{i,z}=Q_i\bigl(H\dot a_z+P_a(z)\bigr),\qquad
\sum_{i<j}\nu_{ij}
\bigl(Q_i\dot b_{j,z}-Q_j\dot b_{i,z}\bigr)=0.
$$

Thus $\bigl(H\dot a_z+P_a(z),\dot b_{i,z}\bigr)$ is an unrestricted $\beta$-cycle tuple with the same fixed relation. Its compatibility has rank zero or five. This conclusion uses the actual source derivative, but does not place $\dot a_z$ in the actual common-column kernel: its division source is $H\dot a_z+P_a(z)$.

## Fixed-curvature lift

The new zero-compatibility theorem gives a precise uniqueness statement for the missing lift. Fix $z\in\mathcal K_a$ with $\beta_z\in B$, and suppose another division tuple $(c',b'_i)$ at $\beta_z$ has the same literal compatibility representatives $k_{ij}$. Apply pair exactness to $b'_i-b_i$ and then use a symplectic member's injectivity on $E^{q-2}$. There is a common $h\in E^{q-4}$ such that

$$
b'_i=b_i+Q_i h,\qquad
c'=c_z+\beta_z h+r,\qquad
r\in J:=\bigcap_i\operatorname{Ann}(Q_i)^{2q-4}.
\tag{12}
$$

Let $T=\operatorname{Ann}(\omega)^{2q-4}$, so $J\subseteq T$, and let $\pi_T$ be projection in the Lefschetz decomposition $E^{2q-4}=H E^{q+1}\oplus T$. At $q=5$, $H=1$ and $T=0$. Identify the quotient map $\Pi:E^{2q-4}\to E^{2q-4}/H E^{q+1}$ with this projection. The condition that $c'$ lie in the image of $H$ becomes exactly

$$
\boxed{\qquad
\Pi P_a(z)=\pi_T(\beta_z h)+r,
\qquad r\in J.
\qquad}
\tag{13}
$$

If (13) is solvable, its class $[h]\in E^{q-4}/H W$ and its residual $r$ are unique. Indeed, subtract two solutions and multiply by $Q_2,Q_3,Q_4$. The [paired-cube injection](paired-cube-zero-compatibility-witness.md) gives $h'-h\in H W$, whose product with $\beta_z$ has zero $T$-projection; hence $r'=r$. Thus the resulting preimage $a'$ with $Ha'=c'$ is unique modulo a boundary $\beta_z v$.

Relation parallelism does not establish that the left side of (13) belongs to the displayed image. If a candidate is also an ambient cycle, then $\beta_z r=0$, because $\beta_zc_z=0$. A physical source further requires $\beta_z a'=0$; this is not implied by $H\beta_z a'=\beta_zc'=0$. Both this cycle obstruction and the solvability of (13) remain unresolved. Changing $h$ by $Hv$ changes $a'$ by the boundary $\beta_zv$ and cannot repair a nonzero cycle obstruction.

## Scope

The result removes variation of the relation line along the five compatibility directions of an actual rank-five source. It does not identify the actual source at the displaced coefficient with the explicit ambient tuple (9). In particular, it does not prove that $P_a(z)$ belongs to $H E^{q+1}$, that its preimage is a $\beta$-cycle, or that the original primitives or compatibility image can be held fixed by an actual source section. The unresolved source-lift conditions remain those in [compatibility source lift](compatibility-source-lift-obstruction.md).
