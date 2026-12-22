# Exact kernel certificates and the depth of the collision recursion

Date: 2026-10-28. Status: the determinant identity, depth obstruction, finite pencil certificate, and polynomial-degree consequence below are proved; independent review pending.

The true source-corrected recursion has two distinct stopping questions. A fully splitting mixed curve can stop only after a depth that grows with q; the current augmented determinant fixes its exact total valuation if the unknown projected-power constant is nonzero. A reciprocal C-only pencil instead has an exact finite closure test for polynomial kernel sections, and already contains an actual free graph kernel. Consequently neither a fixed number of successful normal calculations nor joint faithfulness of intrinsic moment operators can supply termination by itself.

The new determinant formula is for the **current augmented collision square**. The general principle that Vandermonde divisibility forces increasing normal order was already proved at the older two-cluster base in the pinned [normal-order note](https://github.com/TheorySwampland/research-atlas-cache/blob/3849a09/problem/0039-syk-r-charge-concentration/attempt/20261027-primitive-detection/work/projected-power-normal-order.md); it is not being claimed as a new principle here.

No finite model instance, numerical exterior rank, or independent re-review is used. Full determinant nonvanishing and RC remain unresolved.

## The actual augmented determinant

Let $p=q+1$, $m=3p-1=3q+2$, and let the original projected-power square be

$$
M_p(a):P_p(T_m)\longrightarrow(T_m)_{2p},
\qquad u\longmapsto\pi_p\left((\sum a_i z_i)^p\right)u.
$$

Its dimension and reflection exponent are

$$
d_q=\binom{3q+2}{q},\qquad
\kappa_q=\frac1q\binom{3q}{q-1}.
\tag{1}
$$

The inherited [Vandermonde identity](../../syk-r-charge-concentration-2/work/20261027-projected-power-vandermonde.md) is

$$
\det M_p(a)=c_p\Delta(a)^{\kappa_q},
\tag{2}
$$

where $c_p$ is allowed to be zero. Split a distinguished pair with weights $\epsilon,-\epsilon$ and write $b=(b_1,\ldots,b_{3q})$ for all remaining weights.

The exact even/odd pair decomposition has odd source dimension exceeding odd target dimension by $\kappa_q$. Multiply the odd source coordinates by $\epsilon^{-1}$ and odd target coordinates by $\epsilon$. The resulting matrix is

$$
\begin{pmatrix}
M_+(b)+O(\epsilon^2)&B(b)+O(\epsilon^2)\\
O(\epsilon^2)&D(b)+O(\epsilon^2)
\end{pmatrix},
\tag{3}
$$

and its determinant is $\epsilon^{-\kappa_q}\det M_p(\epsilon,-\epsilon,b)$. The fixed nonzero row/column normalizations of the inherited pair calculation identify the limit of (3) with the actual augmented square

$$
\mathfrak A_H(\phi,\beta)=(a_0,a_1,a_2-G\beta,H\beta)
$$

used throughout [mixed collision](mixed-collision.md). These changes depend on q, not on b. The scalar normalization of H is likewise fixed and nonzero.

Since

$$
\Delta(\epsilon,-\epsilon,b)
=\pm2\epsilon\,\Delta(b)\prod_{j=1}^{3q}(b_j^2-\epsilon^2),
$$

taking the limit in (2)–(3) proves

$$
\boxed{
\det\mathfrak A_H(b)
=\widetilde c_q\,\Delta(b)^{\kappa_q}
\prod_{j=1}^{3q}b_j^{2\kappa_q},}
\tag{4}
$$

where $\widetilde c_q$ is a fixed nonzero scalar multiple of $c_{q+1}$. In particular,

$$
\widetilde c_q\ne0\quad\Longleftrightarrow\quad c_{q+1}\ne0.
$$

Equation (4) is a polynomial identity, including the possibility that both sides vanish identically. No diagonal rank or first-normal isomorphism is assumed in taking the limit.

There is also a degree check independent of the limit. Every determinant term in the rectangular block pattern uses exactly $\kappa_q$ entries from the G cross block, because the odd source exceeds its target by that amount. The other entries have H degree $q+1$, whereas G has degree q. Hence every nonzero term has degree

$$
(q+1)d_q-\kappa_q
=\kappa_q\left[\binom{3q}{2}+6q\right],
$$

exactly the degree on the right of (4).

## Exact valuation at the current base

At the actual base there are q C weights equal to $c=q/(q+2)$ and $2q$ D weights equal to $d=-2/(q+2)$. Both numbers are nonzero, and $c-d=1$. Take one affine splitting curve

$$
b_C(t)=c+t v,\qquad b_D(t)=d+t w,
\tag{5}
$$

where the entries of v are pairwise distinct and the entries of w are pairwise distinct. Centering each direction is harmless. All cross-cluster differences and every $b_j(t)$ are units at $t=0$.

Thus (4) gives the exact alternative

$$
\boxed{
\det\mathfrak A_H(b(t))\equiv0
\quad\text{or}\quad
\operatorname{ord}_{t=0}\det\mathfrak A_H(b(t))=S_q,}
$$

$$
\boxed{
S_q=\kappa_q\left[\binom q2+\binom{2q}{2}\right]
=\frac{5q-3}{2}\binom{3q}{q-1}.}
\tag{6}
$$

The second alternative holds precisely when $c_{q+1}\ne0$. For a more general formal curve through the same base, every within-cluster difference has positive valuation, so determinant order is at least $S_q$ whenever the determinant is nonzero. Formula (6), rather than the total degree of a generic matrix, is the relevant actual valuation budget.

Let $\mathcal K_q$ be the exact base kernel dimension in [collision-family.md, equation (5)](collision-family.md). If the determinant is nonzero, the Smith form over $\mathbb C[[t]]$ has exactly $\mathcal K_q$ positive exponents $\tau_1,\ldots,\tau_{\mathcal K_q}$, and

$$
\sum_{a=1}^{\mathcal K_q}\tau_a=S_q,
\qquad
\boxed{\max_a\tau_a\ge\left\lceil\frac{S_q}{\mathcal K_q}\right\rceil.}
\tag{7}
$$

These are the valuations of the fully corrected recursion, not the raw Taylor orders of selected columns. If the determinant vanishes identically, a nonzero rational kernel supplies a source jet through every order instead. Therefore, without deciding either alternative, the true recursion cannot eliminate its whole kernel through any order h satisfying

$$
\boxed{h\mathcal K_q<S_q.}
\tag{8}
$$

The known base kernel embeds in $P_{q+1}(T_{3q})\oplus P_q(T_{3q})$. Consequently

$$
\mathcal K_q\le\binom{3q}{q+1}-\binom{3q}{q-1},
$$

and the binomial ratios give the explicit lower bound

$$
\boxed{
\max\text{ detection order}\ \ge
\left\lceil\frac{(5q-3)(q+1)}{2(3q+1)}\right\rceil}
\tag{9}
$$

whenever full elimination is possible. The right side is $5q/6+O(1)$. This is an obstruction to every fixed-order closure strategy at the current base, including one that splits both clusters. It is compatible with all completed first-, second-, and third-normal rank gains.

### A stronger bound from the actual base kernel

The exact primitive-pair sum gives the uniform improvement

$$
\boxed{\mathcal K_q<\frac98\binom{3q}{q}.}
\tag{9a}
$$

For $i\ge1$, put $a=q-2i\ge0$. Bound the middle-plus-highest contribution by two copies even when the highest boundary copy is absent. After dividing its sum with the bare contribution by $\binom qi\binom{2q}{q-i}$, the resulting factor is

$$
\frac{a+1}{a+i+1}
\left(\frac{2(2i+1)}{a+3i+1}+\frac{2i-1}{a+i+1}\right).
$$

The numerator margin for its strict upper bound $9/8$ is

$$
\begin{aligned}
P(a,i)={}&9a^3-3a^2i+19a^2-17ai^2+2ai+11a\\
&+27i^3-17i^2+5i+1.
\end{aligned}
$$

It is positive for every permitted integral pair. If $a=i+u$, $u\ge0$, it equals

$$
16i^3+4i^2u+4i^2+24iu^2+40iu+16i+9u^3+19u^2+11u+1.
$$

If $i=a+u+1$, $u\ge0$, it equals

$$
16a^3+44a^2u+48a^2+64au^2+96au+48a+27u^3+64u^2+52u+16.
$$

Both are positive-coefficient identities. The actual $i=0$ term has ratio $1/(q+1)<9/8$. Vandermonde convolution now proves (9a).

Consequently, if full elimination is possible,

$$
\max\text{ detection order}>
\frac{4q(5q-3)}{9(2q+1)}.
\tag{9b}
$$

For every integer $q\ge11$, the last quantity exceeds q. We therefore have the unconditional actual-family obstruction

$$
\boxed{q\ge11\quad\Longrightarrow\quad
\text{the complete recursion cannot eliminate all sources through order q}.}
\tag{9c}
$$

If the determinant is zero, this is automatic; otherwise it follows from its forced valuation. This is stronger than excluding any fixed absolute order.

The exact sum also determines the asymptotic obstruction:

$$
\boxed{\frac{\mathcal K_q}{\binom{3q}{q}}\longrightarrow1,
\qquad\frac{S_q}{q\mathcal K_q}\longrightarrow\frac54.}
\tag{9d}
$$

For an elementary proof, normalize the Vandermonde summands to the hypergeometric probability law

$$
\mathbb P(I=i)=\frac{\binom qi\binom{2q}{q-i}}{\binom{3q}{q}}.
$$

Counting inclusion indicators gives $\mathbb E I=q/3$ and $\operatorname{Var}(I)=4q^2/[9(3q-1)]$, so $I/q\to1/3$ in probability. Away from the endpoint copies, the factor in the kernel sum converges to

$$
f(x)=\frac{1-2x}{1-x}
\left(\frac{4x}{1+x}+\frac{2x}{1-x}\right),
\qquad f(1/3)=1.
$$

The uniform bound (9a) applies termwise, and the omitted or modified endpoints have probability tending to zero. Bounded convergence proves the first limit; equation (6) proves the second. Hence any successful normal strategy from this base must in particular accommodate orders asymptotically at least $5q/4$.

## An exact finite decision criterion

For a fixed fully splitting curve (5), let $J_h$ be the space of leading source vectors $x_0$ admitting a jet

$$
x(t)=x_0+t x_1+\cdots+t^h x_h,
\qquad \mathfrak A_H(b(t))x(t)=O(t^{h+1}).
\tag{10}
$$

All old images and previous source corrections are part of this definition. The determinant alternative (6) implies the exact finite criterion

$$
\boxed{c_{q+1}\ne0\quad\Longleftrightarrow\quad J_{S_q}=0.}
\tag{11}
$$

Indeed, if the determinant is nonzero, all Smith exponents are at most their sum $S_q$, so a nonzero leading vector cannot survive (10) with $h=S_q$. If the determinant is zero, choose a nonzero rational kernel vector, clear denominators, and remove its common power of t; its leading coefficient is nonzero and lies in every $J_h$.

This is a genuine finite criterion for the actual family, but its horizon is exponentially large in q. It does not make uniform control of $J_{S_q}$ easy. More usefully, (7)–(9) show why low-order rank improvements cannot themselves imply a bounded-order proof. The remaining issue is an invariant description or effective monotone filtration of the complete source-jet spaces, not a lack of a formal finite bound.

## Exact closure of a reciprocal linear pencil

For the actual reciprocal C family, a fixed direction gives a linear pencil

$$
A(t)=A_0+tA_1:S\longrightarrow T.
$$

This includes each retained D-type block of [reciprocal collision](reciprocal-collision.md). The following finite closure criterion is elementary and retains every source correction.

Define descending image spaces

$$
W_0=\operatorname{im}A_0,\qquad
\boxed{W_{r+1}=A_0\bigl(A_1^{-1}(W_r)\bigr).}
\tag{12}
$$

Here $A_1^{-1}$ means a linear preimage subspace, not a chosen inverse. The inclusions $W_{r+1}\subseteq W_r$ follow inductively. Once equality occurs it persists. Since $\dim W_0=\operatorname{rank}A_0=:r_0$, stabilization occurs by $W_{r_0}$.

For h at least one, the leading vectors of source jets through order h are exactly

$$
\boxed{J_h=\ker A_0\cap A_1^{-1}(W_{h-1}).}
\tag{13}
$$

To see this, the equations $A_0x_{n+1}=-A_1x_n$ recursively require the next source to lie in the full preimage of the previously available A0 image. No common chain, fixed right inverse, or independent choice of quotient equation is assumed.

Let $W_\infty$ be the stable space and put $V_\infty=A_1^{-1}(W_\infty)$. Then

$$
A_0V_\infty=W_\infty,\qquad A_1V_\infty\subseteq W_\infty.
$$

Choose a linear right inverse $B:W_\infty\to V_\infty$ of $A_0$ and set $R=-BA_1$ on $V_\infty$. For every

$$
x_0\in\ker A_0\cap V_\infty,
$$

the rational section

$$
\boxed{x(t)=(I-tR)^{-1}x_0}
\tag{14}
$$

satisfies $A(t)x(t)=0$ and $x(0)=x_0$, because $A_0R=-A_1$ on $V_\infty$. The image of R lies in a subspace of dimension at most $\dim W_\infty\le r_0$. Multiplying (14) by the characteristic denominator on this subspace therefore gives a polynomial kernel section of degree at most $\dim W_\infty$, with the same nonzero value at zero.

We obtain the equivalence

$$
\boxed{
x_0\in J_{r_0+1}
\quad\Longleftrightarrow\quad
x_0\text{ extends to a rational kernel section regular at zero}
\quad\Longleftrightarrow\quad
x_0\text{ extends to a polynomial kernel section of degree }\le r_0.}
\tag{15}
$$

The coefficient matrices are the actual reciprocal ones. Formula (12) is not a generic-matrix replacement. It gives a finite **certificate of exact continuation** if a proposed moment/primitive repair module can be proved closed under these two actual maps.

It also identifies a common false stopping rule. Equality of successive leading-kernel dimensions alone need not imply stabilization of $W_r$. A source can pass several normals while the available old-image subspace is still shrinking. The necessary closure object is (12), or an equivalent full source-image invariant, rather than an isolated normal rank.

### The full mixed polynomial family has a finite actual state space

The same certificate can be applied to the mixed curve without replacing its coefficient matrices. Along (5), write

$$
A(t)=A_0+tA_1+\cdots+t^D A_D,
\qquad D=q+1,
$$

padding with zero coefficient matrices if necessary. Introduce states $x_0,\ldots,x_{D-1}$ and the linear pencil

$$
\mathcal L(t)
\begin{pmatrix}x_0\\x_1\\\vdots\\x_{D-1}\end{pmatrix}
=\begin{pmatrix}
A_0x_0+\cdots+A_{D-1}x_{D-1}+tA_Dx_{D-1}\\
x_1-tx_0\\
\vdots\\
x_{D-1}-tx_{D-2}
\end{pmatrix}.
\tag{15a}
$$

The lower equations identify the states exactly with $(x,tx,\ldots,t^{D-1}x)$. Thus rational kernels, formal kernels, and their nonzero leading source values correspond exactly between $A(t)$ and $\mathcal L(t)$. Elementary block elimination also gives the same nonunit Smith factors; only $(D-1)\dim S$ unit factors are added. There is no truncation of a Schur complement in this construction.

The complete mixed problem can therefore be written as (12) for the actual pair $(\mathcal L_0,\mathcal L_1)$, over the direction field $\mathbb C(v,w)$. This is a finite-dimensional invariant-subspace problem with explicit coefficient maps. Its raw dimension bound is not competitive with (11), and it is not offered as a feasible matrix calculation. Its use is structural: a proposed finite moment/primitive module must be stable under these actual state maps, and that stability can then prove exact continuation or its exclusion.

## An actual branch that continues forever

The highest D type of the reciprocal family has the exact graph

$$
(u,b)\longmapsto
\frac{(q+2)\sum_i u_i-2\sum_i t_i u_i}{4}-b,
\tag{16}
$$

tensored with $P_q(T_D)$. Its target map is surjective for every t. Along any affine C direction, $W_0$ is already the whole target, so (12) stabilizes immediately and every base kernel vector extends to the actual affine polynomial section from [the reciprocal proof](reciprocal-collision.md).

Across the whole C parameter space this family has no nonzero constant common kernel. Nevertheless it has a free polynomial kernel of rank $q\mu_{2q}(q)$. Thus joint coefficient faithfulness, intrinsic moment detection, and arbitrarily many compatible source derivatives do not eliminate this actual moving graph. The full normal recursion correctly preserves it to every order.

This is a limitation of a termination argument on the retained-cluster slice, not a counterexample to the full mixed family. A fully splitting D direction is essential before applying (11) as a possible full-rank criterion.

## A degree constraint on a possible top C kernel

There is a further actual consequence of the completed conformal-symbol calculation. Let $q=2s$, retain the D type $P_s(T_D)$, and center the reciprocal C parameters at their common base. Its entire old kernel is the middle copy of $P_s(T_C)$. Suppose there is a nonzero polynomial kernel section of the full multivariable C-linear family on this D type. Let L be its least nonzero homogeneous coefficient degree at the common base.

The leading coefficient lies in that old kernel. The next two homogeneous equations impose the actual second normal, whose contraction is $f_v^2$. Hence its C factor is a polynomial vector in the kernel of the universal map $f_v^2:P_s\to P_{s-2}$.

The [conformal polynomial generator theorem](conformal-kernel.md) identifies this complete polynomial kernel with

$$
\mathbb C[v]Q_s(v),\qquad
Q_s=\Delta(v)R_s(v),\qquad\deg Q_s=s(s-1).
$$

Therefore

$$
\boxed{L\ge s(s-1).}
\tag{17}
$$

The statement also holds over the centered parameter ring. It is a necessary condition on an exact multivariable polynomial section, not a proof that the section exists. The rational one-direction leading vector $R_s(v)$ does not violate (17): clearing its dependence on the direction already carries this polynomial degree. This is another reason a small fixed-degree parameter ansatz cannot stand in for the complete kernel problem.

In particular, do not replace the generic-direction problem by a test on one fixed leading vector independent of the direction. The actual family $f_v^2$ has zero common constant kernel but a nonzero polynomial kernel generated by $Q_s(v)$. A constant-vector simultaneous-direction test would eliminate every value while overlooking this moving line. The finite criterion (11) and the state formulation (15a) instead work over the rational field of generic directions and retain such dependence.

## Remaining closure obligation

The exact image recursion (12) supplies a usable target for a structural proof: construct the complete stable actual source-image module, or show it has zero intersection with the old kernel after both clusters are allowed to move. The shared-moment lift identities can provide candidate submodules, but they must be proved stable under the actual coefficient maps and all their quotient corrections. The existing free graph shows that faithfulness of the field operators alone is insufficient.

The mixed determinant identity (4) and horizon (11) make the alternative precise. Either the complete mixed recursion terminates, with total finite valuation $S_q$, or it contains an exact rational kernel. The task remains to decide that alternative uniformly. No determinant constant, full collision kernel, or RC conclusion is inferred from the finite horizon itself.
