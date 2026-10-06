# Nonic critical Pfaffian repair

Date: 2026-10-06. Lacia's bounded analytic investigation. The accepted nonic certificate is a premise; it was neither replayed nor modified. This note gives an explicit quadratic candidate for augmenting its minor and an exact noncancellation criterion. It does not improve the accepted bound $h^9\leq2$.

## Result

The three omitted masks are the first, second, and fifth selected colors. The first color block can be eliminated exactly, and a four-vertex alternating path gives a unique nonzero quadratic coefficient in that first Schur complement. For the concrete path below, both added colors are absent from the recorded color list.

The corresponding monomial in the full enlarged Pfaffian is a valid candidate, but its coefficient has not been evaluated. Lowering the first color multiplicity invalidates the exhaustion argument that made the original monomial unique. The exact final Schur complement is controlled by the same canonical scalar $\Psi$ whose nonvanishing is the desired stronger theorem. A local graph augmentation therefore does not, by itself, repair the certificate.

## Accepted premise

Use the actual exterior matrix from [the nonic boundary proof](q9-first-boundary.md): its rows and columns are nine-subsets of $[27]$, and

$$
A(c)_{I,J}=\begin{cases}
\tau(I,J,S)c_S,&I\cap J=\varnothing,\quad S=[27]\setminus(I\cup J),\\
0,&I\cap J\ne\varnothing.
\end{cases}
$$

Here $\tau(I,J,S)$ is the exterior orientation sign. Put

$$
M=\binom{27}{9}=4,686,825,\qquad d=\frac{M-3}{2}=2,343,411.
$$

The [frozen certificate](critical-pfaffian-q9-certificate.json), SHA-256 `c8c8c4a3e2440d7ddc8be58efb601329955246e0f3bdd1114090e56d468d8868`, supplies a matching $\mathcal M$ on a set $T$ of $M-3$ vertices. For its selected colors $S_i$ and exhaustion counts $n_i$, the degree-$d$ monomial

$$
\mathfrak m=\prod_{i=1}^{21600}c_{S_i}^{n_i}
$$

has coefficient $\pm1$ in $p(c)=\operatorname{Pf}(A_T)$. Thus $p\not\equiv0$. The three omitted vertices, decoded with bit $j$ denoting coordinate $j+1$, are

| Name | Mask | Support | Selected color position | Exhaustion count |
| --- | ---: | --- | ---: | ---: |
| $a$ | $15,204,758$ | $\{2,3,5,8,9,20,22,23,24\}$ | $1$ | $24,310$ |
| $b$ | $34,180,124$ | $\{3,4,5,11,12,16,17,20,26\}$ | $2$ | $24,090$ |
| $c$ | $79,767,577$ | $\{1,4,5,12,14,17,23,24,27\}$ | $5$ | $23,103$ |

Their pairwise intersections are

$$
a\cap b=\{3,5,20\},\qquad
a\cap c=\{5,23,24\},\qquad
b\cap c=\{4,5,12,17\}.
$$

Consequently all three direct residual edges vanish identically. The coordinate label $c$ in this table is a support; $c_S$ always denotes a coefficient variable.

## Exact remaining scalar

Order the full matrix as $T$ followed by $R=(a,b,c)$, and write

$$
A=\begin{pmatrix}D&E\\-E^{\mathsf T}&F\end{pmatrix},\qquad D=A_T.
$$

On $p\ne0$ the alternating Schur complement is

$$
S=F+E^{\mathsf T}D^{-1}E.
$$

The canonical cofactor identity from [the critical Pfaffian analysis](critical-pfaffian.md), with orientation fixed in this displayed order, gives

$$
S=\frac{\Psi}{p}
\begin{pmatrix}
0&c_c&-c_b\\
-c_c&0&c_a\\
c_b&-c_a&0
\end{pmatrix}.
\tag{1}
$$

In particular,

$$
\operatorname{Pf}(A_{T\cup\{a,c\}})=-c_b\Psi.
\tag{2}
$$

The other two extensions are $c_c\Psi$ and $c_a\Psi$, with the corresponding order. The rational scalar $\Psi/p$ has degree zero. The residual coordinate vector $(c_a,c_b,c_c)$ cannot vanish on $p\ne0$, because $A(c)c=0$ would then force every coordinate of the form to vanish.

Thus $\Psi\not\equiv0$ is exactly the required generic corank-one conclusion. The accepted certificate leaves only the alternatives generic corank one or three; it does not exhibit an actual corank-three specialization. A complete derivation of (1), including the congruence and signs, is in [the Schur criterion](q9-schur-criterion.md).

## Explicit first color coupling

Let

$$
U=\{I:|I|=9,\ I\cap a=\varnothing\}.
$$

It has $\binom{18}{9}=48,620$ elements. Two disjoint members partition $a^c$, so every nonzero entry of $A_U$ has color $a$. Therefore

$$
A_U=c_aJ_a,\qquad J_a^2=-I.
$$

The first certificate stage removes exactly this entire signed matching. This is an exact pure block in the actual shared-variable matrix. On $c_a\ne0$, its Schur correction is quadratic in the remaining coefficient variables, divided by $c_a$; there is no inverse-series remainder inside this first elimination.

Choose

$$
\begin{aligned}
J&=\{6,7,10,11,13,15,16,18,19\}, &\operatorname{mask}(J)&=448,096,\\
I&=a^c\setminus J=\{1,4,12,14,17,21,25,26,27\}, &\operatorname{mask}(I)&=118,564,873,\\
x&=[27]\setminus(J\cup c)=\{2,3,8,9,20,21,22,25,26\}, &\operatorname{mask}(x)&=54,002,054.
\end{aligned}
$$

The path

$$
a\;--\;I\;--\;J\;--\;c
\tag{3}
$$

uses colors $J,a,x$, respectively. Its middle edge is in $\mathcal M$, because it belongs to the exhausted first color block. Replacing that middle edge by the two outside edges gives a perfect matching on $T\cup\{a,c\}$.

Moreover, the coefficient of

$$
\frac{c_Jc_x}{c_a}
\tag{4}
$$

in the first Schur entry $S^{(a)}_{a,c}$ is exactly $+1$ or $-1$. Indeed the color on an edge from $a$ must be disjoint from $a$. Here $J\cap a=\varnothing$, whereas

$$
x\cap a=a\setminus c\ne\varnothing.
$$

The assignment of the two colors to the path endpoints is therefore forced. The edge from $a$ with color $J$ forces its other endpoint to be $I$, and the color-$a$ mate of $I$ is $J$. There is exactly one contributing first-block path for this unordered color monomial. This proves actual algebraic coupling, not merely the existence of a graph path.

The first-block entry between $b$ and $c$ is nevertheless identically zero: a length-three path through this block would require $b\cap c\subseteq a$, which fails. The first elimination leaves many other vertices besides $a,b,c$, so neither observation determines the final matrix (1).

## Concrete coefficient test

Both $J$ and $x$ are absent from the frozen list of $21,600$ selected colors. The matching obtained from (3) contributes the monomial

$$
\mathfrak n=\mathfrak m\frac{c_Jc_x}{c_a}
\tag{5}
$$

to the Pfaffian in (2), with an individual summand $\pm1$. A sufficient repair certificate would be

$$
[\mathfrak n]\operatorname{Pf}(A_{T\cup\{a,c\}})\ne0.
\tag{6}
$$

Because the new variables have exponent one and do not occur in $\mathfrak m$, this is an explicit second-order criterion:

$$
\left[\frac{\mathfrak m}{c_a}\right]
\left.
\frac{\partial^2}{\partial c_J\partial c_x}
\operatorname{Pf}(A_{T\cup\{a,c\}})
\right|_{c_J=c_x=0}
\ne0.
\tag{7}
$$

Equivalently, by (2),

$$
\left[\frac{\mathfrak m}{c_ac_b}\right]
\left.
\frac{\partial^2\Psi}{\partial c_J\partial c_x}
\right|_{c_J=c_x=0}
\ne0.
\tag{8}
$$

Every variable outside the recorded colors and $\{J,x\}$ can be set to zero when evaluating this coefficient. The divisions in (5), (7), and (8) are divisions of monomials with positive indicated exponents, not rational-function specializations.

Changing which residual vertex is omitted gives the equivalent coefficient test

$$
\left[\mathfrak m\frac{c_Jc_x}{c_b}\right]
\operatorname{Pf}(A_{T\cup\{b,c\}})\ne0,
\tag{9}
$$

with the opposite coefficient sign to (6), because this extension equals $c_a\Psi$. Here the first color multiplicity is unchanged, so every first-color edge is forced. Factoring its Pfaffian reduces (9) to the ordinary principal submatrix on $U^c\setminus\{a\}$, of size $4,638,204$, with first altered selected color $b$ at position two. This is an exact reduction, but it still does not give a bounded tail calculation.

The canonical root-divisibility obstruction does not dispose of this candidate: $\mathfrak n$ contains $c_b^{24090}$, as required by (2). Its diagonal weight is also allowed. Indeed every coordinate belongs to $\binom{26}{8}=1,562,275$ nine-subsets, so the weight of $\mathfrak m$ is

$$
781,136\,\mathbf1+\mathbf1_a+\mathbf1_b+\mathbf1_c.
$$

Since $J$ and $x$ partition $c^c$, the candidate monomial $\mathfrak n/c_b$ in $\Psi$ has weight $781,137\,\mathbf1$, exactly its determinant character. These checks exclude two simple reasons for automatic vanishing; they do not establish nonvanishing.

## Remaining obstruction

For a color multiplicity vector $\beta$, the actual coefficient of an enlarged Pfaffian is

$$
\sum_{\substack{\mathcal N\text{ a perfect matching on the enlarged set}\\
\operatorname{color}(\mathcal N)=\beta}}
\operatorname{sgn}(\mathcal N)\prod_{e\in\mathcal N}\tau(e).
\tag{10}
$$

The path (3) supplies one summand in (10). Other matchings with the same altered multiplicity can cancel it. The original proof forced all $24,310$ first-color edges by demanding their maximal multiplicity. In (5) that exponent is $24,309$, so the proof no longer forces which first-color edge was removed. The unique quadratic term in the first Schur entry does not exclude contributions in which an old coefficient color couples a different pair through later pivots.

There is a precise circumstance in which an existing prefix can be retained. If an augmented monomial keeps every multiplicity in an initial certificate prefix unchanged, every matching contributing to (10) must still contain that entire forced prefix. The coefficient then reduces to the remaining tail Pfaffian, up to one fixed sign. A late first change can therefore give a bounded exact calculation. The candidate (5) changes the first color, while its equivalent version (9) retains only the first color before the first changed multiplicity. Neither reduction reaches a small tail. Any path augmentation involving $a$ must release at least one first-color edge, since every neighbor of $a$ lies in the already matched set $U$.

The frozen matching is also not an actual block-diagonal coefficient specialization. One selected color can appear on many exterior-matrix edges outside its recorded stage. Assigning values to selected coefficients therefore does not remove those other appearances. Consequently the omitted coordinate vectors cannot be treated as the kernel of a known corank-three specialization.

For comparison, if an actual point $c_0$ with $p(c_0)\ne0$ and corank three were supplied, write its kernel as $\langle c_0,u,v\rangle$. The first variation in a form direction $b_0$ is nonzero exactly when

$$
[b_0\wedge u\wedge v]_{\mathrm{top}}\ne0.
$$

Such a direction exists exactly when $u\wedge v\ne0$, and would prove generic corank one. This criterion uses the full kernel at an actual specialization; the three omitted masks do not provide it.

No signed evaluation of (6), alternative complete augmented coefficient, or such actual specialization has been established in this bounded branch. The accepted generic conclusion remains $h^9\in\{0,2\}$, with $h^9\leq2$ certified. The branch stops here without a larger color search or an accepted-certificate replay.

## Source and verification

The new companion [Schur criterion](q9-schur-criterion.md), SHA-256 `7fd0985b111ecdfa90ab3e22de6f637baba7225fbc19e432f431966eea1a32e4`, proves the final matrix, the actual-specialization tangent criterion, the exact first-block formula, and a local repeated-color cancellation rule. It is a contributing derivation rather than an independent review of this whole note.

The finite inspection here only read the frozen JSON fields, decoded the three omitted masks, selected the displayed nine-set $J$, and checked membership of $J,x$ in the color list. The proof of the first block uses its full exterior structure symbolically. No graph prefix was re-enumerated, no large matrix was formed, and no previous certificate was rerun.
