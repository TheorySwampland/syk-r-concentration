# What the full body ideal does and does not force on eta spans

Date: 2026-10-28. Status: this note proves a whole-range obstruction to using the summed body-ideal inclusion alone. For every odd $q\ge9$, that actual ideal attains every sharp numerical spectator-shadow minimum in the full auxiliary coefficient-rank range. It also contains eta-closed coefficient spaces of every such rank for every full eta. These spaces are not asserted to belong to the actual compound kernel. The derivations are new and have not received a separate independent review.

The [unit entry](../ENTRY.md) was reread in full. The accepted adjacent-channel and eta-span theorems are used as inputs, without re-review. No finite exterior matrix, physical-parameter enumeration, or numerical rank certificate is used.

## The actual necessary source inclusion

Let $q=2h+1\ge9$, let $\dim U=q$, and put

$$
A=\Lambda^2U,\qquad a=\dim A=\binom q2,\qquad
Z=E\otimes\mathbb C^2,\qquad \dim E=q+1,
$$

where $E$ is symplectic. Let $W=Z\oplus\mathbb Cz$, so $\dim W=2q+3$, and set $b=q-1$.

Use the same three actual body forms $B_+,B_0,B_-$ and their full span

$$
\mathcal L=\operatorname{span}(B_+,B_0,B_-).
$$

The [adjacent primitive theorem](spin-compound-adjacent-primitive.md#the-full-primitive-quotient-is-absent) gives, on the common actual net open,

$$
X_\Omega\subseteq A\otimes I_b,\qquad
I_b=\mathcal L\,\Lambda^{q-3}Z
=B_+\Lambda^{q-3}Z+B_0\Lambda^{q-3}Z+B_-\Lambda^{q-3}Z.
\tag{1}
$$

For a coefficient span $S\subset\Lambda^bZ$, the exact eta rank is

$$
R(S)=\dim(S\wedge\Lambda^4W)
=R_4^Z(S)+R_3^Z(S).
\tag{2}
$$

The actual incidence criterion concerns the image of $x\mapsto S_x$ for $x\in X_\Omega$, as defined in [eta-coefficient-span-incidence.md](eta-coefficient-span-incidence.md). Membership in $I_b$ is one necessary restriction on that image.

The results below use two explicit subspaces of the actual summed ideal. They do not identify the whole ideal with either one, and they do not identify either subspace with $X_\Omega$.

## An actual conic body direction contains all numerical minimizers

Write $Z_+=E\otimes a$ for one of the two actual halves. It has dimension $q+1$, and $B_+$ restricts to a nondegenerate symplectic form on it. These are the literal forms in [pfaffian-three-span.md](pfaffian-three-span.md#the-actual-three-form-span).

Put $m=(q+1)/2$, so $\dim Z_+=2m$. Since $q\ge9$, $m\ge5$. Symplectic Lefschetz multiplication gives a surjection

$$
B_+:\Lambda^{q-5}Z_+\longrightarrow\Lambda^{q-3}Z_+.
\tag{3}
$$

Indeed its source degree is $2m-6\ge m-1$, the surjective range for multiplication by one symplectic form.

Choose any nonzero decomposable
$\gamma\in\Lambda^{q-3}Z_+$, and let $B=\operatorname{supp}\gamma$. Equation (3) writes $\gamma=B_+\xi$ for some $\xi\in\Lambda^{q-5}Z_+$. Therefore

$$
\boxed{
\gamma\wedge\Lambda^2(Z/B)\subseteq I_b.}
\tag{4}
$$

The quotient has dimension

$$
\dim(Z/B)=2q+2-(q-3)=q+5.
$$

The left side of (4) is interpreted by any complement to $B$; multiplication by $\gamma$ makes its definition independent of that choice.

Let $e=q+3$. Hodge duality on this $(e+2)$-dimensional quotient identifies a two-form subspace $M\subset\Lambda^2(Z/B)$ with an $e$-form space $L_M$. For $S=\gamma\wedge M$, the spectator remains present:

$$
\boxed{
R(S)=\dim\partial^4L_M+\dim\partial^3L_M.}
\tag{5}
$$

Choose $L_M$ to be the initial colex space of dimension $t$. For every
$1\le t\le\binom q2$, the complete sharp spectator formula in [eta-fourth-shadow.md](eta-fourth-shadow.md#sharp-spectator-minimum-throughout-the-actual-rank-range) is attained by such a space supported on $e+2=q+5$ directions. Hence (4)--(5) prove:

**Theorem.** For every odd $q\ge9$ and every $1\le t\le\binom q2$,

$$
\boxed{
\min_{\substack{S\subset I_b\\\dim S=t}}R(S)=B_q(t),}
\tag{6}
$$

where $B_q(t)$ is the unrestricted sharp spectator minimum.

Explicitly, write

$$
t=\frac{\ell(2e+3-\ell)}2+u,\qquad
0\le u<e+1-\ell,\qquad e=q+3.
$$

Then the value in (6) is

$$
B_q(t)=
\binom{e+3}{6}-\binom{e+3-\ell}{6}
+\binom{e+2-\ell}{5}-\binom{e+2-\ell-u}{5}.
\tag{7}
$$

The lower inequality is the already proved bound for arbitrary coefficient spaces. The construction (4) attains it inside the actual body ideal, giving the reverse inequality. Thus ideal membership alone cannot raise the numerical eta-rank budget at any rank in the entire actual auxiliary range.

## Equality and the first pencil gap both remain in the ideal

The same construction makes the low-shadow geometry concrete. Choose a vector $v$ outside $B$ and a $t$-space $U_t$ in the remaining quotient. Then

$$
S=(\gamma\wedge v)\wedge U_t\subset I_b
$$

is the minimum family with common $(q-2)$-factor. Every permitted minimum dimension
$1\le t\le q+4$ inside $Z$ occurs.

For two-dimensional spans, choose any four-dimensional tail modulo $B$ and a pencil
$M\subset\Lambda^2(\text{tail})$ not contained in its decomposable quadric. Then
$S=\gamma\wedge M\subset I_b$ realizes the sharp nonminimum pencil value

$$
R(S)=2\binom{q+4}{4}-\binom{q+2}{2}.
\tag{8}
$$

Both the secant and tangent cases occur. These are exactly the rank-two tail models classified in the fourth-shadow note.

Generic eta already excludes these examples through the accepted small-support or Grassmann-border-rank pruning. Their role here is precise: the body-ideal condition does not remove any numerical minimum or the first pencil-gap geometry before that independent eta input is applied.

## A second actual body direction leaves a large eta-closed space

There is a stronger obstruction after eta itself is fixed. The actual mixed form $B_0$ is nondegenerate on all of $Z$. Put

$$
J_0=B_0\Lambda^{q-3}Z\subseteq I_b.
$$

The symplectic rank of $Z$ is $q+1$, and multiplication by $B_0$ is injective in source degree $q-3$. Consequently

$$
\boxed{\dim J_0=M_q:=\binom{2q+2}{q-3}.}
\tag{9}
$$

For any full $\eta\in\Lambda^qW$, define the literal subspace

$$
K_\eta^0=
\{\alpha\in J_0:\eta\wedge\alpha=0\}.
\tag{10}
$$

Its target has dimension $\dim\Lambda^{2q-1}W=\binom{2q+3}{4}$, so

$$
\boxed{
\dim K_\eta^0\ge
M_q-\binom{2q+3}{4}.}
\tag{11}
$$

This is a source-dimension bound for one fixed actual body subspace and the full eta equation. The target includes both spectator components in (2).

The right side exceeds the full auxiliary rank cap $a=\binom q2$ uniformly for $q\ge9$. By binomial unimodality,

$$
M_q\ge\binom{2q+2}{6},
$$

and

$$
\begin{aligned}
\frac{\binom{2q+2}{6}}{\binom{2q+3}{4}}
&=\frac{(2q-1)(2q-2)(2q-3)}{30(2q+3)}\\
&\ge\frac{17}{21}\frac{16\cdot15}{30}
=\frac{136}{21}>6.
\end{aligned}
\tag{12}
$$

These inequalities use only the general closed formulas and $q\ge9$. Also
$\binom{2q+3}{4}\ge\binom q2$, for example by adjoining two fixed extra indices to a two-subset of a $q$-set. Thus

$$
\boxed{
\dim K_\eta^0>
5\binom{2q+3}{4}\ge5a>a
\quad\text{for every }\eta.}
\tag{13}
$$

No generic-rank hypothesis on eta is needed for this lower bound.

## Distinct coefficient spans survive at every rank allowed by the ideal

For every eta and every $1\le t\le a$, there is the positive-dimensional family

$$
\boxed{\operatorname{Gr}(t,K_\eta^0)}
\tag{14}
$$

of distinct coefficient spans $S\subset I_b$ satisfying $\eta S=0$. If $k_\eta=\dim K_\eta^0$, its dimension is exactly $t(k_\eta-t)$.

This count is over coefficient spans themselves. It does not count different tensors with the same span. Choosing $t$ independent auxiliary bivectors and a basis of one $S$ produces a tensor of coefficient rank $t$ in $A\otimes I_b$ killed by eta, but that observation is not used to multiply the incidence parameter count.

On the generic eta open from the accepted pruning theorem, every nonzero element of $K_\eta^0$ automatically satisfies its strong support and border-rank restrictions. In particular it has essential support at least $q+4$ and Grassmann border rank greater than

$$
\left\lfloor
\frac{\binom{q+4}{4}}{q^2+2q-2}
\right\rfloor.
$$

Hence the large family (14) is compatible with all those eta pruning conditions. The pruning removes the displayed low-shadow models, but does not make the eta-closed part of the body ideal small.

The spaces in (14) are allowed by the body-ideal and eta equations. There is no assertion that they belong to the actual image $\Sigma_t(\Omega)$, or that their representing tensors are killed by $\Lambda^2\Omega$. In particular their existence is consistent with the completed exclusion of the actual rank-one compound source.

## What this establishes for the higher-rank route

The actual inclusion (1) is substantial representation-theoretic information, but it has two exact limits for a subsequent argument that uses only that inclusion.

* Its restriction does not improve any sharp numerical shadow minimum $B_q(t)$ over the full range $1\le t\le a$, by (6).
* Even after imposing generic eta and all the accepted coefficient pruning, it still permits coefficient spans of every such dimension, by (13)--(14).

Therefore no whole-rank-range eta exclusion follows from the body ideal alone. A successful refinement of the span-image incidence must use further structure from the same actual compound equation

$$
\Lambda^2\Omega\,x=0,
$$

or an equivalent bound on its true span image. Replacing that image by all subspaces of the ideal would erase the essential remaining constraint. This note gives a concrete obstruction to that replacement; it does not claim a surviving actual compound source, an RC counterexample, or a new RC theorem.
