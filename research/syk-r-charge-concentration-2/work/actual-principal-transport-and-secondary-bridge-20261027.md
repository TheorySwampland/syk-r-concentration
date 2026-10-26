# Principal transport and the secondary bridge

Date: 2026-10-27. Author: Lacia.

Status: an exact connection between the current secondary output theorem and an odd-dimensional actual multiplier kernel. The transported classes retain all incoming boundaries and inherit multiplication injection through exterior degree three. The construction does not establish that its coefficient belongs to the balanced open. The batch also produces a separate quantitative constraint on the raw projected principal module; neither result proves the required colon inclusion or a new RC range.

The [unit entry](../ENTRY.md) was reread in full and the Markdown style skill was applied. No finite exterior instance, enumeration, or numerical rank calculation is used.

## Actual principal constraint

For a generic balanced coefficient on a space of dimension $3q-2$, let $P_b=b\mathscr K_\gamma$ be the raw quadratic image, let $r=\rho(b)$, and put

$$
a=2q-2,\qquad k=\dim(P_b)_2,\qquad
N=r\binom{3q-1}{2},\qquad g=k(N-k).
$$

The separate [coefficient-transport theorem](actual-projection-coefficient-syzygy-burden-20261027.md) proves

$$
\operatorname{rank}\!\left[
\gamma:\operatorname{Tor}_{a,a+2}^S(P_b,\mathbb C)
\longrightarrow\operatorname{Tor}_{q-2,q}^S(P_b,\mathbb C)
\right]
\ge\max\left\{0,\binom{2q-2}{q}-g\right\}.
\tag{1}
$$

It also gives a lower bound of one plus this quantity for $\beta_{a,a+2}(P_b)$, because the nonzero distinguished class is killed by $\gamma$. In the range $r\le q^2-9$, one has $g\le81q^8/16$, and the bound is positive for every odd $q\ge65$.

The argument uses actual coefficient transport. On a coefficient tangent subspace of codimension at most $g$, the quadratic image subspace $(P_b)_2$ can be held fixed, hence its generated module is constant to first order. Differentiating the actual relation $\gamma\zeta_b^{\mathrm{raw}}=0$ forces the nonzero action in (1). Thus low-rank survivors would require many additional raw syzygies. An argument that assumes the coefficient annihilates their entire top strand would discard this necessary behavior.

This does not supply the unique colon lift from the [canonical transport theorem](20261027-canonical-transport-and-extension-betti-bridge.md). Its remaining test is still

$$
\zeta_b=0
\quad\Longleftrightarrow\quad
b^\circ E_q=b^\circ\operatorname{Ann}(\gamma)^q.
\tag{2}
$$

The new raw syzygies are not automatically boundaries in the full contraction module. The actual primitive vertex-torsion image remains identified with the distinguished Betti image, without a bound that eliminates either one.

## Stationary coefficient restriction

The [stationary-primitive theorem](20261027-stationary-primitive-coefficient-locus.md) supplies a different restriction. Fix a multiplier kernel $J$ with $r\le2q(q-3)$ and $r<\binom{2q-3}{q-3}$. Equality of the distinguished classes for two different actual balanced coefficients is equivalent to equality of their canonical primitive maps on $J$.

Fixing this class therefore fixes a primitive $P$ and gives a linear coefficient domain $D_P\subset E_q$ with unique linear reconstruction

$$
b^\circ=T_P(\gamma),\qquad
F T_P(\gamma)=\gamma P(F)\quad(F\in J).
$$

The remaining cycle condition is $\gamma T_P(\gamma)=0$. This stationary locus is proper: a linear map $T:E_q\to E_{q+1}$ satisfying $\eta T(\eta)=0$ for every $\eta$ must be $T(\eta)=\eta u$, which would give only incoming boundaries. Consequently unrestricted coefficient transport must move $J$ or the distinguished class. A coefficient direction obstructing their simultaneous stationarity is detected by first or second order. This does not bound the cost of allowing those invariants to move.

## Literal secondary extension

Let $q\ge29$ be odd, let $\dim W=3q-3$, and fix an arbitrary two-form $\omega\in\Lambda^2W$. Let

$$
H\in\Lambda^{q-5}W,\qquad \eta\in\Lambda^qW,
\qquad
H:\Lambda^{q+1}W\xrightarrow{\sim}\Lambda^{2q-4}W.
$$

Work on the nonempty full-pair open of the [cubic cohomology output theorem](cubic-cohomology-output-injection.md). It may be intersected with the usual lower-gap open, and in particular $\eta$ is injective through degree four. An extra secondary source and its output obey

$$
Hd=\eta c,\qquad \eta d=0,\qquad
c\in\Lambda^{q-4}W,\quad d\in\Lambda^{q+1}W,\quad c\notin HW.
\tag{3}
$$

Put $R=W\oplus\mathbb Cx$, and define the actual forms

$$
\boxed{
\gamma=\eta+x\omega^2H,\qquad
D=\omega H,\qquad
B=d+x\omega^2c.
}
\tag{4}
$$

Their degrees are $q,q-3,q+1$, respectively. Direct exterior multiplication gives

$$
\boxed{\gamma B=0,\qquad DB=\gamma(\omega c).}
\tag{5}
$$

Indeed, the component of $\gamma B$ containing $x$ is $\omega^2(Hd-\eta c)$, and the component without $x$ is $\eta d$. Also

$$
DB=\omega Hd+x\omega^3Hc
=\eta\omega c+x\omega^3Hc
=\gamma(\omega c).
$$

Thus $[B]\in H_\gamma^{q+1}$ belongs to the actual multiplier kernel of $D$. No balancedness of $\gamma$ was used.

The correspondence retains the forced boundaries exactly. A change $c\mapsto c+Hv$, $d\mapsto d+\eta v$, with $v\in W$, changes $B$ by

$$
\eta v+x\omega^2Hv=\gamma v.
\tag{6}
$$

It therefore induces a linear map

$$
\ker(\eta H^{-1}\eta)/HW
\longrightarrow
\ker\!\left[D:H_\gamma^{q+1}\longrightarrow H_\gamma^{2q-2}\right].
\tag{7}
$$

This map is injective on the stated open. If $B$ is a $\gamma$-boundary, its component without $x$ makes $d$ an $\eta$-boundary. The secondary quotient-row theorem then forces $c\in HW$. Thus a nonzero extra source gives a nonzero cohomology class in (7).

## Transport of multiplication injection

For every nonzero class obtained from (7), one has

$$
\boxed{
\Lambda^jR\longrightarrow H_\gamma^{q+1+j},\qquad
F\longmapsto[FB],
\quad\text{injective for }j=1,2,3.
}
\tag{8}
$$

Write $F=A+xA'$ with $A\in\Lambda^jW$ and $A'\in\Lambda^{j-1}W$. Suppose $FB=\gamma(U+xU')$, where $U\in\Lambda^{j+1}W$ and $U'\in\Lambda^jW$. Comparing the component without $x$ gives

$$
Ad=\eta U.
$$

The output theorem makes $A=0$. The low-degree coefficient injection then gives $U=0$. The component containing $x$ now reads

$$
A'd=-\eta U'.
$$

When $j\ge2$, output injection in degree $j-1$ gives $A'=0$. When $j=1$, the same conclusion follows because $[d]\ne0$ and $A'$ is a scalar. Hence $F=0$, proving (8).

All products in (5)--(8) use the same actual coefficient. The assertion does not replace the target by a quotient with a different boundary space. It is independent of the choice in (6).

## Balanced-open obstruction

The bridge does not yet put these classes in the balanced family used by (1)--(2). Its coefficient is restricted by

$$
\iota_{x^*}\gamma=\omega^2H.
\tag{9}
$$

Even if $\omega$ is symplectic, nonemptiness of the full balanced coefficient open does not imply nonemptiness of its intersection with (9).

There is an exact additional test when

$$
\Theta=\omega^2H:\Lambda^{q-1}W\xrightarrow{\sim}\Lambda^{2q-2}W.
\tag{10}
$$

Condition (10) itself is a nonempty open condition on $H$ for fixed symplectic $\omega$: it holds at $H=\omega^{(q-5)/2}$ by exterior Lefschetz. Write a source of the balanced map as $A+xC$, with $\deg A=q-1$ and $\deg C=q-2$. Its image under $\gamma$ is

$$
\eta A+x(\Theta A-\eta C).
$$

Using only the actual inverse in (10), its kernel is therefore identified with

$$
\boxed{
\ker\!\left[
\eta\Theta^{-1}\eta:\Lambda^{q-2}W
\longrightarrow\Lambda^{2q-1}W
\right].
}
\tag{11}
$$

The two spaces in (11) have equal dimension. Thus $\gamma$ is balanced exactly when this additional secondary map is invertible. Its source and middle form differ from those in (3); cubic output injection does not prove its invertibility.

The [earlier power-family analysis](20261025-positive-power-moment-radical.md#full-constant-kernel) already leaves the balanced-open intersection unproved for the power specialization. No new claim about that intersection, or about surjectivity of the column $D$ on the restricted family, is made here. Equations (4)--(8) provide the exact connection between the branches while keeping this obstruction explicit.
