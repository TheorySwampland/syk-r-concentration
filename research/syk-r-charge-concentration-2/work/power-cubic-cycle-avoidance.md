# Power-cubic cycle avoidance

Date: 2026-10-23. Author: Lacia research team.

Status: a uniform coefficient-incidence deduction, awaiting independent review. The unit [entry](../ENTRY.md) was read in full. No finite exterior instance, enumeration, or numerical multiplication-rank calculation was used.

This note excludes low-parameter families of literal degree-$q$ cycles. In particular, ordinary ambient Koszul relations among the row multipliers cannot themselves be tuples of principal cycles. It does not prove ambient row exactness or exclude the remaining non-Koszul row relations.

## General bound

Let $q=2s+3\ge5$ be odd, let $\dim W=m=3q-1$, and write

$$
A=\binom mq,\qquad M=\binom m2,\qquad B=\binom m3,
\qquad R=\binom{2q-1}{q},\qquad T=M+B=\binom{3q}{3}.
$$

For $k\ge1$, let $\Sigma_k\subset\Lambda^qW$ be the closure of the family

$$
h=\sum_{i=1}^k\Omega_i^s z_i,
\qquad \Omega_i\in\Lambda^2W,\quad z_i\in\Lambda^3W.
\tag{1}
$$

**Theorem.** The locus of coefficients $\beta\in\Lambda^qW$ for which

$$
\operatorname{Ann}(\beta)^q\cap\Sigma_k\ne\{0\}
$$

has codimension at least

$$
\boxed{\qquad R-kT+1.\qquad}
\tag{2}
$$

In particular, if $R>kT$, a nonempty full coefficient open satisfies

$$
\boxed{\qquad
\beta h=0,\quad h\in\Sigma_k
\quad\Longrightarrow\quad h=0.
\qquad}
\tag{3}
$$

The quadrics in (1) vary arbitrarily, including degenerate quadrics. They are not fixed before choosing this coefficient open.

## Coefficient rank

For every nonzero $h\in\Lambda^qW$, multiplication by $h$ has rank at least $R$ on the full coefficient space $\Lambda^qW$.

Choose an exterior monomial order, and let $e_I$ be the leading monomial of $h$, with $|I|=q$. For each $q$-subset $J$ of the complementary $m-q=2q-1$ coordinates, the product $he_J$ has nonzero leading monomial $e_{I\cup J}$. These leading monomials are distinct as $J$ varies. The products are therefore linearly independent, proving

$$
\operatorname{rank}(h:\Lambda^qW\longrightarrow\Lambda^{2q}W)
\ge\binom{m-q}{q}=R.
\tag{4}
$$

Equivalently, one may choose a generic weight selecting $e_I$ and use the corresponding monomial degeneration. The same rank lower bound applies to every nonzero point in a closure such as $\Sigma_k$.

The parametrization (1) has $k(M+B)=kT$ parameters. Its image is a cone, since all $z_i$ may be rescaled together; its closure is also a cone. Hence

$$
\dim\mathbb P(\Sigma_k)\le kT-1.
$$

For fixed $[h]$ in this projective variety, $\beta h=0$ imposes at least $R$ independent linear conditions on $\beta$, by (4). Thus the incidence of $\beta$ and $[h]$ has dimension at most

$$
A-R+kT-1.
$$

Projection over the projective $h$-space is closed. Its image has the codimension bound (2), proving the theorem. This keeps the same actual coefficient $\beta$ and the actual exterior product throughout.

## Eight-power consequence

For every odd $q\ge9$,

$$
\binom{2q-1}{q}>8\binom{3q}{3}.
\tag{5}
$$

Here is a uniform symbolic comparison. The ratio of the left side at $q+1$ to that at $q$ is

$$
\frac{2(2q+1)}{q+1}>3.
$$

For $q\ge9$, the corresponding ratio for $\binom{3q}{3}$ is decreasing and is at most

$$
\frac{30\cdot29\cdot28}{27\cdot26\cdot25}<2.
$$

The lower-endpoint binomial inequality is

$$
\binom{17}{9}=24310>23400=8\binom{27}{3}.
$$

The two ratio comparisons propagate it to every larger integer $q$. These are evaluations and inequalities for symbolic dimension formulas, not exterior-instance computations.

Taking $k=8$ in (3) therefore gives, on one generic coefficient open and uniformly over all choices of eight quadrics,

$$
\boxed{\qquad
\beta\sum_{i=1}^8\Omega_i^s z_i=0
\quad\Longrightarrow\quad
\sum_{i=1}^8\Omega_i^s z_i=0.
\qquad}
\tag{6}
$$

Every smaller number of powers is included by setting the unused cubic factors to zero.

## Common-power consequence

The same argument treats the family

$$
h=\omega^{s-1}\sum_{i=1}^k Q_i z_i,
\qquad \omega,Q_i\in\Lambda^2W,\quad z_i\in\Lambda^3W.
\tag{7}
$$

Its parameter dimension is at most

$$
(k+1)M+kB=kT+M.
$$

The corresponding bad coefficient locus has codimension at least

$$
\boxed{\qquad R-kT-M+1.\qquad}
\tag{8}
$$

For $k=4$ and odd $q\ge9$, this is positive by (5), since $4T+M<8T$. Thus a generic $\beta$ has no nonzero cycle of the form (7), simultaneously for every common form $\omega$ and every quadratic quartet. Requiring $\omega$ to be symplectic only restricts this family. The good coefficient opens for (6) and (7) may be intersected with each other and with the accepted lower-gap open.

## Actual row consequence

Take four row multipliers of either form

$$
D_i=\Omega_i^s
\qquad\text{or}\qquad
D_i=\omega^{s-1}Q_i.
$$

An ordinary ambient Koszul row tuple has the form

$$
h_i=\sum_jD_j z_{ij},
\qquad z_{ij}\in\Lambda^3W,
\qquad z_{ij}=-z_{ji}.
\tag{9}
$$

Because the $D_i$ have even degree, this tuple satisfies $\sum_iD_i h_i=0$ literally. If in addition every $h_i$ is an actual $\beta$-cycle, (6) or (8) makes every $h_i$ zero. Thus, throughout odd $q\ge9$ on the stated generic coefficient open,

$$
\boxed{\qquad
\text{an ambient Koszul row tuple of actual $\beta$-cycles is zero.}
\qquad}
\tag{10}
$$

This is not a statement that every ambient row relation is Koszul. In fact, the ambient row map has kernel dimension at least

$$
4\binom mq-\binom m{q+2}
=\frac{6(3q+1)}{(q+1)(q+2)}\binom mq,
\tag{11}
$$

whereas the space parametrizing (9) has dimension only $6\binom m3$. The lower bound (11) exceeds that dimension for every $q\ge5$. For example, monotonicity of binomial coefficients up to the middle gives

$$
\frac{\binom mq}{\binom m3}
\ge\frac{\binom m5}{\binom m3}
=\frac{(3q-4)(3q-5)}{20},
$$

and the required comparison follows from

$$
(3q+1)(3q-4)(3q-5)-20(q+1)(q+2)>0.
$$

Writing $q=5+z$, its left side is $27z^3+313z^2+1078z+920$. Thus substantial non-Koszul ambient relations remain unavoidable. Neither their intersection with the actual cycle space nor the allowed principal boundary in $\sum_iD_i h_i=\beta b$ is removed by (10).

The result is a uniform restriction on possible actual row obstructions. It supplies no new RC vanishing by itself.
