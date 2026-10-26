# Unrestricted odd coefficient and linear-kernel vanishing

Date: 2026-10-27. Author: Lacia research team.

Status: a uniform same-coefficient witness for vanishing of the entire reduced homogeneous degree-one kernel for every odd $q\ge23$, awaiting independent review. The even coefficient is chosen in the established primitive Hodge-zero family. The odd coefficient is then chosen in its full exterior space. A standalone scalar-form estimate first proves the result for $q\ge75$; the exact full-residual rank improves the cutoff to $q\ge23$. Both use the actual raw-quotient bound, the same-family strong-symbol theorem, and the previously established forced-branch rank open. Neither asserts RC or vanishing in higher polynomial degree.

The [unit entry](../ENTRY.md) was reread in full. The Markdown style skill was applied. No finite exterior instance, enumeration, or numerical rank calculation is used. The cutoff follows from uniform scalar inequalities.

## Actual pencil

Let

$$
q=2s+3,\qquad s\ge1,\qquad n=3s+3,\qquad
N=\dim W=2n=6s+6,\qquad E=\Lambda W,
\qquad D=L^s,
$$

where $L$ is a fixed symplectic two-form. Put

$$
B=E^{2s}/\mathbb CD,\qquad
M=(D:E^{2s+3}\xrightarrow{\sim}E^{4s+3})^{-1}.
$$

For actual exterior coefficients $\alpha\in E^{2s+2}$ and $\beta\in E^{2s+3}$, consider

$$
T^{\alpha,\beta}_{\tau,v}
=(\tau\beta-v\alpha)M(\tau\beta-v\alpha)
:B\longrightarrow E^{4s+6}.
\tag{1}
$$

The scalar quotient is legitimate for every coefficient pair: $(\tau\beta-v\alpha)D$ is carried by $M$ to $\tau\beta-v\alpha$, whose square is zero because it has odd degree.

**Baseline theorem.** For every $s\ge36$, there is a real coefficient pair with

$$
\alpha\in\mathcal A=P_L^{s+1,s+1}W,
\qquad \beta\in E^{2s+3},
$$

such that

$$
\boxed{
T^{\alpha,\beta}_{\tau,v}\bigl(\tau u_0+u_1(v)\bigr)=0
\quad\text{for all }(\tau,v)
\quad\Longrightarrow\quad
u_0=0,\quad u_1=0
\text{ in }B.
}
\tag{2}
$$

Here $u_1:W\to B$ is arbitrary and linear. Consequently (2) holds on a nonempty Zariski-open subset of both $\mathcal A\times E^{2s+3}$ and the unrestricted coefficient space $E^{2s+2}\times E^{2s+3}$. The odd coefficient at the final witness is not required to be primitive or to have only two rotation weights.

## Same-family even input

Fix the compact Hodge splitting $W=X\oplus Y$ and the even space $\mathcal A=P_L^{s+1,s+1}W$. Define the actual primitive multiplication map by

$$
\alpha u=Dc+L^{s-1}C_\alpha(u),
\qquad C_\alpha(u)\in P_L^{2s+4}W.
$$

For a linear leading family, write

$$
P_{u_1}(v)=C_\alpha(u_1(v)),\qquad
Q_{u_1}(v)=\rho_vP_{u_1}(v).
$$

Thus $Q_{u_1}$ is a homogeneous cubic with primitive exterior values of degree $2s+4$. The raw infinity space and its fixed forced subspace are

$$
\begin{aligned}
\mathcal I_\alpha
&=\{u_1\in W^*\otimes B:\alpha Q_{u_1}(v)=0\text{ for all }v\},\\
\mathcal F
&=\{v\mapsto v\xi:\xi\in E^{2s-1}\}.
\end{aligned}
\tag{3}
$$

The vector-Koszul map defining $\mathcal F$ is injective after the scalar quotient, and $Q_{u_1}=0$ on $\mathcal F$. In particular $\mathcal F\subset\mathcal I_\alpha$ for every $\alpha$.

The [primitive Hodge raw dimension bound](20261027-primitive-hodge-raw-infinity-reduction.md#global-dimension-bound) supplies a nonempty even-coefficient open on which

$$
\boxed{
\dim(\mathcal I_\alpha/\mathcal F)\le B_s,
\qquad B_s=2n d_1+8\binom n3 d_3,
}
\tag{4}
$$

where

$$
\begin{aligned}
d_1&=\binom{3s+3}{s}
+(3s+2)\binom{3s+1}{s-1}-1,\\
d_3&=3\binom{3s+1}{s-1}
+3s\binom{3s-1}{s-2}.
\end{aligned}
$$

The bound first comes from the only nonforced paired types, of singleton sizes one and three, and then continues on the fixed quotient source by matrix-rank semicontinuity. No product-group decomposition is assumed for a general coefficient in $\mathcal A$.

The [Hodge strong-symbol theorem](20261027-hodge-strong-symbol-socle.md#statement), on another nonempty open of the same $\mathcal A$, gives

$$
\boxed{
Q_{u_1}(v)=0\text{ for every }v
\quad\Longrightarrow\quad u_1(v)=v\xi\text{ in }B
\text{ for some }\xi\in E^{2s-1}.
}
\tag{5}
$$

Its hypotheses include the actual injection of $C_\alpha$ and the vanishing of the stated penultimate socle; they hold for every $s\ge3$ on the established open.

For a fixed $\alpha$ satisfying (4), retain its actual cubic image space

$$
\mathcal Q_\alpha
=\{Q_{u_1}:u_1\in\mathcal I_\alpha\}
\subset\operatorname{Sym}^3W^*\otimes P_L^{2s+4}W.
\tag{6}
$$

Because $\mathcal F$ is in the kernel of this map, $\dim\mathcal Q_\alpha\le B_s$. This bound does not require replacing the actual image by a freely chosen space of cubic tensors.

## Exact odd-coefficient consequence

Write

$$
\begin{aligned}
A_\beta&=\beta M\beta,\\
B_{\beta,v}&=\beta M(v\alpha)+(v\alpha)M\beta,\\
C_{\alpha,v}&=(v\alpha)M(v\alpha).
\end{aligned}
$$

The coefficients of the full equation in (2) are exactly

$$
\begin{aligned}
C_{\alpha,v}u_1(v)&=0,\\
C_{\alpha,v}u_0-B_{\beta,v}u_1(v)&=0,\\
A_\beta u_1(v)-B_{\beta,v}u_0&=0,\\
A_\beta u_0&=0.
\end{aligned}
\tag{7}
$$

The first line is the raw equation in (3). Multiply the second line on the left by $v$. The term involving $C_{\alpha,v}$ and the term with outer factor $v\alpha$ both vanish. Thus

$$
v\beta M\bigl(v\alpha u_1(v)\bigr)=0.
$$

At each $v$, the actual primitive decomposition is

$$
\alpha u_1(v)=Dc(v)+L^{s-1}P_{u_1}(v),
$$

and the fixed Lefschetz identity gives

$$
M\bigl(v\alpha u_1(v)\bigr)
=vc(v)+\frac1s\iota_vP_{u_1}(v).
$$

Using oddness of $\beta$ therefore proves the exact necessary condition

$$
\boxed{\beta Q_{u_1}(v)=0\qquad(v\in W).}
\tag{8}
$$

The vector in the rank-one action remains the argument of $P_{u_1}$. No coefficientwise Casimir assertion is used. Equation (8) comes from the actual mixed $\tau$ row and uses the same $\beta$ as every other line of (7).

## Uniform exterior coefficient rank

For every nonzero form $z\in E^{2s+4}$,

$$
\boxed{
\operatorname{rank}\bigl[E^{2s+3}\longrightarrow E^{4s+7},
\ \beta\longmapsto\beta z\bigr]
\ge R_s,
\qquad R_s=\binom{4s+2}{2s+3}.
}
\tag{9}
$$

At a decomposable form $z=e_1\cdots e_{2s+4}$, the nonzero products are indexed by the $(2s+3)$-subsets of the complementary $4s+2$ basis vectors. These products are independent, so the rank is exactly $R_s$.

For an arbitrary nonzero $z$, choose a basis with a nonzero coefficient on that decomposable monomial and use a diagonal one-parameter subgroup whose unique highest exterior weight is that monomial. This degenerates the projective $\operatorname{GL}(W)$ orbit of $z$ to a decomposable form. Multiplication rank is constant along the orbit and cannot increase at its limit. This proves (9) uniformly. The argument concerns unrestricted exterior multiplication; it need not preserve $L$, $\alpha$, or the actual cubic image space.

Now let $Q\in\mathcal Q_\alpha$ be nonzero. Choose one nonzero exterior coefficient $z$ of the polynomial $Q$. Extracting that coefficient after multiplication is a linear projection of the map $\beta\mapsto\beta Q$. Consequently

$$
\boxed{
\operatorname{rank}\bigl[E^{2s+3}\longrightarrow
\operatorname{Sym}^3W^*\otimes E^{4s+7},
\ \beta\longmapsto\beta Q\bigr]\ge R_s.
}
\tag{10}
$$

The selected coefficient may depend on $Q$. This does not choose a separate odd coefficient: (10) is a rank bound for the one actual parameter $\beta$ acting on the entire polynomial.

## Uniform cutoff

For $s\ge1$, set $m=2s+1$. Then

$$
\frac{\binom{2m}{m+2}}{\binom{2m}{m}}
=\frac{m(m-1)}{(m+1)(m+2)}\ge\frac14
\qquad(m\ge3).
$$

The central coefficient is at least the average coefficient in $(1+x)^{2m}$. Therefore

$$
\boxed{R_s\ge\frac{16^s}{4s+3}.}
\tag{11}
$$

For the source cap, both $d_1$ and $d_3$ in (4) are at most $n\binom ns$. Hence

$$
B_s\le\left(2n^2+8n\binom n3\right)\binom ns
<2n^4\binom ns.
$$

Also

$$
\frac{\binom{3s+3}{s}}{\binom{3s}{s}}
=\prod_{j=1}^3\frac{3s+j}{2s+j}<\left(\frac32\right)^3,
\qquad
\binom{3s}{s}\le\left(\frac{27}{4}\right)^s,
$$

where the latter inequality is the single-coefficient bound in $(1+1/2)^{3s}$. In particular,

$$
\boxed{B_s<2n^4\left(\frac{27}{4}\right)^{s+1}.}
\tag{12}
$$

For $s\ge3$, use $n\le4s$ and $4s+3\le5s$. Equations (11)--(12) imply

$$
\frac{R_s}{B_s}
>\frac{(64/27)^s}{(27/2)n^4(4s+3)}
>\frac{(64/27)^s}{2^{15}s^5}.
\tag{13}
$$

Finally,

$$
\left(\frac{64}{27}\right)^3>12,
\qquad
12^{12}=\frac92\,2^{15}\,36^5.
$$

The first inequality follows, for example, by squaring $2^8>3^5$. Thus $(64/27)^{36}>2^{15}36^5$. For integers $s\ge36$,

$$
\left(1+\frac1s\right)^5
\le\frac1{1-5/s}
\le\frac{36}{31}<\frac{64}{27},
$$

using the geometric majorant of the binomial expansion. Hence $(64/27)^s/s^5$ is increasing in this range. We conclude

$$
\boxed{R_s>B_s\qquad(s\ge36).}
\tag{14}
$$

All comparisons are uniform scalar estimates. No exterior matrix is evaluated at the cutoff.

## One odd coefficient detects the actual image

Fix an even coefficient $\alpha$ satisfying the cap (4), and let $m_\alpha=\dim\mathcal Q_\alpha\le B_s$. Consider the closed incidence

$$
\mathcal Z_\alpha
=\{(\beta,[Q])\in E^{2s+3}\times\mathbb P(\mathcal Q_\alpha):
\beta Q=0\}.
$$

For a fixed $[Q]$, equation (10) imposes at least $R_s$ independent linear conditions on the one coefficient $\beta$. Consequently

$$
\dim\mathcal Z_\alpha
\le\dim E^{2s+3}+m_\alpha-1-R_s
<\dim E^{2s+3}.
$$

Projection from the projective source is proper, so the bad-coefficient image is closed and proper. Its complement is a nonempty Zariski-open set $\mathcal O_{\rm det}(\alpha)$ with

$$
\boxed{
\beta\in\mathcal O_{\rm det}(\alpha),\quad
Q\in\mathcal Q_\alpha,\quad \beta Q=0
\quad\Longrightarrow\quad Q=0.
}
\tag{15}
$$

This uses the whole actual image simultaneously. There is no independent choice of $\beta$ for different polynomial coefficients, rotation weights, or raw source vectors.

For $\alpha$ satisfying both (4) and (5), equations (7)--(8) and (15) force every full linear kernel to have

$$
u_1(v)=v\xi\quad\text{in }B.
\tag{16}
$$

Thus the full linear kernel has been reduced to the actual forced family by a condition on the unrestricted odd coefficient.

## Intersecting the actual forced open

It remains to choose the same pair so that the forced family in (16) has no full kernel. The [Hodge forced theorem](20261027-hodge-coefficient-forced-injection.md#full-forced-consequence) constructs a pair in

$$
\mathcal A\times E^{2s+3}
$$

with no reduced full forced kernel. Although that construction uses a compact primitive odd coefficient, the assertion itself is injection of a fixed-source polynomial matrix on

$$
B\oplus E^{2s-1},\qquad
(u_0,\xi)\longmapsto
T^{\alpha,\beta}_{\tau,v}(\tau u_0+v\xi).
$$

Choose one maximal minor $f(\alpha,\beta)$ nonzero at that witness. It is a polynomial in the actual coefficients. The set

$$
\mathcal A_{\rm for}
=\{\alpha\in\mathcal A:f(\alpha,\cdot)\text{ is not identically zero}
\}
\tag{17}
$$

is nonempty and Zariski open: its complement is the common zero set of the coefficients of $f$ when expanded as a polynomial in $\beta$. For every $\alpha\in\mathcal A_{\rm for}$, the forced-good fiber $\{\beta:f(\alpha,\beta)\ne0\}$ is a nonempty open in the full odd coefficient space.

Choose one $\alpha$ in the intersection of $\mathcal A_{\rm for}$ with the nonempty cap and strong-symbol opens. This is possible because all are opens of the same irreducible $\mathcal A$. They have a real point by density of the compatible real form. For this fixed $\alpha$, choose one $\beta$ in

$$
\mathcal O_{\rm det}(\alpha)
\cap\{\beta:f(\alpha,\beta)\ne0\}.
\tag{18}
$$

Both sets are nonempty opens of the same unrestricted exterior space, so they intersect. A real coefficient may again be chosen by density.

At this pair, every full linear kernel has the forced form (16), and the second condition in (18) makes that forced kernel zero. This proves (2).

Compact positivity is not being reapplied to the final unrestricted $\beta$. Its earlier use supplied one nonzero forced minor; the present argument uses the resulting algebraic open and its nonempty fibers. Thus no compact-odd restriction is silently combined with an unrestricted-coefficient incidence.

## Improved cutoff

The [full cubic residual rank theorem](20261027-full-cubic-residual-rank.md#uniform-minimum) retains all polynomial coefficients of a nonzero residual $Q(v)=\rho_vP(v)$, rather than extracting one exterior coefficient as in (10). Its exact uniform minimum is

$$
\boxed{
\operatorname{rank}\bigl[\beta\mapsto\beta Q\bigr]\ge r_s,
\qquad
r_s=
\binom{4s+2}{2s+3}
+(2s+4)\binom{4s+2}{2s+2}
-\binom{2s+4}{3}.
}
\tag{19}
$$

The [analytic comparison with the actual raw cap](20261027-full-cubic-residual-rank.md#comparison-with-the-raw-space) proves

$$
\boxed{r_s>B_s\qquad\text{for every integer }s\ge10.}
\tag{20}
$$

The bound uses the same $B_s$ from (4). It applies to every nonzero member of the actual $\mathcal Q_\alpha$, without requiring that this space be invariant under the symplectic group.

**Corollary.** The full reduced homogeneous degree-one vanishing statement (2), including its real witness and generic promotion, holds for every $s\ge10$, equivalently every odd $q\ge23$.

Indeed, replace $R_s$ by $r_s$ in the projective incidence proving (15), and use (20). The even-coefficient cap and strong-symbol opens are available throughout this range. Equations (16)--(18) then give the same forced reduction and the same intersection in the full odd-coefficient fiber. No other step changes, and there is still one actual pair $(\alpha,\beta)$ throughout. The scalar-form proof above remains a separate sufficient argument for $q\ge75$.

## Promotion and scope

Stack all cubic polynomial coefficients of

$$
(u_0,u_1)\longmapsto
T^{\alpha,\beta}_{\tau,v}(\tau u_0+u_1(v))
$$

on the fixed source $(\mathbb C\tau\oplus W^*)\otimes B$. Its entries are polynomial in $(\alpha,\beta)$. The witness above supplies a nonzero maximal minor, proving a nonempty rank open in $\mathcal A\times E^{2s+3}$ and in the full even--odd coefficient space.

The conclusion is absence of reduced homogeneous degree-one polynomial kernels for every odd $q=2s+3\ge23$, with $L$ fixed. The numerical cutoff is sufficient rather than optimized. The argument neither proves RC nor controls homogeneous kernels of degree two or higher.
