# Positive-power moment radical

Date: 2026-10-25. Author: Lacia research team.

Status: a uniform classification of the diagonal primitive common radical, and its exclusion from the actual multiplication image, awaiting independent review. For a positive diagonal symplectic power, the common radical of the hyperplane pencil is exactly the kernel of its multiplication factor. No injectivity of that factor on the power specialization is assumed. On the balanced coefficient locus, the remaining constant kernel is precisely the fixed-column row defect. Nonemptiness of the balanced, surjective-column locus inside this power family remains a separate condition.

The [unit entry](../ENTRY.md) was reread in full and the Markdown style skill was applied. No finite exterior instance, enumeration, or numerical rank computation is used. This continues the exact diagonal reduction in the [primitive moment-map note](20261025-fixed-column-primitive-moment-map.md).

## Power specialization

Let

$$
q=2s+3\ge5,\qquad n=3s+3,\qquad
W=\bigoplus_{i=1}^{n}(\mathbb Ce_i\oplus\mathbb Cf_i),
$$

and put

$$
z_i=e_if_i,\qquad L=\sum_i z_i,\qquad
A=\sum_i\lambda_i z_i,\qquad
D=L^s,\qquad \alpha=A^{s+1},
\tag{1}
$$

where the real numbers $\lambda_i$ are positive and pairwise distinct. The pair-only part of the exterior algebra is

$$
R_n=\mathbb C[z_1,\ldots,z_n]/(z_1^2,\ldots,z_n^2),
$$

with pair degree one for each $z_i$. Let $P=P_L^{q+1}=P_L^{2s+4}$ be the primitive exterior representation. Its pair-only elements have pair degree $s+2$ and satisfy $\sum_i\partial_i p=0$, where $\partial_i$ is squarefree lowering. Equivalently, Lefschetz theory gives $L^sp=0$ in this degree.

**Primitive classification.** For every pair-only $p\in P$,

$$
\boxed{
\alpha\,\rho(\mathfrak{sp}(W))p=0
\quad\Longleftrightarrow\quad
A^sp=0.
}
\tag{2}
$$

All products in (2) are literal exterior products. The statement concerns the complete collection of Lie-algebra operators, not a separate primitive selected for each operator.

## Coupled coefficient equation

Write $k=s+2$. For $i\ne j$, the symplectic cross-root operator

$$
g_{ij}=e_i\iota_{f_j^*}+e_j\iota_{f_i^*}
$$

satisfies

$$
g_{ij}p=e_ie_j(\partial_i p-\partial_jp)|_{z_i=z_j=0},
\qquad
g_{ij}A=(\lambda_i-\lambda_j)e_ie_j.
\tag{3}
$$

Assume the left side of (2). Put

$$
a=A^sp\in(R_n)_{2s+2},\qquad
b=Aa=\alpha p\in(R_n)_{2s+3}.
\tag{4}
$$

Apply $g_{ij}$ to $b=\alpha p$. Since $\alpha g_{ij}p=0$ and the symplectic action is a derivation,

$$
g_{ij}b=(s+1)A^s(g_{ij}A)p
=(s+1)(\lambda_i-\lambda_j)e_ie_j a.
$$

Thus

$$
(\partial_i b-\partial_jb)|_{z_i=z_j=0}
=(s+1)(\lambda_i-\lambda_j)a|_{z_i=z_j=0}.
\tag{5}
$$

For a set $S$ of size $s+1$, write $h_S$ for the coefficient of $z_{S^c}$ in $a$. For a set $Q$ of size $s$, write $d_Q$ for the coefficient of $z_{Q^c}$ in $b$. Fix $R$ of size $s-1$, let $U=\{1,\ldots,n\}\setminus R$, and abbreviate $d_j=d_{R\cup\{j\}}$ for $j\in U$. Taking the coefficient indexed by $(R\cup\{i,j\})^c$ in (5) gives

$$
d_j-d_i=(s+1)(\lambda_i-\lambda_j)h_{R\cup\{i,j\}}.
\tag{6}
$$

The original equation $b=Aa$ also gives

$$
d_j=\sum_{i\in U\setminus\{j\}}\lambda_i h_{R\cup\{i,j\}}.
$$

Combining these two equations yields the exact finite-set operator equation

$$
\boxed{
(\mathsf B_Ud)_j
:={\sum_{i\in U\setminus\{j\}}
\lambda_i\frac{d_j-d_i}{\lambda_i-\lambda_j}}
=(s+1)d_j.
}
\tag{7}
$$

The size $|U|=2s+4$ varies symbolically with $s$. Equation (7) is derived from all coupled exterior equations; it is not a numerical rank test.

## Divided-difference spectrum

For $0\le r\le |U|-1$, let

$$
f_j^{(r)}=e_r(\lambda_{U\setminus\{j\}}),
\tag{8}
$$

where $e_r$ denotes the elementary symmetric polynomial. Then

$$
f_j^{(r)}-f_i^{(r)}
=(\lambda_i-\lambda_j)
e_{r-1}(\lambda_{U\setminus\{i,j\}}).
$$

Each monomial of degree $r$ in the nodes other than $j$ appears exactly $r$ times in the resulting weighted sum. Consequently

$$
\boxed{\mathsf B_Uf^{(r)}=r f^{(r)}.}
\tag{9}
$$

These vectors form a basis. Indeed,

$$
e_r(\lambda_{U\setminus\{j\}})
=\sum_{t=0}^r(-\lambda_j)^t e_{r-t}(\lambda_U)
$$

is a polynomial of degree $r$ in $\lambda_j$ with leading coefficient $(-1)^r$. The evaluation matrix for degrees zero through $|U|-1$ is therefore a triangular change of the Vandermonde matrix at the distinct nodes. In particular, the eigenvalue $s+1$ in (7) has a one-dimensional eigenspace, so

$$
d_j=c_R e_{s+1}(\lambda_{U\setminus\{j\}})
$$

for one scalar $c_R$. Substitution into (6) gives

$$
\boxed{
h_S=\frac{c_R}{s+1}e_s(\lambda_{S^c})
\quad\text{whenever }R\subset S,\quad |R|=s-1,\ |S|=s+1.
}
\tag{10}
$$

Positivity of the nodes makes every $e_s(\lambda_{S^c})$ nonzero. Any adjacent pair of $(s-1)$-subsets, meaning a pair differing by one exchanged index, is contained in a common $(s+1)$-subset. Equation (10) therefore gives equality of the corresponding $c_R$. The graph of these subsets under single exchanges is connected. When $s=1$ there is only the empty subset. Hence all $c_R$ equal one scalar $c$.

## Primitive conclusion

The coefficient of $z_I$, $|I|=2s+2$, in $A^sL^{s+2}$ is

$$
s!(s+2)!\,e_s(\lambda_I).
$$

Thus (10), after absorbing one nonzero factorial factor into a scalar $c'$, says

$$
a=c'A^sL^{s+2}.
\tag{11}
$$

Multiply by $L^{s+1}$. Since $p$ is $L$-primitive of exterior degree $2s+4$, it satisfies $L^sp=0$, and the left side $L^{s+1}a=A^sL^{s+1}p$ vanishes. On the right,

$$
\operatorname{top}(A^sL^{2s+3})
=s!(2s+3)!\,e_s(\lambda_1,\ldots,\lambda_n)>0.
$$

Therefore $c'=0$, and $A^sp=a=0$. This proves the forward implication in (2).

Conversely, if $A^sp=0$, then $\alpha p=A^{s+1}p=0$. For every $g\in\mathfrak{sp}(W)$,

$$
0=g(\alpha p)=(s+1)A^s(gA)p+\alpha(gp).
$$

The first term is zero because all powers of $A$ and the even form $gA$ commute. Hence $\alpha(gp)=0$. This proves the converse, and completes (2).

## Actual multiplication image

Retain

$$
B=\Lambda^{q-3}W/\mathbb CD,
\qquad
\alpha u=Db+L^{s-1}C_\alpha(u),
\qquad S_\alpha=C_\alpha(B)\subset P,
$$

and the primitive pairing $J(p,p')=\operatorname{top}(L^{s-1}pp')$ from the [moment-map construction](20261025-fixed-column-primitive-moment-map.md#actual-quotient-map). No injectivity of $C_\alpha$ is imposed.

**Image-radical theorem.** For the coefficients (1),

$$
\boxed{
\{p\in S_\alpha:\rho(\mathfrak{sp}(W))p\subseteq S_\alpha^{\perp_J}\}=0.
}
\tag{12}
$$

To see this, $\alpha$ and $L$ are fixed by the product of the symplectic groups on the individual two-planes. The actual image $S_\alpha$ is stable under this product group. The compact real structure $e_i\mapsto f_i$, $f_i\mapsto-e_i$ fixes both $\alpha$ and $L$, and the invariant form $J$ is definite up to a common sign on the real locus of the even primitive representation. Hence $J|_{S_\alpha}$ is nondegenerate.

A vector in the space on the left of (12) is therefore killed by the Lie algebra of that product group: its image lies both in $S_\alpha$ and in its orthogonal complement. The vector must consequently be pair-only. The transpose identity for $C_\alpha$ identifies its radical condition with $\alpha\rho(\mathfrak{sp}(W))p=0$ literally. Equation (2) now gives $A^sp=0$, hence $\alpha p=0$.

Finally, for every $u\in B$,

$$
J(C_\alpha(u),p)=\operatorname{top}(\alpha u p)=0.
$$

Thus $p\in S_\alpha\cap S_\alpha^{\perp_J}=0$, proving (12). This last use of the actual image is essential: the primitive intersection $\ker A^s\cap P$ is not asserted to vanish.

Let $M=(D\wedge-)^{-1}$ on the middle exterior degrees. The exact moment-map identity now gives

$$
\boxed{
\bigcap_{v\in W}\ker\bigl[(v\alpha)M(v\alpha):B\to B^*\bigr]
=\ker C_\alpha.
}
\tag{13}
$$

The same equality holds for a nonempty Zariski open set of complex distinct-node parameters $\lambda_i$. Indeed, the stacked quadratic map in (13) factors through $C_\alpha$, so its rank is at most that of $C_\alpha$ for every parameter. The positive distinct real locus is Zariski dense and satisfies equality. Choose there a point where $C_\alpha$ has its maximal rank; the corresponding maximal-rank conditions give the asserted complex open.

## Full constant kernel

Put $R=W\oplus\mathbb Cz$, let $\gamma=\beta+z\alpha$ be balanced, and consider the full actual pencil

$$
T_h=(\tau\beta-v\alpha)M(\tau\beta-v\alpha).
$$

For the positive distinct-node coefficients (1), a constant reduced kernel vector $[u]\in B$ belongs to $\ker C_\alpha$ by (13). Write $\alpha u=Db$ and put $a=M(\beta u)$. The $\tau^2$ and $\tau v$ coefficients of $T_hu=0$ give

$$
\beta a=0,\qquad \alpha a=\beta b.
$$

For the second equality, the coefficient equation first gives $v(\alpha a-\beta b)=0$ for all $v\in W$; its exterior degree is below the top degree of $W$, so the form itself is zero. Thus $c=a+zb$ is a literal $\gamma$-cycle and

$$
Dc=\gamma u.
$$

Conversely, any cycle $c=a+zb$ with $Dc=\gamma u$ satisfies these same equations and yields a constant kernel vector. Balanced lower-degree injectivity makes $u$ unique for a fixed $c$, and changing $c$ by a scalar multiple of $\gamma$ changes $u$ by the same scalar multiple of $D$. Hence

$$
\boxed{
\{[u]\in B:T_hu=0\text{ identically}}
\cong\ker\bigl[D:H_\gamma^q\to H_\gamma^{2q-3}\bigr].
}
\tag{14}
$$

In particular, if the transposed column of $D$ is surjective, then this constant reduced kernel is zero. The implication uses the actual row-injection condition, not merely ambient invertibility of $D$ on $W$.

The balanced and surjective-column locus is known to be nonempty in the full coefficient space. Its intersection with the constrained family $\alpha=A^{s+1}$ has not been proved here. If that intersection is nonempty, its rank-open conditions intersect the distinct-node open in (13), and the resulting witness would imply absence of constant reduced kernels for generic full coefficients. This conditional promotion does not establish the missing intersection.

The subsequent [two-power kernel theorem](20261025-two-power-primitive-kernel.md) computes $\dim\ker C_{A^{s+1}}=\binom{3q-3}{q-5}$ for every distinct nonzero weight configuration. Thus primitive multiplication injection cannot establish this restricted witness. That note retains the actual linear and quadratic $\beta$ equations on this kernel; they remain necessary to determine the row defect in (14).

## Scope

The coupled Boolean equations are solved on the positive distinct-weight power family, with the actual image condition retained. This proves (12) and the exact remaining row-defect description (14). It does not prove that the power family meets the balanced, surjective-column open, eliminate linear or compatible quadratic polynomial kernels, determine generic corank, or establish RC.
