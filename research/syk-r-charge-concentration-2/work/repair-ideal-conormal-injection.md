# Conormal injection for the exact repair ideal

Date: 2026-10-27. Author: Lacia research team. Status: a coefficient-motion annihilator theorem and a finite generic bootstrap, awaiting independent review. The unit entry was reread in full. No finite exterior instance, enumeration, or numerical rank calculation was used.

Actual coefficient motion strengthens the annihilator of an exact correction. If a quadratic expression in known annihilators can be written as $Ha+\eta b$ in an eligible degree, then both $a$ and $b$ annihilate the correction. This does not cancel $H$ or $\eta$ formally: differentiation in their independent full coefficient spaces supplies the cancellation. Equivalently, their two classes give an injective truncated map into the conormal module of the correction's annihilator.

The construction can be iterated using only actual source and output ideals. It does not prove that the resulting annihilator is large enough to force vanishing or that low correction degrees generate the terminal kernel-motion space.

## Generic exact correction

Use the setup of [higher-source-correction-module.md](higher-source-correction-module.md). Let $q\ge29$ be odd, $N=3q-3$, $E=\Lambda W$, and put

$$
h=q-5,\qquad k=q-4.
$$

Work at a general full pair $(H,\eta)$ where $H:E^{q+1}\to E^{2q-4}$ is an isomorphism and the established generic identities hold. Set

$$
K=\ker(\eta H^{-1}\eta),\qquad d_c=H^{-1}(\eta c),
\qquad I=(H,K,\eta,d(K)).
\tag{1}
$$

The exact correction ideal $\Delta$ satisfies

$$
I\Delta=0.
\tag{2}
$$

Its component $\Delta_j$ lies in actual exterior degree

$$
m_j=q+1+j.
$$

All arguments can be made over the rational function field of the full coefficient space. Kernel, image, annihilator, and relation spaces then are finite-dimensional vector spaces over that field. Equivalently, for any finite stage below, restrict to a common nonempty open on which their dimensions are constant and choose local sections. Thus every vector being differentiated is a section of its actual moving space.

For clarity, a local exact correction has a presentation

$$
z=\sum_i a_i d_{c_i}-(-1)^j\eta b,
\qquad
\sum_i a_i c_i=Hb,
\tag{3}
$$

with $a_i\in E^j$, $b\in E^{j+1}$, and $c_i\in K$. In a coefficient direction $(\Phi,\theta)\in E^h\oplus E^q$, all its repairs are retained:

$$
\sum_i\dot a_i c_i+\sum_i a_i\dot c_i
=\Phi b+H\dot b,
$$

$$
H\dot d_{c_i}=\theta c_i+\eta\dot c_i-\Phi d_{c_i},
$$

$$
\dot z=\sum_i\dot a_i d_{c_i}+\sum_i a_i\dot d_{c_i}
-(-1)^j(\theta b+\eta\dot b).
\tag{4}
$$

These equations give

$$
H\dot z=-\Phi z,\qquad \eta\dot z=-\theta z.
\tag{5}
$$

They also follow by differentiating the literal annihilator identities, but (4) identifies the source, relation, and boundary repairs responsible for them.

## Square of the annihilator kills the derivative

Let $J$ be any moving homogeneous ideal known to annihilate $\Delta_j$. It need not equal $I$ or the full annihilator. For sections $f,g\in J$ and $z\in\Delta_j$, differentiation gives

$$
f\dot z=-\dot f\,z.
$$

Multiplying by $g$ kills the right side, since $gz=0$ and exterior multiplication is graded commutative. Therefore

$$
\boxed{J^2\dot z=0.}
\tag{6}
$$

In particular, with $J=I$, neither $\dot c_i$ nor $\dot d_{c_i}$ is assumed to remain among the original generators. Their terms disappear only after multiplication by a second annihilator.

This lemma applies also to $A_j=\operatorname{Ann}(\Delta_j)$ itself, using its actual local annihilator sections.

## Joint conormal injection

**Theorem.** Let $A=A_j=\operatorname{Ann}(\Delta_j)$ and $m=m_j$. The natural graded map

$$
\boxed{
(E/A)(-h)\oplus(E/A)(-q)
\longrightarrow A/A^2,
\qquad ([a],[b])\longmapsto[Ha+\eta b]
}
\tag{7}
$$

is injective in every total degree

$$
\boxed{t\le N-m=2q-4-j.}
\tag{8}
$$

More generally, if $J\subset A$ is a known moving annihilator ideal and

$$
Ha+\eta b\in J^2,
\qquad \deg a=t-h,\quad\deg b=t-q,
\quad t\le2q-4-j,
\tag{9}
$$

then

$$
\boxed{a\Delta_j=b\Delta_j=0.}
\tag{10}
$$

**Proof.** Fix $z\in\Delta_j$ and first vary $H$ in an arbitrary actual direction $\Phi\in E^h$, keeping $\eta$ fixed. Equations (5)--(6) give

$$
0=(Ha+\eta b)\dot z=-\Phi az.
\tag{11}
$$

The term involving $\eta$ is zero because $\eta\dot z=0$ in this variation. Since $\Phi$ is arbitrary and

$$
\deg(az)=m+t-h\le N-h,
$$

exterior nondegeneracy gives $az=0$.

Likewise, vary $\eta$ in an arbitrary direction $\theta\in E^q$, keeping $H$ fixed. Now (5)--(6) give

$$
0=(Ha+\eta b)\dot z=-\theta bz.
\tag{12}
$$

The exterior signs in moving $b$ past odd $\eta$ and odd $\theta$ cancel. The bound $m+t-q\le N-q$ gives $bz=0$.

The exterior fact used here is that if $x\in E^s$, $s\le N-r$, and $E^r x=0$, then $x=0$: otherwise one can multiply a nonzero monomial coefficient to a nonzero top pairing. This proves (10). Taking $J=A$ proves that the kernel in (7) is zero. The map itself is well defined because $H,\eta\in A$. $\square$

No derivative of a chosen presentation in (9) was discarded. Its left side is used as a member of $J^2$ at the base point, where (6) already applies; (11)--(12) then use the differentiated exact correction equations.

## Divided quadratic source product

An immediate consequence is a simultaneous colon upgrade:

$$
\boxed{
(J^2:H)_a\,\Delta_j=0
\quad(a\le q+1-j),
}
$$

$$
\boxed{
(J^2:\eta)_b\,\Delta_j=0
\quad(b\le q-4-j).
}
\tag{13}
$$

The mixed form (9) is stronger than these two separate statements. In particular, suppose an actual quadratic source product has a decomposition

$$
x=Ha+\eta b,\qquad x\in K^2,
\qquad a\in E^{q-3},\quad b\in E^{q-8}.
\tag{14}
$$

Since $K^2\subset I^2$ and $\deg x=2q-8$, the theorem gives

$$
\boxed{a\Delta_j=b\Delta_j=0\qquad(1\le j\le4).}
\tag{15}
$$

This holds for every such decomposition, without choosing canonical representatives. When $b=0$, it says that an $H$-divided quadratic source product annihilates the low exact correction. When both terms are needed, it also supplies an annihilator of degree $q-8$, below the initial generator degree $h=q-5$ of $I$.

The conclusion is not a consequence of simply multiplying (14) by $z$: that would only give $H(az)+\eta(bz)=0$. Independent full coefficient motion is what forces both terms individually to vanish.

For $j=3,4$, (15) concerns $\Delta_j$, not the entire primitive intersection $P_j$. The source-cycle defect in the higher-source note prevents substituting $P_j$ into the premise $J P_j=0$.

## Finite annihilator bootstrap

Fix $j$, and start with $J^{(0)}=I$. Given $J^{(n)}$, for every total degree $t\le2q-4-j$ form the actual linear relation space

$$
\mathcal L_t(J^{(n)})=
\left\{(a,b)\in E^{t-h}\oplus E^{t-q}:
Ha+\eta b\in(J^{(n)})^2\right\}.
\tag{16}
$$

Let $J^{(n+1)}$ be the ideal generated by $J^{(n)}$ and both projections of all spaces in (16). The theorem proves inductively that

$$
\boxed{J^{(n)}\Delta_j=0\quad\text{for every }n.}
\tag{17}
$$

This ascending chain stabilizes in the finite-dimensional exterior algebra over the coefficient function field. Thus it defines a finite generic annihilator closure using actual $H$, $\eta$, $K$, and their source-product relations. It does not introduce independent matrix coefficients.

A version uniform in a set of low degrees is useful. Fix $g\ge1$, use the common cutoff $t\le2q-4-g$ in (16), and start again from $I$. Every resulting ideal annihilates

$$
\Delta_{\le g}^{\mathrm{gen}}
=E\cdot\left(\bigoplus_{1\le j\le g}\Delta_j\right).
\tag{18}
$$

For example, if this closure contains $1$ and the terminal component $\Delta_q$ is generated by the components in (18), then $\Delta_q=0$. The terminal criterion in the higher-source note would then give generic minimality. Neither that generation statement nor termination at the unit ideal is established here.

## Limit of a higher-derivative shortcut

Higher derivatives give a related identity, but they do not automatically strengthen the initial step in this degree range. Along $H(t)=H+t\Phi$, repeated differentiation gives

$$
J^{n+1}z^{(n)}=0,
\qquad
H^n z^{(n)}=(-1)^n n!\,\Phi^n z.
\tag{19}
$$

The first statement follows by induction from differentiated annihilator identities, with every derivative of a moving generator retained. Since $h$ is even, polarization of $\Phi^n$ spans $E^{nh}$ whenever that degree is nonzero. Thus the corresponding cancellation range is

$$
(J^{n+1}:H^n)_a\,\Delta_j=0
\quad\text{for }a\le(2-n)q+5n-4-j.
\tag{20}
$$

For the original $I$, its smallest generator degree is $h$. At $n=2$ and $j\ge1$, the usable range is $a\le6-j\le5$, so

$$
2h+a<3h,
\qquad (I^3)^{2h+a}=0.
$$

Moreover $H^2$ is injective through degree six for every middle-isomorphism $H$: compose the injective map $H:E^6\to E^{q+1}$ with (1), and then descend to lower degrees by exterior multiplication. Hence

$$
\boxed{(I^3:H^2)_a=0\qquad(0\le a\le5).}
\tag{21}
$$

For $n\ge3$, the bound in (20) is negative when $q\ge29$ and $j\ge1$. Thus this direct higher-$H$-derivative shortcut contributes nothing further from the original ideal. An enlarged bootstrap ideal could have lower-degree generators, so (21) is not asserted after arbitrary iterations.

## Scope

The new conclusion is the actual truncated conormal injection (7), or equivalently the coefficient-motion cancellation (9)--(10), and its source-product specialization (15). These strengthen the known annihilator of the exact repair ideal and permit an explicit finite bootstrap. They do not establish new annihilation for unrepaired primitive output spaces, produce a bound on $\delta_1$, or prove terminal vanishing.

The joint statement uses the general full-$H$ open. It is not specialized to a fixed symplectic power without another argument. With $H$ fixed, the $\eta$-only version of (13) remains valid whenever the chosen ideal is already known to annihilate the moving exact correction; the $H$ cancellation and the joint injection require the independent actual $H$ directions.
