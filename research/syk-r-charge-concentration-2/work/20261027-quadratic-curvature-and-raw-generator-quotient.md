# Quadratic curvature and the raw generator quotient

Date: 2026-10-27. Author: Lacia.

Status: an exact identification between the first primitive curvature and the raw quadratic generators surviving modulo the degree-one part of the full contraction module, awaiting independent review. It separates the source parameters available to boundary absorption from the genuine quadratic-generator contribution. The scalar curvature direction and scalar quadratic source are both retained. No upper bound on the remaining low-rank absorption incidence, or projected $9\rho$ estimate, is proved.

The [unit entry](../ENTRY.md) was reread in full and the Markdown style skill was applied. No finite exterior instance, enumeration, or numerical rank calculation is used.

## Actual source and curvature

Let $q\ge5$ be odd, $\dim R=n=3q-2$, and write $E=\Lambda R$, $S=\operatorname{Sym}(R^*)$, $t=q-3$, and $a=2q-2$. Fix a balanced coefficient $\gamma\in E_q$, with

$$
\Gamma=\gamma\wedge:E_{q-1}\xrightarrow{\sim}E_{2q-1},
\qquad Q=E/(\gamma).
$$

Choose an actual cycle representative $b\in\operatorname{Ann}(\gamma)^{q+1}$ of a nonzero cohomology class. Put

$$
J=\ker(E_t\xrightarrow{b}H_\gamma^{2q-2}),
\qquad \widehat B=J^\perp=bH_\gamma^q\subset E_{2q+1}.
$$

The actual primitive is unique:

$$
Fb=\gamma\pi(F),\qquad \pi(F)\in E_{q-2},\qquad F\in J.
\tag{1}
$$

For the relation module

$$
K=\ker(E\otimes J\longrightarrow EJ),
$$

with generator degree $t$, define

$$
\Theta\left(\sum_i A_i\otimes F_i\right)
=\sum_i A_i\pi(F_i).
\tag{2}
$$

This has degree one and takes values in $\operatorname{Ann}(\gamma)$. Its linear-relation part is zero: it has exterior degree $q-1$, where multiplication by $\gamma$ is injective. Set

$$
\boxed{L_b=\Theta(K_{q-1})\subset\operatorname{Ann}(\gamma)^q.}
\tag{3}
$$

Thus $L_b$ is the image of the first potentially nonzero curvature, arising from quadratic relations of $J$. It is the image denoted $\operatorname{im}\Theta_1$ in the [primitive curvature duality note](20261025-primitive-curvature-duality.md#first-obstruction-transpose). It is retained as a literal subspace; it may contain the boundary line $\mathbb C\gamma$.

## Quadratic projection modulo linear generation

Let

$$
M=\ker\left[S\otimes\widehat B\xrightarrow{x\wedge}
S(1)\otimes E_{2q+2}\right],
\qquad P=b\mathscr K_\gamma\subset M.
$$

The raw module $P$ is generated in degree two. Its full generator map is

$$
\phi_b:Q^a\twoheadrightarrow P_2,
\qquad
\phi_b([u])(x)=b\,x\Gamma^{-1}(xu).
\tag{4}
$$

The full contraction module has $M_0=0$ and

$$
M_1\cong G_J:=\{c\in E_{2q}:Rc\subset\widehat B\}
=\{c\in E_{2q}:Jc=0\},
\qquad c\longmapsto(x\longmapsto xc).
\tag{5}
$$

Consequently its degree-two minimal-generator quotient is $M_2/(S_1M_1)$. The actual part supplied by $P$ is

$$
\overline P_2
=\operatorname{im}\bigl[P_2\longrightarrow M_2/(S_1M_1)\bigr]
\cong P_2/(P_2\cap S_1M_1).
\tag{6}
$$

**Theorem.** Top exterior pairing induces a canonical isomorphism

$$
\boxed{\overline P_2\cong L_b^*.}
\tag{7}
$$

More explicitly,

$$
\boxed{
\phi_b([u])\in S_1M_1
\quad\Longleftrightarrow\quad
\operatorname{top}(u\theta)=0\quad\text{for every }\theta\in L_b.
}
\tag{8}
$$

In particular,

$$
\dim\overline P_2=\dim L_b.
\tag{9}
$$

There is no multiplier-rank threshold in this statement.

## One constant correction

First, membership on the left side of (8) is equivalent to the existence of a constant $h\in E_{2q-1}$ satisfying

$$
\boxed{Fh=\pi(F)u\qquad(F\in J).}
\tag{10}
$$

Indeed, membership means that

$$
\phi_b([u])(x)=xC(x)
$$

for a linear polynomial $C(x)$ with values in $G_J$. Since $b$ has even degree, universal-vector Koszul exactness gives

$$
b\Gamma^{-1}(xu)=C(x)+xh
\tag{11}
$$

for one constant $h\in E_{2q-1}$. The [constrained-operator calculation](actual-raw-boundary-low-rank-incidence-20261027.md#constrained-linear-operator) gives, directly from (1),

$$
F\bigl(b\Gamma^{-1}(xu)-xh\bigr)
=x\bigl(\pi(F)u-Fh\bigr).
\tag{12}
$$

The bracket has degree $n-2$. Being killed by every $x\in R$ makes it zero. Equations (5) and (12) prove (10). Conversely (10) makes the linear polynomial in (12) take values in $G_J$, so (11) supplies the required element of $S_1M_1$.

## Only quadratic curvature survives this degree

Condition (10) asks that the assignment

$$
F\longmapsto\pi(F)u\in E_{n-2}
$$

extend to an $E$-linear map $EJ\to E$ of degree $2q-1$. Its value on a homogeneous relation of coefficient degree $j$ is

$$
\Theta(\sigma)u,
\qquad
\deg\bigl(\Theta(\sigma)u\bigr)=3q-4+j.
\tag{13}
$$

For $j=1$, the curvature itself is zero by balance. For $j=2$, (13) is top exterior degree $n$, and vanishing is exactly orthogonality to $L_b$. For $j\ge3$, (13) exceeds $n$ and vanishes automatically. Thus orthogonality on the right side of (8) is precisely the condition that the assignment kill every relation.

When it does, the descended map $EJ\to E$ extends to $E\to E$, because the exterior algebra is injective over itself. There is also an elementary graded proof. Extend the functional $F\mapsto\operatorname{top}(f(F))$ from $(EJ)_{n-(2q-1)}$ to $E_{n-(2q-1)}$, and represent it by top pairing with some $h\in E_{2q-1}$. For arbitrary homogeneous $F\in EJ$, test $f(F)-Fh$ against every complementary exterior form. $E$-linearity and perfect top pairing make all tests zero, so $f(F)=Fh$. This produces (10), proving sufficiency. Necessity follows by applying the relation to $h$.

This establishes (8) without a hypothesis on the degrees of the generators of $K$.

## Exact quotient and boundary retention

Every $\theta\in L_b$ is a $\gamma$-cycle. Therefore top pairing with $L_b$ annihilates the incoming subspace $\gamma E_{q-2}\subset E_a$, and gives a surjective map

$$
Q^a\twoheadrightarrow L_b^*.
$$

Its kernel is exactly the preimage of $S_1M_1$ in (8). This kernel contains $\ker\phi_b$, since a zero projected quadric certainly belongs to $S_1M_1$. The map consequently descends through $P_2$, with kernel $P_2\cap S_1M_1$, proving (7).

Equivalently, the transpose of (4) identifies $L_b$ with a subspace of the literal coefficient span of the actual factor family $\kappa_x(E_t b)$. This is a restriction arising from the primitive relations, not an arbitrary subspace of the quadratic source.

The scalar direction is explicit. If $\gamma\in L_b$, then the functional $[u]\mapsto\operatorname{top}(\gamma u)$ occurs in (7), so this part of the full scalar quadratic source survives modulo $S_1M_1$. Passing prematurely to the cohomological hyperplane would lose that information. The formulas are gauge invariant: changing $b$ by $\gamma v$ changes $\pi(F)$ by $Fv$ and changes no relation curvature or projected polynomial.

## Consequence for absorption

All actual quadrics that can be written using the first-colon vectors have source parameters in the annihilator of $L_b$. The [low-rank absorption theorem](actual-raw-boundary-low-rank-incidence-20261027.md) therefore requires its large rank-at-most-three family to lie entirely in this specified part of $P_2$.

If $L_b=0$, then every raw quadratic generator lies in $S_1M_1$. This does not imply that every raw high syzygy becomes a boundary: relations among the degree-one generators can still obstruct lifting a high cycle. Conversely, a nonzero $L_b$ measures exactly how many independent raw quadrics survive as genuine quadratic generators of $M$; it does not on its own bound the high absorption space.

The moving-column obstruction uses the compatible restriction $\Theta(\ker\gamma)$ in the [moving-curvature theorem](20261027-compatible-curvature-and-moving-column-tangent.md). Equation (7) identifies a different, low-degree part of that same actual curvature map with the polynomial-module side. An estimate relating these compatible curvature pieces or bounding the low-rank incidence is still needed for projected conormal control.
