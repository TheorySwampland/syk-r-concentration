# Propagation of a column syzygy through the Wick blocks

Date: 2026-10-27. Author: Lacia research team.

Status: a uniform actual-family obstruction, awaiting independent review. A column syzygy of body degree at most $q-2$ already forces more critical corank than the current allowance. This rules out a scalar symplectic carrier core with an arbitrary last row, even when that row escapes the previously excluded small body ideals. No small-corank coefficient is constructed.

The [unit entry](../ENTRY.md) was reread in full. No finite exterior instance, enumeration, or numerical rank certificate is used.

## Whole-block propagation

Let $q\ge5$ be odd, $\dim A=q$, $\dim B=2q$, and let $\beta$ be any skew matrix of actual two-forms on $B$. The $s$th [Wick block](20261027-critical-wick-parity-target.md) has source

$$
E_s=\Lambda^sA\otimes\Lambda^{q-s}B
$$

and determinant-compound entries $\operatorname{Comp}_s(\beta)$, with the fixed block sign immaterial to its kernel.

Suppose that a nonzero vector

$$
c=\sum_{i=1}^q a_i\otimes c_i,
\qquad c_i\in\Lambda^dB,
\qquad \beta c=0
\tag{1}
$$

is an actual column syzygy. The degree $d$ may be even or odd. Since the matrix entries are even, they commute with every $c_i$.

For every $s\ge1$ with $s+d\le q$, the determinant-compound identity gives

$$
\boxed{\qquad
\bigl(c\wedge\Lambda^{s-1}A\bigr)
\Lambda^{q-s-d}B
\subseteq\ker M_s(\beta).
\qquad}
\tag{2}
$$

Here the wedge involving $c$ is in the carrier indices, followed by body multiplication. Any uniform sign from ordering the carrier and body factors has no effect on the assertion. One can prove (2) by expanding each determinant along the column occupied by $c$: the resulting factor is a component of $\beta c$. Equivalently, the functorial compound identity sends $c\wedge u$ to $(\beta c)\wedge(\Lambda^{s-1}\beta)u$.

This inclusion has a uniform dimension bound:

$$
\boxed{\qquad
\operatorname{corank}M_s(\beta)
\ge
\binom{q-1}{s-1}
\binom{2q-d}{q-s-d}.
\qquad}
\tag{3}
$$

For a direct proof, choose $i$ with $c_i\ne0$ and choose a basis of $B$ such that $c_i$ has a nonzero coefficient on $b_1\cdots b_d$. Let $B_0$ be the coordinate complement of these $d$ vectors and let $A_0$ be the span of the carrier basis vectors other than $a_i$. Restrict (2) to

$$
\Lambda^{s-1}A_0\otimes\Lambda^{q-s-d}B_0.
$$

Projection onto carrier components containing $a_i$ discards every $c_j$ with $j\ne i$. Further projection onto body components containing $b_1\cdots b_d$ identifies the displayed domain with a nonzero scalar multiple of its image. Thus the restriction is injective and has exactly the dimension on the right of (3). No decomposability of $c_i$ is assumed.

Since different Wick blocks are direct summands, summing (3) and applying Vandermonde's identity gives the stronger whole-coefficient bound

$$
\boxed{\qquad
\operatorname{corank}C
\ge\sum_{s=1}^{q-d}
\binom{q-1}{s-1}\binom{2q-d}{q-s-d}
=\binom{3q-d-1}{q-d-1}.
\qquad}
\tag{3a}
$$

Here $0\le d\le q-1$. In particular, a fixed-degree column relation produces an exponentially large critical kernel as $q$ grows. The next section needs only the first two summands.

## Necessary lower-degree injection

Suppose $d\le q-2$. The first and second blocks in the Wick decomposition are distinct direct summands, so (3) gives the combined lower bound

$$
\begin{aligned}
\operatorname{corank}(C:\Lambda^q(A\oplus B)\to\Lambda^{2q}(A\oplus B))
&\ge
\binom{2q-d}{q-1-d}
+(q-1)\binom{2q-d}{q-2-d}\\
&\ge 2q+1.
\end{aligned}
\tag{4}
$$

For the last inequality, put $a=q-2-d\ge0$ and $N=2q-d=q+2+a$. The first binomial is $\binom N{a+1}\ge N$, since $1\le a+1\le N-1$, and the second is at least one. Therefore the sum is at least $N+q-1\ge2q+1$.

Consequently every Wick coefficient meeting the present target

$$
\operatorname{corank}C\le q+\lfloor\sqrt{q-4}\rfloor
$$

must satisfy the actual lower-degree injection conditions

$$
\boxed{\qquad
\beta:A\otimes\Lambda^dB
\longrightarrow A^*\otimes\Lambda^{d+2}B
\text{ is injective for every }0\le d\le q-2.
\qquad}
\tag{5}
$$

These are necessary conditions only. They do not control the first block in body degree $q-1$, nor the higher compound blocks. The canonical maximal-Pfaffian column has body degree $q-1$, just beyond the interval in (5), so its existence does not contradict that condition.

## A scalar symplectic core with a free row

Let $A=A'\oplus\mathbb Ca_q$, with $\dim A'=q-1$. Choose an invertible scalar skew matrix $h$ on $A'$, choose an arbitrary body two-form $L$, and allow an arbitrary column $v$ of $q-1$ body two-forms. Consider the actual coefficient matrix

$$
\beta=
\begin{pmatrix}
hL&v\\
-v^{\mathsf T}&0
\end{pmatrix}.
\tag{6}
$$

If at least one of $L,v$ is nonzero, it has the nonzero degree-two column syzygy

$$
\boxed{\qquad
c=\begin{pmatrix}-h^{-1}v\\L\end{pmatrix},
\qquad \beta c=0.
\qquad}
\tag{7}
$$

The first row block in the product is $-Lv+vL=0$. The last entry is $v^{\mathsf T}h^{-1}v=0$, because the entries of $v$ commute and $h^{-1}$ is skew. No inverse of a body form is used. If $L=v=0$, the entire matrix vanishes and the corank obstruction is immediate.

When $L$ is symplectic, the restriction of $M_2$ to $\Lambda^2A'\otimes\Lambda^{q-2}B$ is indeed nonsingular: its carrier coefficient is the invertible compound of $h$, and $L^2$ is a middle Lefschetz isomorphism. Nevertheless (7) forces the literal kernel in the full second block

$$
\boxed{\qquad
\operatorname{corank}M_2(\beta)
\ge(q-1)\binom{2q-2}{q-4}.
\qquad}
\tag{8}
$$

Thus a Schur elimination of that nonsingular restriction cannot make the remaining block small. The column relation remains present in the exact Schur form, even if selected commutator or primitive terms look nondegenerate in isolation.

The free row in (6) need not lie in a body ideal generated by at most $q-2$ vectors. This obstruction therefore differs from the [carrier-row ideal theorem](20261027-critical-second-wick-row-factor-obstruction.md). It retains every free-row coefficient and excludes the entire construction (6). An unrestricted two-form matrix with no low-degree column syzygy is not excluded by this argument.
