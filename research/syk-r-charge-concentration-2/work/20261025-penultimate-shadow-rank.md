# Penultimate shadow improves actual multiplier rank

Date: 2026-10-25. Author: Lacia research team.

Status: a uniform actual multiplier-rank theorem and exact rank-stratum reductions, awaiting independent review. The new bound improves $\rho(b)\ge q+1$ to $\rho(b)\ge\sqrt2\,q+O(1)$. It applies to every balanced coefficient and every nonzero column class, including the class with no linear annihilator. No ten-multiplier theorem or new RC range is proved.

The [unit entry](../ENTRY.md) was reread in full. No finite exterior instance, enumeration, or numerical rank calculation is used. This follows the [actual multiplier note](20261025-actual-multiplier-high-factor-incidence.md) and the [primitive-curvature note](20261025-primitive-curvature-duality.md).

## Actual setup

Let $q\ge5$ be odd, let $\dim R=n=3q-2$, put $E=\Lambda R$ and $t=q-3$, and let $\gamma\in E_q$ be balanced. Write

$$
K=\operatorname{Ann}(\gamma),\qquad
H=K/(\gamma),\qquad A=H^q,\qquad B=H^{q+1}.
$$

For $0\ne b\in B$, let

$$
r=\rho(b)=\operatorname{rank}\left(E_t\longrightarrow H^{2q-2},\quad D\longmapsto Db\right).
$$

All cohomology multiplications retain their incoming $\gamma$-boundaries. For literal products, choose a cycle representative of $b$; products of this representative with cycles are unchanged by any incoming boundary change.

Define the final and penultimate cyclic pieces

$$
T_b=E_tb\subset H^{2q-2},\qquad
U_b=E_{t-1}b\subset H^{2q-3},\qquad
\dim T_b=r,\quad \dim U_b=h.
\tag{1}
$$

Let $\partial_t(r)$ be the Kruskal–Katona lower-shadow function for $r$ distinct $t$-subsets. Explicitly, if

$$
r=\binom{a_t}{t}+\binom{a_{t-1}}{t-1}+\cdots+\binom{a_j}{j},
\qquad a_t>a_{t-1}>\cdots>a_j\ge j,
$$

is its canonical binomial expansion, then

$$
\partial_t(r)=\binom{a_t}{t-1}+\binom{a_{t-1}}{t-2}+\cdots+\binom{a_j}{j-1}.
$$

## Penultimate-shadow inequality

**Theorem.** Every balanced coefficient and every nonzero $b\in B$ satisfy

$$
\boxed{
\partial_{q-3}(\rho(b))
\le (\rho(b)-q)(2q-2).
}
\tag{2}
$$

The two sides arise from different constraints on the same actual penultimate space $U_b$.

First put

$$
W_b=bK_q\subset E_{2q+1}.
$$

The literal transpose of the multiplier map gives $\dim W_b=r$. Likewise the transpose of $E_{q-4}\to H^{2q-3}$, $F\mapsto Fb$, is the literal map

$$
B\longrightarrow E_{2q+2},\qquad c\longmapsto bc.
$$

The [balanced principal-generation theorem](balanced-transverse-lift.md#balanced-principal-generation) gives $K_{q+1}=RK_q$. Boundaries in degree $q+1$ are killed by $b$, so

$$
\boxed{h=\dim(bB)=\dim(RW_b).}
\tag{3}
$$

This identity is where the actual cohomology quotient is used; it does not substitute an ambient cyclic space for $U_b$.

Choose initial monomials for the literal space $W_b\subset E_{n-t}$. Complementing their supports gives a family of $r$ distinct $t$-subsets. Every member of its lower $(t-1)$-shadow is the complement of the leading support of a vector multiple of an element of $W_b$. Distinct such supports give independent elements of $RW_b$. Kruskal–Katona therefore yields

$$
h\ge\partial_t(r).
\tag{4}
$$

For the upper bound, multiplication identifies $U_b$ with an $h$-dimensional linear space of matrices

$$
U_b\longrightarrow\operatorname{Hom}(R,T_b),\qquad
w\longmapsto(x\longmapsto xw).
$$

The image lies in $T_b$ because $w\in E_{t-1}b$. Every nonzero $w$ has rank at least $q+1$ by the [sharp actual linear-shadow theorem](balanced-linear-shadow-threshold.md#sharp-rank-of-one-class). In particular the displayed map is injective.

Inside $\mathbb P\operatorname{Hom}(R,T_b)$, the variety of matrices of rank at most $q$ has codimension

$$
(r-q)(n-q)=(r-q)(2q-2).
$$

The projective linear space $\mathbb P(U_b)$ avoids that determinantal variety. The projective dimension theorem consequently gives

$$
h\le(r-q)(2q-2).
\tag{5}
$$

Equations (4)–(5) prove (2). No generic-matrix hypothesis is involved: the determinantal variety is used only to bound the dimension of the actual matrix space supplied by cohomology.

## Explicit rank bound

**Corollary.** For every odd $q\ge7$, every balanced $\gamma$, and every $0\ne b\in B$,

$$
\boxed{
\rho(b)\ge
\left\lceil\frac{\sqrt{8q^2+24q+1}-7}{2}\right\rceil.
}
\tag{6}
$$

In particular this is at least $q+2$ throughout that range, and its leading growth is $\sqrt2\,q$.

The preceding multiplier theorem gives $r\ge q+1=t+4$. When $r\le2t$, write

$$
r=t+1+s,\qquad 0\le s\le t-1.
$$

The canonical binomial expansion consists of $\binom{t+1}{t}$ followed by $s$ terms equal to one. Thus its exact lower shadow is

$$
\partial_t(r)
=\frac{t(t+1)}2+s(t-1)-\frac{s(s-1)}2.
\tag{7}
$$

Substitution in (2), using $t=q-3$, gives

$$
r^2+7r\ge2q^2+6q-12,
$$

which is precisely (6).

If $r>2t$, the same conclusion is automatic: for $q\ge7$ the right side before taking the ceiling in (6) is at most $2t+1=2q-5$. After squaring positive quantities, this follows from

$$
q^2-6q+1=(q-3)^2-8>0.
$$

Finally, the radical bound is strictly greater than $q+1$ because

$$
8q^2+24q+1-(2q+9)^2
=4(q^2-3q-20)>0
\qquad(q\ge7).
$$

The argument is an analytic interval proof and uses no exterior-instance calculation. The exact inequality (2) remains valid also at odd $q=5$; no separate finite computation is required.

## Actual conormal quotient

There is a direct rank-stratum target that retains both kernels of the same class. Put

$$
J_b=\ker(E_t\to A^*,\ D\mapsto Db),\qquad
C_b=\ker(A\to E_{2q+1},\ a\mapsto ba).
$$

Both have codimension $r$ in their respective spaces. Let $X_r\subset\mathbb P(B)$ denote a locally closed locus of multiplier rank exactly $r$.

At a point $b$ of a smooth constant-rank stratum, every tangent variation $c\in B$ satisfies

$$
cC_b\subset W_b.
\tag{8}
$$

This is the ordinary derivative condition for a rank-$r$ map, applied to the actual literal multiplication map $a\mapsto ba$. Pairing (8) with $J_b=W_b^\perp$ identifies its determinantal conormal image with

$$
J_bC_b\subset H^{2q-3}=B^*.
$$

Consequently, with

$$
\kappa(b)=\dim\bigl(B^*/(J_bC_b)\bigr),
$$

one has

$$
\boxed{\dim X_r\le\kappa(b)-1}
\tag{9}
$$

at a general smooth point of each component. It would therefore suffice to establish $\kappa(b)\le10r$ on the relevant rank strata. For ten independent multipliers only $r\le\dim E_t-10$ is relevant, since a smaller multiplier kernel cannot contain their span.

The two losses in this quotient can be separated exactly. Put $L_b=E_tC_b\subset B^*$ and let

$$
\mathcal R_b=\ker(E_t\otimes C_b\to B^*)
$$

be its actual cohomology product-relation space. Write $\overline{\mathcal R}_b$ for its image in $(E_t/J_b)\otimes C_b$. Then

$$
0\longrightarrow
\frac{(E_t/J_b)\otimes C_b}{\overline{\mathcal R}_b}
\longrightarrow B^*/(J_bC_b)
\longrightarrow B^*/L_b
\longrightarrow0.
\tag{10}
$$

If $a=\dim A$, this gives

$$
\boxed{
\kappa(b)=\dim(B^*/L_b)+r(a-r)-\dim\overline{\mathcal R}_b.
}
\tag{11}
$$

The final quotient $B^*/L_b$ is the degree-$(2q-3)$ part of $H/(EC_b)$. The relation space in (10) retains the actual principal boundaries. Neither term has yet been bounded sufficiently in $r$; replacing either by an unrelated generic relation space would lose the needed condition.

## Gauge-invariant square

The literal symmetric product

$$
\beta:B\times B\longrightarrow E_{2q+2},\qquad
\beta(b,c)=\widetilde b\widetilde c
\tag{12}
$$

is independent of both cycle representatives. Every boundary change is a multiple of $\gamma$, which is killed by the other cycle. Hence $Q(b)=\beta(b,b)=\widetilde b^2$ is a well-defined quadratic map, and

$$
\operatorname{rank}(dQ_b)=\dim(bB)=h.
\tag{13}
$$

Thus (2) bounds the rank of this actual square-map derivative as well as the penultimate cyclic space.

Every class with a nonzero cohomological linear annihilator lies in $Q^{-1}(0)$: the Cartan normalization gives a representative with a vector factor, whose square vanishes, and (12) makes the conclusion intrinsic. No converse is asserted.

At a point of the zero-square locus, the transpose of its derivative has image

$$
E_{q-4}b\subset H^{2q-3}.
$$

Accordingly, for a stratum satisfying both the rank and zero-square conditions, the available actual conormal space contains

$$
J_bC_b+E_{q-4}b.
\tag{14}
$$

This gives an additional boundary-retaining condition on the locus with linear annihilators. For classes with no linear annihilator, the square may or may not vanish; the identities above do not exclude scalar primitive curvature in that case.

## Remaining requirement

The proved uniform advance is the exact inequality (2) and its radical consequence (6). These remove more small multiplier ranks while keeping the same actual coefficient and all principal boundaries. Ten-column separation still requires bounds on the dimensions of the surviving rank strata. Equations (9)–(11) give a concrete sufficient target for that step, but no estimate of $\kappa(b)$ strong enough for ten multipliers is supplied here.
