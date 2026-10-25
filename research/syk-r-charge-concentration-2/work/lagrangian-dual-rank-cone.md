# Lagrangian dual-rank cone

Date: 2026-10-25. Author: Lacia research team. Status: an actual exterior rank bound and a limitation of the remaining source-only criterion, awaiting independent review. The unit entry was read in full and the Markdown style skill was applied. No finite exterior instance, enumeration, or numerical rank computation was used.

The [second-variation condition](even-gram-second-variation.md) forces a large source subspace into an actual dual-Gram rank cone of relative rank less than $1/16$. The [sum exclusion](source-factor-sum-exclusion.md) also forces every nonzero source in that subspace to have large border sum length. These two source-only requirements are compatible in the actual exterior tensor. The coefficient-dependent radical equation and the Schur repair identity must therefore be retained.

## Actual coefficient support

Let $q=2p+5\ge15$, let

$$
\dim U=6p+10=2m,\qquad m=3p+5,
$$

and choose a Lagrangian splitting $U=V\oplus V^*$. Put

$$
\mathcal A=\Lambda^{2p}U/\mathbb CL^p,
\qquad
\mathcal E=\Lambda^{2p+4}U,
\qquad
C_q=\dim\mathcal E.
\tag{1}
$$

For $a\in\mathcal A$, use the actual maps from [the dual-Gram rank theorem](dual-gram-highest-weight-rank.md):

$$
L^{p-1}T_a(\delta)=\Pi(a\delta),\qquad
D_a=T_a^*QT_a.
\tag{2}
$$

Consider the full linear source space

$$
\mathcal H=\Lambda^{2p}V\subset\mathcal A.
\tag{3}
$$

The inclusion is injective: $\mathcal H$ has weight $2p$ for the cocharacter scaling $V$ by $t$ and $V^*$ by $t^{-1}$, whereas $L^p$ has weight zero.

Decompose the actual coefficient space as

$$
\mathcal E=\bigoplus_i\mathcal E_i,
\qquad
\mathcal E_i=\Lambda^iV\otimes\Lambda^{2p+4-i}V^*.
\tag{4}
$$

Every $a\in\mathcal H$ has weight $2p$, and $\mathcal E_i$ has weight $2i-(2p+4)$. Therefore $T_a(\mathcal E_i)$ has weight $2i-4$. The invariant pairing $Q$ pairs opposite weights. It follows exactly that

$$
\boxed{D_a(\mathcal E_i,\mathcal E_{i'})=0\quad\text{unless }i+i'=4.}
\tag{5}
$$

In particular, every coefficient block with $i>4$ lies in the radical. This is a statement about the full actual coefficient space, not a restricted test matrix.

Write $c_i=\dim\mathcal E_i=\binom mi\binom m{2p+4-i}$. Since $c_0<c_1<c_2<c_3<c_4$ for $p\ge5$, the two rectangular paired blocks and the central symmetric block in (5) give

$$
\boxed{
\operatorname{rank}D_a\le B_p:=2c_0+2c_1+c_2
\qquad(a\in\mathcal H).
}
\tag{6}
$$

The monotonicity follows directly from

$$
\frac{c_{i+1}}{c_i}
=\frac{(3p+5-i)(2p+4-i)}{(i+1)(p+2+i)}>1,
\qquad 0\le i\le3.
$$

## Uniform severe-rank bound

The first two ratios in (6) can be written without asymptotic notation:

$$
c_1=2m c_0,
\qquad
c_2=\frac{m(m-1)(2p+3)}{p+3}c_0.
\tag{7}
$$

Consequently

$$
B_p<(2m^2+2m+2)c_0
=(18p^2+66p+62)c_0.
\tag{8}
$$

Selecting all $2p+4$ coefficient variables from one Lagrangian half gives

$$
\frac{c_0}{C_q}
=\frac{\binom m{2p+4}}{\binom{2m}{2p+4}}
\le2^{-(2p+4)}.
\tag{9}
$$

For every $p\ge5$,

$$
18p^2+66p+62<4^p.
$$

The scalar endpoint is $842<1024$, and the polynomial on the left grows by a factor less than $4$ when $p$ increases by one. Thus (6)--(9) prove

$$
\boxed{
\operatorname{rank}D_a<\frac{C_q}{16}
\qquad\text{for every }a\in\Lambda^{2p}V,
\quad q\ge15.
}
\tag{10}
$$

The entire linear space (3), not merely its decomposable elements, lies in the severe actual rank cone appearing in the second-variation condition.

## Large border sum length

Let

$$
D_q=\binom{q+5}{4},\qquad
d_q=2q(q-5)+1,
\qquad
T_q=\left\lfloor\frac{D_q-N+1}{d_q}\right\rfloor,
\qquad N=3q-3.
\tag{11}
$$

The projective family $\Sigma_{T_q}$ of border sums used in [the sum exclusion](source-factor-sum-exclusion.md) has dimension at most $T_qd_q-1$. On the other hand,

$$
h:=\dim\mathcal H=\binom{3p+5}{2p}
>R_s+D_q,
\qquad
R_s=\binom{2p-1}{p-1}.
\tag{12}
$$

Here is a uniform elementary comparison. Vandermonde gives

$$
h\ge\binom{2p-1}{p-1}\binom{p+6}{6}>2R_s.
$$

Also, for $p\ge5$, binomial unimodality and $3p+5\ge2p+10$ give

$$
h\ge\binom{2p+10}{5}
=\frac{2p+6}{5}D_q>2D_q.
$$

Together these imply (12).

A general vector subspace $\mathcal H'\subset\mathcal H$ of dimension $h-T_qd_q$ has projectivization disjoint from $\Sigma_{T_q}$. Indeed, the sum of its projective dimension and the dimension of $\Sigma_{T_q}\cap\mathbb P(\mathcal H)$ is at most $h-2$. Therefore

$$
\boxed{
\dim\mathcal H'>R_s,
\qquad
\operatorname{rank}D_a<C_q/16,
\qquad
[a]\notin\Sigma_{T_q}
\quad(0\ne a\in\mathcal H').
}
\tag{13}
$$

Thus severe actual dual rank, a linear dimension much larger than the existing lower threshold, and large border sum length are jointly possible. In particular, an unrestricted dimension theorem for linear spaces inside this rank cone cannot complete the source-factor argument.

## Product constraint and missing coupling

There is also a direct weight check on the product condition. Suppose the actual even coefficient $\delta$ has Lagrangian bidegree $(p+2,p+2)$, hence weight zero. Then $R_\delta(a)$ has weight $2p$ for $a\in\mathcal H$. The product $aR_\delta(b)$ has degree $4p+6$ and weight $4p$.

However, the largest weight occurring in $\Lambda^{4p+6}U$ is

$$
2m-(4p+6)=2p+4<4p
\qquad(p>2).
$$

It follows that

$$
aR_\delta(b)=0
\quad(a,b\in\mathcal H),
\qquad
\mathcal H^2R_\delta(\mathcal H)=0.
\tag{14}
$$

Equation (14) is an actual exterior identity for this proper coefficient subspace. It does not establish $\delta R_\delta(\mathcal H)=0$, injectivity of the full row, membership in the Gram radical, or the second-jet repair factorization. No generic secondary counterexample is constructed.

The conclusion is therefore a precise limitation of a proposed shortcut. The remaining argument must use the common actual coefficient $\delta$, the equation $\delta R_\delta a=0$, the full row open, or the Schur repair identity. Discarding those conditions leaves the large spaces in (13), and even the product identity alone does not remove the balanced special case in (14).
