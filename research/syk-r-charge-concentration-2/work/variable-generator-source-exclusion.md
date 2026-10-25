# Variable generator source exclusion

Date: 2026-10-25. Author: Lacia research team. Status: a uniform actual coefficient-incidence theorem, awaiting independent review. The unit entry was reread in full and the Markdown style skill was applied. No finite exterior instance, enumeration, numerical rank computation, or entropy optimization was used.

The [critical source module](critical-mixed-source-module.md) used one pure coefficient generator. Enlarging the source complement and allowing that generator to vary turns its primitive row into ordinary exterior multiplication. A separate actual coefficient block then acts injectively on every nonzero generator output. These two coefficient blocks give a full coefficient-incidence theorem, including the source line and flag parameters.

## Statement

Let

$$
q=2p+5,\qquad p\ge8,\qquad
N=6p+12=3q-3,
\qquad \dim W=N,
\tag{1}
$$

fix a symplectic form $X$, and put $H_0=X^p$. For each line $\ell=\mathbb Cx$, let

$$
U_\ell=x^\perp/\ell,
\qquad m=\tfrac12\dim U_\ell=3p+5,
\qquad L_\ell\in\Lambda^2U_\ell
\tag{2}
$$

be the symplectic quotient. Choose a Lagrangian $V\subset U_\ell$ and a subspace $A\subset V$. For an integer

$$
\left\lceil\frac p2\right\rceil\le h\le p-1,
\qquad t=p-h,
\qquad \dim A=t+1,
\tag{3}
$$

let $\xi_A$ be a nonzero volume of $A$ and define the intrinsic source space

$$
S_{A,V,h}
=L_\ell^h\xi_A\Lambda^{t-1}(V/A)
\subset\Lambda^{2p}U_\ell.
\tag{4}
$$

Wedge multiplication by $\xi_A$ makes the expression independent of the lifts from $V/A$. Multiplication by $x$ then gives a well-defined source subspace in $\Lambda^{q-4}W$.

**Theorem.** A nonempty Zariski-open set of full actual coefficients $\eta\in\Lambda^qW$ satisfies, simultaneously for every line, every flag $A\subset V$, and every integer in (3),

$$
\boxed{
\ker(\eta H_0^{-1}\eta)\cap xS_{A,V,h}=0.
}
\tag{5}
$$

The map $H_0:\Lambda^{q+1}W\to\Lambda^{2q-4}W$ is the usual middle Lefschetz isomorphism. The same source-family conclusion holds on a nonempty joint open of full actual pairs $(H,\eta)$, with the source family still defined by the fixed auxiliary $X$.

The source family contains nondecomposable forms and has dimension exponential in $p$ when $h$ and $t$ are proportional to $p$. Its nonzero members have exact Lefschetz height $t$ and exact Lagrangian thickness $h$. In particular, the range $p/2\le h<3p/5$ includes selected source spaces of height above the earlier uniform cutoff $2p/5$.

## Enlarged generator row

Fix a line and flag. Choose local Darboux coordinates

$$
U=V\oplus Y,
\qquad V=A\oplus T,
\qquad Y=Y_A\oplus Y_T,
\qquad d:=\dim T=2p+4+h.
\tag{6}
$$

Put $k=t-1=p-h-1$. A source in (4) is

$$
a=L^h\xi_A b,
\qquad b\in\Lambda^kT.
\tag{7}
$$

This source parametrization is injective. Indeed $\xi_Ab$ is primitive and pure in the Lagrangian $V$, and multiplication by $L^h$ is injective in the indicated degree. Thus

$$
f:=\dim S_{A,V,h}=\binom dk.
\tag{8}
$$

For the actual even coefficient $\delta\in\Lambda^{2p+4}U$, use the primitive row

$$
L^{p-1}R_\delta(a)
=\Pi_{L^{p-1}P_U^{2p+6}}(\delta a).
\tag{9}
$$

Let $\beta\in\Lambda^{2p+4}Y_T$ be the pure $Y_T$ block of $\delta$. The generator identity is

$$
\boxed{
R_\beta(L^h\xi_Ab)
=c_{p,h}\,\xi_A\iota_b\beta,
\qquad
c_{p,h}\ne0,
\qquad |c_{p,h}|=\frac{h!}{(p-1)!}
}
\tag{10}
$$

in consistent exterior-coordinate conventions. In fact the product before primitive projection is already

$$
\beta L^h\xi_Ab
=c_{p,h}L^{p-1}(\xi_A\iota_b\beta).
\tag{11}
$$

To check (11), it suffices to take $b=x_H$ and $\beta=y_J$, with $|H|=k$ and $|J|=2p+4$. If $H\not\subset J$, fewer than $h$ indices of $T$ remain available to the factor $L^h$, so the left side vanishes; the contraction on the right also vanishes. If $H\subset J$, the surviving Lefschetz factors are exactly the $h$ pairs on $T\setminus J$, with coefficient $h!$. The pure form $\xi_Ay_{J\setminus H}$ admits exactly $p-1=h+k$ further pairs, on $H\cup(T\setminus J)$, so its $L^{p-1}$ multiple has coefficient $(p-1)!$. This proves the identity on a basis and hence in general. Its output is primitive because it has only $x$ factors on $A$ and only $y$ factors on $T$.

Choose a volume of $T$. Hodge duality identifies

$$
\beta\longleftrightarrow u\in\Lambda^hT\otimes\det(T)^*,
\qquad
\iota_b\beta\longleftrightarrow b\wedge u.
\tag{12}
$$

Thus the variable generator row is exactly the ordinary exterior multiplication tensor

$$
\Lambda^hT\otimes\Lambda^kT
\longrightarrow\Lambda^{p-1}T.
\tag{13}
$$

## Isolation inside the actual output

The identity is useful for the full actual coefficient, not only for the pure specialization $\delta=\beta$. In $R_\delta(a)$, select the diagonal symplectic torus weight $+1$ at every index in $A$, and then select $X_T$-degree zero. This component is exactly the expression in (10).

Indeed, a coefficient containing any $X_A$ factor annihilates $a$. A coefficient containing a $Y_A$ factor lowers the corresponding $A$ weight and cannot contribute to the selected component. The remaining coefficient has no $A$ variables. The source has $X_T$-degree $h+k=p-1$, and inversion along $L^{p-1}$ subtracts $p-1$ from that degree. Therefore output $X_T$-degree zero forces coefficient $X_T$-degree zero, leaving precisely $\beta$.

Return to the full line decomposition

$$
W=U\oplus\mathbb Cx\oplus\mathbb Cy,
\qquad X=L+xy,
\qquad
\eta=\beta_q+x\alpha+y\delta+xy\varepsilon.
\tag{14}
$$

Here $\beta_q$ has degree $q$, while $\alpha$ and $\delta$ have degree $q-1=2p+4$. The generator $\beta$ in (10) is a block of $\delta$ and is distinct from $\beta_q$.

For $c=xa$, write $d_c=H_0^{-1}(\eta c)$. Its component modulo $x$ is the primitive form

$$
z=-p^{-1}R_\delta(a),
\tag{15}
$$

as in the actual even-block reduction. There is no $y$ component modulo $x$. Consequently the selected component of $z$ is a nonzero scalar multiple of $\xi_A\iota_b\beta$.

## The independent affine equation

Take the actual free coefficient block

$$
\alpha_0\in\Lambda^{2p+4}X_T,
\qquad
e:=\dim\Lambda^{2p+4}X_T=\binom dh.
\tag{16}
$$

The entire output $d_c$ is independent of $\alpha$, because the summand $x\alpha$ annihilates $c=xa$. The $x$ component of the actual cycle equation $\eta d_c=0$ is therefore affine in $\alpha$ with linear part $\alpha z$.

Project this equation to $A$ weight $+1$ at every index and to $X_T$-degree $2p+4$. After all other coefficient blocks are fixed, its dependence on $\alpha_0$ is exactly

$$
\boxed{
\alpha_0\longmapsto
\alpha_0\xi_A\iota_b\beta.
}
\tag{17}
$$

All other terms remain as the actual affine right side. No homogeneous replacement of the cycle equation is made.

If $b\wedge u\ne0$, the map (17) is injective: its factors use the disjoint vector spaces $A$, $X_T$, and $Y_T$. It therefore imposes exactly $e$ independent affine conditions, or has no solution. The fact that the same coefficient $\eta$ produced $z$ has been retained; the free block is available because its occurrence in the first multiplication vanishes literally.

## Generator rank stratum

Put

$$
v=\binom d{p-1},
\qquad
\lambda=\frac fe+\frac fv,
\qquad
R_0=\binom{d-k}{h}=\binom{p+2h+5}{h}.
\tag{18}
$$

Every nonzero source $b$ in the exterior tensor (13) has coefficient-slice rank at least $R_0$: choose a nonzero coordinate of $b$ and use coefficient monomials on its complement.

The three exterior-power slots in (13) are irreducible under $\mathrm{GL}(T)$. The invariant Gram normalization gives source Gram $I$, coefficient Gram $(f/e)I$, and target Gram $(f/v)I$. The established [tensor rank-stratum argument](robust-quartic-cycle-exclusion.md#enlarging-a-controlled-tensor-source) therefore bounds every affine rank-$r$ source stratum by $\lambda r$ dimensions. Projectivizing and imposing $b\wedge u=0$ gives

$$
\boxed{
\operatorname{codim}_{\Lambda^hT}
\{u:\exists,0\ne b,\ b\wedge u=0\}
\ge(1-\lambda)R_0+1
}
\tag{19}
$$

when $\lambda<1$. The locus is closed by proper projective incidence. This counts every source rank stratum, including exceptional sources, and is a statement in the full generator coefficient block.

## Two actual branches

Fix the line and flag. For sources with $b\wedge u=0$, equation (19) bounds the bad full-$\eta$ coefficient locus by the same codimension, since the map from $\eta$ to the block $u$ is surjective.

For sources with $b\wedge u\ne0$, the actual affine equation (17) imposes $e$ coefficient conditions. The projective source costs $f-1$ dimensions. Therefore this second branch has bad full-coefficient codimension at least $e-f+1$.

Combining the branches gives the fixed-line, fixed-flag estimate

$$
\boxed{
\operatorname{codim}_\eta(\text{bad source image})
\ge\min\{(1-\lambda)R_0+1,\ e-f+1\}.
}
\tag{20}
$$

This is a full actual coefficient estimate. The generator block and the free block are distinct slots of $\eta$, and all unselected coefficients and affine offsets were retained.

## Uniform binomial margin

Assume the range (1), (3). Since $h\ge\lceil p/2\rceil$, one has $h-k=2h-p+1\ge1$. The ratio

$$
\frac fe
=\prod_{j=k+1}^h\frac{j}{d-j+1}
<\frac14.
\tag{21}
$$

If the product has one factor, then $p$ is even and $h=p/2$, giving $h/(2p+5)<1/4$. If it has at least two factors, every factor is less than $1/2$, giving the same bound. Also

$$
\frac fv
=\prod_{j=k+1}^{p-1}\frac{j}{d-j+1}
\le\left(\frac{p-1}{p+h+6}\right)^h
<\left(\frac23\right)^h
\le\frac{16}{81}.
\tag{22}
$$

Here $h\ge4$. Thus

$$
\lambda<\frac14+\frac{16}{81}<\frac12,
\qquad e-f>\frac34e.
\tag{23}
$$

Binomial unimodality gives

$$
R_0\ge\binom{2p+5}{4},
\qquad
e\ge\binom{2p+8}{4}.
\tag{24}
$$

It follows that

$$
(1-\lambda)R_0>\frac{p^4}{3},
\qquad
e-f>\frac{p^4}{2}.
\tag{25}
$$

These conservative polynomial lower bounds suffice; the actual binomial margins are much larger.

## Moving line and flag

For fixed $\ell$, the flag $A\subset V\subset U_\ell$ has dimension

$$
g=\frac{m(m+1)}2+(t+1)d.
\tag{26}
$$

The first term chooses the Lagrangian and the second chooses $A$ within it. The line costs $N-1$ additional dimensions. Local complements and Darboux frames add no parameter cost.

Since $h\ge p/2$,

$$
g+N-2
\le\frac{23}{4}p^2+27p+29
<10p^2
<\frac{p^4}{3}
\qquad(p\ge8).
\tag{27}
$$

Subtracting the line and flag dimensions from (20), and using (25)--(27), leaves strictly positive coefficient codimension. The incidence over the projective source and flag bundle is proper; alternatively, the two branch images may first be closed without changing their dimension. Its complement proves (5) for each $h$. There are finitely many integers in (3), so intersecting these opens proves the simultaneous theorem.

## Full even-form promotion

Keep $X$ fixed. The line and flag bundles above are projective, and their source spaces form a vector bundle of constant rank $f$. Multiplication by $x$ and $L_\ell^h$ gives an injective map of that bundle into the fixed exterior source space. Thus the family of projective sources in (5) is proper.

On the open of full $H\in\Lambda^{2p}W$ for which the middle map is invertible, the equation

$$
\eta H^{-1}(\eta c)=0
\tag{28}
$$

defines a closed incidence with this proper source family. Its projection to $(H,\eta)$ is closed and misses the witness at $H_0$ just proved. Its complement is a nonempty full-pair open. This keeps the auxiliary source family defined by one fixed $X$; it does not infer simultaneous genericity over moving $X$.

## Scope

The result excludes a whole family of sources of thickness at least half the degree parameter, including an interval beyond the earlier bounded-height cutoff for the whole source space. It uses variable actual coefficient blocks and the literal cycle equation, rather than only an isolated mixed-rank witness.

The source family still has a substantial common isotropic factor $\xi_A$. It does not contain every source in the thick Lagrangian cone, and no claim derives that factor from severe dual-Gram rank. Sources with maximal primitive height and no such factor remain outside the theorem. Full secondary-kernel minimality and RC remain open.
