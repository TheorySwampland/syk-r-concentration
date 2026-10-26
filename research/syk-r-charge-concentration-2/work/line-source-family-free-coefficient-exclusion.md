# Line source family exclusion

Date: 2026-10-27. Author: Lacia research team. Status: a general actual-coefficient incidence theorem and two enlarged source-family consequences, awaiting independent review. The unit entry was reread in full and the Markdown style skill was applied. No finite exterior instance, enumeration, numerical rank computation, or independent review was used.

The [common isotropic factor theorem](common-isotropic-factor-exclusion.md) uses the actual free coefficient block of a line-factored source. That block does not require the additional common isotropic factor. Once the forced source is quotiented out, it excludes every sufficiently small proper projective source family. This note makes that principle explicit and applies it to exponential border length and to complete Lagrangian residual modules, including sums of different Lefschetz heights.

## General criterion

Work over $\mathbb C$. Put

$$
q=2p+5,\qquad p\ge5,\qquad
N=6p+12,\qquad \dim W=N,
\qquad H_0=X^p,
\tag{1}
$$

where $X$ is a fixed nondegenerate symplectic two-form. Write

$$
\mathcal K_{H,\eta}
=\ker\bigl(\eta H^{-1}\eta:
\Lambda^{2p+1}W\longrightarrow\Lambda^{4p+11}W\bigr).
\tag{2}
$$

The inverse in (2) refers to the middle multiplication map, which is an isomorphism at $H_0$. For every actual coefficient, $HW\subseteq\mathcal K_{H,\eta}$.

For a line $\ell=\mathbb Cx$, let

$$
U_\ell=\ell^\perp/\ell,
\qquad M=\dim U_\ell=6p+10,
\qquad m=M/2=3p+5,
\tag{3}
$$

with induced symplectic form $L_\ell$. The even source quotient and its canonical representative space are

$$
\mathcal A_\ell
=\Lambda^{2p}U_\ell/\mathbb C L_\ell^p,
\qquad
\mathcal A_\ell^\circ
=\bigoplus_{t=1}^pL_\ell^{p-t}P_{U_\ell}^{2t}.
\tag{4}
$$

Lefschetz decomposition identifies these spaces canonically. They form vector bundles over $\mathbb P(W)$. Given $[a]\in\mathbb P(\mathcal A_\ell)$, write $a^\circ$ for its representative in (4), defined up to scale. The associated actual source is $c=xa^\circ$.

Let $Z$ be any closed subvariety of the relative projective bundle $\mathbb P(\mathcal A)$, and put

$$
D=\dim Z,\qquad
R_p=\binom{4p+4}{2p+4},\qquad
C_p=\frac{19}{24}\binom{2p-1}{p-1}-N+2.
\tag{5}
$$

Here $D$ includes the line parameter. The established shifted-row estimate gives $C_p>0$ for $p\ge5$.

**Source-family theorem.** The full actual coefficient locus admitting a point $(\ell,[a])\in Z$ with

$$
xa^\circ\in\mathcal K_{H_0,\eta}
\tag{6}
$$

has codimension at least

$$
\boxed{\min\{C_p,\ R_p-D\}.}
\tag{7}
$$

In particular, $D<R_p$ gives one nonempty coefficient open excluding every source in $Z$. At $H_0$, the same conclusion holds for every forced translation $xa^\circ+\lambda H_0x$: membership in the secondary kernel is independent of $\lambda$.

The canonical actual family $\{[xa^\circ]:(\ell,[a])\in Z\}$ is proper. Consequently the exclusion promotes to a nonempty open of full actual pairs $(H,\eta)$, with $X$ and this canonical source family fixed in advance. Bound (7) is asserted only at $H_0$.

## Two actual coefficient branches

Fix a local Darboux splitting

$$
W=U\oplus\mathbb Cx\oplus\mathbb Cy,
\qquad X=L+xy,
\qquad
\eta=\beta+x\alpha+y\delta+xy\varepsilon,
\tag{8}
$$

where $\deg\beta=2p+5$, $\deg\alpha=\deg\delta=2p+4$, and $\deg\varepsilon=2p+3$. For $c=xa^\circ$, put $d=H_0^{-1}(\eta c)$. The product $\eta c$ is independent of $\alpha$ and $\varepsilon$, so the entire actual output $d$ is independent of those two blocks.

Write $d=z+xu+yv+xyw$. The components of $H_0d=\eta c$ without $x$ imply

$$
L^pz=0,\qquad L^pv=0.
\tag{9}
$$

The map $L^p$ is injective in the degree $2p+5$ of $v$, hence $v=0$. Its kernel in degree $2p+6$ is $P_U^{2p+6}$. Therefore

$$
d=z+xu+xyw,\qquad
z=-p^{-1}R_\delta(a^\circ)\in P_U^{2p+6},
\tag{10}
$$

with the primitive row normalization

$$
L^{p-1}R_\delta(a^\circ)
=\Pi_{L^{p-1}P_U^{2p+6}}(\delta a^\circ).
\tag{11}
$$

In particular, $z$ depends on $a^\circ$ and $\delta$, and does not change upon adding a multiple of $L^p$ to the source representative.

The zero-output branch is controlled before using any free equation. If $z=0$, then $d$ is divisible by $x$, so cancellation of this displayed factor in $H_0d=\eta c$ gives, on $W/\ell$,

$$
\bar\eta a^\circ\in\bar H_0\Lambda^{2p+5}(W/\ell).
\tag{12}
$$

Since $a^\circ$ is a nonzero class modulo $\mathbb C\bar H_0$, this violates the simultaneous shifted-row injection from the [line-output theorem](shifted-odd-row-factor-exclusion.md#uniformity-over-every-line). Its fixed-line bad coefficient codimension is strictly greater than

$$
\frac{19}{24}\binom{2p-1}{p-1}+1.
\tag{13}
$$

Subtracting $N-1$ for the moving line bounds the entire zero-output branch by codimension strictly greater than $C_p$. This argument uses the shifted row itself; the additional lower-gap condition used in the full line-output theorem is unnecessary because the source already contains $x$.

For the nonzero-output branch, the $x$ component of the actual equation $\eta d=0$ is

$$
\alpha z-\beta u=0.
\tag{14}
$$

After fixing the source and $(\beta,\delta,\varepsilon)$, this is an affine equation in the actual free block $\alpha$. All terms on its right side are retained. The same coefficient $\eta$ occurs in both multiplications defining (2).

For every nonzero $z\in\Lambda^{2p+6}U$, actual exterior multiplication satisfies

$$
\operatorname{rank}\bigl(
\Lambda^{2p+4}U\longrightarrow\Lambda^{4p+10}U,
\ \alpha\longmapsto\alpha z\bigr)
\ge R_p.
\tag{15}
$$

To prove this, choose a nonzero coordinate of $z$ on a $(2p+6)$-dimensional coordinate subspace $A$, and let $B$ be its coordinate complement. Restrict $\alpha$ to $\Lambda^{2p+4}B$ and project the product to full $A$-degree. This gives a nonzero scalar times the injective tensor product with the volume of $A$. Since $\dim B=4p+4$, the restricted rank is $R_p$.

Thus, for each fixed source, every nonzero-output coefficient fiber has codimension at least $R_p$: (14) either has no solution or imposes at least that many independent affine conditions. Allowing all sources in $Z$ costs $D$ dimensions. The nonzero branch has codimension at least $R_p-D$, while the zero branch has the independent bound from (13). Their union proves (7). No radical-fiber parameter is added: $Z$ already parametrizes every possible projective source.

## Proper representative and full coefficient promotion

The map

$$
\ell\otimes\mathcal A_\ell^\circ
\longrightarrow\Lambda^{2p+1}W,
\qquad x\otimes a^\circ\longmapsto xa^\circ
\tag{16}
$$

is a well-defined injective bundle map. Lifts of a quotient vector from $U_\ell$ to $\ell^\perp$ differ by $x$, which vanishes after wedging by $x$. The fixed symplectic Lefschetz decomposition in (4) supplies the representative without choosing a Darboux partner.

No nonzero source in (16) is forced at $H_0$. Indeed, if $xa^\circ=H_0v$, then $H_0(xv)=0$. Multiplication by $X^p$ is injective in degree two, so $xv=0$ and $v$ is proportional to $x$. The resulting $a^\circ$ is proportional to $L^p$, contrary to (4).

Since $Z$ is closed in a projective bundle over the projective line parameter space, its image under the projectivization of (16) is a closed projective family of actual sources. On the middle-isomorphism open for full $H$, the equation

$$
\eta H^{-1}(\eta c)=0
\tag{17}
$$

defines a closed incidence with that fixed source family. Its coefficient projection is closed and misses a point at $H_0$ by the theorem. Its complement is therefore a nonempty full-pair open.

For general $H$, this conclusion concerns the fixed canonical representatives in (16), and also their translates by the current forced subspace $HW$. It does not identify a discarded $H_0x$ term with a current $Hx$ boundary.

## Exponential decomposable border length

For a fixed line, consider all projective source classes represented by

$$
L^{p-j}u,
\qquad 1\le j\le p,
\qquad u\in\Lambda^{2j}U\text{ nonzero and decomposable}.
\tag{18}
$$

Their images in $\mathbb P(\mathcal A_\ell)$ are well-defined. If $L^{p-j}u$ were proportional to $L^p$, Lefschetz injectivity would make $u$ proportional to $L^j$. A nonzero decomposable positive-degree form has a nonzero linear annihilator, whereas $L^j$ has none for $j\le p<m$. Thus no point of (18) is lost in the quotient.

Let $Z_r^{\mathrm{dec}}$ be the closed relative projective family of border sums of at most $r$ terms (18), allowing different heights. It is the closure inside $\mathbb P(\mathcal A)$, so both coefficient cancellations and moving-line limits are included. The affine cone of decomposable $2j$-forms has dimension

$$
2j(M-2j)+1
\le d_p:=2p(4p+10)+1
=8p^2+20p+1.
\tag{19}
$$

The expression increases for $1\le j\le p$, since $2p<M/2$. The affine sum map and closure cannot increase dimension, giving

$$
\dim Z_r^{\mathrm{dec}}\le N+rd_p-2.
\tag{20}
$$

Define

$$
\boxed{
T_p^{\mathrm{dec}}
=\left\lfloor\frac{R_p-N+1}{8p^2+20p+1}\right\rfloor.
}
\tag{21}
$$

**Border-length consequence.** For every $p\ge5$, generic actual $\eta$ at $H_0$ excludes every nonzero line-source class of the form (18) having border length at most $T_p^{\mathrm{dec}}$. The same conclusion holds simultaneously for all smaller lengths. The coefficient codimension at length $r$ is at least

$$
\min\{C_p,\ R_p-N-rd_p+2\}.
\tag{22}
$$

Full $(H,\eta)$ promotion holds for the canonical representatives from (4). At $H_0$, every representative obtained by adding $H_0x$ is covered as well.

The cutoff is positive for $p\ge5$, for example by unimodality $R_p\ge\binom{4p+4}{4}>N+d_p$. Stirling's formula gives

$$
T_p^{\mathrm{dec}}
\sim\sqrt{\frac2\pi}\,\frac{16^p}{p^{5/2}}.
\tag{23}
$$

This is an exponential complexity obstruction for sources in the actual secondary kernel. The earlier [bounded-sum theorem](source-factor-sum-exclusion.md) excludes conormal zeros at a quadratic length scale under a weaker equation. The present assertion uses the full secondary equation and is not an exponential-length assertion for arbitrary conormal zeros.

## Complete Lagrangian residual module

Fix a Lagrangian $V\subset U_\ell$ and consider the whole source space

$$
\boxed{
\mathcal M_V
=\bigoplus_{t=1}^pL_\ell^{p-t}\Lambda^{2t}V
\subset\mathcal A_\ell^\circ.
}
\tag{24}
$$

Every pure $V$ form is primitive. The summands in (24) have different Lefschetz heights and are linearly independent. Therefore

$$
F_p:=\dim\mathcal M_V
=\sum_{t=1}^p\binom{3p+5}{2t}
\le2^{3p+4}-1.
\tag{25}
$$

The Lagrangian parameter costs

$$
g_p=\frac{(3p+5)(3p+6)}2.
\tag{26}
$$

Let $Z_r^{\mathrm{Lag}}$ be the closed relative family of border sums of at most $r$ members of these modules, with the Lagrangian allowed to differ between terms but with the same source line. The projective module bundle has fiber dimension $F_p-1$, so

$$
\dim Z_r^{\mathrm{Lag}}
\le N+r(F_p+g_p)-2.
\tag{27}
$$

Set

$$
\boxed{
T_p^{\mathrm{Lag}}
=\left\lfloor\frac{R_p-N+1}{F_p+g_p}\right\rfloor.
}
\tag{28}
$$

**Lagrangian-module consequence.** For every $p\ge8$, generic actual $\eta$ at $H_0$ excludes every nonzero source in $Z_r^{\mathrm{Lag}}$ whenever $r\le T_p^{\mathrm{Lag}}$. These literal canonical source families also admit full $(H,\eta)$ promotion with $X$ fixed. The coefficient codimension at $H_0$ is at least

$$
\min\{C_p,\ R_p-N-r(F_p+g_p)+2\}.
\tag{29}
$$

In particular, the theorem covers the whole module (24), simultaneously for every line and Lagrangian, without any extra common factor and without a fixed-height restriction.

For completeness, the cutoff in (28) is at least two throughout this range. Put $B_p=2^{3p+4}$. The elementary central-binomial bound from the common-factor note gives

$$
R_p>\frac{2^{4p+3}}{4p+5}>3B_p
\qquad(p\ge8).
\tag{30}
$$

The second inequality is equivalent to $2^{p-1}>3(4p+5)$; it holds at the scalar endpoint $p=8$ and propagates by doubling. Moreover

$$
2g_p+N-1=9p^2+39p+41<B_p
\qquad(p\ge8),
\tag{31}
$$

as follows at the same scalar endpoint and then from the successive ratios: the positive quadratic grows by less than two, while $B_p$ grows by eight. Equations (25), (30), and (31) imply $R_p>2(F_p+g_p)+N-1$.

The asymptotic scale is larger than a fixed number of modules:

$$
F_p\sim2^{3p+4},\qquad
\boxed{T_p^{\mathrm{Lag}}\sim\frac{2^p}{\sqrt{2\pi p}}.}
\tag{32}
$$

The first relation follows from the elementary binomial tail estimate, since the cutoff $2p$ is asymptotically $2/3$ of $3p+5$, above its midpoint. Combining it with the central-binomial asymptotic for $R_p$ gives the second.

The absence of an additional common factor is literal. Choose $1\le t\le p$, a $2(p+1)$-dimensional subspace of $V$, and a symplectic two-form $\Omega$ on that subspace. Then

$$
a=L^{p-t}\Omega^t\in\mathcal M_V
\tag{33}
$$

has no nonzero linear annihilator in $U$. Indeed, multiplication by $L^{p-t}$ is injective in degree $2t+1$, and multiplication by $\Omega^t$ is injective on degree-one vectors because $t\le p$. Components outside the support of $\Omega$ remain independent as well. Thus the actual source $xa$ has exactly the displayed line $\ell$ as its linear annihilator. The source module in (24) therefore contains forms outside the additional common-blade hypothesis of the earlier theorem.

## Scope

The general criterion retains one actual coefficient, charges the entire zero-output branch through the uniform shifted row, and charges every nonzero-output fiber through the free affine equation. It supplies exponentially large border-length exclusions and complete Lagrangian residual modules with only one common source line. Border limits are included by using closed families in the source quotient, and canonical representatives make the full-coefficient promotion proper.

The remaining line-factored sources can have complexity above these thresholds. Sources with no common line require a different free-coefficient construction; this note does not extend (14) to them. It also does not derive any of these source geometries from small dual-Gram rank. Full secondary-kernel minimality and R-charge concentration remain open.
