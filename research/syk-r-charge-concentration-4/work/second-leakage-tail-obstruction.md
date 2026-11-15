# A one-column obstruction to removing second leakage

Date: 2026-11-15. Status: the actual image-of-$z^2$ construction, uniform dimension bound, and lifted repair below have complete derivations, pending independent review. They show that the homogeneous second-leakage equations alone do not force a repair into $\operatorname{Ann}(z^2)$. The special inhomogeneous image of a length-at-most-one terminal source remains an additional condition.

The [entry](../ENTRY.md) was read in full. The actual body branching in [the complete cross-kernel theorem](body-cross-kernel.md) and the invertible even compound in [the repaired transfer](repaired-star-transfer.md) are accepted inputs. No finite physical parameter calculation or numerical rank is used.

## Actual image space and endpoint equation

Let $M=M_{s,2c}$, $s\ge0$, $c\ge1$, put $m=s+c$, $p=s+1$, and write

$$
b=\dim M_{m-1}
=\frac{(s+1)[(2c+1)s+2c(c+2)]}{2}.
$$

Keep the same actual null multiplier $z$ and the bidiagonal matrix $D$ with diagonal $f_i=x+t_i y$ and subdiagonal $z$, indexed by $0,\ldots,h-1$. Define literal body image spaces

$$
A=z^2M_{m-1}\subset M_{m+1},\qquad
B=z^2M_m\subset M_{m+2},\qquad
C=z^3M_{m-1}\subset M_{m+2}.
\tag{1}
$$

Put $r_2=\dim A$ and $r_3=\dim C$. The complete CI branching gives

$$
\boxed{
r_2=b-(2c+1)p+1,\qquad
\dim B=r_2-p,
}
\tag{2}
$$

and

$$
\boxed{
r_3=
\begin{cases}
c(c-1),&s=0,\\
b-3(c+1)p+4,&s\ge1.
\end{cases}
}
\tag{3}
$$

Consider the actual bounded vector space

$$
\mathcal V=\{q=(q_0,\ldots,q_{h-2},0):
q_i\in A,\ Dq=0\}.
\tag{4}
$$

The first $h-1$ equations in (4) have values in $B$, because all three body multipliers commute. The final equation is only $zq_{h-2}=0$ and has values in the smaller space $C$. Thus ordinary dimension counting on these literal maps gives

$$
\boxed{
\dim\mathcal V\ge
\max\{0,(h-1)r_2-[(h-1)(r_2-p)+r_3]\}
=\max\{0,(h-1)p-r_3\}.
}
\tag{5}
$$

This retains the final equation separately; replacing its target by $B$ would give a weaker bound. No independence or surjectivity of the equations is assumed. Formula (5) holds for every node choice.

## Derivation of the actual image dimensions

In the accepted restriction to the two commuting null Lefschetz factors, the summands are

$$
R_{a,b'}=\mathbb C[x',z]/(x'^{a+1},z^{b'+1}),
\qquad a=\mu+j,\quad b'=\mu-j,
$$

where $c\le\mu\le s+c$ and $-c\le j\le c$, each with multiplicity one. The critical and middle CI degrees are respectively $\mu-1$ and $\mu$.

The number of critical monomials killed by $z^2$ is $2c$ after summing over $j$ when $\mu=c$, and $2c+1$ when $\mu>c$. Therefore its total is $(2c+1)p-1$, proving the first formula in (2).

For the comparison of critical and middle $z^2$ images, their dimensions in one summand are respectively

$$
\begin{array}{c|cc}
&z^2(R_{a,b'})_{\mu-1}&z^2(R_{a,b'})_\mu\\ \hline
j\ge0&\max(\mu-j-1,0)&\max(\mu-j-1,0)\\
j=-1&\mu&\mu-1\\
j\le-2&\mu+j+1&\mu+j+1.
\end{array}
$$

The difference is one at each $\mu$, proving $\dim B=r_2-p$.

Finally, the kernel of $z:A\to C$ has dimension $c$ at $\mu=c$, $c+1$ at $\mu=c+1$, and $c+2$ at every larger $\mu$. These counts follow by retaining a critical monomial whose image under $z^2$ is exactly at the top of its $z$ string. Their total is $c$ when $s=0$ and $(c+2)p-3$ when $s\ge1$. Subtracting this from $r_2$ gives (3). All absent strings and endpoint truncations are included in these counts.

## A skew leakage supported in one terminal column

Let $e=e_{h-1}$ be the last auxiliary basis vector. For every $q\in\mathcal V$, set

$$
\boxed{Q=q e^{\mathsf T}-e q^{\mathsf T}.}
\tag{6}
$$

This is a skew auxiliary matrix with coefficients in $M_{m+1}$, supported only in the last row and column. Since $q_{h-1}=0$,

$$
Qe=q,
\qquad DQe=Dq=0,
$$

and actual commutativity of the body multipliers gives

$$
\boxed{
DQD^{\mathsf T}
=(Dq)(De)^{\mathsf T}-(De)(Dq)^{\mathsf T}=0.
}
\tag{7}
$$

The map $q\mapsto Q$ is injective. Therefore the complete homogeneous second-leakage problem has the actual lower bound

$$
\boxed{
\dim\{Q\in\Lambda^2Y\otimes z^2M_{m-1}:
DQD^{\mathsf T}=0,\ DQe=0,
Q_{ij}=0\ (i,j<h-1)\}
\ge\max\{0,(h-1)p-r_3\}.
}
\tag{8}
$$

In particular, at depth zero this is

$$
\boxed{\dim\{Q\text{ as in (8)}\}\ge
\max\{0,h-c(c-1)-1\}.}
\tag{9}
$$

For every $c\ge2$, it is positive once $h\ge c(c-1)+2$, even though the support has terminal size one and hence satisfies $1\le c-1$. Thus a uniform vanishing theorem based only on those homogeneous equations and the image-of-$z^2$ restriction is false.

## Complete lift to an actual repair

Each coefficient of $q$ lies in $z^2M_{m-1}$. Choose $w_i\in M_{m-1}$ with $z^2w_i=q_i$, and set $w_{h-1}=0$. Define

$$
W=w e^{\mathsf T}-e w^{\mathsf T},\qquad
T=DWD^{\mathsf T},\qquad
R=-zDWe.
\tag{10}
$$

Then $z^2W=Q$. Equations (7) imply

$$
\boxed{z^2T=0,\qquad zR=0.}
\tag{11}
$$

These are actual top and root outputs of the same repair $W$, in the required body degree $M_{m+1}$. The matrix $W$ is also supported only in its terminal row and column. For nonzero nodes, the accepted even-compound theorem makes $\Lambda^2D$ invertible between the critical body source and target. Hence $W$ is precisely the unique actual quadratic repair of its top output $T$. A nonzero $Q$ gives a repair outside $\operatorname{Ann}(z^2)$; it is not an unlifted formal leakage vector.

The conclusion still has a specific limit. Outputs of a length-at-most-one terminal source have additional correlated formulas in the source coefficients and star weights. Equations (10)–(11) supply outputs in their necessary annihilator spaces, but do not prove membership in that special inhomogeneous source image. No full-compound kernel or generic RC counterexample is inferred. A successful repair theorem for that source must use its actual image, auxiliary coupling, or another condition beyond the homogeneous constraints ruled out here.
