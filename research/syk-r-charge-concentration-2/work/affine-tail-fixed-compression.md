# Fixed compression of the affine tail

Date: 2026-10-25. Author: Lacia research team. Status: exact structural reductions and a rank-one coefficient calculation, awaiting independent review. The unit entry was reread in full and the Markdown style skill was applied. No finite exterior instance, enumeration, or numerical rank calculation was used.

The [affine tail](affine-tail-secondary-repair.md) has a fixed compression that is stronger than the formal Schur identities alone: testing against a second, possibly unequal source flag removes the entire tail coefficient. Every moving kernel vector and every source repair must lie in the resulting fixed kernel. The coefficient also has an exact translation gauge. These statements do not yet produce a nondegenerate principal-form witness.

## Setup

Let

$$
q=2p+5,\qquad k=2p+1,\qquad n=3p+6,\qquad
W=V\oplus Y,\qquad \dim V=\dim Y=n,
\qquad H=X^p,
\tag{1}
$$

where $p\ge1$ and $V,Y$ are complementary Lagrangians for $X$. For $0\le a\le k$, put

$$
F_a=(V)^{k-a}\cap\Lambda^kW.
$$

The actual secondary map and its symmetric scalar form are

$$
M_\eta(c)=\eta H^{-1}(\eta c),
\qquad
B_\eta(a,c)=\int_W(\eta a)H^{-1}(\eta c).
\tag{2}
$$

The inverse is the literal middle isomorphism
$H:\Lambda^{2p+6}W\to\Lambda^{4p+6}W$.
Write $T=\Lambda^{4p+11}W$, and use the restriction map

$$
R_s:T\longrightarrow F_s^*,
\qquad R_s(t)(a)=-\int_W at.
\tag{3}
$$

Since $a$ and $\eta$ are odd, $R_sM_\eta(c)=B_\eta(-,c)|_{F_s}$.

Fix $0\le r\le p-1$ and the actual affine tail

$$
I=\left\lfloor\frac{q+r}{2}\right\rfloor+1,
\qquad
\mathcal T_I=\bigoplus_{i\ge I}
\Lambda^iV\otimes\Lambda^{q-i}Y.
\tag{4}
$$

For a fixed lower coefficient $b=\sum_{i<I}\eta_i$ and $\gamma\in\mathcal T_I$, the established identity is

$$
M_{b+\gamma}|_{F_r}=M_b|_{F_r}+L_{b,\gamma}|_{F_r},
\qquad
L_{b,\gamma}c=
\gamma H^{-1}(bc)+bH^{-1}(\gamma c).
\tag{5}
$$

Both mixed terms are retained throughout.

## Unequal flag compression

**Theorem.** If $0\le s\le k$ and

$$
\boxed{r+s+4<I,}
\tag{6}
$$

then the complete scalar block is independent of the tail:

$$
\boxed{
R_sM_{b+\gamma}|_{F_r}=R_sM_b|_{F_r}
\quad(\gamma\in\mathcal T_I).
}
\tag{7}
$$

Indeed, let $c_h\in F_r$ and $a_\ell\in F_s$ have $Y$-degrees $h\le r$ and $\ell\le s$. A scalar term involving coefficient blocks $\eta_i,\eta_j$ has $V$-degree

$$
2k+i+j-h-\ell-p=3p+2+i+j-h-\ell.
$$

For its integral to be nonzero, this must equal $n=3p+6$. Thus

$$
\boxed{i+j=h+\ell+4.}
\tag{8}
$$

If either coefficient index belongs to the tail, the left side is at least $I$, while the right side is at most $r+s+4<I$. This proves (7), including every mixed coefficient term. In fact the block depends only on coefficient indices at most $r+s+4$.

Define the fixed map and its kernel by

$$
Q_{b;r,s}=R_sM_b|_{F_r}:F_r\longrightarrow F_s^*,
\qquad
K_{b;r,s}=\ker Q_{b;r,s}.
\tag{9}
$$

Then, for every tail coefficient,

$$
\boxed{
\ker(M_{b+\gamma}|_{F_r})
=\ker\bigl(M_{b+\gamma}|_{K_{b;r,s}}:
K_{b;r,s}\longrightarrow\ker R_s\bigr).
}
\tag{10}
$$

The target in (10) is literal: (7) makes both $M_b$ and every $L_{b,\gamma}$ map $K_{b;r,s}$ into $\ker R_s$. There is no additional quotient or omitted affine offset.

Moreover,

$$
\boxed{
\operatorname{rank}(M_{b+\gamma}|_{F_r})
=\operatorname{rank}Q_{b;r,s}
+\operatorname{rank}(M_{b+\gamma}|_{K_{b;r,s}}).
}
\tag{11}
$$

To see this, choose any complement $F_r=A\oplus K_{b;r,s}$. The restriction of $Q_{b;r,s}$ to $A$ is injective. Therefore $M_{b+\gamma}(A)$ has dimension $\dim A$ and has zero intersection with $\ker R_s$, which contains the image of $K_{b;r,s}$. This proves (11).

Whenever $I-r-5\ge0$, the largest allowed test depth is

$$
s=I-r-5.
\tag{12}
$$

It is asymptotic to $p-r/2$. The principal choice $s=r$ is available precisely under $I>2r+4$, asymptotically the depth range $r<2p/3$. Unequal flags retain a fixed compression when that principal choice is unavailable.

## Repair inside the fixed kernel

Suppose the affine pencil has a nonzero generic kernel, and choose a maximal-rank tail point $\gamma_0$. Every local or formal kernel section $c(\zeta)\in F_r$ obeys

$$
Q_{b;r,s}c(\zeta)=0.
\tag{13}
$$

Consequently every coefficient of its power-series expansion lies in $K_{b;r,s}$. This includes all source repairs, not merely the initial kernel vector.

The same conclusion follows directly for the first Schur repair. If $c\in\ker M_{b+\gamma_0}$ and a repair $B_\zeta(c)\in F_r$ satisfies

$$
M_{b+\gamma_0}B_\zeta(c)+L_{b,\zeta}c=0,
$$

then applying $R_s$ gives $Q_{b;r,s}B_\zeta(c)=0$. Thus the complete hierarchy in the [affine-tail note](affine-tail-secondary-repair.md#exact-repair-hierarchy) can be formed on the smaller actual pencil

$$
\mathcal T_I\longrightarrow
\operatorname{Hom}(K_{b;r,s},\ker R_s).
\tag{14}
$$

Its source dimension is $\dim F_r-\operatorname{rank}Q_{b;r,s}$. The fixed equations already removed by $Q_{b;r,s}$ impose no additional independent repair obstruction afterward.

## Coefficient gauge

There is also an exact quotient in the actual coefficient, valid on the full source rather than only on a flag:

$$
\boxed{M_{\eta+H\tau}=M_\eta\qquad(\tau\in\Lambda^5W).}
\tag{15}
$$

Indeed, the middle inverse gives

$$
H^{-1}((\eta+H\tau)c)=H^{-1}(\eta c)+\tau c.
$$

The two mixed terms in $M_{\eta+H\tau}c$ are $\eta\tau c$ and $\tau\eta c$, which cancel because $\eta$ and $\tau$ are odd. The pure term is $H\tau^2c=0$. This proves (15).

Thus $M$ factors through

$$
\Lambda^qW/(H\Lambda^5W).
\tag{16}
$$

In particular $L_{b,H\tau}=0$ identically for every $b$. Multiplication by $H$ is injective on $\Lambda^5W$ by Hard Lefschetz. Since its bidegree is $(p,p)$, the directions in this gauge that lie in the tail are exactly

$$
\mathcal T_I\cap H\Lambda^5W
=H\!\bigoplus_{\substack{0\le a\le5\\p+a\ge I}}
\Lambda^aV\otimes\Lambda^{5-a}Y.
\tag{17}
$$

They contribute no mixed rank or repair equation. When $I>p+5$, this tail intersection is zero, so the quotient is not by itself a new large-tail rank estimate.

## Decomposable coefficient of index two

The principal-form witness question is already nontrivial for $F_0=\Lambda^kV$ and coefficients of $V$-degree two. There is an exact elementary calculation in this family.

**Proposition.** Let

$$
\eta=(u_1u_2)\beta\in
\Lambda^2V\otimes\Lambda^{2p+3}Y,
\tag{18}
$$

where $u_1,u_2$ are independent and $\beta$ is nonzero and decomposable. Let $t\in\{0,1,2\}$ be the rank of the natural pairing between $\langle u_1,u_2\rangle$ and the support of $\beta$. Then

$$
\boxed{
\operatorname{rank}M_\eta=
\operatorname{rank}(M_\eta|_{F_0})=
\operatorname{rank}(B_\eta|_{F_0\times F_0})
=\begin{cases}0,&t<2,\\1,&t=2.\end{cases}
}
\tag{19}
$$

Here the first rank is on the full source $\Lambda^kW$.

For $t<2$, a Darboux normal form of $\eta$ has $q-2t>k$ unpaired basis factors. The square of its torus weight requires each source argument in $B_\eta$ to contain the opposite factor at every such index. This would require more than $k$ source factors, so the entire form is zero.

For $t=2$, choose Darboux coordinates with

$$
\eta=z_1z_2y_A,
\qquad z_i=x_iy_i,
\qquad |A|=k,
\qquad A\cap\{1,2\}=\varnothing.
\tag{20}
$$

At every index in $A$, the coefficient has weight $-1$. A nonzero scalar pairing therefore forces both degree-$k$ source arguments to be $x_A$, up to scalar. Thus the full rank is at most one. Its one diagonal is nonzero, as follows.

Set $l=p+3$, so $n=2l+p$. In the paired-coordinate algebra, $X^p$ has the matrix

$$
\mathcal A_{U,T}=p!\,\mathbf1_{U\cap T=\varnothing},
\qquad |U|=|T|=l,
\tag{21}
$$

where a target monomial is indexed by the complement of its support. Its inverse is

$$
(\mathcal A^{-1})_{U,T}
=\frac{(-1)^j(p+j-1)!(l-j)!}
{(p-1)!(p+l)!},
\qquad j=|U\cap T|.
\tag{22}
$$

For completeness, to multiply (21) and (22), put $a=|U\cap T|$. The sum is over $j$ with multiplicity
$\binom{l-a}{j}\binom{p+a}{l-j}$. If $a=l$, it equals one. Otherwise, after cancelling factorials, it is the alternating finite difference of a polynomial of degree $l-a-1$ over $l-a$ steps, and hence is zero. This proves (22) uniformly.

The product $\eta x_A$ is a signed paired monomial on $A\cup\{1,2\}$, of degree $2p+3$. Its complementary paired monomial has degree $l$. The required inverse coefficient is the diagonal $j=l$ of (22). With $\int_Wz_1\cdots z_n=1$, the two exterior reordering signs square to one, so

$$
\boxed{
B_\eta(x_A,x_A)
=\frac{(-1)^{p+3}}{(p-1)!(2p+3)}\ne0.
}
\tag{23}
$$

This proves (19). In particular, the degree-two coefficient family has genuine principal diagonals; no universal sign or parity identity makes that entire principal form zero. A single decomposable coefficient in this family, however, supplies only one rank.

## Remaining witness

If one lower coefficient $b$ made $Q_{b;r,s}$ injective, equation (10) would exclude $F_r$ for every tail over that $b$. The resulting nonzero minor would then give exclusion for generic full coefficients at the fixed $H$. For $s=r$, it would suffice to find one nondegenerate restriction $B_b|_{F_r\times F_r}$.

No such full principal witness or sufficient rank bound on $Q_{b;r,s}$ is established here. The rank-one calculation does not justify adding ranks after summing coefficient tensors: the actual quadratic cross terms remain. The new unconditional conclusions are the fixed compression (7)--(11), confinement of every repair to its fixed kernel, the coefficient quotient (15)--(17), and the exact rank calculation (19).
