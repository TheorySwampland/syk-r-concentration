# Balanced linear shadow threshold

Date: 2026-10-23. Author: Lacia research team.

Status: an exact principal-cohomology quotient formula and sharp linear-shadow threshold, awaiting independent review. The result concerns the entire dual column space. It does not exclude a bounded number of shadows on the restricted, linked products arising in the four-column transfer.

The [unit entry](../ENTRY.md) was reread in full. No finite exterior instance, enumeration, or numerical rank calculation is used. The proof uses the same low-degree primitive mechanism as [balanced principal generation](balanced-transverse-lift.md#balanced-principal-generation), retaining all actual boundaries.

## Principal setup

Let $q\ge5$ be odd, let $\dim R=n=3q-2$, and let $\gamma\in\Lambda^qR$ be balanced:

$$
\gamma:\Lambda^jR\longrightarrow\Lambda^{j+q}R
\quad\text{is injective for }j\le q-1.
$$

Put $p=2q-3$ and $H=H_\gamma$. Thus $H^p$ is the dual of the odd-base column source $H^{q+1}$. A linear shadow of $w\in H^p$ is the actual product $xw\in H^{p+1}$, with $x\in R$.

For a subspace $L\subset R$, write

$$
(0:_H L)^p=\{w\in H^p:xw=0\text{ for every }x\in L\}.
$$

## Exact quotient formula

**Proposition.** Let $\dim L=k$, put $\bar R=R/L$, and let $\bar\gamma=\gamma\bmod L$. Multiplication by a volume of $L$ induces an isomorphism

$$
\boxed{\qquad
\det L\otimes H_{\bar\gamma}^{p-k}
\xrightarrow{\ \cong\ }(0:_H L)^p.
\qquad}
\tag{1}
$$

Negative exterior degrees are interpreted as zero. After choosing a complement and a nonzero $\ell\in\det L$, the map is $[t]\mapsto[\ell t]$. Changing a lift of $t$ changes it by a term killed by $\ell$, and quotient boundaries map to actual $\gamma$-boundaries.

To prove surjectivity, take an actual cycle representative $w\in\Lambda^pR$ whose class is killed by $L$. For each $x\in L$ there is a unique primitive

$$
xw=\gamma b_x,
\qquad b_x\in\Lambda^{q-2}R.
\tag{2}
$$

Uniqueness makes $x\mapsto b_x$ linear. Anticommuting two vectors in $L$ and using the lower gap in degree $q-1$ gives the literal relation

$$
xb_y+yb_x=0\qquad(x,y\in L).
\tag{3}
$$

Here is the relative Cartan step, including its dependence on $L$. Choose a basis $x_1,\ldots,x_k$ of $L$, dual contractions $\iota_i$, and a complement of $L$. Decompose each $b_x$ by its $L$-degree $j$, writing $b_x^{(j)}$. Contracting and summing (3) gives

$$
(k-j+1)b_x^{(j)}
=x\sum_{i=1}^k\iota_i b_{x_i}^{(j)}.
\tag{4}
$$

The denominator $k-j+1$ is positive for every possible $L$-degree $j\le k$. The degree-zero component vanishes. Therefore there is one $c\in\Lambda^{q-3}R$ such that $b_x=xc$ for every $x\in L$. Since $\gamma$ is odd, (2) becomes

$$
x(w+\gamma c)=0\qquad(x\in L).
$$

Thus $w+\gamma c=\ell t$ for an actual form $t$ on the quotient. The cycle equation gives $\bar\gamma t=0$, proving surjectivity of (1).

For injectivity, suppose $\ell t=\gamma c$ is a boundary, with $\deg c=q-3$. Multiplication by every $x\in L$ gives $\gamma(xc)=0$. The lower gap in degree $q-2$ forces $xc=0$ for every such $x$, hence $c=\ell u$. It follows that $t$ is, up to the fixed exterior sign, the quotient boundary $\bar\gamma u$. This identifies precisely the boundaries and proves (1).

By exterior duality, (1) also gives

$$
\dim(0:_H L)^p
=\dim H_{\bar\gamma}^{q+1}.
\tag{5}
$$

The complementary degree stays $q+1$ independently of $k$.

## Sharp rank of one class

For $0\ne w\in H^p$, define its shadow map

$$
\mu_w:R\longrightarrow H^{p+1},\qquad x\longmapsto xw.
$$

**Theorem.** Every nonzero class satisfies

$$
\boxed{\qquad\operatorname{rank}\mu_w\ge q+1,\qquad}
\tag{6}
$$

and equality occurs for every balanced $\gamma$.

Indeed, if $L=\ker\mu_w$ had dimension larger than $p$, the quotient degree in (1) would be negative, forcing $w=0$. Hence $\dim\ker\mu_w\le p$, which gives (6).

To attain equality, choose any $(p-1)$-plane $L_0\subset R$. Its quotient $S=R/L_0$ has dimension $q+2$, which is odd. Multiplication by the quotient coefficient gives a square map

$$
\bar\gamma:S\longrightarrow\Lambda^{q+1}S.
$$

Under top-wedge duality its pairing is $(h,h')\mapsto\operatorname{top}(\bar\gamma hh')$, an alternating form on the odd-dimensional space $S$. It has a nonzero kernel vector $h$. There is no incoming boundary in degree one, so (1) gives a nonzero class

$$
w=[\operatorname{vol}_{L_0}h]\in H^p.
$$

Its representative is a decomposable $p$-form, annihilated literally by the $p$-plane $L_0\oplus\mathbb Ch$. Thus its shadow rank is exactly $q+1$.

More precisely, the classes attaining equality in (6) are exactly the nonzero scalar multiples of decomposable volumes $\operatorname{vol}_L$ for $p$-planes satisfying $\gamma\bmod L=0$. Formula (1) at $k=p$ proves both directions, and the cohomological linear annihilator of such a class is exactly $L$.

## Exact number of common vectors

**Theorem.** The minimum number of generic linear shadows that detect the entire space $H^p$ is exactly

$$
\boxed{\qquad p=2q-3.\qquad}
\tag{7}
$$

Every choice of at most $p-1$ vectors fails, not merely a special choice. Their span extends to a $(p-1)$-plane $L_0$, and the alternating-quotient construction above supplies a nonzero class killed by all of $L_0$.

Conversely, let $L$ be a $p$-plane. Its quotient has dimension $q+1$, and (1) gives

$$
(0:_H L)^p\cong\det L\otimes H_{\gamma\bmod L}^{0}.
\tag{8}
$$

This is zero exactly when $\gamma\bmod L\ne0$. Since $\gamma\ne0$, some $(q+1)$-dimensional quotient retains a nonzero coefficient: begin with a $q$-dimensional quotient on which one nonzero coefficient survives, and enlarge that quotient by one dimension. Nonvanishing is open on the irreducible Grassmannian. Therefore a generic $p$-plane, or $p$ generic vectors spanning it, has zero common annihilator.

Since $2q-3\ge7$ throughout $q\ge5$, six or fewer independently chosen linear shadows of one unrestricted class in $H^p$ always have nonzero common kernel.

## Restricted product scope

Suppose actual odd forms $K_i\in\Lambda^{q-4}R$ give linked classes

$$
w_i=[K_i a]\in H^p
$$

from one column source $[a]\in\mathcal K\subset H^{q+1}$. The theorem does not assert that its ambient common kernel meets these linked images. For a fixed vector span $L$, formula (1) gives the exact retained condition: all products $xK_i a$ are boundaries for $x\in L$ if and only if there exist actual forms $c_i\in\Lambda^{q-3}R$ and quotient cycles $t_i$ such that

$$
K_i a+\gamma c_i=\operatorname{vol}_L t_i,
\qquad \bar\gamma t_i=0.
\tag{9}
$$

The same source $a$, the same $K_i$, and the original restrictions defining $\mathcal K$ must still be retained.

Nor does (7) rule out six operators of the more general form

$$
a\longmapsto\sum_i x_{ji}K_i a,
\qquad j=1,\ldots,6,
$$

with different vector combinations in each row. The result excludes an ambient shadow-injection shortcut for all of $H^p$; the proposed small-shadow conversion on the actual restricted products remains open.
