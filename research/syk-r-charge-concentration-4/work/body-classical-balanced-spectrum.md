# The complete body quadratic spectrum and its balanced chain

Date: 2026-11-15. Status: the exact quadratic decomposition and its complete determinant roots below have uniform derivations, pending independent review. The final perturbation criterion is conditional on an actual recoupling expansion; no higher-label matched-spin gap is inferred merely from this classical body operator.

The [entry](../ENTRY.md) was reread in full. The actual [complete CI branching](body-cross-kernel.md) and its scalar specialization in [the scalar chain-selection theorem](scalar-cluster-selection.md) are accepted inputs. All source and target summands are retained. No finite physical parameter enumeration or numerical rank is used.

The subsequent [universal vector recoupling](body-vector-subprincipal.md) proves the actual expansion required by the conditional criterion below, including the generator-spin term. The [polynomial body theorem](body-polynomial-threshold.md) then supplies a uniform sufficient range for full injection. The classical determinant here remains a separate exact input, not a substitute for those operator and normal arguments.

## Every actual body summand

Let $M=M_{s,2c}$, $s,c\ge0$, and $m=s+c\ge1$. In two independent null body coordinates $a,b$, the full restriction to the commuting long-root factors is

$$
M=\bigoplus_{\mu=c}^{s+c}\ \bigoplus_{j=-c}^{c}
\operatorname{CI}_{\mu,j},\qquad
\operatorname{CI}_{\mu,j}
=\mathbb C[a,b]/(a^{\mu+j+1},b^{\mu-j+1}),
\tag{1}
$$

with the actual grading shift $m-\mu$ on each summand. Thus the complete critical source and quadratic target are respectively degrees $\mu-1$ and $\mu+1$ in that summand. A negative source degree is zero; in particular $\mu=0$ contributes no critical source.

Consider the literal quadratic multiplier

$$
q_u=(u-2)ab-a^2-b^2.
\tag{2}
$$

With $a=X+iZ$, $b=X-iZ$, this is $q_u=uZ^2-(4-u)X^2$. Its parameter $u$ is a scalar; no auxiliary representation has been substituted for it.

## Unbalanced summands are invertible at every parameter

Suppose $j\ge1$, and set $r=\mu-j$. Both critical degrees have dimension $r+1$, with bases

$$
a^{\mu-1-k}b^k,\qquad
a^{\mu+1-k}b^k,
\qquad0\le k\le r.
$$

Multiplication by $a^2$ maps the first basis to the second and is an actual graded isomorphism. In this identification, multiplication by $ab$ is the nilpotent shift $N:k\mapsto k+1$, and multiplication by $b^2$ is $N^2$, including the vanishing boundary entries. Therefore

$$
\boxed{(a^2)^{-1}m_{q_u}=-I+(u-2)N-N^2.}
\tag{3}
$$

Its determinant is $(-1)^{r+1}$ for every $u$. Its inverse is a terminating polynomial in $N$, hence a polynomial matrix in $u$. When $j\le-1$, exchange $a,b$ and normalize by $b^2$ to obtain the same conclusion, with dimension $\mu-|j|+1$.

Thus no unbalanced summand has any quadratic-pencil root. The notation in (3) is the inverse of a graded map, not localization of the finite body ring. The normalization is chosen separately on the retained summands and does not assert that one common quadratic $a^2$ is invertible on the whole body.

## The full root spectrum lies in balanced summands

At $j=0$, the source and target have dimension $\mu$. Multiplication by $ab$ is an isomorphism. In the critical monomial basis, its normalization gives

$$
\boxed{(ab)^{-1}m_{q_u}=(u-2)I_\mu-J_\mu,}
\tag{4}
$$

where $J_\mu$ is the path matrix with ones on its adjacent diagonals. Its determinant is

$$
\det[(u-2)I_\mu-J_\mu]
=U_\mu\!\left(\frac{u-2}{2}\right),
\tag{5}
$$

as follows directly from the determinant recurrence $D_\mu=(u-2)D_{\mu-1}-D_{\mu-2}$, $D_0=1$, $D_1=u-2$.

Let $A$ denote the complete blockwise source-target isomorphism: $a^2$ for $j>0$, $ab$ for $j=0$, and $b^2$ for $j<0$. It is independent of $u$. Combining every actual summand gives

$$
\boxed{
\det(A^{-1}m_{q_u})
=(-1)^{D_{\rm unbal}}
\prod_{\mu=c}^{s+c}
U_\mu\!\left(\frac{u-2}{2}\right),
\qquad
D_{\rm unbal}=c(s+1)(s+c+1).
}
\tag{6}
$$

The convention $U_0=1$ includes the scalar endpoint. The entire root set, with multiplicities, is therefore

$$
\boxed{u_{\mu,k}=2+2\cos\frac{k\pi}{\mu+1},
\quad c\le\mu\le s+c,\quad1\le k\le\mu.}
\tag{7}
$$

Every zero belongs to a balanced CI summand. The balanced critical dimension is $(s+1)(s+2c)/2$; subtracting this from the full critical dimension gives the value of $D_{\rm unbal}$ in (6), also obtained by summing the dimensions in (3).

Distinct roots in (7) have the same elementary separation bound as in [the scalar comparison](scalar-classical-cluster.md): with $S=s+c+1$, their distance is at least $8/S^3$, and every root lies in $[4/S^2,4-4/S^2]$. Restricting the allowed denominator range cannot weaken those bounds.

## A single complement cannot split a repeated cluster

The long-root restriction of the Lie algebra is

$$
\mathfrak{sp}_4=
(\mathfrak{sl}_2\oplus\mathfrak{sl}_2)\oplus\mathfrak p,
\qquad \mathfrak p\cong(1,1).
$$

Tensoring the highest labels $(\mu+j,\mu-j)$ by $(1,1)$ shows that one complement factor can connect only

$$
\boxed{(\mu,j)\longrightarrow
(\mu+1,j),\ (\mu-1,j),\ (\mu,j+1),\ (\mu,j-1),}
\tag{8}
$$

when those summands are present. Interspersed long-root operators and their degreewise inverses preserve the branch indices. The normalization $A^{-1}$ above also preserves them.

In particular one complement factor connects one balanced branch to another only when their path lengths differ by one; it has no same-branch balanced block. Equal roots in two distinct paths in (7) require

$$
\frac{k}{\mu+1}=\frac{k'}{\mu'+1}=\frac{a}{b},
\qquad0<a<b,\quad\gcd(a,b)=1.
$$

Thus $|\mu-\mu'|$ is a positive multiple of $b\ge2$. This statement does not require a choice of reflection parity.

Let $P_\lambda$ project onto the full balanced root space at a root $\lambda$ in (7), using the ordinary orthonormal path bases. If a degree-preserving normalized operator $B$ is a sum of words containing exactly one complement factor, then

$$
\boxed{P_\lambda B P_\lambda=0.}
\tag{9}
$$

Every diagonal branch block vanishes by (8), and every possible adjacent branch has a different root by the preceding denominator argument. Unbalanced branches are retained in the complementary space, not discarded from the actual operator.

## A conditional localization criterion with no positive-metric assumption

Suppose a finite-$h$ recoupling of the actual matched body map, after the same fixed branch normalization, has the uniform expansion

$$
\mathsf K_{h,T}=A^{-1}m_{q_u}
+H^{-1/2}B(u)+O(H^{-1}),
\qquad H=h(h+1),\quad u=\frac{T(T+1)}H,
\tag{10}
$$

on a compact interior interval of $u$, and suppose the actual first correction satisfies (9) for every root. These are hypotheses here, not a proved higher-label recoupling formula. All matrix dimensions are fixed at fixed $s,c$.

Away from the finite root set, the leading matrix and its inverse are uniformly bounded on compact sets by (3)–(7); a Neumann argument excludes a kernel for sufficiently large $h$. Near a root $\lambda$, decompose into $P_\lambda$ and its full complement. The leading matrix is $(u-\lambda)I$ on $P_\lambda$, has no off-diagonal block, and has a bounded inverse on the complement. The latter includes every unbalanced branch; their explicit polynomial inverses from (3) are uniformly bounded on the same compact interval.

Taking the complete Schur complement in (10), its first correction on $P_\lambda$ vanishes by (9). Its off-diagonal correction is $O(H^{-1/2})$, so its repaired contribution is $O(H^{-1})$. Thus a nonzero actual kernel would force

$$
\boxed{|u-\lambda|\le C_{s,c}/H,
\qquad |T(T+1)-\lambda H|\le C_{s,c}.}
\tag{11}
$$

This implication does not require a positive Frobenius metric on the unbalanced blocks. It uses their actual uniformly bounded inverse and the scalar leading block on the complete repeated root space. It also does not infer (10) from the leading quadratic alone: generator-spin recoupling, the actual quotient, and the complete first correction must still be established for a positive label.

The [coherent body window](body-coherent-spin-floor.md) supplies the required compact interior range for every fixed physical body. The outstanding higher-label bridge is exactly (10) with its actual complement-degree statement. If established, (11) would imply eventual spin separation by the integer-Casimir argument already retained in the scalar cluster note. Higher-label self-normal signs and the actual crossed restriction would remain separate obligations before compound injection.
