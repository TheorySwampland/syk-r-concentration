# Endpoint-power seed and its pure two-variable response

Date: 2026-11-15. Status: the uniform endpoint seed criterion and the exact pure two-variable first response below have complete derivations, pending independent review. They show that endpoint-power injection is not intrinsically impossible and identify a genuine repair test when that endpoint map has a kernel. They do not establish endpoint injection in all dimensions or nondegeneracy of the displayed response.

The [entry](../ENTRY.md) was reread in full. The predecessor already records the complete [hyperplane secondary criterion](../../syk-r-charge-concentration-3/work/hyperplane-power-secondary.md) and the [socle and parity limitation](../../syk-r-charge-concentration-3/work/hyperplane-power-string.md). Those formulas are retained rather than rederived. The new seed is a full-coefficient incidence theorem; the new response compares an actual two-variable edge lift with variation of the lower endpoint-power kernel.

## A uniform endpoint seed

Let $q=2h+1\ge3$ and $1\le b<q$, and set

$$
\dim W=q+2b=2(h+b)+1.
$$

Fix a maximal-rank quadratic $\beta\in\Lambda^2W$. Its ambient multiplication

$$
\beta^h:\Lambda^bW\longrightarrow\Lambda^{q+b-1}W
\tag{1}
$$

is injective. Indeed split off the one-dimensional radical of $\beta$. On its even-dimensional symplectic complement, the nonradical part of (1) is the middle Lefschetz isomorphism, and the radical part is one degree below that middle map and is injective.

Write $J=\beta^h\Lambda^bW$. For any nonzero $u\in\Lambda^{b-1}W$, multiplication by $u$ has coefficient rank at least

$$
\operatorname{rank}\!\left(\Lambda^qW\xrightarrow{\ \wedge u\ }
\Lambda^{q+b-1}W\right)
\ge\binom{q+b+1}{b+1}.
$$

This follows by selecting a nonzero coordinate coefficient of $u$ and restricting the input to its complementary coordinate subspace. Since $\dim J=\binom{q+2b}{b}$, the condition $cu\in J$ imposes coefficient codimension at least

$$
\binom{q+b+1}{b+1}-\binom{q+2b}{b}.
$$

The source parameter space $\mathbb P(\Lambda^{b-1}W)$ has dimension $\binom{q+2b}{b-1}-1$. Proper projective incidence therefore proves

$$
\boxed{\binom{q+b+1}{b+1}>
\binom{q+2b+1}{b}-1
\quad\Longrightarrow\quad
\beta^h:H_c^b\longrightarrow H_c^{b+q-1}
\text{ is injective for full generic }c.}
\tag{2}
$$

Here is the complete boundary argument. The incidence inequality makes the raw map

$$
\Lambda^{b-1}W\longrightarrow
\Lambda^{q+b-1}W/J,
\qquad u\longmapsto cu\pmod J
$$

injective for generic $c$. If a cycle $\alpha\in\Lambda^bW$ has $\beta^h\alpha=cu$, the raw injection forces $u=0$, and (1) then forces $\alpha=0$. Because $b<q$, there is no incoming source in degree $b$. Thus (2) is actual cohomological injection with every target boundary retained, not just ambient Lefschetz injection. This argument itself does not require concentration of $c$.

The inequality holds for the entire family $b=1,q\ge3$, and for $b=2,q\ge5$. For the latter its strict margin is

$$
\binom{q+3}{3}-\binom{q+5}{2}+1
=\frac{(q+3)(q^2-16)}6>0.
$$

A convenient general sufficient condition is

$$
\boxed{q+1\ge4b^2.}
\tag{3}
$$

To prove it, the ratio of the two binomials in (2), before subtracting one, satisfies

$$
\begin{aligned}
\frac{\binom{q+b+1}{b+1}}{\binom{q+2b+1}{b}}
&=\frac{q+b+1}{b+1}
\prod_{i=1}^{b}\frac{q+i}{q+b+1+i}\\
&\ge\frac{q+1}{b+1}
\exp\!\left(-\frac{2b^2}{q+1}\right)\\
&>\frac{2b^2}{b+1}\ge1.
\end{aligned}
$$

The exponential bound uses $\log(1+x)\le x$, and the strict final estimate uses $e^{-1/2}>1/2$. Thus (3) implies the stronger inequality without the minus one.

These are uniform symbolic ranges, not finite physical examples. Since $q+2b<3q+3$ in the stated range, the accepted predecessor concentration results can be intersected with this new injection open. Hence these are genuine concentrated-body endpoint witnesses, with the exact zero-index endpoint retained. They show that the power $a=h$ is not ruled out by a universal parity obstruction. The criterion does not cover all larger endpoint degrees $b$.

## A pure two-variable edge family

For the response calculation, use a lower odd body $U$ with a full generic coefficient $c_0$ and cohomology $T=H_{c_0}$ supported in

$$
[\ell,u],\qquad u=\ell+q,\qquad \dim U=\ell+u.
$$

Fix an actual quadratic $B$ on $U$, also writing $B$ for its cohomology action. Put $a=h-1\ge1$ and assume

$$
B^{h-2}:T^{\ell+2}\to T^{u-3},\qquad
B^{h-1}:T^{\ell+1}\to T^{u-2}
\quad\text{are injective}.
\tag{4}
$$

The remaining endpoint space is

$$
K_{\rm end}=\ker(B^h:T^\ell\to T^{u-1}).
$$

Adjoin exterior vectors $x,y$ and consider the actual family

$$
C_\epsilon=c_0+\epsilon xyE,\qquad
\Beta=B+xy,\qquad E\in\Lambda^{q-2}U.
\tag{5}
$$

The lower coefficient $c_0$ is chosen on an open where its cohomology ranks and the endpoint-power rank are constant. For each $w\in K_{\rm end}$ choose a local family of endpoint-kernel representatives for the genuine body coefficient variation

$$
c_t=c_0+tBE.
$$

Thus, for actual exterior representatives $w(t),z(t)$,

$$
c_t w(t)=0,\qquad B^h w(t)=c_t z(t).
\tag{6}
$$

Their degrees are $\deg w=\ell$ and $\deg z=\ell-1$. Such local sections and primitives exist on the constant-rank open. Differentiation gives

$$
c_0w'=-BEw,\qquad
B^h w'=c_0z'+BEz.
\tag{7}
$$

In particular the familiar degree-$q$ annihilation is retained as an actual boundary with a specified primitive; it is not used to set that primitive to zero.

## An exact cycle and its first response

Define the degree-$(\ell+2)$ form

$$
\alpha_\epsilon=-\frac1aBw
+xy\left(w-\frac\epsilon a w'\right).
\tag{8}
$$

Equations (6), (7) show directly that $C_\epsilon\alpha_\epsilon=0$ for every $\epsilon$: its $xy$ coefficient is
$-\epsilon BEw/a-\epsilon c_0w'/a=0$.

Using $(B+xy)^a=B^a+a xyB^{a-1}$ gives the exact response identity

$$
\boxed{\Beta^a\alpha_\epsilon
-C_\epsilon(-z/a)
=\frac\epsilon a\,xy\left(Ez-B^{h-1}w'\right).}
\tag{9}
$$

The body form in parentheses is closed by (6), (7). Its class

$$
r_E(w)=[Ez-B^{h-1}w']\in T^{u-3}
$$

satisfies the additional exact condition

$$
\boxed{B r_E(w)=0.}
\tag{10}
$$

Indeed the second identity in (7) makes $B(Ez-B^{h-1}w')=-c_0z'$. Neither $Ez$ nor $B^{h-1}w'$ separately need be closed. Their difference in (9) is the required actual secondary class.

## The complete free-pair repair quotient

At $\epsilon=0$, the free-pair power map on
$\Lambda(x,y)\otimes T$ in degree $\ell+2$ has complete kernel

$$
w\longmapsto-\frac1aBw+xyw,
\qquad w\in K_{\rm end}.
$$

This follows from the full free-pair equations and the two injection hypotheses (4). Set

$$
Y=B^{h-2}T^{\ell+2}\subseteq T^{u-3}.
$$

For a body class $r\in\ker(B:T^{u-3}\to T^{u-1})$, the target $xy r$ lies in the image of the full free-pair power map exactly when $r\in Y$. To verify this, its even-block preimage equations are

$$
B^{h-1}x_0=0,\qquad
aB^{h-2}x_0+B^{h-1}w_0=r.
$$

Applying $B$ forces $B^h w_0=0$, so both terms on the left lie in $Y\cap\ker B$. Conversely if $r=B^{h-2}x_0$ and $Br=0$, the source $x_0/a$ supplies a preimage. The two odd copies vanish independently by (4).

Thus the actual first normal supplied by (9) is represented in the precise quotient

$$
\boxed{K_{\rm end}\longrightarrow
\frac{\ker(B:T^{u-3}\to T^{u-1})}{Y\cap\ker B},
\qquad w\longmapsto[r_E(w)]/a.}
\tag{11}
$$

Changing the local kernel section, cycle representative, or primitive changes its expression only by the old-image repairs defining this quotient. The target degree $u-1$ upstairs has no incoming transferred source, because $(u-1)-q=\ell-1$ is below $T$. Thus (11) retains the full target cohomology quotient relevant to the actual edge map.

There is a useful literal dual test. The annihilator of $Y$ is

$$
Y^\perp=\ker(B^{h-2}:T^{\ell+3}\to T^{u-2}).
$$

For a cycle representative $t$ of a class there, choose the actual primitive $\tau$ satisfying

$$
c_0\tau=B^{h-2}t,\qquad\deg\tau=\ell-2.
$$

Then the complete paired response is

$$
\boxed{\langle r_E(w),t\rangle
=\operatorname{top}_U\!\left(
E\,[zt+(-1)^\ell B^2w\tau]\right).}
\tag{12}
$$

Indeed

$$
\begin{aligned}
\operatorname{top}(B^{h-1}w't)
&=\operatorname{top}(Bw'c_0\tau)\\
&=(-1)^\ell\operatorname{top}(Bc_0w'\tau)\\
&=(-1)^{\ell+1}\operatorname{top}(EB^2w\tau),
\end{aligned}
$$

using $c_0w'=-BEw$. In particular $w'$ is generally not a cycle, so the bare expression $\operatorname{top}(Ezt)$ would omit a necessary correction even though $B^{h-2}[t]=0$ in cohomology.

The corrected literal tensor

$$
\mathcal P_B(w,t)=zt+(-1)^\ell B^2w\tau
\in\Lambda^{2\ell+2}U
\tag{13}
$$

is independent of all primitive and cycle-representative choices. Changing $z$ or $\tau$ by a cycle changes it by zero: these primitive degrees lie below the lower cohomology gap, so their changes are boundaries, and a boundary multiplied by a cycle vanishes literally. If $w$ changes by $c_0s$, take $z$ to change by $B^hs$. The two new terms cancel because

$$
B^hst=B^2s c_0\tau=(-1)^{\ell-1}B^2c_0s\tau.
$$

If $t$ changes by $c_0r$, take $\tau$ to change by $B^{h-2}r$; the new terms cancel using $c_0z=B^hw$ and $\deg z=\ell-1$. This also shows directly that a boundary endpoint input gives zero tensor. Formula (12) is therefore a well-defined coefficient pairing for the actual normal, with every primitive correction retained.

Degree-$q$ annihilation of the first source-cycle test $EBw$ does not by itself set (13) to zero. Nonvanishing or injection of (11) remains a separate question. For example, when $h=2$, $Y=T^{u-3}$ and this quotient is zero, so this first normal gives no repair in that case.

The endpoint seed (2) supplies a genuine positive range. Beyond that range, the response (11) identifies an actual alternative to assuming endpoint-power injection outright: one may seek enough independent secondary repairs on its remaining kernel. A vanishing first normal alone would still leave higher source repairs and cannot establish all-order persistence.
