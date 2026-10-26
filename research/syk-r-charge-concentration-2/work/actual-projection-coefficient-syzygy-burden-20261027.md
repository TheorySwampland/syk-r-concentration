# Coefficient transport forces extra raw syzygy

Date: 2026-10-27. Author: Lacia research team.

Status: a quantitative constraint on the actual raw projected quadratic module at generic coefficients, awaiting independent review. Low multiplier rank forces exponentially many high linear syzygies on which the principal coefficient acts nontrivially. The distinguished top class is killed by that coefficient, so it cannot describe the entire high strand in this range. This is a constraint on the raw image, not a lower bound for the multiplier rank or a proof that the distinguished class becomes a boundary after saturation.

The [unit entry](../ENTRY.md) was read in full. The Markdown style skill was applied. No finite exterior instance, enumeration, or numerical rank calculation is used. The argument keeps the actual principal projection and its coefficient family. It does not assume flatness of its image or cokernel along arbitrary deformations.

## Statement

Let $q\ge5$ be odd, put $n=3q-2$, and set

$$
E=\Lambda R,\qquad S=\operatorname{Sym}(R^*),\qquad
\dim R=n,\qquad a=2q-2.
$$

There is a nonempty open subset of the balanced coefficient locus such that the following holds simultaneously for every $0\ne b\in H_\gamma^{q+1}$. Write

$$
r=\rho(b),\qquad
\widehat B=bH_\gamma^q\subset E_{2q+1},
\qquad
P=b\mathscr K_\gamma\subset S\otimes\widehat B,
$$

where $\mathscr K_\gamma$ is the full balanced polynomial kernel and the projection is literal multiplication by $b$. Put

$$
k=\dim P_2,\qquad
N=r\binom{n+1}{2},\qquad
g=k(N-k),\qquad
R_q^{\mathrm{coef}}=\binom{2q-2}{q}.
\tag{1}
$$

The coefficient $\gamma\in\Lambda^qR$ acts by contraction on the linear Koszul strand. Then

$$
\boxed{
\operatorname{rank}\left[
\gamma:\operatorname{Tor}_a^S(P,\mathbb C)_{a+2}
\longrightarrow
\operatorname{Tor}_{a-q}^S(P,\mathbb C)_{a-q+2}
\right]
\ge\max\{0,R_q^{\mathrm{coef}}-g\}.
}
\tag{2}
$$

The target is $\operatorname{Tor}_{q-2}^S(P,\mathbb C)_q$. Since the distinguished nonzero class $\zeta_b^{\mathrm{raw}}$ is killed by $\gamma$, it follows that

$$
\boxed{
\beta_{2q-2,2q}(P)
\ge1+\max\{0,R_q^{\mathrm{coef}}-g\},
\qquad
\beta_{q-2,q}(P)\ge\max\{0,R_q^{\mathrm{coef}}-g\}.
}
\tag{3}
$$

In particular, throughout $r\le q^2-9$ one has

$$
g\le\frac{N^2}{4}\le\frac{81}{16}q^8.
\tag{4}
$$

For all sufficiently large odd $q$, and in particular for every odd $q\ge65$, the right side of (2) is positive. Thus in this range the actual principal coefficient does not annihilate the whole top linear-strand space, even though it annihilates the distinguished class.

## Actual distinguished class and its relation

The [distinguished Betti theorem](actual-distinguished-betti-obstruction-20261027.md#actual-source-and-raw-image) gives a nonzero raw cycle

$$
z_b\in\Lambda^aR^*\otimes P_2,
\qquad
z_b(u)(x)=b\,\kappa_x(u),
\qquad
\kappa_x(u)=x\Gamma^{-1}(xu),
\tag{5}
$$

where $\Gamma=\gamma\wedge:E_{q-1}\xrightarrow{\sim}E_{2q-1}$. Its class is $\zeta_b^{\mathrm{raw}}$. The raw module is generated in degree two and has $P_1=0$, so the linear-strand group is literally its cycle space:

$$
\operatorname{Tor}_i^S(P,\mathbb C)_{i+2}
=\ker\left[
\Lambda^iR^*\otimes P_2
\xrightarrow{d_{\mathrm{Kos}}}
\Lambda^{i-1}R^*\otimes P_3
\right].
\tag{6}
$$

Contraction by a vector in $R$ anticommutes with $d_{\mathrm{Kos}}$, and therefore gives the exterior action used in (2). The coefficient relation of the source principal resolution gives

$$
\gamma\zeta_b^{\mathrm{raw}}=0.
\tag{7}
$$

Here is the exact rank of all degree-$q$ relations of this distinguished class. Let

$$
W_b=E_{q-3}b\subset H_\gamma^{2q-2}
$$

and let $V_b\subset\operatorname{Ann}(\gamma)^q$ be the literal coefficient span of all actual factor polynomials

$$
x\longmapsto\kappa_x(w),\qquad w\in W_b.
\tag{8}
$$

The raw representatives in (8), including their vector factor, are retained. For $c\in E_j$, $0\le j\le a$, contraction of (5) gives

$$
c\zeta_b^{\mathrm{raw}}=0
\quad\Longleftrightarrow\quad
b\kappa_x(Dc)=0
\quad\text{for all }D\in E_{a-j},\ x\in R.
$$

Pair with $F\in E_{q-3}$. Symmetry of the actual quadratic factor and perfect top pairing give, up to the fixed exterior sign,

$$
\operatorname{top}\bigl(Fb\kappa_x(Dc)\bigr)
=\operatorname{top}\bigl(Dc\kappa_x(Fb)\bigr).
$$

Varying $D$ therefore proves

$$
\boxed{
\operatorname{Ann}_E(\zeta_b^{\mathrm{raw}})^j
=\operatorname{Ann}_E(V_b)^j
\qquad(0\le j\le a).
}
\tag{9}
$$

In particular (7) holds because every element of $V_b$ is a literal $\gamma$-cycle. The space $V_b$ is nonzero: the nonzero raw cycle (5), the same symmetry, and top pairing detect a nonzero factor in (8).

Choose $0\ne v\in V_b\subset E_q$. Literal multiplication by $v$ on $E_q$ has rank at least $\binom{n-q}{q}$. Indeed, choose a nonzero coefficient of $v$ on a $q$-set $I$, use the degree-$q$ monomials supported outside $I$ as columns, and use their unions with $I$ as rows. The resulting square minor is diagonal with nonzero diagonal entries. Hence the map

$$
\theta_b:E_q\longrightarrow
\operatorname{Tor}_{a-q}^S(P,\mathbb C)_{a-q+2},
\qquad c\longmapsto c\zeta_b^{\mathrm{raw}}
\tag{10}
$$

satisfies

$$
\boxed{
\operatorname{rank}\theta_b
=\operatorname{codim}_{E_q}\operatorname{Ann}_E(V_b)^q
\ge\binom{n-q}{q}=R_q^{\mathrm{coef}}.
}
\tag{11}
$$

No assertion that the degree-$q$ annihilator in (9) is only $\mathbb C\gamma$ is needed.

## Simultaneous coefficient lifting

Work over the balanced coefficient open, where the relevant exterior cohomology spaces are vector bundles. Consider the finite-type algebraic family of pairs $(\gamma,b)$ with $b\ne0$. The literal product $bH_\gamma^q$ and the quadratic projection (5) are algebraic; the only inverse used is the invertible balanced map $\Gamma$.

Stratify this family into finitely many smooth locally closed pieces on which $r$ and $k$ are constant. Thus $\widehat B$ and $P_2$ are vector subbundles on each piece. A piece whose coefficient image is not dense is removed by deleting that image closure from coefficient space. For each remaining piece, generic smoothness gives a nonempty coefficient open over which its projection is smooth. One may justify the base-open statement directly: its generic fiber is regular, hence smooth over its characteristic-zero function field by [Stacks Project, Lemma 33.25.8](https://stacks.math.columbia.edu/tag/0B8X), and the nonsmooth locus has constructible image avoiding the generic coefficient point.

Intersecting these finitely many coefficient opens gives one open with the following simultaneous property: every pair above it lies on a stratum $Y$ for which

$$
d\operatorname{pr}_{(\gamma,b)}:T_{(\gamma,b)}Y\twoheadrightarrow E_q
\tag{12}
$$

is surjective. The same smooth projection permits lifting arbitrary Artinian coefficient deformations within this stratum by [the infinitesimal lifting criterion](https://stacks.math.columbia.edu/tag/02H6). We use only its tangent consequence (12); we do not assume that the full raw image is flat in every lifted direction.

The [principal deformation theorem](actual-principal-deformation-rigidity-20261027.md) identifies $E_q/\mathbb C\gamma$ with all graded first-order deformations of $\mathscr K_\gamma$. Thus (12) tests all ambient graded kernel directions. The affine scaling direction in $E_q$ is harmless, since it belongs to the kernel of (10).

## Keeping the quadratic image fixed

Fix a pair on such a stratum and trivialize the rank-$r$ bundle $\widehat B$ near that point. Since the raw image is generated in degree two, its embedded module is determined by the subspace

$$
P_2\subset S_2\otimes\mathbb C^r.
$$

This gives a regular classifying map

$$
G:Y\longrightarrow\operatorname{Gr}(k,N),
\qquad \dim\operatorname{Gr}(k,N)=g=k(N-k).
\tag{13}
$$

Set

$$
\Xi=d\operatorname{pr}(\ker dG)\subset E_q.
$$

Surjectivity in (12) and elementary linear algebra imply

$$
\boxed{\operatorname{codim}_{E_q}\Xi\le g.}
\tag{14}
$$

For a tangent vector in $\ker dG$, the rank-$k$ quadratic subspace is constant over the dual numbers in the chosen target frame. Because $P$ is generated by that subspace, the entire embedded module $P$ is then constant to first order. In particular its image and cokernel are flat in these selected directions. This conclusion is a consequence of $dG=0$, rather than an assumption about arbitrary pair deformations.

The tensor (5) varies regularly along the actual family. Along one of these selected directions, both $P_2$ and its Koszul differential are fixed. Therefore its derivative $\dot\zeta$ is an element of the fixed cycle space

$$
\mathcal T_b=\operatorname{Tor}_a^S(P,\mathbb C)_{a+2}.
$$

Differentiate the actual coefficient relation (7). If the coefficient derivative is $\xi\in\Xi$, the result is

$$
\xi\zeta_b^{\mathrm{raw}}+\gamma\dot\zeta=0.
$$

Consequently

$$
\boxed{\theta_b(\Xi)\subseteq\gamma\mathcal T_b.}
\tag{15}
$$

There is no need to assume flatness or constancy of the Betti groups on the whole stratum: in the selected first-order direction the quadratic subspace, the module it generates, and the cycle complex in (6) are all constant.

Combining (11), (14), and (15) yields

$$
\dim\gamma\mathcal T_b
\ge\operatorname{rank}\theta_b-g
\ge R_q^{\mathrm{coef}}-g,
$$

which proves (2). The nonzero class (7) belongs to the kernel of this $\gamma$ action, so rank-nullity proves (3). The stronger pair-dependent lower bound $\operatorname{rank}\theta_b-g$ can be retained whenever the literal space (8) gives more information than the uniform minor estimate.

## Uniform low-rank consequence

If $r\le q^2-9$, then

$$
N=r\frac{(3q-2)(3q-1)}2
\le\frac92q^4,
$$

proving (4). Also

$$
R_q^{\mathrm{coef}}
=\binom{2q-2}{q-2}
\ge\left(\frac{2q-2}{q-2}\right)^{q-2}
>2^{q-2}.
\tag{16}
$$

Thus the exact lower bound in (2) is at least

$$
\binom{2q-2}{q}-\frac{81}{16}q^8,
\tag{17}
$$

which is positive eventually and grows exponentially. For an explicit elementary threshold, the ratio $2^{q-2}/q^8$ increases for integers $q\ge64$, since $(1+1/q)^8<2$. At $q=64$ this ratio is $2^{14}>81/16$. Therefore every odd $q\ge65$ satisfies the stated positivity. These are symbolic bounds for the full family, not finite exterior-instance calculations.

It follows that a low-rank survivor in this interval must have many additional top linear syzygies beyond $\zeta_b^{\mathrm{raw}}$, and the principal coefficient must act nontrivially on them. In particular, the tempting strengthening

$$
\gamma\operatorname{Tor}_{2q-2}^S(P,\mathbb C)_{2q}=0
$$

is incompatible with such a generic low-rank survivor in the displayed range.

## Scope

The finite quadratic presentation of $P$ has polynomial parameter cost $g$, while the marked distinguished Betti class can carry exponentially many parameters. The proof measures that cost through the nonzero $\gamma$ action in (2); it does not silently regard the marked class as determined by the unmarked module.

The extra syzygies in (3) may exist. No upper bound ruling them out has been proved for the actual raw image. In particular the argument does not recover $\gamma$ uniquely from $P$, force $\rho(b)$ above the low-rank interval, constrain the degree-one Plücker vertex torsion by itself, or construct the linear boundary that kills the distinguished class in the saturated or full contraction module. It supplies a quantitative principal-family constraint that any such low-rank image must satisfy.
