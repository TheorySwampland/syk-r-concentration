# Actual response on a coefficient scheme of length at most three

Date: 2026-11-01. Status: the exact response-rank theorem, the resulting auxiliary-stratum bounds, and the limitation of the secant argument below have complete derivations, pending independent review. They retain tangential and other nonreduced coefficient schemes. They do not exclude every nondecomposable rank-three raw source.

The unit [entry](../ENTRY.md) was read in full. The actual generic-net Pfaffian separation and polar-kernel theorems are used as established inputs. No finite physical-parameter computation or independent review is performed.

## Actual response and its dual

Put $q=2h+1\ge9$, $A=\Lambda^2U$, and $m=\dim A=\binom q2$. Let $L$ be the three-dimensional coefficient-direction space. Fix one actual net $\Omega$ on the common open where every projective coefficient matrix has corank one and its Pfaffian map

$$
P:\mathbb P(L)\longrightarrow\mathbb P(U)
$$

separates every length-three coefficient scheme. The latter is the accepted [higher-separation theorem](../../syk-r-charge-concentration-3/work/spin-net-higher-separation.md), equation (8).

For a coefficient scheme $\Gamma\subset\mathbb P(L)$ of length $r\le3$, set

$$
E_\Gamma=\operatorname{im}\left[
H^0(\Gamma,\mathcal O_\Gamma(2))^*
\longrightarrow\operatorname{Sym}^2L\right].
$$

Quadratic polynomials separate every such scheme, so $\dim E_\Gamma=r$. Define the actual restricted response

$$
F_\Gamma:A\otimes E_\Gamma\longrightarrow A^*,
\qquad B\otimes t^2\longmapsto\Lambda^2\Omega(t)B,
\tag{1}
$$

with the same coefficient map applied to tangent and higher evaluation functionals. The coefficients of (1) are always the compound coefficients of the same three alternating matrices.

Because $\Omega(t)$ is alternating, its second compound is symmetric under the natural dual pairing:

$$
\langle D,\Lambda^2\Omega(t)B\rangle
=\langle B,\Lambda^2\Omega(t)D\rangle.
$$

Consequently

$$
\boxed{(\operatorname{im}F_\Gamma)^\perp
=\{D\in A:(\Lambda^2\Omega\,D)|_\Gamma=0\}.}
\tag{2}
$$

## Exact rank on every scheme

**Theorem 1.** The ranks and kernel dimensions of (1) are

| Length $r$ | $\dim(\operatorname{im}F_\Gamma)^\perp$ | $\operatorname{rank}F_\Gamma$ | $\dim\ker F_\Gamma$ |
| --- | --- | --- | --- |
| $1$ | $q-1$ | $m-q+1$ | $q-1$ |
| $2$ | $1$ | $m-1$ | $m+1$ |
| $3$ | $0$ | $m$ | $2m$ |

For length two, the annihilator in (2) is exactly

$$
\boxed{\Lambda^2\langle P(\Gamma)\rangle,}
\tag{3}
$$

the Pfaffian secant or tangent bivector line. In particular, every length-three response is surjective, including every collision type.

**Proof.** At a coefficient point $t$, the kernel of $\Lambda^2\Omega(t)$ is $P(t)\wedge U$, proving the first row. For a fixed $D$ in (2), restriction to any point of $\Gamma$ therefore makes $D$ decomposable unless it is zero.

Locally in coefficient space, the constant-corank-one matrix identifies the quotient by its Pfaffian kernel line with its image bundle. Thus $\Lambda^2\Omega\,D$ vanishes over an arbitrary local Artinian coefficient scheme exactly when $D$ belongs to the exterior ideal of that moving kernel line. If $D=u\wedge v\ne0$ is constant, this is equivalent to the scheme-theoretic condition

$$
P(\Gamma)\subset\mathbb P\langle u,v\rangle.
\tag{4}
$$

For length two, Pfaffian separation says that $\langle P(\Gamma)\rangle$ is two-dimensional, so (4) gives precisely (3). For length three, its span is three-dimensional, and (4) is impossible. Formula (2) then gives all ranks; subtracting them from the source dimensions $rm$ gives the kernel dimensions. $\square$

Here is an explicit jet check of the nonreduced assertions. For a double point write $P(t)=p_0+tp_1$ and $\Omega(t)=X+tY$. A constant $D$ vanishing at the point is $p_0\wedge v$. Its first response derivative is $-Xp_1\wedge Xv$, so derivative vanishing forces $v\in\langle p_0,p_1\rangle$. For a curvilinear triple, write

$$
P(t)=p_0+tp_1+t^2p_2,
\qquad\Omega(t)=X+tY+t^2Z\pmod{t^3}.
$$

After the double-point condition, $D$ is a multiple of $p_0\wedge p_1$. Its second response coefficient is $Xp_1\wedge Xp_2$, which is nonzero because $p_0,p_1,p_2$ are independent. At the fat point defined by the square of a maximal ideal, the two independent tangent conditions instead force $v$ into both $\langle p_0,p_1\rangle$ and $\langle p_0,p_2\rangle$, hence into $\mathbb Cp_0$. A double point plus a distinct point is excluded by the same three-dimensional Pfaffian span. No reduced generic-position replacement is used.

## What the second secant forces when the response is at most nine

Fix an auxiliary three-space $K\subset A$ and let

$$
C_K:K\otimes\operatorname{Sym}^2L\longrightarrow A^*,
\qquad c(K)=\operatorname{rank}C_K,
\qquad J_K=\ker C_K.
$$

The Segre–Veronese variety $X_K=\mathbb P(K)\times\nu_2\mathbb P(L)$ lies in $\mathbb P^{17}$ and has dimension four. Its second secant has dimension nine. One can check this directly at $A_1\otimes s^2,A_2\otimes t^2$ with independent $A_1,A_2$ and distinct $s,t$: their affine tangent spaces each have dimension five and have zero intersection. Therefore, if $c(K)\le9$,

$$
\dim\mathbb P(J_K)+\dim\sigma_2(X_K)
=(17-c(K))+9\ge17,
$$

so they intersect.

Every point of $\sigma_2(X_K)$ belongs to $\mathbb P(K\otimes E_\Gamma)$ for a length-two coefficient scheme $\Gamma$. This includes tangent points: take the limit of the two coefficient points in the proper length-two parameter space, and use the constant two-dimensional quadratic evaluation space. Hence some nonzero tensor in $\ker F_\Gamma$ has its auxiliary coefficient span contained in $K$.

This yields the following actual fixed-net stratification, not merely an abstract dimension count on a freely chosen response matrix.

**Proposition 2.** If $c(K)\le9$, at least one of the following occurs.

* There is a length-two scheme $\Gamma$ and a response-kernel tensor of auxiliary coefficient rank two whose coefficient plane is contained in $K$.
* The space $K$ contains a nonzero bivector killed by one rank-two quadratic coefficient relation.
* The space $K$ contains a bivector $P(t)\wedge v$ for a coefficient point $t$.

The first alternative retains distinct-point and tangent relations with two independent auxiliary coefficients. The last two alternatives are the auxiliary-rank-one tensors in the second secant; their quadratic factor has matrix rank two or one.

For the first alternative, Theorem 1 gives a projective kernel bundle of fiber dimension $m$ over the length-two coefficient-scheme space of dimension four. Its total parameter dimension is $m+4$. A tensor of auxiliary coefficient rank two determines its coefficient plane; the family of three-spaces containing that plane has dimension $m-3$. Thus the locus of such $K$ has dimension at most

$$
2m+1.
\tag{5}
$$

For the second alternative, the exact [polar-kernel theorem](response-six.md) says that a fixed rank-two quadratic relation has an $h$-dimensional actual kernel. Rank-two projective ternary quadrics have dimension four. The possible bivector lines therefore have dimension at most $h+3$, and the corresponding three-space locus has dimension at most

$$
2m+h-3.
\tag{6}
$$

For the last alternative, the parameter space of lines $\mathbb C(P(t)\wedge v)$ has dimension at most $2+(q-2)=q$. The corresponding three-space locus has dimension at most

$$
2m+q-6.
\tag{7}
$$

These are bounds inside $\operatorname{Gr}(3,A)$ for one actual net, uniform over all choices of $K$ depending on that net. In particular the whole locus $c(K)\le9$ has codimension at least $m-q-3$ there. If $\mathbb P(K)$ contains no decomposable bivector at all, the last alternative is absent, and (5)–(6) give codimension at least $m-h-6$. These are auxiliary-Grassmann bounds; they are not dimensions of the actual body coefficient-span image and do not by themselves settle eta incidence.

## A two-evaluation relation can have full auxiliary support

The existence of the relation in Proposition 2 does not force its auxiliary coefficients to be decomposable or supported on a small subspace. This can be seen inside every constant-corank-one actual net, without specializing its third matrix.

Choose distinct coefficient points with matrices $X,Y$ and independent Pfaffian kernel vectors $p,q$. Let

$$
R=\langle p,q\rangle,\qquad
0\ne C\in\Lambda^2R^\perp\subset\Lambda^2U^*.
$$

Since $\operatorname{im}\Lambda^2X=\Lambda^2p^\perp$ and similarly for $Y$, there are lifts

$$
\Lambda^2X A_0=C,
\qquad\Lambda^2Y B_0=-C.
$$

Their full independent lifting freedoms are

$$
A=A_0+p\wedge v,
\qquad B=B_0+q\wedge w.
\tag{8}
$$

For generic $C$ in the displayed space, $\operatorname{rank}C=q-3$. Choose the initial lifts in complements of $p$ and $q$ so that each has this same rank. Choosing $v$ outside the support of $A_0$ plus $\mathbb Cp$ raises $\operatorname{rank}A$ to $q-1$; choose $w$ analogously. Their support hyperplanes can be made distinct, so their joint support is all of $U$. Nevertheless

$$
\boxed{\Lambda^2X A+\Lambda^2Y B=0.}
\tag{9}
$$

The parameter count is consistent with Theorem 1: the common response $C$ contributes $\binom{q-2}{2}$ dimensions and the two kernel freedoms contribute $2(q-1)$, totaling $m+1$.

This construction only satisfies one evaluation relation. It does not assert $c(\langle A,B,\cdot\rangle)\le9$ or construct an actual raw body source. Its implication is narrower and precise: Pfaffian separation plus a single two-square relation cannot, without further coefficient equations, imply decomposability or low auxiliary support.

## Why the third secant need not involve three auxiliary directions

The third secant $\sigma_3(X_K)$ has dimension fourteen. At three independent coefficient directions and independent auxiliary directions, its three tangent spaces have affine sum dimension fifteen: in each auxiliary coordinate their sum contains the three squares and the two mixed quadrics through that coordinate. Thus $c(K)\le10$ forces an intersection of projective dimension at least four with $\mathbb P(J_K)$.

However, this argument alone does not force the relation to span all of $K$. In fact

$$
\boxed{\{\text{auxiliary-flattening rank at most two}\}
\subset\sigma_3(X_K).}
\tag{10}
$$

To prove (10), consider a generic tensor $A\otimes Q_1+B\otimes Q_2$. A generic pair of ternary quadrics has a nonsingular first member and a simple-spectrum self-adjoint relative operator, so it is simultaneously diagonalizable:

$$
Q_1=\sum_{i=1}^3\ell_i^2,
\qquad Q_2=\sum_{i=1}^3\lambda_i\ell_i^2.
$$

Then the tensor is $\sum_i(A+\lambda_iB)\otimes\ell_i^2$. Such pairs are dense, and the third secant is closed, proving the full inclusion including singular and non-diagonalizable limits.

The rank-at-most-two flattening variety has dimension $2(3+6-2)-1=13$. For $c(K)\le10$, its intersection with $\mathbb P(J_K)$ already has dimension at least three. No upper bound on that intersection is supplied by the projective dimension argument, so the forced third-secant locus cannot automatically be treated as an auxiliary-rank-three relation.

Conditionally, if an auxiliary-rank-three relation does occur, Theorem 1 gives a useful parameter bound: the length-three kernel bundle has projective fiber dimension $2m-1$, over a coefficient-scheme space of dimension six. Its tensor determines $K$, so the corresponding three-space locus has dimension at most $2m+5$, or codimension at least $m-14$ in $\operatorname{Gr}(3,A)$. The missing statement is that the actual response-ten kernel must meet this full-rank stratum, or a replacement control of its rank-two relation locus.

The nonreduced coefficient schemes remain included throughout. None of these response statements replaces the actual correlated body-response subspace, removes eta boundaries or primitive terms, or establishes the first-wall equality or generic RC.
