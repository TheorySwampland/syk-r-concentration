# Lagrangian common-coefficient exclusion

Date: 2026-10-25. Author: Lacia research team. Status: two uniform actual coefficient-incidence theorems, awaiting independent review. The unit entry was read in full and the Markdown style skill was applied. No finite exterior instance, enumeration, or numerical rank computation was used.

The [Lagrangian low-rank cone](lagrangian-dual-rank-cone.md) is large even after the border-sum exclusion. Retaining the common actual coefficient removes it from the relevant kernels. The mechanism is a lowest nonzero output component and a higher coefficient block which leaves that output fixed but enters the actual cycle equation freely.

## Statement

Let $q=2p+5$ be odd, let $W$ have dimension $N=6p+12=3q-3$, fix a symplectic two-form $X$, and put $H_0=X^p$. Write

$$
\mathcal K_{H,\eta}=\ker(\eta H^{-1}\eta:E^{q-4}\to E^{2q+1}),
\qquad E=\Lambda W,
\tag{1}
$$

on the open where $H:E^{q+1}\to E^{2q-4}$ is an isomorphism.

**Secondary-source theorem.** For every odd $q\ge15$, a nonempty Zariski-open set of actual $\eta\in E^q$ satisfies

$$
\boxed{
\mathcal K_{H_0,\eta}\cap\Lambda^{q-4}V=0
\quad\text{for every $X$-Lagrangian }V\subset W.
}
\tag{2}
$$

The same statement holds on a nonempty open of full actual pairs $(H,\eta)$, with $X$ fixed in advance. No linear-factor assumption on the source is imposed in (2).

**Even-Gram theorem.** For every odd $q\ge19$, a nonempty actual coefficient open has the following property simultaneously over every line $\ell=\mathbb Cx$. On the symplectic quotient $U=x^\perp/\ell$, let $L$ be the induced form, let $\delta$ be the actual even coefficient block, and let $G_\delta$ be the canonical even-source Gram form. Then

$$
\boxed{
\ker G_\delta\cap\Lambda^{q-5}V=0
\quad\text{for every Lagrangian }V\subset U.
}
\tag{3}
$$

Here the source space is identified with its image in $\Lambda^{q-5}U/\mathbb CL^p$. The statement (3) is at $H_0=X^p$; no full-$H$ version of that particular Gram decomposition is asserted.

## Secondary lowest component

Fix a Lagrangian splitting $W=V\oplus V^*$, with

$$
n=\dim V=3p+6.
$$

The symplectic form has bidegree $(1,1)$. Decompose $\eta=\sum_i\eta_i$ by its $V$-degree $i$, so

$$
\eta_i\in\Lambda^iV\otimes\Lambda^{2p+5-i}V^*.
$$

For a pure source $0\ne c\in\Lambda^{2p+1}V$, put $d=H_0^{-1}(\eta c)=\sum_i d_i$. Bidegrees give

$$
d_i\in\Lambda^{p+1+i}V\otimes\Lambda^{p+5-i}V^*.
\tag{4}
$$

If $\eta_0\ne0$, then $\eta_0c\ne0$: it is a tensor product in disjoint exterior factors. The middle isomorphism therefore gives

$$
d_0\ne0
\qquad\text{for every }c\ne0.
\tag{5}
$$

Take the coefficient block

$$
\gamma=\eta_{p+6}\in
\Lambda^{p+6}V\otimes\Lambda^{p-1}V^*.
\tag{6}
$$

It annihilates every such source literally, since its product with $c$ has $V$-degree $3p+7>n$. Thus the entire output $d$ is independent of $\gamma$. The component of the actual equation $\eta d=0$ with total index $p+6$ is an affine equation in $\gamma$, whose linear part is exactly

$$
\gamma\longmapsto\gamma d_0.
\tag{7}
$$

All other terms are fixed when the other coefficient blocks and the source are fixed. In particular, no homogeneous replacement of this equation is made.

Choose a nonzero coordinate of $d_0$, of bidegree $(p+1,p+5)$. Restrict $\gamma$ to the complementary coordinates in each exterior factor and project to the chosen coordinate degrees. This gives an injective restricted multiplication map of dimension

$$
\mathcal R_p=
\binom{2p+5}{p+6}\binom{2p+1}{p-1}
=\binom{2p+5}{p-1}\binom{2p+1}{p-1}.
\tag{8}
$$

Thus (7) has rank at least $\mathcal R_p$, uniformly in the actual nonzero output.

## Secondary incidence and promotion

Put

$$
h_p=\binom{3p+6}{2p+1},\qquad
g_p=\frac{(3p+6)(3p+7)}2.
$$

The projective source costs $h_p-1$ parameters and the moving Lagrangian costs $g_p$. On the open $\eta_0\ne0$, (8) therefore gives bad-coefficient codimension at least

$$
\mathcal R_p-h_p-g_p+1.
\tag{9}
$$

The excluded condition $\eta_0=0$ itself has codimension $\binom{3p+6}{p+1}$ at a fixed Lagrangian. This exceeds $g_p$ for $p\ge5$: by unimodality it is at least $\binom n3>n(n+1)/2$.

The bound in (9) is positive for every $p\ge5$. At the scalar endpoint,

$$
\mathcal R_5=450450>352716+231=h_5+g_5.
$$

These are binomial inequalities, not exterior instances. They propagate because

$$
\frac{\mathcal R_{p+1}}{\mathcal R_p}
=\frac{(2p+7)(2p+6)}{p(p+7)}
\frac{(2p+3)(2p+2)}{p(p+3)}
>\left(\frac72\right)^2,
\tag{10}
$$

while $h_{p+1}/h_p<12$ and $g_{p+1}/g_p<12$. For the first assertion, use

$$
\frac{h_{p+1}}{h_p}
=\frac{(3p+9)(3p+8)(3p+7)}{(2p+3)(2p+2)(p+6)}<3\cdot2\cdot2.
$$

The second assertion is immediate from its positive quadratic formula. Since $49/4>12$, (9) remains positive. Incidence over the projective Lagrangian Grassmannian and projective source bundle proves (2).

For the full-coefficient promotion, keep $X$ fixed. The family of projective sources supported on an $X$-Lagrangian is projective. On the middle-isomorphism open, the equation $\eta H^{-1}\eta c=0$ defines a closed incidence with that family. Its projection to $(H,\eta)$ is closed and misses the witness just proved at $H_0$. Its complement is therefore a nonempty full-coefficient open. This argument asserts nonemptiness of the promoted open, not preservation of the quantitative codimension in (9), and does not take the union over moving $X$.

## Even-Gram lowest component

Fix a line and use $U=x^\perp/\ell$, with $\dim U=2m$ and $m=3p+5$. Choose a Lagrangian splitting $U=V\oplus V^*$. For $a\in\Lambda^{2p}V$, define the actual primitive row by

$$
L^{p-1}R_\delta(a)=\Pi(\delta a),\qquad
R_\delta(a)\in P_U^{2p+6}.
\tag{11}
$$

The Gram radical equation is exactly

$$
a\in\ker G_\delta\quad\Longleftrightarrow\quad
\delta R_\delta(a)=0.
\tag{12}
$$

Indeed the dual pairing with all even source classes gives the right side, and the omitted class $L^p$ pairs to zero because $L^pR_\delta(a)=0$.

Write $\delta=\sum_i\delta_i$ by $V$-degree. Its lowest block is $\delta_0\in\Lambda^{2p+4}V^*$, and its contribution $z_0$ to $R_\delta(a)$ has bidegree $(p+1,p+5)$. The crucial assertion is

$$
\boxed{a\ne0,\quad\delta_0\ne0\quad\Longrightarrow\quad z_0\ne0.}
\tag{13}
$$

This time there is a primitive projection, so the disjoint-factor argument alone is insufficient. Identify

$$
\Lambda^{2p+4}V^*\simeq\Lambda^{p+1}V\otimes\det(V)^*.
$$

The bidegree-$(p+1,p+5)$ primitive target is the Cartan component of

$$
\Lambda^{2p}V\otimes\Lambda^{p+1}V\otimes\det(V)^*.
\tag{14}
$$

One can see this from the exterior Pieri decomposition: the tensor product before the determinant twist has summands indexed by $j=0,\ldots,p+1$, with partitions $(2^j,1^{3p+1-2j})$. Symplectic contraction maps surjectively to the corresponding tensor product indexed by $j=0,\ldots,p$. Its kernel is the remaining Cartan summand $j=p+1$.

The actual map to this component is nonzero. Take $a=x_1\cdots x_{2p}$ and $\delta_0=y_{p+2}\cdots y_m$. Their product is a nonzero scalar multiple of $L^{p-1}z_0$, where

$$
z_0=x_1\cdots x_{p+1}y_{2p+1}\cdots y_m
$$

is primitive. Thus the map is the Cartan projection up to a nonzero scalar.

The Cartan projection of two nonzero vectors is nonzero. Here is the needed argument. Take highest-weight functionals in the two dual representations; their product lies in the dual Cartan component. For each nonzero vector, its matrix coefficient on $\mathrm{GL}(V)$ is a nonzero regular function, by irreducibility. The product of these two functions is nonzero because $\mathrm{GL}(V)$ is irreducible. Some translate of the dual Cartan functional therefore evaluates nontrivially on the tensor product. This proves (13). The multiplicity-one Cartan component used here is the standard construction in [Goodman, Proposition 16.7](https://sites.math.rutgers.edu/~goodman/pub/hklect.pdf); the nonvanishing argument has been supplied explicitly.

## Even-Gram free equation

Take

$$
\gamma=\delta_{p+6}\in
\Lambda^{p+6}V\otimes\Lambda^{p-2}V^*.
\tag{15}
$$

Its product with every pure source $a$ is zero by $V$-degree, so the entire $z=R_\delta(a)$ is independent of $\gamma$. The component of $\delta z=0$ with total index $p+6$ is an actual affine equation in $\gamma$ with linear part $\gamma z_0$. By (13) and the complementary-coordinate argument, its rank is at least

$$
\mathcal S_p=
\binom{2p+4}{p-2}\binom{2p}{p-2}.
\tag{16}
$$

Let

$$
e_p=\binom{3p+5}{2p},\qquad
f_p=(N-1)+\frac{m(m+1)}2.
$$

The flag consisting of a line and a Lagrangian in its symplectic quotient has dimension $f_p$. Equivalently, it is a line contained in a Lagrangian of $W$. Local choices of complements add no parameters. The bad locus on $\delta_0\ne0$ has codimension at least

$$
\mathcal S_p-e_p-f_p+1.
\tag{17}
$$

The locus $\delta_0=0$ costs $\binom{3p+5}{p+1}$ conditions and can also be excluded uniformly over the flag. Indeed it is at least $\binom m3>f_p=(m^2+5m+2)/2$ in the stated range.

For $p\ge7$, (17) is positive. The scalar endpoint is

$$
\mathcal S_7=17153136>9657700+404=e_7+f_7.
$$

The propagation is the same as above:

$$
\frac{\mathcal S_{p+1}}{\mathcal S_p}
=\frac{(2p+6)(2p+5)}{(p-1)(p+7)}
\frac{(2p+2)(2p+1)}{(p-1)(p+3)}
>\left(\frac72\right)^2,
$$

whereas $e_{p+1}/e_p<12$ and $f_{p+1}/f_p<12$. This proves (3).

## Consequence

The large actual rank cone constructed on pure Lagrangian sources is not realized inside the relevant Gram radical for generic actual coefficients. The common coefficient matters twice: its lowest component makes the output nonzero for every source, and its independent higher component imposes an affine cycle equation of rank larger than the whole source and carrier parameter cost.

These are source-stratum exclusions. They do not prove that every remaining even-Gram radical or secondary source is Lagrangian-supported, and do not establish the general RC statement.
