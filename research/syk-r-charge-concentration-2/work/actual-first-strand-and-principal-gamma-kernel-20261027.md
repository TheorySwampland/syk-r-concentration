# Actual first strand and the principal coefficient kernel

Date: 2026-10-27. Author: Lacia research team.

Status: exact first-strand and coefficient-action identifications for the actual contraction module, awaiting independent review. In the stated small-rank range, the principal coefficient maps the relevant high Koszul boundary space isomorphically onto the lower boundary space. Consequently every top Betti class killed by that coefficient has one unique literally coefficient-closed cycle representative. These classes are precisely degree-zero maps from the actual balanced kernel. Their parameter space consists of the actual constant-kernel column space, with at most $r$ additional noncycle directions. No upper bound for the coefficient's image on the raw top strand is proved.

The [unit entry](../ENTRY.md) was reread in full. The Markdown style skill was applied. No finite exterior instance, enumeration, or numerical rank calculation is used.

## Actual contraction module

Let $q\ge5$ be odd and put

$$
n=3q-2,\qquad t=q-3,\qquad p=2q+1,\qquad a=2q-2,
\qquad E=\Lambda R,\quad S=\operatorname{Sym}(R^*).
$$

Fix a balanced coefficient $\gamma\in E_q$, so

$$
\Gamma=\gamma\wedge:E_{q-1}\xrightarrow{\sim}E_{2q-1}.
\tag{1}
$$

Write $Q=E/(\gamma)$ and $H=\operatorname{Ann}(\gamma)/(\gamma)$. For a nonzero actual class $b\in H^{q+1}$ set

$$
J=\ker(E_t\xrightarrow{b}H^{2q-2}),\qquad
\widehat B=J^\perp=bH^q\subset E_p,\qquad r=\dim\widehat B.
$$

A fixed volume is understood in the orthogonal-complement notation. Consider the full polynomial contraction kernel

$$
M=M_J=\ker\bigl[S\otimes\widehat B
\xrightarrow{x\wedge}S(1)\otimes E_{p+1}\bigr].
\tag{2}
$$

The degree-zero piece of $M$ is zero, because a form of degree $p<n$ killed by every vector is zero. Let $d$ denote the ordinary polynomial Koszul differential, and let contraction by $\gamma$ on its exterior factor be denoted by the same symbol $\gamma$. The two operations commute up to the usual degree sign.

## Entire first linear strand

For $0\le i\le p-1$, there is a natural identification

$$
\boxed{
\operatorname{Tor}^S_i(M,\mathbb C)_{i+1}
\cong
\{c\in E_{p-1-i}:E_{i+1}c\subseteq\widehat B\}.
}
\tag{3}
$$

In particular, its degree-zero case is the familiar first exterior colon

$$
M_1\cong\{c\in E_{2q}:Rc\subseteq\widehat B\},
\qquad c\longmapsto(x\longmapsto xc).
\tag{4}
$$

To prove (3), first replace $\widehat B$ by all of $E_p$. Universal-vector Koszul exactness gives a minimal one-linear resolution of the resulting module, with term $S(-i-1)\otimes E_{p-1-i}$ in homological degree $i$. Its canonical linear-strand cycle associated with $c\in E_{p-1-i}$ sends $u\in E_i$ to the polynomial $xuc$.

The inclusion of (2) in that full module identifies the first linear strand with the cycles whose coefficients belong to $M_1$. There are no boundaries in this strand because $M_0=0$. Requiring $xuc\in\widehat B$ for every $x$ and $u$ is exactly the condition on the right of (3). This proves the formula for the actual embedded module, without a saturation or generation hypothesis.

Recall the literal multiplication minor: every nonzero $c\in E_d$ satisfies

$$
\dim(E_sc)\ge\binom{n-d}{s}.
\tag{5}
$$

Choose a nonzero coefficient on a coordinate $d$-set and use the degree-$s$ monomials in its complement as columns; projecting to the corresponding unions gives an invertible diagonal minor.

Assume from now on that

$$
r<R_q:=\binom{2q-3}{q}=\binom{2q-3}{q-3}.
\tag{6}
$$

Equations (3) and (5) then give

$$
\boxed{
\operatorname{Tor}^S_{q-1}(M,\mathbb C)_q=0,
\qquad
\operatorname{Tor}^S_{2q-1}(M,\mathbb C)_{2q}=0.
}
\tag{7}
$$

For the first vanishing the possible form $c$ has degree $q+1$, so its degree-$q$ image has dimension at least $R_q$. For the second it has degree one, so its degree-$2q$ image has dimension at least

$$
\binom{3q-3}{2q}=\binom{3q-3}{q-3}\ge R_q.
$$

## Isomorphism on the boundary space

Define the two Koszul boundary spaces

$$
\begin{aligned}
\mathcal D_{\mathrm{hi}}
&=d\bigl(\Lambda^{2q-1}R^*\otimes M_1\bigr)
\subset\Lambda^{2q-2}R^*\otimes M_2,\\
\mathcal D_{\mathrm{lo}}
&=d\bigl(\Lambda^{q-1}R^*\otimes M_1\bigr)
\subset\Lambda^{q-2}R^*\otimes M_2.
\end{aligned}
\tag{8}
$$

Both displayed differentials are injective by (7). Balancedness gives an isomorphism

$$
\gamma:\Lambda^{2q-1}R^*\xrightarrow{\sim}\Lambda^{q-1}R^*:
\tag{9}
$$

under the fixed-volume duality this is precisely the map (1), up to sign. Since contraction commutes with the Koszul differential up to sign, (8)--(9) prove

$$
\boxed{\gamma:\mathcal D_{\mathrm{hi}}\xrightarrow{\sim}\mathcal D_{\mathrm{lo}}.}
\tag{10}
$$

Thus a high raw cycle that becomes a nonzero boundary in $M$ has nonzero coefficient action as a literal cycle. The coefficient does not annihilate this source of additional raw syzygies. Its action transports the whole boundary space isomorphically.

## Unique closed representative

Put

$$
Z_i(M)=\ker\bigl[d:\Lambda^iR^*\otimes M_2
\longrightarrow\Lambda^{i-1}R^*\otimes M_3\bigr].
$$

Every element in

$$
\mathcal G_J=
\ker\left[
\gamma:\operatorname{Tor}^S_a(M,\mathbb C)_{a+2}
\longrightarrow\operatorname{Tor}^S_{a-q}(M,\mathbb C)_{a-q+2}
\right]
\tag{11}
$$

has a unique representative $z\in Z_a(M)$ satisfying $\gamma z=0$ literally. Indeed, start with any representative. Its coefficient action belongs to $\mathcal D_{\mathrm{lo}}$, so (10) supplies a unique $\beta\in\mathcal D_{\mathrm{hi}}$ with $\gamma\beta=\gamma z$. Then $z-\beta$ is the required representative. Two such representatives differ by a member of $\mathcal D_{\mathrm{hi}}$ killed by $\gamma$, which is zero by (10).

Consequently,

$$
\boxed{\mathcal G_J\cong Z_a(M)\cap\ker\gamma.}
\tag{12}
$$

The actual distinguished class $\zeta_b$ has the unique representative

$$
z_b(u)(x)=b\,x\Gamma^{-1}(xu).
\tag{13}
$$

It is a literal Koszul cycle and is literally killed by $\gamma$ by the [actual principal-source construction](actual-distinguished-betti-obstruction-20261027.md#actual-source-and-raw-image).

## Identification with the principal source

Let $\mathscr K_\gamma$ be the full balanced polynomial kernel. Its [complete resolution](balanced-kernel-resolution-and-jet-quotient.md#complete-linear-resolution) starts at the generator end with

$$
S(-3)\otimes Q^{a-1}
\longrightarrow S(-2)\otimes Q^a
\longrightarrow\mathscr K_\gamma\longrightarrow0,
\tag{14}
$$

where the first differential is multiplication by the universal vector. For every graded $S$-module $L$, there is a direct identification

$$
\boxed{
\operatorname{Hom}^0_S(\mathscr K_\gamma,L)
\cong Z_a(L)\cap\ker\gamma.
}
\tag{15}
$$

View a tensor on the right as a map $z:E_a\to L_2$. Literal annihilation by $\gamma$ says that it vanishes on $\gamma E_{a-q}$, so it descends to $Q^a$. Its Koszul-cycle equation is precisely the assertion that the resulting map $S(-2)\otimes Q^a\to L$ kills the relations in (14). It therefore induces a unique map $\mathscr K_\gamma\to L$. Conversely, applying a module map to the universal top cycle gives this tensor. The coefficients of that cycle span the quadratic generators, so the constructions are inverse.

Combining (12) and (15) gives the actual-source interpretation

$$
\boxed{\mathcal G_J\cong\operatorname{Hom}^0_S(\mathscr K_\gamma,M_J).}
\tag{16}
$$

For the raw module $P=b\mathscr K_\gamma$, one has $P_1=0$, so (15) already identifies the kernel of $\gamma$ on its top linear strand with $\operatorname{Hom}^0_S(\mathscr K_\gamma,P)$, without the small-rank hypothesis. Equation (16) needs (6) because it removes the boundary ambiguity in the larger module.

## Actual column parameter

The map space in (16) has an explicit exterior description. Define

$$
\mathcal C_J=
\{c\in Q^{q+1}:Jc=0\text{ in }Q^{2q-2}\}.
\tag{17}
$$

The condition permits $c$ to be a noncycle. Then

$$
\boxed{\operatorname{Hom}^0_S(\mathscr K_\gamma,M_J)\cong\mathcal C_J.}
\tag{18}
$$

Here is a derivation retaining the actual coefficient. Dualizing the first presentation (14), and using exterior top pairing, identifies

$$
(\mathscr K_\gamma^*)_d
=\{f\in S_{d+2}\otimes\operatorname{Ann}(\gamma)^q:xf=0\}.
\tag{19}
$$

The literal kernel in (19) is canonically the cohomological kernel $(\mathscr K_\gamma)_{d+2}$. To see this, lift any cohomological kernel vector to $f\in S_{d+2}\otimes\operatorname{Ann}(\gamma)^q$. Its vector product is $xf=\gamma c$ with $c\in S_{d+3}\otimes R$. Applying $x$ and using injectivity of $\gamma$ in exterior degree two gives $xc=0$. Universal-vector Koszul exactness gives $c=xh$, and adding the appropriately signed $\gamma h$ to $f$ makes it literally killed by $x$. This adjustment is unique because $x\gamma h=0$ forces the scalar polynomial $h=0$. The construction is $S$-linear. Therefore

$$
\mathscr K_\gamma^*\cong\mathscr K_\gamma(2).
\tag{20}
$$

The degree-zero identification sends $[u]\in Q^a$ to the literal polynomial $x\Gamma^{-1}(xu)$. Thus a map into $S\otimes\widehat B$ becomes a tensor in $\mathscr K_2\otimes\Lambda^tR^*$ with coefficients annihilating $J$. The condition that it land in $M_J$ becomes the ordinary Koszul-cycle equation for this tensor: multiplication by $x$ on $\widehat B$ is contraction by $x$ on its volume-dual $t$-forms. The complete linear resolution identifies these degree-$t$ cycles with

$$
Q^{a-t}=Q^{q+1},
$$

and the coefficient of a cycle on $F\in E_t$ is $[Fc]\in Q^a$. Requiring all coefficients on $J$ to vanish is exactly (17). This proves (18).

This calculation uses the full quadratic generator space $Q^a$, including its extra scalar direction. In particular,

$$
\dim\operatorname{Hom}^0_S(\mathscr K_\gamma,S)
=\dim Q^a=\dim H^q+1.
\tag{21}
$$

The last equality follows from the one-dimensional top image of $\gamma:E_a\to E_n$ and principal cohomology duality. Replacing $Q^a$ by the cohomological hyperplane $H^{2q-2}$ would discard this direction and would incorrectly force every column in (17) to be a cycle.

Let

$$
V_J=\{v\in H^{q+1}:Jv=0\text{ in }H^{2q-2}\}
$$

be the actual constant-kernel column space. Multiplication by $\gamma$ gives an exact sequence at its first two terms

$$
\boxed{0\longrightarrow V_J\longrightarrow\mathcal C_J
\xrightarrow{\ \gamma\ }\widehat B.}
\tag{22}
$$

Indeed, $F c\in(\gamma)$ for $F\in J$ implies $F\gamma c=0$, so $\gamma c\in J^\perp=\widehat B$. Its kernel consists precisely of the cycle classes in (17), namely $V_J$. Surjectivity onto $\widehat B$ is not asserted. Combining (16), (18), and (22) gives

$$
\boxed{
\dim V_J\le\dim\mathcal G_J\le\dim V_J+r.
}
\tag{23}
$$

The inclusion of $V_J$ sends a cycle column $v$ to its actual distinguished class $\zeta_v$. Thus the coefficient-annihilated part of the full top Betti group has at most $r$ directions beyond the actual constant-kernel distinguished-class space.

## Limit of the upper-bound route

The [raw coefficient-transport burden](actual-projection-coefficient-syzygy-burden-20261027.md) bounds the image of $\gamma$ on the top strand of $P=b\mathscr K_\gamma$ from below. Equations (16)--(23) identify its complementary kernel after passing to the full contraction module, but do not bound that image from above.

In particular, adjoining degree-one kernel vectors supplies high raw cycles that become boundaries in $M_J$. Equation (10) shows that their coefficient action remains injective as a literal cycle and maps onto the corresponding lower boundary space. They can therefore contribute substantially to the raw burden even when they contribute nothing to either Betti group of the full module. The established saturated transpose-image lex bound cannot discard this contribution. No claim that the raw image is saturated, that it has a pure linear resolution, or that $M_1=0$ is used here.
