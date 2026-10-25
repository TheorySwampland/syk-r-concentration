# Affine tail secondary repair

Date: 2026-10-25. Author: Lacia research team. Status: exact coefficient-block and repair reductions, awaiting independent review. The unit entry was reread in full and the Markdown style skill was applied. No finite exterior instance, enumeration, or numerical rank computation was used.

The [two-block filtration theorem](two-block-filtration-secondary-exclusion.md) gives a complete exclusion for every fixed depth fraction below $1/4$. This note records a different mechanism that can access an earlier coefficient tail: the quadratic tail term vanishes on the whole source filtration, so any hypothetical persistent kernel must satisfy the repair hierarchy of an affine matrix pencil. This is an exact reduction, not a further exclusion theorem.

## Global affine tail

Let

$$
q=2p+5,\qquad n=3p+6,\qquad
W=V\oplus Y,\qquad \dim V=\dim Y=n,
\qquad H_0=X^p,
\tag{1}
$$

where $V,Y$ are complementary Lagrangians for $X$. Put $k=2p+1$ and

$$
F_r=(V)^{k-r}\cap\Lambda^kW,
\qquad 0\le r\le p-1.
\tag{2}
$$

Write a source as $c=\sum_{h=0}^r c_h$ according to its $Y$-degree and a coefficient as $\eta=\sum_i\eta_i$ according to its $V$-degree. The term

$$
\eta_iH_0^{-1}(\eta_jc_h)
$$

has $V$-degree $i+j+p+1-h$. Therefore

$$
\boxed{
i+j>q+r\quad\Longrightarrow\quad
\eta_iH_0^{-1}(\eta_jc)=0
\quad(c\in F_r).
}
\tag{3}
$$

Choose

$$
I=\left\lfloor\frac{q+r}{2}\right\rfloor+1,
\qquad
\mathcal T_I=\bigoplus_{i\ge I}
\Lambda^iV\otimes\Lambda^{q-i}Y.
\tag{4}
$$

For every $\gamma\in\mathcal T_I$,

$$
\boxed{\gamma H_0^{-1}\gamma|_{F_r}=0.}
\tag{5}
$$

Fix the remaining coefficient $b=\sum_{i<I}\eta_i$. The actual secondary map restricted to $F_r$ is exactly the affine pencil

$$
\boxed{
M_{b+\gamma}|_{F_r}
=M_b|_{F_r}+L_{b,\gamma}|_{F_r},
\qquad
L_{b,\gamma}c
=\gamma H_0^{-1}(bc)+bH_0^{-1}(\gamma c).
}
\tag{6}
$$

Both terms in $L$ are required. The first alone is the ordinary multiplication map used by the later, literally annihilating coefficient block; the earlier tail in (4) generally changes the output $H_0^{-1}\eta c$.

The cutoff in (4) is asymptotic to $p+r/2$, whereas literal annihilation of every source in $F_r$ requires $V$-degree at least $p+6+r$.

## Extreme output and its limitation

The output component of maximal $V$-degree $n$ is

$$
\sum_{h=0}^r
\sum_{\substack{i\ge I,\ j<I\\i+j=q+h}}
\operatorname{pr}_{V^n}
\left[
\gamma_iH_0^{-1}(b_jc_h)
+b_jH_0^{-1}(\gamma_i c_h)
\right].
\tag{7}
$$

For a fixed coefficient antidiagonal $i+j=q+r$, only the highest source layer $c_r$ contributes: every lower layer would exceed the available $V$-degree. Formula (7) also makes explicit that other coefficient antidiagonals contribute lower source layers to the same output component. They cannot be silently discarded when several lower coefficient blocks are present.

If $j<p$ on that highest antidiagonal, then $i=q+r-j\ge p+6+r$, so $\gamma_i c=0$ on all of $F_r$. In precisely that range the second term disappears by literal annihilation. For $j\ge p$, the new earlier-tail terms remain genuinely mixed. The [primitive mixed family](primitive-mixed-coefficient-family.md) exhibits both noncancellation and exact cancellation in the analogous even-Gram setting.

## Exact repair hierarchy

The following statement applies to any finite-dimensional affine matrix pencil, and here it is applied to the actual pencil (6). Fix the lower coefficient $b$. Suppose the restricted map has constant generic rank $s<\dim F_r$ as the tail varies. Choose a tail point $\gamma_0$ in that open rank stratum, and write

$$
M_0=M_{b+\gamma_0}|_{F_r},
\qquad
K=\ker M_0,
\qquad
J=\operatorname{im}M_0.
\tag{8}
$$

Choose complements $F_r=A\oplus K$ and $T=J\oplus C$, where $T$ is the secondary output space. Let $\pi:T\to J$ and $P:T\to C$ be the corresponding projections, and let $G=M_0|_A:A\to J$, an isomorphism. For a tail direction $\zeta$, write $L_\zeta=L_{b,\zeta}|_{F_r}$.

The pencil has rank at most $s$ identically, since its rank-$s$ locus is dense and the larger-rank minors vanish there. On the open where the $A\to J$ block is invertible, the exact Schur condition is

$$
\boxed{
P L_\zeta|_K
-P L_\zeta|_A
\bigl(G+\pi L_\zeta|_A\bigr)^{-1}
\pi L_\zeta|_K=0.
}
\tag{9}
$$

Its linear term gives

$$
P L_\zeta K=0.
\tag{10}
$$

Thus the actual kernel vector has a first repair in $A$,

$$
B_\zeta=-G^{-1}\pi L_\zeta|_K,
\qquad
M_0B_\zeta+L_\zeta|_K=0.
\tag{11}
$$

The polarized quadratic condition is

$$
\boxed{
P\bigl(L_\zeta B_\xi+L_\xi B_\zeta\bigr)=0
\quad\text{for all tail directions }\zeta,\xi.
}
\tag{12}
$$

There is no explicit quadratic coefficient term to add to (12): it vanished identically on $F_r$ in (5). Expanding the inverse in (9) supplies all higher repair identities. Equivalently, for every integer $a\ge0$, the homogeneous polynomial

$$
\boxed{
P L_\zeta|_A
\bigl(G^{-1}\pi L_\zeta|_A\bigr)^a
G^{-1}\pi L_\zeta|_K
}
\tag{13}
$$

vanishes identically in $\zeta$, and hence so does its complete polarization. Equations (10) and (13) are together equivalent to the formal Schur identity at the chosen rank-stratum point.

If the entire source filtration had a generically nonzero secondary kernel, this hierarchy would hold for generic fixed lower coefficients $b$. It retains one common actual coefficient and the repair source in the same filtration. No independent multipliers are substituted.

## Even-Gram version

For the even-Gram source space, let $U=V\oplus Y$ have dimension $6p+10$, put $m=3p+5$, and use

$$
F_r^{\rm ev}=(V)^{2p-r}\cap\Lambda^{2p}U,
\qquad
\delta\in\Lambda^{2p+4}U.
$$

Since $r<p$, this source space has zero intersection with the omitted class $\mathbb CL^p$. The actual radical map is $a\mapsto\delta R_\delta(a)$. Its coefficient terms have $V$-degree $i+j+p+1-h$ on a source layer of $Y$-degree $h$. Thus the earlier cutoff is

$$
2I>2p+4+r.
\tag{14}
$$

The [mixed coefficient note](primitive-mixed-coefficient-family.md#affine-tail) proves that the radical map is the affine pencil

$$
\boxed{
a\longmapsto\beta R_\beta(a)
+\gamma R_\beta(a)+\beta R_\gamma(a),
\qquad\gamma\in\mathcal T_I.
}
\tag{15}
$$

Applying (8)--(13) to this actual map gives its complete tail repair hierarchy. In particular, a generically persistent intersection of the Gram radical with the thick filtration must satisfy all those polarized identities with the mixed operator $N^\beta_a(\gamma)$, rather than only the individual dual-Gram rank bound.

## Parameter scale and scope

For $r=\lfloor\theta p\rfloor$, $0<\theta<1$, put

$$
f(t)=3\mathsf h\!\left(\frac{1+t}{3}\right)
+3\mathsf h\!\left(\frac{1-t}{3}\right),
$$

where $\mathsf h$ is binary entropy. The global tail (4) and source filtration have exponential scales

$$
\frac1p\log\dim\mathcal T_I\longrightarrow f(\theta/2),
\qquad
\frac1p\log\dim F_r\longrightarrow f(1-\theta).
\tag{16}
$$

The first follows because the tail starts past the balanced coefficient degree and its first terms maximize the binomial exponent; the second is the filtration entropy already established in the proportional carrier note. Since $f$ decreases strictly on $(0,1)$, the earlier tail has a larger exponential parameter count than the source filtration whenever $\theta<2/3$. This comparison is only a scale calculation. It gives no lower bound on the actual mixed-map rank and does not establish exclusion at those depths.

For near-maximal depth $r=p-O(\sqrt p)$, the tail exponent tends to $f(1/2)$ while the source exponent tends to $f(0)$. Thus even this larger tail does not absorb the whole source family by a uniform rank-versus-source-dimension estimate alone. The actual mixed tensor, its rank strata, and the repair hierarchy remain necessary targets. The complete result currently obtained by the independent two-block incidence is the range $\theta<1/4$.
