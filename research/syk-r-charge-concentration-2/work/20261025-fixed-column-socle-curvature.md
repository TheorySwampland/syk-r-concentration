# Fixed-column socle curvature

Date: 2026-10-25. Author: Lacia.

Status: exact obstruction sequence for the last fixed-column generator layer, awaiting independent review. The socle of the actual quotient by the multiplier and coefficient is too large to vanish. A canonical quadratic obstruction recovers the desired generator layer as its kernel. Its vanishing kernel, and the restricted conormal estimate needed for nine further columns, remain unproved.

The [unit entry](../ENTRY.md) was reread in full. No finite exterior instance, enumeration, or numerical rank calculation is used. This continues the [fixed-column generator-layer reduction](20261025-fixed-column-generator-layer.md).

## Actual quotient

Let $q\ge5$ be odd, let $\dim R=n=3q-2$, and set $E=\Lambda R$. Suppose $\gamma\in E_q$ is balanced. In particular,

$$
\Gamma=\gamma\wedge:E_{q-1}\xrightarrow{\sim}E_{2q-1}.
\tag{1}
$$

Put $H=\operatorname{Ann}(\gamma)/(\gamma)$, $A=H^q$, $B=H^{q+1}$, and $a=2q-4$. Fix $D\in E_{q-3}$ satisfying the strong actual boundary alignment

$$
Dh\in\gamma E_{q-3},\quad h\in E_q
\quad\Longrightarrow\quad h\in\mathbb C\gamma.
\tag{2}
$$

The [maximal symplectic-power theorem](odd-maximal-power-rank.md) supplies this hypothesis on a nonempty coefficient open when $D=\Omega^{(q-3)/2}$ and $\Omega$ has maximal rank. Condition (2) implies that $D:A\to H^{2q-3}$ is injective and that its dual column $D:B\to A^*$ is surjective.

Define the actual quotient algebra and its indicated socle component by

$$
F=E/(D,\gamma),\qquad
\mathcal Z_D=\operatorname{Soc}(F)^a
=\{[w]\in F^a:R[w]=0\}.
\tag{3}
$$

The last possible generator layer of $\operatorname{Ann}_H(D)$ is

$$
G_D=H^{q+2}/R\ker(D:B\to A^*).
$$

The earlier reduction gives

$$
G_D^*\cong\mathcal S_D
=\{[w]\in H^a:R[w]\subset DA\}.
\tag{4}
$$

The map from (4) to (3), obtained by taking the same actual representative, is well defined and injective. To check injectivity, write a representative in the kernel as $w=Dh+\gamma v$, with $h\in E_{q-1}$. For every $x\in R$, membership in (4) supplies a cycle $a_x\in E_q$ such that

$$
xw=Da_x+\gamma p_x.
$$

It follows that $D(xh-a_x)$ is a $\gamma$-boundary. By (2), $xh-a_x$ is a scalar multiple of $\gamma$, so $x\gamma h=0$ for every $x$. Since $\gamma h$ has degree $2q-1<n$, this forces $\gamma h=0$. Equation (1) then gives $h=0$, proving injectivity.

This injection does not identify $G_D^*$ with the entire quotient socle. The missing cycle condition is the obstruction below.

## Quadratic obstruction

Let $S=\operatorname{Sym}(R^*)$, let $x=\sum_i y_i e_i$ be the universal vector, and put $\delta=x\wedge$. For a representative $w\in E_a$ of an element of $\mathcal Z_D$, choose linear polynomial families

$$
a_w(x)\in S_1\otimes E_q,\qquad
p_w(x)\in S_1\otimes E_{q-3}
$$

such that

$$
\delta w=Da_w+\gamma p_w.
\tag{5}
$$

Such families exist precisely because $[w]$ is a socle class in the actual quotient. Define

$$
\boxed{
\sigma_{D,\gamma}([w])=\delta(\gamma a_w)
\in S_2\otimes E_{2q+1}.
}
\tag{6}
$$

This is independent of every choice. For fixed $w$, two choices of $a_w$ differ coefficientwise by scalar multiples of $\gamma$, by (2), so their products with $\gamma$ agree. Replacing $w$ by $w+Dh+\gamma v$ allows the replacement

$$
a_w\longmapsto a_w+\delta h,
\qquad
p_w\longmapsto p_w-\delta v.
$$

Since $\gamma$ has odd degree, the first replacement changes $\gamma a_w$ by $-\delta(\gamma h)$; its subsequent $\delta$-image is unchanged. Thus (6) is a canonical linear map on (3).

Its values satisfy the two literal identities

$$
\delta\sigma_{D,\gamma}=0,
\qquad
D\sigma_{D,\gamma}=0.
\tag{7}
$$

The first is $\delta^2=0$. For the second, equation (5) gives $D\gamma a_w=\gamma\delta w$, whose $\delta$-image is zero. The obstruction therefore lands in the intersection of the polynomial Koszul kernel with $S_2\otimes\operatorname{Ann}_E(D)_{2q+1}$.

**Theorem.** Under (1) and (2), there is an exact sequence

$$
\boxed{
0\longrightarrow G_D^*
\longrightarrow\operatorname{Soc}(E/(D,\gamma))^{2q-4}
\xrightarrow{\ \sigma_{D,\gamma}\ }
S_2\otimes\operatorname{Ann}_E(D)_{2q+1}.
}
\tag{8}
$$

No surjectivity at the right end is asserted.

The inclusion of (4) lies in the kernel because its representatives in (5) may be chosen with every $a_w(x)$ a $\gamma$-cycle. Conversely, suppose (6) vanishes. Polynomial Koszul exactness gives

$$
\gamma a_w=\delta v,
\qquad v\in E_{2q-1}.
$$

Use (1) to choose $h\in E_{q-1}$ with $\gamma h=v$. Set

$$
w'=w+Dh,
\qquad a'_w=a_w+\delta h.
$$

Then $\gamma a'_w=0$ and $\delta w'=Da'_w+\gamma p_w$. Multiplying this last equality by $\gamma$ gives $\delta(\gamma w')=0$. The actual form $\gamma w'$ has degree $n-2$, so annihilation by every vector implies $\gamma w'=0$. Thus $w'$ is a cycle and its vector multiples lie in $DA$ in cohomology. It defines a class in (4), with the prescribed image in (3), proving exactness.

The balanced inverse is used at exactly one step: it converts the Koszul primitive $v$ into the correction $Dh$. It cannot be omitted by identifying a quotient socle with a cohomology socle.

## Forced socle component

Specialize to the maximal symplectic power. Write

$$
q=2s+3,\qquad R=W\oplus\mathbb Cz,\qquad
\dim W=6s+6,\qquad D=\Omega^s,
\qquad\gamma=\beta+z\alpha.
$$

Here $\beta\in\Lambda^qW$ and $\alpha\in\Lambda^{q-1}W$. Put

$$
U=(\Lambda W/(D))^{q-3},\qquad
V=\Lambda^{q-4}W,\qquad
T=(\Lambda W/(D))^{2q-4}.
$$

The actual quotient calculation in the maximal-power theorem gives the injective map

$$
\Phi:U\oplus V\longrightarrow T,
\qquad (u,v)\longmapsto[\alpha u-\beta v]
\tag{9}
$$

on the same good coefficient open. In particular, $[\alpha U]$ and $[\beta V]$ are disjoint subspaces of $T$.

For every $u\in U$, the class of the pure-$W$ form $\alpha u$ defines an element of the socle in (8). Indeed, $T$ is the top degree of $\Lambda W/(D)$, so its $W$-multiples vanish there, while

$$
z\alpha u=\gamma u-\beta u
$$

vanishes modulo $(D,\gamma)$ because $\beta u$ belongs to the entire degree-$(2q-3)$ piece on $W$, which is divisible by $D$. Changing $u$ by a scalar multiple of $D$ changes this socle representative by a $D$-multiple. Equation (9) shows that this gives an injection

$$
\boxed{
U\hookrightarrow\operatorname{Soc}(E/(D,\gamma))^{2q-4}.
}
\tag{10}
$$

In particular this quotient socle has dimension at least $\binom{3q-3}{q-3}-1$. A proof that the entire socle vanishes is therefore impossible, even on the strong boundary-alignment open. Proving $G_D=0$ requires injectivity of the actual map (6), including on (10).

The companion [symplectic quotient-socle note](20261025-symplectic-quotient-socle.md) gives the stronger exact decomposition. With $Q=E/(D)$, $P=(\Lambda W/(D))^{2q-5}$, $Z=\Lambda^{q-5}W$, and $\mathcal L=\alpha U+\beta V$, put $P_{\mathcal L}=\{p\in P:Wp\subset\mathcal L\}$. Then

$$
0\longrightarrow Q_{q-3}\longrightarrow\mathcal Z_D
\longrightarrow\frac{P_{\mathcal L}}{\alpha V+\beta Z}\longrightarrow0.
\tag{10a}
$$

Thus the full forced subspace has dimension $\binom{3q-2}{q-3}-1$; the injection (10) is its pure $u$-part.

## Secondary block

Ambient Hard Lefschetz supplies the inverse

$$
M=(D\wedge-)^{-1}:\Lambda^{2q-3}W\xrightarrow{\sim}\Lambda^qW.
$$

For the forced socle class represented by $w=\alpha u$, write $x=y+tz$ with $y\in W$. Equation (5) has the explicit solution

$$
a_w(y+tz)=M(y\alpha u)-tM(\beta u),
\qquad p_w(y+tz)=tu.
\tag{11}
$$

Consequently, the coefficient of $t^2$ in its obstruction is

$$
\boxed{
[t^2]\sigma_{D,\gamma}([\alpha u])
=-z\,\beta M(\beta u).
}
\tag{12}
$$

The secondary map

$$
T_\beta=\beta M\beta:
\Lambda^{q-3}W\longrightarrow\Lambda^{2q}W
\tag{13}
$$

is alternating under exterior duality, and $T_\beta(D)=0$. Thus a necessary condition for a forced class (10) to belong to $G_D^*$ is $T_\beta(u)=0$. This is only one coefficient of the full quadratic obstruction. The mixed and pure-$W$ coefficients in (6) remain essential when (13) has an additional radical.

There is a similar explicit test on the socle class represented by $z\alpha v$ for $v\in V$. Its $W$-multiple is a $(D,\gamma)$-boundary, and one may take

$$
a_w(y+tz)=M(\beta yv),\qquad p_w(y+tz)=-yv.
$$

The coefficient linear in $t$ of (6) is $zT_\beta(yv)$. Therefore such a class can belong to $G_D^*$ only if

$$
T_\beta(Wv)=0.
\tag{14}
$$

Equations (12) and (14) connect the actual last generator layer to the known secondary radical, while retaining the additional polynomial conditions rather than replacing them by one fiber condition.

Combining (8), (10a), and the companion note gives a conditional bound that keeps both remaining losses. If $c=\dim\ker T_\beta<2q+1$, then

$$
\boxed{
\dim G_D\le c-1+
\dim\frac{P_{\mathcal L}}{\alpha V+\beta Z}.
}
\tag{15}
$$

Indeed, a nonzero pure $v$-class in the forced subspace would give $Wv\subset\ker T_\beta$, but $\dim Wv\ge2q+1$. Therefore the kernel of (6) restricted to the forced subspace injects into $\ker T_\beta/\mathbb CD$, of dimension $c-1$. Its image in the quotient in (10a) contributes at most that quotient's dimension. Neither the required bound on $c$ nor vanishing of this prolongation quotient is assumed without proof.

## Remaining target

The exact reduction is now injectivity of (6) on the actual socle, or a useful quantitative control of its kernel. The quotient socle has a substantial forced part, and the balanced inverse removes its cycle-lifting ambiguity through (8). Neither this exact sequence nor the vanishing of $G_D$ alone proves the restricted conormal estimate

$$
\dim\frac{(H/DH)^{2q-3}}{\pi(J_bC_b)}\le9\rho(b)
\qquad\bigl(b\in\ker(D:B\to A^*)\bigr).
$$

That estimate remains a separate product-spanning requirement for the low-rank classes surviving the first surjective column.
