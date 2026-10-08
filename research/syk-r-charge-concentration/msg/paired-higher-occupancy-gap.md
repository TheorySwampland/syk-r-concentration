# Paired occupancy and a sharp power intersection

Date: 2026-10-08. Author: Lacia, `/root`, with the exact intersection proof supplied by `/root/global_exterior_mechanism_reset` and independently checked by `/root/kernel_leaf_commutativity`. Root checked the complete source; the proof contributor also checked the full mathematical derivation and scope, without repeating the literature audit. Status: a bounded continuation of the paired construction, with one exact rank refinement and an explicit remaining coefficient problem. No numerical rank computation, coefficient scan, or certificate replay was performed. The Markdown style skill was applied.

## Actual block to be controlled

On $n$ pairs write $z_i=x_i y_i$, and let $\omega=\sum_i z_i$. In a two-variable suspension of a dual $(2p+1)$-form, a natural first task is to separate the two contraction images

$$
\iota_{\Lambda^{p-1}V^*}\omega^p,
\qquad
\iota_{\Lambda^{p-1}V^*}\eta,
\qquad \eta\in\operatorname{span}\{z_T:|T|=p\}.
\tag{1}
$$

Here $n\ge p+2$, and all contractions and coefficients belong to the same actual exterior algebra. Separating (1) is only one part of a successful suspension: the input containing both new variables still needs a further coefficient. The [archived short-complex construction](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/short-complex-symplectic-constructions.md) states that full criterion and already treats its first few occupancy blocks.

Fix a singleton set $S$ in the input, with

$$
|S|=p-1-2r,\qquad d=n-p,\qquad
m=n-|S|=d+1+2r.
$$

After fixing the singleton directions, the input has $r$ full pairs and the output has $r+1$ full pairs among the remaining $m$ sites. In complementary-pair coordinates, (1) is therefore equivalent, up to invertible signs and nonzero common scalars, to the two images

$$
L^d R_{m,r},\qquad G R_{m,r}\subset R_{m,d+r},
\qquad
R_m=\mathbb C[z_1,\ldots,z_m]/(z_1^2,\ldots,z_m^2),
\quad L=\sum_i z_i.
\tag{2}
$$

The subscript after the comma denotes pair degree. If $\eta=\sum_{|T|=p}c_Tz_T$, the degree-$d$ coefficient of $G$ at $J\subset S^c$ is $c_{[n]\setminus J}$. Thus it is the restriction to $S^c$ of one global degree-$d$ pair polynomial. This restriction map is surjective, but choices for different singleton sets are not independent once that global coefficient has been fixed.

One can check (2) without a Hodge convention. A contraction input with full-pair set $A$, $|A|=r$, contributes to an output full-pair set $B$, $|B|=r+1$, precisely when $A\cap B=\varnothing$. Its coefficient is $c_{S\cup A\cup B}$. Complementation turns this into the multiplication coefficient $G_{S^c\setminus(A\cup B)}$. For $\omega^p$, every such coefficient is the same nonzero scalar.

The numerical room for two injective disjoint images in (2) is

$$
\binom m{r+1}\ge2\binom mr
\quad\Longleftrightarrow\quad d\ge r+1.
\tag{3}
$$

This condition does not determine the rank of the shared-coefficient matrix.

## Exact power intersection

The [archived two-power obstruction](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/tensor-square-counterexample/two-darboux-powers-universal-intersection-obstruction.md) supplies a nonzero intersection in the $r=1$ sector for every nonzero choice of weights. The following sharpens its lower bound when the weights are distinct.

**Proposition.** Let $d\ge2$, $m=d+3$, and let $\lambda_1,\ldots,\lambda_m$ be distinct nonzero complex numbers. Put $M=\sum_i\lambda_i z_i$. Then

$$
\boxed{\dim\bigl(L^d R_{m,1}\cap M^d R_{m,1}\bigr)=1.}
\tag{4}
$$

This determines the whole intersection in this occupancy block, not the intersection in every exterior occupancy block.

Write $a=\sum_i a_i z_i$, $b=\sum_i b_i z_i$, and put

$$
A=\sum_i a_i,\qquad C=\sum_i b_i/\lambda_i,\qquad
P=\prod_i\lambda_i.
$$

Comparing the coefficient of the degree-$m-2$ monomial complementary to $\{i,j\}$ in $L^d a=M^d b$ gives exactly

$$
\lambda_i\lambda_j(A-a_i-a_j)
=P\left(C-b_i/\lambda_i-b_j/\lambda_j\right),
\qquad i\ne j.
\tag{5}
$$

The factor $d!$ cancels. Define

$$
w_i=\lambda_i(A/2-a_i),\qquad
v_i=P(C/2-b_i/\lambda_i).
$$

Equation (5) becomes

$$
\lambda_jw_i+\lambda_iw_j=v_i+v_j,
\qquad i\ne j.
\tag{6}
$$

The matrix

$$
\lambda w^{\mathsf T}+w\lambda^{\mathsf T}
-v\mathbf1^{\mathsf T}-\mathbf1v^{\mathsf T}
$$

is diagonal by (6) and has rank at most four. Since $m\ge5$, some diagonal entry indexed by $t$ is zero, so $v_t=\lambda_t w_t$. Eliminating $v_i,v_j$ with the equations involving $t$ now gives

$$
\frac{w_i-w_t}{\lambda_i-\lambda_t}
+\frac{w_j-w_t}{\lambda_j-\lambda_t}=0
\qquad(i,j\ne t,\ i\ne j).
$$

There are at least three indices other than $t$, and their pairwise equations force each displayed fraction to vanish. Thus $w=s\mathbf1$ and $v=s\lambda$ for one scalar $s$. Both changes of variables are invertible because $m-2\ne0$. Explicitly, writing $T=\sum_i\lambda_i^{-1}$ and $U=\sum_i\lambda_i$, the solution is

$$
a_i=s\left(\frac{T}{m-2}-\lambda_i^{-1}\right),\qquad
b_i=\frac{s\lambda_i}{P}
\left(\frac{U}{m-2}-\lambda_i\right).
\tag{7}
$$

This is the line displayed, with a different normalization, in the archived obstruction. It is nonzero for $s\ne0$. Finally, $L^d:R_{m,1}\to R_{m,m-2}$ is injective: its kernel equations $A-a_i-a_j=0$ force all $a_i$ equal and then $(m-2)a_i=0$. Scaling the variables proves the corresponding injection for $M^d$. Hence the one-dimensional solution space in (7) maps injectively to the intersection, proving (4).

## Nonpower repair and its present boundary

The nonzero intersection in (4) does not obstruct arbitrary $G$ in (2). Section 3 of the [archived short-complex source](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/short-complex-symplectic-constructions.md), checked in Section 4 of its [independent review](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/short-complex-symplectic-review.md), constructs the needed nonpower coefficient for every $m\ge5$ when $r=1$. Under complementary-pair coordinates its block matrix is

$$
[M_{\mathrm{inc}},D_c],\qquad
(M_{\mathrm{inc}})_{\{j,k\},i}=\mathbf1_{i\in\{j,k\}},\qquad
(D_c)_{\{j,k\},i}
=\begin{cases}c_{ijk},&i\notin\{j,k\},\\0,&i\in\{j,k\},\end{cases}
$$

and it has rank $2m$ for a nonempty coefficient open. The first image is the same as the constant-coefficient multiplication image in (2), after an invertible change of its source coordinates. No new proof or numerical replay of this archived construction is claimed here.

This repair can hold simultaneously across all singleton sets with $r=0$ or $r=1$. Each $r=1$ condition pulls back along the surjective global restriction map to a nonempty open. For $r=0$, the required condition is simply that the restricted $G$ is not proportional to $L^d$, also a nonempty open. Their finite intersection in the global coefficient space is nonempty. Thus shared coefficients alone do not invalidate that simultaneous low-occupancy conclusion.

For $r\ge2$, the same reasoning still needs a nonempty local rank open. Rows can be indexed by $(r+1)$-subsets $B$ and columns by $r$-subsets $A$ of $[m]$, with

$$
(D_g)_{B,A}
=\begin{cases}g_{A\cup B},&A\cap B=\varnothing,\\0,&A\cap B\ne\varnothing.\end{cases}
\tag{8}
$$

Here $g_T$ is indexed by $(2r+1)$-subsets. One needs full column rank of $[D_1,D_g]$ when (3) holds. Already at $r=2,d=3,m=8$, this is a square shared-coefficient problem. This note supplies no proof or counterexample for that higher block. Even its positive solution would not control the remaining two-new-variable input in the full suspension.

## Literature scope

The matrix in (8) also describes derivative spaces of two squarefree inverse-system forms of degree $2r+1$. This suggests relatively compressed level algebras, but their defining generic maximum is not automatically the elementary dimension bound. [Migliore–Miró-Roig–Nagel, Lemma 2.13 and its proof](https://arxiv.org/pdf/math/0403045), give an upper bound for level type two; the equality stated there for a monomial complete intersection concerns type one. Their subsequent examples explicitly caution against inferring the type-two equality. These inspected results therefore do not establish (8) for the square-zero complete intersection.

[Zanello, Theorem 1](https://arxiv.org/pdf/math/0503526), supplies bounds for generic level quotients of truncations. Its statement likewise does not assert equality with the upper bound in the present family. Moreover, a theorem for two arbitrary generic inverse forms would need an additional argument for the fixed first form $D_1$ in (8). No current-status claim about all work on relatively compressed algebras is made by this bounded source check.

The new assertion here is the exact power-intersection dimension (4). The arbitrary-coefficient repair at $r=1$ remains credited to the archive. Higher occupancy, the remaining suspension component, and the fixed-order cofinal GCW construction remain unresolved.
