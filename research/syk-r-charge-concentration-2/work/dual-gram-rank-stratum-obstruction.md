# Dual Gram rank-stratum obstruction

Date: 2026-10-25. Author: Lacia research team. Status: an exact parametric obstruction to an abstract inference, awaiting independent review. The unit entry was read in full and the Markdown style skill was applied. No finite exterior instance, enumeration, or numerical rank computation was used.

The [dual Gram rank theorem](dual-gram-highest-weight-rank.md) proves the actual exterior bound

$$
\operatorname{rank}(T_a^*QT_a)\ge\binom{q+5}{4}
\qquad(a\ne0).
\tag{1}
$$

To use (1) over all sources, one needs more information about its low-rank source strata. This note shows why positivity on a real form, irreducibility of the tensor slots, a small ordinary tensor rank-stratum slope, and a large uniform dual rank do not supply that information by themselves. The example is a different tensor family, not an exterior source or a counterexample to the research conjecture.

## Tensor family

Let $d\ge2v$ and $v\ge10$ be arbitrary integers. Give $V=\mathbb C^d$ and $E=\mathbb C^v$ their standard symmetric forms. Set

$$
\mathcal A=V,\qquad
\mathcal C=V\otimes E,\qquad
\mathcal P=\operatorname{Sym}^2_0V\otimes E,
\qquad
h=\dim\operatorname{Sym}^2_0V=\frac{(d-1)(d+2)}2.
\tag{2}
$$

The three slots are irreducible for $\operatorname{SO}(d,\mathbb C)\times\operatorname{SO}(v,\mathbb C)$. The subscript $0$ means trace zero. Equip the target with the trace pairing in the first factor and the standard pairing in the second. This pairing is positive definite on real coefficients.

For $a,b\in V$, write

$$
\sigma(a,b)=\frac{ab^{\mathsf T}+ba^{\mathsf T}}2
-\frac{a^{\mathsf T}b}{d}I_d.
\tag{3}
$$

An actual coefficient is a tuple $\delta=(\delta_1,\ldots,\delta_v)$, and the equivariant tensor is

$$
R_\delta(a)=T_a(\delta)
=\bigl(\sigma(a,\delta_1),\ldots,\sigma(a,\delta_v)\bigr).
\tag{4}
$$

If $a\ne0$, then $\sigma(a,b)=0$ implies $b=0$. Indeed, (3) would equate a matrix of rank at most two with a scalar identity matrix. Since $d>2$, that scalar is zero. The remaining identity $ab^{\mathsf T}+ba^{\mathsf T}=0$ forces $b=0$, as is seen from a coordinate with $a_i\ne0$. Consequently

$$
\operatorname{rank}T_a=dv\quad(a\ne0),
\qquad
R_\delta\text{ is injective whenever }\delta\ne0.
\tag{5}
$$

Thus the coefficient-to-target slice has full column rank at every nonzero source, while the source-to-target row is injective at every nonzero coefficient.

## Ordinary tensor estimate

Use invariant positive Hermitian products for the compact real form. Rescale the tensor so that its source Gram operator is the identity. Irreducibility and traces give the coefficient and target Gram scalars

$$
\mu=\frac{d}{dv}=\frac1v,
\qquad
\nu=\frac{d}{vh}.
\tag{6}
$$

The ordinary three-projection rank-stratum argument therefore has slope

$$
\lambda=\mu+\nu
=\frac1v\left(1+\frac{d}{h}\right)
<\frac1v\left(1+\frac2{d-1}\right)
\le\frac{21}{190}<\frac18.
\tag{7}
$$

In particular, this family has the same type of small ordinary tensor slope that is useful for the actual shifted row. There is no conflict with the corresponding rank-stratum estimate: the unique nonzero ordinary rank is $dv$, and $\lambda dv=d+d^2/h>d$.

## Dual rank

Put

$$
\alpha=\frac12,\qquad \beta=\frac12-\frac1d>0.
$$

Direct expansion of the trace pairing gives

$$
\operatorname{tr}\bigl(\sigma(a,b)^2\bigr)
=\alpha(a^{\mathsf T}a)(b^{\mathsf T}b)
+\beta(a^{\mathsf T}b)^2.
\tag{8}
$$

The fixed-source quadratic form is consequently

$$
F_a(\delta)
=Q(T_a\delta,T_a\delta)
=\alpha(a^{\mathsf T}a)\sum_{j=1}^v\delta_j^{\mathsf T}\delta_j
+\beta\sum_{j=1}^v(a^{\mathsf T}\delta_j)^2.
\tag{9}
$$

Its coefficient Gram matrix $D_a$ consists of $v$ equal blocks

$$
\alpha(a^{\mathsf T}a)I_d+\beta aa^{\mathsf T}.
\tag{10}
$$

When $a^{\mathsf T}a\ne0$, each block is invertible: its eigenvalues are $\alpha(a^{\mathsf T}a)$ on $a^\perp$ and $(\alpha+\beta)(a^{\mathsf T}a)$ along $a$. When $a\ne0$ is isotropic, each block has rank one. Hence

$$
\boxed{
\operatorname{rank}D_a=
\begin{cases}
dv,&a^{\mathsf T}a\ne0,\\
v,&a\ne0,\ a^{\mathsf T}a=0.
\end{cases}}
\tag{11}
$$

The uniform nonzero-source dual rank is the arbitrarily large number $v$. Nevertheless, its minimum-rank source stratum is the punctured affine quadric, of dimension $d-1>v$. Thus no rank-stratum bound with slope below one follows from (5)–(7), even with a uniform dual rank tending to infinity.

This failure produces actual generic critical sources in this tensor family. For isotropic $a$, the critical equation $D_a\delta=0$ is equivalent to

$$
a^{\mathsf T}\delta_j=0\qquad(1\le j\le v).
\tag{12}
$$

For generic $\delta$, the span of its columns is a nondegenerate $v$-plane. Its orthogonal complement has dimension $d-v$. Its isotropic projective quadric therefore has dimension $d-v-2$, which is positive in the stated range. Every point of that quadric satisfies (12).

## Large-corank hypersurface

The coefficient-indexed source Gram is equally explicit. Let $\Delta$ be the matrix with columns $\delta_j$ and put

$$
f(\delta)=\sum_{j=1}^v\delta_j^{\mathsf T}\delta_j.
$$

Equation (9), now read as a quadratic form in $a$, gives

$$
G_\delta=R_\delta^*QR_\delta
=\alpha f(\delta)I_d+\beta\Delta\Delta^{\mathsf T}.
\tag{13}
$$

The equation $f=0$ defines an irreducible complex quadric hypersurface. On it,

$$
\operatorname{corank}G_\delta\ge d-v.
\tag{14}
$$

Equality holds on the nonempty open where $\Delta$ has full column rank. Such coefficients exist on $f=0$: take mutually orthogonal columns with nonzero squared lengths summing to zero. On that open, $\Delta^{\mathsf T}$ is surjective and $\Delta$ is injective, so $\Delta\Delta^{\mathsf T}$ has rank $v$.

At every nonzero real coefficient, in contrast, $G_\delta$ is positive definite by (5). Thus a nondegenerate real witness and injectivity of the actual row coexist with an arbitrarily large complex corank on a codimension-one locus. The collective conormal along the generic part of this hypersurface has dimension one, consistently with differentiating (13): on its kernel $J=\ker\Delta^{\mathsf T}$, the derivative is $\alpha\,df\,(\cdot^{\mathsf T}\cdot)|_J$.

## Scope

The actual exterior theorem (1) remains useful: for a fixed source it charges polynomially many independent coefficient conditions, and it excludes any sufficiently small prescribed source family by incidence. It also supplies a nonzero quadratic covariant at every nonzero source. What (1) does not provide is a general bound for the dimensions of its dual-rank source strata.

The family above has positive real Gram forms, irreducible tensor slots, a small ordinary rank-stratum slope, an everywhere-injective nonzero row, no zero dual quadratic form, and arbitrarily large minimum dual rank. Yet its high-corank Gram locus is a hypersurface. Therefore a proof excluding the remaining actual exterior high-corank locus must use additional structure of the exterior products or of the sources that occur there. No conclusion about the actual exterior degeneracy locus is inferred from this separate family.
