# Coordinate planes in the primitive square image

Date: 2026-10-27. Author: Lacia research team.

Status: the actual primitive square image contains every coordinate $r$-plane whenever $r\ge2$ and $p\ge8r-13$. Consequently its vanishing ideal has no nonzero equation of degree at most $r$. In particular there is no nonzero quadratic equation on the image for any $p\ge3$. This does not establish dominance.

The [unit entry](../ENTRY.md) was reread in full. No finite instance, enumeration, or numerical rank computation is used. The construction uses uniform harmonic factors in the actual Boolean multiplication tensor.

## Square map

Let

$$
m=3p-1,\qquad
T=\mathbb C[z_1,\ldots,z_m]/(z_i^2),\qquad
V=P_p(T),\qquad q:V\longrightarrow T_{2p},\quad q(h)=h^2.
\tag{1}
$$

The output monomial coordinates are indexed by the $2p$-subsets of $[m]$. Choose any distinct such subsets $I_1,\ldots,I_r$. We will construct harmonic coefficients $h_1,\ldots,h_r\in V$ with

$$
\boxed{
h_a h_b=0\quad(a\ne b),\qquad
h_a^2=c_a z_{I_a},\quad c_a\ne0.
}
\tag{2}
$$

These equations imply that the $h_a$ are independent and that

$$
q\left(\sum_{a=1}^r t_a h_a\right)
=\sum_{a=1}^r c_a t_a^2z_{I_a}.
\tag{3}
$$

Over $\mathbb C$, this restricted square map is onto the entire coordinate plane $\operatorname{span}\{z_{I_1},\ldots,z_{I_r}\}$ and is generically finite there.

## Orthogonal harmonic factor

On four distinct Boolean variables $a,b,c,d$, put

$$
g=(a-b)(c-d),\qquad
f=(a-c)(b-d),\qquad e=2f-g.
$$

Both $g$ and $e$ are primitive of degree two, since $g$ and $f$ are products of harmonic differences on disjoint pairs. Their exact products are

$$
g^2=4abcd,\qquad f^2=4abcd,\qquad gf=2abcd,
\qquad
\boxed{ge=0,\quad e^2=12abcd.}
\tag{4}
$$

Thus this factor makes two coefficients orthogonal under multiplication while preserving nonzero squares of each.

## Allocation of pair factors

For every unordered pair $\{a,b\}\subset[r]$, choose a four-element set

$$
B_{ab}\subset I_a\cap I_b
$$

such that the sets attached to edges incident to any fixed index $a$ are pairwise disjoint. Sets attached to nonincident edges may overlap.

A direct greedy allocation works under the stated bound. Each pair intersection has

$$
|I_a\cap I_b|\ge4p-m=p+1.
$$

When assigning the edge $\{a,b\}$, at most $2(r-2)$ previously assigned edges are incident to $a$ or $b$. Their blocks exclude at most $8(r-2)$ variables. Therefore at least four variables remain available whenever

$$
\boxed{p\ge8r-13.}
\tag{5}
$$

This proves the required allocation for every prescribed collection of output coordinates, without a special configuration of the $I_a$.

On $B_{ab}$, use the factor $g_{ab}$ in $h_a$ and $e_{ab}$ in $h_b$, assigning the two roles by any fixed ordering of $a,b$. For each $a$, these $r-1$ factors occupy $4(r-1)$ disjoint variables in $I_a$ and contribute degree $2(r-1)$. Pair the remaining variables of $I_a$ arbitrarily and use one harmonic difference on each pair. There are

$$
p-2(r-1)\ge0
$$

such differences; nonnegativity follows from (5) for $r\ge2$.

Let $h_a$ be the product of these factors. All of its factors have disjoint variable supports and are harmonic, so $h_a\in P_p(T)$. The factors partition $I_a$, and every squared factor is a nonzero multiple of the top monomial on its support. Hence $h_a^2=c_a z_{I_a}$ with $c_a\ne0$.

For $a\ne b$, the product $h_a h_b$ contains the factor $g_{ab}e_{ab}=0$. This proves (2), and therefore the coordinate-plane assertion.

## Equation consequence

Let $Y$ be the Zariski closure of $q(V)$, and let $y_I$ denote the linear coordinate on $T_{2p}$ corresponding to $z_I$. Since $Y$ contains every coordinate $r$-plane, every polynomial vanishing on $Y$ vanishes on their union. Thus

$$
\boxed{
\mathcal I(Y)
\subseteq
\left(\prod_{a=0}^{r}y_{J_a}:J_0,\ldots,J_r\text{ distinct}\right).
}
\tag{6}
$$

The ideal on the right is precisely the ideal of the union of all coordinate $r$-planes. Equivalently, every monomial of every equation of $Y$ must involve at least $r+1$ distinct output coordinates. In particular

$$
\boxed{\mathcal I(Y)_d=0\qquad(0\le d\le r).}
\tag{7}
$$

For every $p\ge3$, one may take

$$
r=\left\lfloor\frac{p+13}{8}\right\rfloor\ge2.
\tag{8}
$$

Thus a non-dominant square image, if it occurs, has no equation below degree $r+1$, and any equation has the support restriction (6). The case $r=2$ already excludes all quadratic output relations uniformly for $p\ge3$.

This concerns equations in the output coordinates, rather than the degree of a polynomial vector field in the kernel of $dq$. It complements the [low-degree kernel-field exclusion](20261027-primitive-square-low-degree-kernel.md). A proper irreducible variety can contain all coordinate planes of a fixed small dimension, so (6) and (7) do not imply that $Y=T_{2p}$.
