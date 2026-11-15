# Quadratic-action floor for the interior source

Date: 2026-11-15. Status: the simultaneous generic action bound and its extension to deeper initial source degrees below have complete derivations, pending independent review. They supply an actual rank input for [the alternating corner incidence](alternating-corner-incidence.md). They do not bound the full interior source dimension or establish RC.

The [entry](../ENTRY.md) was reread in full. Inputs are the accepted [initial-layer factor theorem](primitive-two-variable.md#the-factor-theorem-extends-through-the-initial-layer), the prior [vector-action bound](volume-vector-action-incidence.md), and the concentrated predecessor used in [the interior relation](odd-volume-interior-relation.md). No finite physical-parameter computation is used.

## Setting and statement

Let

$$
q=2h+1\ge5,\qquad p\ge q+1,\qquad
\dim W=2p+1,\qquad A=H_c(\Lambda W),
\qquad \operatorname{supp}A\subseteq[p-h,p+h+1].
\tag{1}
$$

The coefficient $c\in\Lambda^qW$ is full generic on the available concentration open. For a cohomology class $a$, write $Wa$ and $\Lambda^2W\,a$ for its actual exterior-action images in cohomology.

On one nonempty full-coefficient open, simultaneously for every nonzero $a\in A^{p-1}$,

$$
\boxed{\dim(\Lambda^2W\,a)\ge p+3.}
\tag{2}
$$

If $p\ge q+2$, the stronger bound is

$$
\boxed{\dim(\Lambda^2W\,a)\ge p+4.}
\tag{3}
$$

There is also a simultaneous deeper-source statement:

$$
\boxed{
2\le r\le h,\quad 0\ne a\in A^{p-r}
\quad\Longrightarrow\quad
\dim(\Lambda^2W\,a)\ge p+r+3.
}
\tag{4}
$$

All products and zero relations refer to the same actual coefficient $c$. The point of (2) is the uniform range including the first wall $p=q+1$.

## Initial-layer linear rank and its missing value

For every degree $d$ in

$$
p-h\le d\le p+h-2,
$$

the initial-layer factor theorem gives

$$
\dim\operatorname{Ann}_W(b)\le d
\quad(0\ne b\in A^d).
$$

Thus the vector-action rank satisfies

$$
\dim(Wb)\ge (2p+1)-d.
\tag{5}
$$

The next value, $(2p+1)-d+1$, is impossible. Indeed it would make the full linear annihilator have dimension $d-1$. Factoring by that annihilator gives a nonzero quotient class in degree one. Such a class is represented by a vector, whose own wedge square is zero, and so supplies an additional annihilating direction. The exact factor theorem identifies that quotient annihilator with the remaining ambient annihilator, a contradiction.

For $b\in A^p$, the theorem applies because $h\ge2$. In particular

$$
\boxed{\dim(Wb)\ge p+1,\qquad \dim(Wb)\ne p+2.}
\tag{6}
$$

For $a\in A^{p-1}$, the earlier full-coefficient incidence gives

$$
\boxed{\dim(Wa)\ge p+4.}
\tag{7}
$$

The proof below uses the whole space $Wa$; it does not select one favorable product.

## A constant-rank obstruction with a complete proof

We need the following elementary special case of a constant-rank matrix bound.

Let $\mathcal V$ be a linear space of maps $\mathbb C^{2p+1}\to\mathbb C^{p+2}$ such that every nonzero map has rank exactly $p+1$. Then

$$
\boxed{\dim\mathcal V\le p+2.}
\tag{8}
$$

Suppose instead that $\dim\mathcal V\ge p+3$, and restrict to a projective $(p+2)$-plane in $\mathbb P(\mathcal V)$. The universal matrix gives a constant-rank bundle map

$$
\mathcal O(-1)^{2p+1}\longrightarrow\mathcal O^{p+2}.
$$

Its kernel $K$ has rank $p$, and its cokernel is a line bundle $\mathcal O(t)$. Multiplicativity of total Chern classes in the two image sequences gives

$$
c(K)=(1-H)^{2p+1}(1+tH).
\tag{9}
$$

Since $K$ has rank $p$, both coefficients of $H^{p+1}$ and $H^{p+2}$ must vanish. The first gives

$$
-\binom{2p+1}{p+1}
+t\binom{2p+1}{p}=0,
$$

so $t=1$. The second is then, up to sign,

$$
\binom{2p+1}{p+1}-\binom{2p+1}{p+2}\ne0.
$$

This contradicts the rank of $K$, proving (8). The argument only uses the actual constant rank, line-bundle classification on projective space, and the displayed Chern identity; no generic independent-entry model is involved.

## Proof of the uniform quadratic floor

Fix $0\ne a\in A^{p-1}$ and put

$$
V_1=Wa\subseteq A^p,\qquad Q_2=\Lambda^2W\,a\subseteq A^{p+1}.
$$

For every $b\in V_1$, multiplication by a vector maps $Wb$ into $Q_2$. Therefore the actual vector action defines a linear map

$$
V_1\longrightarrow\operatorname{Hom}(W,Q_2),
\qquad b\longmapsto(w\mapsto wb).
\tag{10}
$$

It is injective by the positive lower bound in (6).

If $\dim Q_2\le p+2$, equations (6) force every nonzero map in (10) to have rank exactly $p+1$. Pad the target by zero rows to dimension $p+2$ if needed. Equation (8) then bounds $\dim V_1\le p+2$, contradicting (7). Consequently $\dim Q_2\ge p+3$, proving (2).

This proof keeps both linear-action constraints: the large dimension of $Wa$ and the forbidden rank $p+2$ for every nonzero member of that entire image.

## The stronger range

The degree-$p$ minimum-rank locus admits a useful uniform bound. A class $b\in A^p$ with $\dim(Wb)=p+1$ has an exact $p$-dimensional annihilator $K$. The factor theorem identifies it with a quotient degree-zero class, so

$$
c\bmod K=0
\quad\text{on }W/K,\qquad \dim(W/K)=p+1.
$$

For fixed $K$, this imposes $\binom{p+1}{q}$ independent coefficient conditions. Its Grassmannian has dimension $p(p+1)$. The degree-zero projective cohomology fiber is a single point. Hence, for generic $c$,

$$
\boxed{
\dim\{[b]\in\mathbb P(A^p):\dim(Wb)=p+1\}
\le p(p+1)-\binom{p+1}{q}.
}
\tag{11}
$$

A negative bound means the locus is empty. This counts all special quotient coefficients; it does not assume genericity of every quotient.

For $p\ge q+2$, the right side is at most zero. To prove it symbolically, put $t=p+1\ge q+3$. At $t=q+3$,

$$
\frac{\binom tq}{t(t-1)}=\frac{q+1}{6}\ge1.
$$

For fixed $q\ge5$, the ratio increases with $t$, because it is
$\binom{t-2}{q-2}/[q(q-1)]$. Equality occurs only at $q=5,p=7$.

Now suppose $\dim Q_2=p+3$. The projectivization of (10) is a linear subspace of dimension at least $p+3$ in the projective space of $(p+3)\times(2p+1)$ matrices. The nonsurjective determinantal variety has codimension $p-1$. The projective dimension theorem forces their intersection to have dimension at least four. Every point of the intersection must have rank $p+1$ by (6), while (11) bounds the entire such locus in $\mathbb P(A^p)$ by zero. This contradiction proves (3).

The argument does not claim that the degree-$p$ minimum-rank locus is empty in the equality case. Its zero-dimensional bound is already sufficient.

## Deeper initial source degree

Take $2\le r\le h$ and $0\ne a\in A^{p-r}$. Put $e=p-r+1$. Both the degree of $a$ and $e$ lie in the initial layer. By (5),

$$
\dim(Wa)\ge p+r+1.
\tag{12}
$$

For $b\in A^e$, the smallest possible vector-action rank is $p+r$, and the value $p+r+1$ is absent by the same factor argument. The minimum rank would require an $e$-plane $K$ with $c\bmod K=0$ on a quotient of dimension $p+r$. For generic $c$, its class locus has dimension at most

$$
(p-r+1)(p+r)-\binom{p+r}{q}.
\tag{13}
$$

This is negative throughout the stated range. Indeed the first term decreases with $r\ge2$, while the binomial increases; at $r=2$ negativity is the already established uniform inequality

$$
\binom{p+2}{q}>(p-1)(p+2)
\qquad(q\ge5,\ p\ge q+1)
$$

from the vector-action note. Thus every nonzero $b\in A^e$ has

$$
\dim(Wb)\ge p+r+2.
\tag{14}
$$

Set $V_1=Wa$ and $Q_2=\Lambda^2W\,a$ again. If $\dim Q_2\le p+r+2$, (14) makes every nonzero map $V_1\to\operatorname{Hom}(W,Q_2)$ a surjection onto a target of dimension exactly $p+r+2$. The nonsurjective determinantal variety in that full matrix space has codimension

$$
(2p+1)-(p+r+2)+1=p-r.
$$

But $\mathbb P(V_1)$ has dimension at least $p+r$ by (12), so it must meet that variety. This contradiction proves (4). Finitely many source degrees occur, so all full-coefficient opens used above can be intersected with the predecessor concentration open.

## Interior consequence and limit

For the $C_{q-2}$ corner of the actual interior map, every nonzero coefficient of a source tuple lies in $A^{p-1}$. Therefore [the exact alternating-corner theorem](alternating-corner-incidence.md) applies with

$$
m=p+3,\qquad\text{or }m=p+4\text{ when }p\ge q+2.
$$

Its smallest coefficient codimension before the retained target quotient is consequently $(q-1)m$. Source tuples of coefficient rank two and at least three have the additional improvements stated there.

These bounds control the actual quadratic response, not the dimension of the remaining interior relation space. Injection still requires the exact source-repair quotient and the fixed invisible kernel from that note. The deeper-degree estimate (4) is available for lower coefficient layers but does not identify their full Schur corrections.
