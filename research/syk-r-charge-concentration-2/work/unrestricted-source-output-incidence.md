# Unrestricted source output incidence

Date: 2026-10-27. Author: Lacia research team. Status: a general first-equation coefficient-incidence theorem and output-complexity consequences, awaiting independent review. The unit entry was reread in full and the Markdown style skill was applied. No finite exterior instance, enumeration, or numerical rank computation was used.

The previous free-coefficient arguments restricted the source geometry so that one actual coefficient block remained unused by the first multiplication. A different incidence argument absorbs the entire source space through the ordinary exterior tensor rank strata. It then excludes a prescribed output family, without assuming any factor, carrier, or ideal for the source.

## General output criterion

Work over $\mathbb C$. Let $q\ge5$ be odd, let

$$
N=3q-3,\qquad \dim W=N,\qquad E=\Lambda W,
\tag{1}
$$

and fix any even form $H\in E^{q-5}$ whose middle multiplication map

$$
H:E^{q+1}\xrightarrow{\sim}E^{2q-4}
\tag{2}
$$

is an isomorphism. Set

$$
B=\dim E^{q-4},\qquad C=\dim E^q,\qquad A=\dim E^{2q-4}=\dim E^{q+1},
\qquad \lambda_q=\frac BC+\frac BA,
\qquad R_q=\binom{2q+1}{q}.
\tag{3}
$$

One has $\lambda_q<1/8$. Indeed,

$$
\frac BC
=\frac{q(q-1)(q-2)(q-3)}{(2q-2)(2q-1)(2q)(2q+1)}<\frac1{16},
\qquad
\frac BA=\frac BC\frac{q+1}{2q-3}<\frac1{16}.
\tag{4}
$$

Let $Z\subset\mathbb P(E^{q+1})$ be any closed projective output family, with $D=\dim Z$.

**Output-incidence theorem.** The actual coefficient locus admitting nonzero forms $c,d$ with

$$
\eta c=Hd,\qquad [d]\in Z,
\tag{5}
$$

has codimension at least

$$
\boxed{(1-\lambda_q)R_q-D>\frac78R_q-D.}
\tag{6}
$$

In particular, if $D<7R_q/8$, generic actual $\eta$ satisfies

$$
\boxed{H^{-1}(\eta E^{q-4})\cap\widehat Z=\{0\},}
\tag{7}
$$

where $\widehat Z$ is the affine cone. This assertion controls every source $c\in E^{q-4}$ at once. The same coefficient $\eta$ appears in the actual first equation; no independent copy is introduced.

The theorem holds for every fixed $H$ satisfying (2). It also holds with the same codimension bound in the full joint coefficient space of such $(H,\eta)$. It does not assert one coefficient $\eta$ that works simultaneously for all $H$.

## Absorbing the source parameter

Consider the full exterior multiplication tensor

$$
E^q\otimes E^{q-4}\longrightarrow E^{2q-4}.
\tag{8}
$$

All three slots are irreducible under the general linear group. After normalizing the source Gram operator to the identity, the coefficient and target Gram operators are respectively $(B/C)I$ and $(B/A)I$. The established three-slot rank-stratum estimate therefore gives

$$
\dim S_r\le\lambda_q r
\tag{9}
$$

for every smooth affine source stratum $S_r$ on which $\eta\mapsto\eta c$ has rank $r$. To recall its content, differentiate a local coefficient-kernel section along the source stratum and project to the tangent, coefficient-kernel, and target-cokernel slots. Their product annihilates the tensor. The three commuting projection traces yield (9). This is the ordinary exterior tensor argument used in the [coefficient-shift exclusion](secondary-gauge-saturation-exclusion.md), now applied before introducing an output family.

Every nonzero source slice has rank at least $R_q$. Choose a nonzero coordinate of $c$ on a $(q-4)$-dimensional coordinate space and restrict the coefficient to its complement, which has dimension $2q+1$. Projection of the product to full degree on the chosen source coordinate is injective on $E^q$ of that complement. Thus

$$
r\ge R_q.
\tag{10}
$$

For a fixed projective source $[c]\in\mathbb P(S_r)$, choose a local representative. Requiring its coefficient image to lie in $H\widehat Z$ allows at most $D+1$ dimensions of that image. Consequently the coefficient fiber has dimension at most

$$
C-r+\min\{r,D+1\}\le C-r+D+1.
\tag{11}
$$

The projective source stratum costs at most $\lambda_qr-1$. Combining (9)--(11), the coefficient bad image on this stratum has codimension at least

$$
(1-\lambda_q)r-D\ge(1-\lambda_q)R_q-D.
\tag{12}
$$

Take the finite union of rank strata and their closures. This proves (6). The estimate includes the possible zero first output, since the cone contains zero; that branch also has the usual injection margin. Thus no extra source-kernel parameter is left uncounted.

For properness, one may impose the closed condition that $\eta c$ and $Hd$ span a line, allowing $\eta c=0$, in the product of the projective source space and $Z$. Its projection to the coefficient space is closed. The same projective incidence works over the middle-isomorphism open for $H$, and (12) holds uniformly on each $H$ fiber. This proves the joint assertion.

## Exterior border length of every output

Let $Z_r^{\mathrm{dec}}$ be the projective closure of sums of at most $r$ decomposable $(q+1)$-forms. The affine atom cone has dimension

$$
d_q=(q+1)(N-q-1)+1=(q+1)(2q-4)+1,
\tag{13}
$$

so

$$
\dim Z_r^{\mathrm{dec}}\le rd_q-1.
\tag{14}
$$

Define the conservative integer cutoff

$$
\boxed{
T_q^{\mathrm{dec}}
=\left\lfloor\frac{7\binom{2q+1}{q}}{8((q+1)(2q-4)+1)}\right\rfloor.
}
\tag{15}
$$

For every fixed middle-isomorphism $H$, generic actual $\eta$ has no nonzero first output $H^{-1}(\eta c)$ of exterior border length at most $T_q^{\mathrm{dec}}$, for any nonzero source $c$. This also holds for generic full pairs. Its scale is

$$
T_q^{\mathrm{dec}}=\Theta\!\left(\frac{4^q}{q^{5/2}}\right).
\tag{16}
$$

The restriction is on outputs, not on a chosen presentation of the source. In particular it applies to every possible secondary-kernel output, but it does not use the additional equation $\eta d=0$.

## Moving two-form output module

Write $q=2p+5$, $p\ge0$, and put

$$
n=N/2=3p+6.
$$

Choose any two-form $X\in\Lambda^2W$ and any ordinary $n$-plane $V\subset W$. Neither nondegeneracy of $X$ nor isotropy of $V$ is required. Define the degree-$(q+1)$ output module

$$
\boxed{
\mathcal D_{X,V}
=\sum_{j=0}^{p+3}X^{p+3-j}\Lambda^{2j}V
\subset E^{2p+6}.
}
\tag{17}
$$

The sum need not be direct. It allows arbitrary residual forms and mixtures of every displayed power. Such outputs can have full ordinary support and need not belong to a small covector ideal.

Let $Z^{\mathrm{mod}}$ be the projective closure of the union of these modules. Put

$$
f_p=\sum_{j=0}^{p+3}\binom{3p+6}{2j},
\qquad F_p=2^{3p+5},
\qquad f_p\le F_p.
\tag{18}
$$

The half-plane parameter costs $n^2$. Scaling $X$ does not change the module, since it only rescales its summands, so the two-form parameter costs $\binom N2-1$. Therefore

$$
D_p:=\dim Z^{\mathrm{mod}}
\le f_p+\binom N2+n^2-2
\le F_p+P_p,
\qquad P_p=27p^2+105p+100.
\tag{19}
$$

One can justify (19) by the rational map from the projective bundle with fibers $\bigoplus_j\Lambda^{2j}V$, with the appropriate powers of the tautological two-form line. Its domain has the stated dimension. Taking the closure of its image includes cancellations and degenerate two-form limits without increasing dimension. No constant-rank claim for the sum in (17) is needed.

**Moving-module consequence.** For every odd $q\ge5$, every fixed $H$ satisfying (2), and generic actual $\eta$,

$$
\boxed{
H^{-1}(\eta E^{q-4})\cap\mathcal D_{X,V}=0
\quad\text{for every two-form }X\text{ and every half-plane }V.
}
\tag{20}
$$

The same holds for generic full pairs. In fact the bad coefficient image has codimension greater than $13F_p/24$.

Here is a uniform scalar comparison. The coefficient slice bound is the central binomial

$$
R_q=\binom{4p+11}{2p+5}\ge\frac{2^{4p+11}}{4p+12},
$$

so

$$
\frac78R_q
\ge\frac{14\,2^p}{p+3}F_p
\ge\frac{14}{3}F_p.
\tag{21}
$$

The final ratio increases with $p$. Also $P_0/F_0=25/8$, and the positive quadratic $P_p$ increases by a factor less than eight while $F_p$ increases by eight. Hence

$$
P_p\le\frac{25}{8}F_p,
\qquad
\frac78R_q-D_p
\ge\left(\frac{14}{3}-1-\frac{25}{8}\right)F_p
=\frac{13}{24}F_p>0.
\tag{22}
$$

Equations (6), (19)--(22) prove (20), including the entire closed moving family.

## Border sum of output modules

Let $Z_r^{\mathrm{mod}}$ be the projective closure of sums of at most $r$ members of (17), allowing unrelated $X,V$ in the different summands. Put

$$
L_p=f_p+\binom N2+n^2-1.
\tag{23}
$$

The affine module-union cone has dimension at most $L_p$, so $\dim Z_r^{\mathrm{mod}}\le rL_p-1$. Consequently all lengths

$$
\boxed{
r\le T_p^{\mathrm{mod}}
:=\left\lfloor\frac{7\binom{4p+11}{2p+5}}{8L_p}\right\rfloor
}
\tag{24}
$$

are excluded for every actual first output on one generic coefficient open. The cutoff is positive by the preceding estimate. Since the even binomial cutoff in (18) is asymptotically above the midpoint,

$$
f_p\sim2^{3p+5},
\qquad
T_p^{\mathrm{mod}}
\sim\frac{56\,2^p}{\sqrt{2\pi p}}.
\tag{25}
$$

These are border sums of entire residual modules, rather than only decomposable outputs. Every source parameter remains unrestricted and has already been absorbed by (9).

## Scope

The theorem supplies an all-source bound for the first equation: every nonzero output avoids the stated proper families. It works for any fixed middle-isomorphism form and therefore does not depend on specializing that form to a symplectic power. It also charges zero first output in the same incidence calculation.

The output condition remains substantial. Arbitrary forms, including possible outputs of a large secondary kernel, can lie outside these complexity cutoffs. No implication from the actual second cycle equation to one of these output families is asserted. Full secondary-kernel minimality and R-charge concentration remain open.
