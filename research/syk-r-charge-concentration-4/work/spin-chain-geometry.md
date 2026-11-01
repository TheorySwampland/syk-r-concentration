# Intrinsic rank geometry of the auxiliary three step chain

Date: 2026-11-01. Status: the symbolic rank profile, support classification, rootedness criterion and endpoint kernel map below have complete derivations. They concern the actual auxiliary three-spaces, not independent response matrices. They do not evaluate the response dimension, prove eta injection or settle RC.

The [entry](../ENTRY.md) was reread in full for this task. The source is the actual highest-chain normal form used by [spin-chain-response.md](spin-chain-response.md). The present calculation is separate from its response-rank derivation and uses no finite physical-parameter rank computation.

## The actual auxiliary space

Let $n\ge8$ be even, let $U=\operatorname{Sym}^n\mathbb C^2$, and write $u_i=u^{n-i}v^i$. Identify $u_i\wedge u_j$ with the antisymmetric polynomial

$$
t_1^it_2^j-t_1^jt_2^i
$$

on the affine chart. Put $d=t_2-t_1$, $\tau=t_1+t_2$ and define

$$
C=d^k,\qquad B=-\frac12\tau d^k,
\qquad A=\left(\frac18\tau^2+a d^2\right)d^k,
\qquad K_{k,a}=\langle C,B,A\rangle,
\tag{1}
$$

where $k$ is odd and $1\le k\le n-1$. For $k\le n-3$ every scalar $a$ is admissible. At $k=n-1$, polynomial degree in each variable is at most $n$ only when $a=-1/8$; then $A=\tfrac12t_1t_2d^{n-1}$.

For a bivector $T$, its rank is the rank of the contraction map $U^*\to U$. Its support is the image of that map. The joint support of $K$ is the span of these supports, equivalently the smallest $W\subset U$ with $K\subset\Lambda^2W$. A rooted space means $K\subset u\wedge U$ for some nonzero vector $u$; this is stronger than a common intersection of supports.

## Uniform antidiagonal coefficient

Assume first $k\le n-3$, and put

$$
m=k+2,\qquad r=\frac{k+3}{2},\qquad
W_j=\langle u_0,\ldots,u_{j-1}\rangle.
$$

The coefficient of $t_1^it_2^{m-i}$ in $A$ is exactly

$$
\boxed{
(-1)^i\binom mi
\left(a+\frac{(m-2i)^2-m}{8m(m-1)}\right).
}
\tag{2}
$$

Indeed the coefficient from $\tau^2d^{m-2}$ is

$$
(-1)^i\left[
\binom{m-2}{i}-2\binom{m-2}{i-1}
+\binom{m-2}{i-2}\right],
$$

and division by $\binom mi$ gives $((m-2i)^2-m)/(m(m-1))$. Since $m$ is odd, the antidiagonal has $r$ distinct pairs. The squared integers $(m-2i)^2$, for $0\le i\le(m-1)/2$, are distinct.

Define the exceptional values

$$
\boxed{
a_i=\frac{m-(m-2i)^2}{8m(m-1)},
\qquad 0\le i\le\frac{m-1}{2}.
}
\tag{3}
$$

At each exceptional value exactly one antidiagonal pair of $A$ vanishes. Thus $A$ has rank $k+3$ away from (3), and rank $k+1$ at each value in (3).

## The full projective rank profile

Every nonzero member of the pencil $\langle C,B\rangle$ has rank exactly $k+1$. If the $B$ coefficient is nonzero, delete the central index $(k+1)/2$ from $W_{k+2}$. The resulting $(k+1)$-dimensional principal submatrix has a nonzero Pfaffian depending only on that coefficient: every matching must use the top antidiagonal of total index $k+1$. If the $B$ coefficient is zero, $C$ is nondegenerate on $W_{k+1}$.

Now take

$$
T=\lambda C+\mu B+\nu A.
$$

All its entries have index sum at most $m=k+2$. In a perfect matching of the $2r=k+3$ indices $0,\ldots,m$, the sum of the index sums is $mr$. Hence every edge must have index sum exactly $m$. The full Pfaffian is therefore

$$
\operatorname{Pf}(T|_{W_{k+3}})
=\nu^r\operatorname{Pf}(A|_{W_{k+3}}).
\tag{4}
$$

At an exceptional $a_i$, delete its one vanishing antidiagonal pair. The remaining $k+1$ indices have total sum $m(r-1)$, so the same extremal-index argument shows that their Pfaffian is a nonzero scalar times $\nu^{r-1}$. This proves the exact complete profile

$$
\boxed{
\begin{array}{c|c}
\text{parameter and member}&\operatorname{rank}T\\ \hline
a\notin\{a_i\},\ \nu\ne0&k+3\\
a\notin\{a_i\},\ \nu=0,\ T\ne0&k+1\\
a=a_i,\ T\ne0&k+1.
\end{array}}
\tag{5}
$$

Thus every exceptional three-space is a constant-rank plane. Away from the exceptional values, the rank-drop locus in $\mathbb P(K)$ is set-theoretically the line $\nu=0$. Its full top-Pfaffian equation is the nonreduced divisor $\nu^r=0$, not a reduced line or a general conic.

This argument keeps arbitrary coefficients $(\lambda,\mu,\nu)$ and proves the rank profile simultaneously; it is not a collection of selected rank witnesses.

## Joint support and a distinguished constant rank plane

The joint support of $C$ and $B$ is $W_{k+2}$. The outer coefficient of $A$ in (2) is $a+1/8$. Consequently

$$
\boxed{
\operatorname{Supp}(K_{k,a})=
\begin{cases}
W_{k+2},&a=-1/8=a_0,\\
W_{k+3},&a\ne-1/8.
\end{cases}}
\tag{6}
$$

Its common contraction kernel in $U^*$ is exactly the annihilator of this joint support. In particular a constant-rank plane need not have a nonzero common kernel inside its own support.

At $a=-1/8$ one has

$$
K_{k,-1/8}=d^k\langle1,\tau,t_1t_2\rangle.
\tag{7}
$$

As an intrinsic bivector space on $W_{k+2}$, this is the canonical three-dimensional skew-operator space for the even symmetric power $\operatorname{Sym}^{k+1}\mathbb C^2$. This assertion uses the effective symmetric-power form on $W_{k+2}$; it does not assert that this initial-coordinate subspace is invariant under the original degree-$n$ lowering operator. Its constant rank $k+1$ also follows from the endpoint argument below with effective degree $k+1$.

For every $k\ge3$, $C$ already has rank at least four. Hence no such $K_{k,a}$ is rooted.

## The complete rootedness distinction at the first chain

For $k=1$, put $b=a+1/8$. Then

$$
C=u_0\wedge u_1,\qquad
B=-\tfrac12u_0\wedge u_2,
\qquad
A=b\,u_0\wedge u_3+left(\tfrac12-3b\right)u_1\wedge u_2.
\tag{8}
$$

There are three intrinsic cases.

* If $b=0$, then $K=\Lambda^2\langle u_0,u_1,u_2\rangle$. Every nonzero member has rank two, but there is no common exterior factor. This is the triangle plane in the Grassmannian.
* If $b=1/6$, then $K=u_0\wedge\langle u_1,u_2,u_3\rangle$. Every nonzero member has rank two and $u_0$ is its common factor. This is the rooted plane.
* If $b\ne0,1/6$, the joint support is four-dimensional. The members with nonzero $A$ coefficient have rank four, and the line $\mathbb P\langle C,B\rangle$ has rank two. The Grassmannian intersection is the double line $\nu^2=0$ scheme-theoretically.

To see the rootedness assertion directly, a common factor of $C$ and $B$ must lie in the intersection $\langle u_0,u_1\rangle\cap\langle u_0,u_2\rangle=\mathbb Cu_0$. It divides $A$ exactly when its $u_1\wedge u_2$ coefficient is zero, namely $b=1/6$. Thus no other rooted parameter is hidden in the family.

In the third case all nonzero choices of the two coefficients of $A$ are equivalent under a diagonal change of basis on the four-dimensional joint support. The parameter $b$ therefore retains information about the chosen spin framing beyond this intrinsic $\operatorname{GL}(U)$ orbit. The triangle, rooted and double-line cases remain distinct.

## Endpoint rank and its kernel surface

At $k=n-1$ the admissible space is

$$
K_{n-1,-1/8}
=\left\langle d^{n-1},-\tfrac12\tau d^{n-1},
\tfrac12t_1t_2d^{n-1}\right\rangle.
\tag{9}
$$

The invariant symmetric form on $U$ can be normalized by

$$
\langle u_i,u_j\rangle
=\frac{(-1)^i}{\binom ni}\,\mathbf1_{i+j=n}.
\tag{10}
$$

Under the resulting identification $\Lambda^2U\simeq\mathfrak{so}(U)$, the three bivectors in (9) act respectively as

$$
-\frac1nE,\qquad -\frac1{2n}H,\qquad\frac1{2n}F.
\tag{11}
$$

For example the first antidiagonal coefficient ratio is $\binom{n-1}{i}/\binom n{i+1}=(i+1)/n$, giving the actual raising operator. Hence (9) is the full adjoint $V_2$ copy, rather than a rooted or decomposable auxiliary family.

Every nonzero element of $\mathfrak{sl}_2$ over $\mathbb C$ is conjugate to a nonzero semisimple element or a nonzero nilpotent element. On $\operatorname{Sym}^n$, the semisimple element has the weights $n,n-2,\ldots,-n$ and therefore exactly one zero weight; a nonzero raising operator also has a one-dimensional kernel. Consequently

$$
\boxed{\operatorname{rank}T=n
\quad\text{for every }0\ne T\in K_{n-1,-1/8}.}
\tag{12}
$$

The kernel is equally explicit. For $T=\lambda C+\mu B+\nu A$, put $h=n/2$ and

$$
Q_{\lambda,\mu,\nu}(u,v)
=2\lambda u^2-2\mu uv+\nu v^2.
$$

The operator $\nu F-\mu H-2\lambda E$ annihilates this quadratic. Its one-dimensional kernel on $\operatorname{Sym}^{2h}$ is therefore

$$
\boxed{\ker T=\mathbb C\,Q_{\lambda,\mu,\nu}^{\,h}.}
\tag{13}
$$

The kernel map is the basepoint-free degree-$h$ map

$$
\mathbb P^2\longrightarrow\mathbb P(\operatorname{Sym}^{2h}\mathbb C^2),
\qquad [Q]\longmapsto[Q^h].
\tag{14}
$$

The kernel line bundle in the unshifted matrix presentation $U\otimes\mathcal O\to U^*\otimes\mathcal O(1)$ is $\mathcal O(-h)$. On the conic $\mu^2-2\lambda\nu=0$, the kernel vector is a pure $2h$th power; off that conic it is the $h$th power of a quadratic with two distinct roots. The kernel lines span all of $U$, since their conic restriction already contains the rational normal curve of pure powers. The common kernel and the common intersection of images are both zero inside $U$.

Equations (12)–(14) explain why the endpoint can have a small actual response dimension while every one of its nonzero auxiliary bivectors has maximal rank. Its response behavior cannot be inferred from rootedness or a low individual bivector rank.
