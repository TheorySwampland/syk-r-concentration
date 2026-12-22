# Signed alternant pairing for the actual constant blocks

Date: 2026-10-28. Status: the full finite dual test space, exact remainder-determinant operator, signed adjunction, and upper-band block theorem below are proved. The remaining constant blocks are not all shown invertible. The full determinant scalar and RC remain unresolved.

The unit entry was reread in full. The accepted [current operator](gaudin-current-operator.md), [complete partition integral](gaudin-current-straightening.md), and [hook coefficient](gaudin-hook-coefficient.md) fix the actual map. This continuation uses exact alternant descent, rather than replacing it by a same-dimension model. No finite-parameter enumeration, numerical rank, or scalar-projector deformation is used.

## Grassmannian trace and signed localization

Fix $N=3p-1$, $p\ge2$. Write

$$
\mathcal G_k=
\mathbb C[x_1,\ldots,x_k]^{S_k}/
(h_{N-k+1},\ldots,h_N).
$$

This is the selected-subset realization of the Boolean-degree-$k$ invariant coinvariant space. Its Schur basis is the rectangle $((N-k)^k)$. Let $\int_k$ extract the top Schur class $s_{((N-k)^k)}$ with coefficient one. Its top degree is $D_k=k(N-k)$, and the pairing between complementary degrees is perfect.

For a symmetric polynomial $P$ in $k$ variables, let

$$
R_k[P](a)=
\sum_{|I|=k}
\frac{\Delta(a_I)^2P(a_I)}
{\prod_{i\in I}F_a'(a_i)}z_I,
\qquad F_a(t)=\prod_{i=1}^N(t-a_i).
$$

For a polynomial covariant $U=\sum U_I(a)z_I$, cancellation of the internal Vandermonde gives

$$
\boxed{
\langle U,R_k[P]\rangle
=(-1)^{\binom k2}
\sum_{|I|=k}
\frac{U_I(a)P(a_I)}
{\prod_{i\in I,j\notin I}(a_i-a_j)}.}
\tag{1}
$$

The sum is the equivariant Grassmannian trace. In total parameter degree $D_k$ it is the ordinary trace $\int_k$; below that degree it vanishes. This also follows by multiplying by a Vandermonde and extracting the top staircase exponent.

The rational vectors in (1) are used only on the distinct-site locus to prove polynomial localization identities. Their denominators are not inverted inside the nilpotent coinvariant ring.

## The full dual test space

Multiplication by $E_0$ sends $\mathcal G_{p-1}$ to $\mathcal G_p$. Its Poincaré adjoint has a particularly simple finite formula. For a class $P\in\mathcal G_p$ and $Y=(y_1,\ldots,y_{p-1})$, put

$$
\boxed{
\mathcal D_pP(Y)=
[t^{3p-2}]
\prod_{y\in Y}(t-y)^2P(Y,t)
=
\sum_{j\ge0}(-1)^je_j(Y^{[2]})[t^{p+j}]P(Y,t).}
\tag{2}
$$

It has degree $-p$ and descends to $\mathcal G_{p-1}$. With the stated top-Schur traces,

$$
\boxed{
\int_p(E_0F)\,P
=(-1)^{p-1}\int_{p-1}F\,\mathcal D_pP.}
\tag{3}
$$

For a direct proof, the coefficient of $z_J$ in $fR_p[P]$, $|J|=p-1$, is $[R_{p-1}]_J$ times

$$
\sum_{i\notin J}
\frac{\prod_{j\in J}(a_i-a_j)^2P(a_J,a_i)}
{F_a'(a_i)}.
$$

The numerator vanishes at the omitted indices in $J$, so this is the full Lagrange sum. For a polynomial $Q(t)$,

$$
\sum_i\frac{Q(a_i)}{F_a'(a_i)}
=\sum_{\ell\ge0}h_\ell(a_1,\ldots,a_N)
[t^{N-1+\ell}]Q(t).
$$

After passage to coinvariants only $\ell=0$ remains, giving (2). Transposing $E_0$ and $f$ in (1) produces the sign in (3). This proves well-definedness without reducing rational denominators modulo the invariant ideal.

Put

$$
D_s=2p(p-1),\qquad D_t=p(2p-1)=D_s+p,
$$

and let $\mathcal Q_p=\mathcal G_p/E_0\mathcal G_{p-1}$ be the actual primitive quotient. Then

$$
\boxed{
(\mathcal Q_p^{D_t-d})^*
\simeq
\mathcal K_d:=
\ker\bigl(\mathcal D_p:\mathcal G_p^d
\longrightarrow\mathcal G_{p-1}^{d-p}\bigr).}
\tag{4}
$$

The pairing is the actual trace $\int_p$. Since $E_0$ is injective below the Boolean middle, (3) makes $\mathcal D_p$ surjective in each applicable degree. Therefore

$$
\operatorname{Hilb}\ker\mathcal D_p
=
\begin{bmatrix}N\\p\end{bmatrix}_q
-q^p\begin{bmatrix}N\\p-1\end{bmatrix}_q
=
\begin{bmatrix}N\\p-1\end{bmatrix}_q.
\tag{5}
$$

Equation (4), not the dimension identity alone, identifies the full dual test space.

## The full finite remainder determinant

Here is an explicit actual operator on every selected-root class, including widths beyond the inherited rectangle. Write $Y$ for the $(p-1)$-variable output alphabet and introduce

$$
F_Y(v)=\prod_{y\in Y}(v-y),\qquad
F_S(v)=\sum_{j=0}^{2p}h_j(Y)v^{2p-j}.
\tag{6}
$$

In $\mathcal G_{p-1}$ one has $F_Y(v)F_S(v)=v^N$. The polynomial $F_S$ is monic of degree $2p$.

It suffices to define the operator on pure symmetric tensors

$$
P_Q(X)=\prod_{i=1}^pQ(x_i),\qquad \deg Q\le2p-1,
$$

because these span the selected-root rectangle $((2p-1)^p)$. For auxiliary $u,c$, set

$$
A(v)=F_Y(v)(1+uv),\qquad B(v)=Q(v)(1-cuv).
$$

Form the $2p\times2p$ coefficient matrix whose columns, in this order, are the residues

$$
v^jA(v)\bmod F_S(v),\quad
v^jB(v)\bmod F_S(v),\qquad 0\le j<p,
$$

with coefficient rows $v^0,\ldots,v^{2p-1}$. Define $\mathcal R_Y(A,B)$ to be $(-1)^{p^2}$ times its determinant. Monic division makes every entry polynomial in the indicated coefficients.

The exact dual product operator is

$$
\boxed{
\mathfrak B_p(P_Q)(Y)
=
p!p\int_0^1(1-t)^{2p-1}[u^p]\,
\prod_{y\in Y}(1-cuy)\,
\mathcal R_Y(A,B)\,dt,
\qquad c=\frac t{1-t}.}
\tag{7}
$$

The coefficient extraction involves only finitely many terms. The maximum power of $c$ is $2p-1$, so the displayed beta weight makes each coefficient integrable. Formula (7) defines a degree-preserving map $\mathcal G_p\to\mathcal G_{p-1}$.

To verify that this is the actual map, initially let $S$ be the complementary alphabet of $2p$ distinct sites. Cauchy–Binet gives

$$
\sum_{\substack{I\subset S\\|I|=p}}
\frac{\prod_{i\in I}A(a_i)\prod_{k\in S\setminus I}B(a_k)}
{\prod_{i\in I,k\in S\setminus I}(a_i-a_k)}
=\mathcal R_Y(A,B),
\tag{8}
$$

where before reduction $F_S(v)=\prod_{s\in S}(v-a_s)$. Reducing each polynomial column modulo $F_S$ leaves its evaluations unchanged; the ordinary Vandermonde determinant cancels. This proves (8) for arbitrary degrees of $B$, not merely the resultant degree range.

Insert the actual projector beta formula for $h_I$ from the pinned [rectangle action](https://github.com/TheorySwampland/research-atlas-cache/blob/3849a09/problem/0039-syk-r-charge-concentration/attempt/20261027-primitive-detection/work/projected-power-rectangle-operator.md), together with the factor $\prod_{i\in I}F_Y(a_i)$ from the rational-Vandermonde cancellation. The remaining factor on the output alphabet is exactly the product in (7). Finally the global symmetric relation gives $F_S$ in (6). This proves (7) and its descent to the finite Grassmannian quotient.

The higher-width corrections are exactly the remainders modulo $F_S$ in (7). They are not obtained by extending a scalar moment formula across a zero denominator.

## Exact signed adjunction for the full map

Let $\beta_F$ be the covariant whose selected-subset coefficient is $F\in\mathcal G_{p-1}$. For $P\in\mathcal K_d$ and $F$ of complementary degree $D_s-d$,

$$
\boxed{
\int_p \Phi_p(\overline A_h\beta_F)\,P
=
(-1)^p\int_{p-1}F\,\mathfrak B_pP.}
\tag{9}
$$

Here $\Phi_p$ means the selected-subset coefficient of a coinvariant Boolean-degree-$p$ vector. The condition $P\in\ker\mathcal D_p$ makes the pairing insensitive to the $E_0$ term removed by the final primitive projection, by (3). Thus that projection has not been silently discarded.

Before the quotient, the rational-Vandermonde cancellation says that $\star(hR_p[P])$ has coefficient $-[R_{p-1}]_J$ times the divided symmetrization in (8) with the inserted actual $h$. Combining this minus sign with the ratio of the two signs in (1) gives $(-1)^p$ in (9). The result is the actual adjoint of the constant-block map on the full test space (4).

## Rectangle reduction and an entire block family

Let $\mathscr P_{p,d}$ be the degree-$d$ symmetric polynomials in $p$ variables with separate degree at most $p-1$. These lie in $\ker\mathcal D_p$ directly from (2). On this test space the columns in (7) have degree at most $2p-1$, so no remainder is required. The classical resultant calculation gives

$$
\boxed{
\mathfrak B_pP
=C_p\Psi_pP,\qquad C_p=\frac{p!p}{2p-1},}
\tag{10}
$$

where the actual rectangle operator is

$$
\Psi_pP(Y)=
\sum_{j=0}^{p-1}
\frac{e_j(Y^{[2]})}{\binom{2p-2}{j}}
[x^j]P(Y,x).
$$

This is the pinned actual action identity, recovered inside the full remainder formula rather than substituted for it.

For $0\le d\le p$, the inclusion $\mathscr P_{p,d}\subseteq\mathcal K_d$ is an equality. One proof uses the two rectangle characters:

$$
\operatorname{Hilb}\mathscr P_p=
\begin{bmatrix}2p-1\\p\end{bmatrix}_q
=
\begin{bmatrix}2p-1\\p-1\end{bmatrix}_q,
\qquad
\operatorname{Hilb}\mathcal K=
\begin{bmatrix}3p-1\\p-1\end{bmatrix}_q.
$$

Their coefficients agree through degree $p$: after transposing the first rectangle, both count partitions of height at most $p-1$, and the widths $p$ and $2p$ first differ at degree $p+1$. Independence follows because the rectangle polynomials are independent Schur classes in $\mathcal G_p$.

Consequently (9)--(10) identify the full constant block of source degree $D_s-d$, for $d\le p$, with the signed Poincaré adjoint of the entire degree-$d$ rectangle block.

The inherited [stable-degree theorem, equation (18)](https://github.com/TheorySwampland/research-atlas-cache/blob/3849a09/problem/0039-syk-r-charge-concentration/attempt/20261027-primitive-detection/work/projected-power-stable-accretivity.md) injects $\Psi_p$ in every degree $0\le d\le p-1$. Its source and target in those degrees have the same dimension. Therefore:

**Upper constant-block theorem.** For every $p\ge2$,

$$
\boxed{
\overline A_h:
\mathcal H_{p-1}^{D_s-d}
\xrightarrow{\sim}
(\ker F_0)_p^{D_t-d}
\qquad(0\le d\le p-1).}
\tag{11}
$$

These are entire constant blocks, each of dimension $\operatorname{part}(d)$. The source vectors are near the top Grassmannian degree, where free-current overflow is substantial; all that straightening has been included in the adjunction.

This theorem transfers the inherited rectangle result to full constant blocks. Its dimensions should not be added again to the same previously detected rectangle family as an independent rank gain.

## A signed accretive pairing on that band

There is a concrete pairing behind (11). Identify the degree-$d$ test spaces with the stable symmetric functions $\Lambda_d$, which is legitimate for $d\le p-1$. Use the bilinear Fock form

$$
b_{1/2}(p_\lambda,p_\mu)
=\delta_{\lambda\mu}\,2^{-\ell(\lambda)}z_\lambda.
$$

Let $J_s:\Lambda_d\to\mathcal G_{p-1}^{D_s-d}$ be the unique Poincaré-dual map satisfying

$$
\int_{p-1}J_s(F)\,P=b_{1/2}(F,P).
$$

Define the sesquilinear pairing

$$
\mathcal B_d(F,G)=
(-1)^p\int_p
\Phi_p\bigl(\overline A_h\beta_{J_s(\overline F)}\bigr)\,G.
$$

The exact adjunction gives

$$
\boxed{\mathcal B_d(F,G)=C_p\langle F,\mathcal T_{p-1}G\rangle_{1/2},}
\tag{12}
$$

where $\mathcal T_{p-1}$ is the actual stable lift of $\Psi_p$, not a substituted map. Its inherited accretivity estimate yields

$$
\boxed{\operatorname{Re}\mathcal B_d(F,F)
\ge\frac{C_p}{8}\|F\|_{1/2}^2
\qquad(0\le d\le p-1).}
\tag{13}
$$

This signed pairing uses alternant Poincaré duality and is not the entrywise-nonnegative Gram descent ruled out in the current-monomial channels. It gives a nondegenerate pairing for the complete block family (11).

As a normalization check, after dividing by $(-1)^pC_p$, the deficit-zero scalar is $1$ and the deficit-one scalar in the Poincaré gauges is $p/(p-1)$, because $\Psi_pp_1(X)=p\,p_1(Y)/(p-1)$.

## The next complete block is the exact admissibility boundary

At $d=p$, equation (2) reduces to

$$
\mathcal D_pP=[x^p]P(Y,x)=P[1].
$$

Thus $\mathcal K_p$ is the stable Schur span of partitions of $p$ other than the single row $(p)$. The target of $\Psi_p$ in degree $p$ is the evaluation quotient by the line $\mathbb Ce_p$.

The same inherited accretivity theorem makes $\mathcal T_{p-1}$ invertible on the full stable degree $p$. Hence the next full constant block is invertible precisely when

$$
\boxed{
\gamma_{p-1}:=
\bigl(\mathcal T_{p-1}^{-1}e_p\bigr)[1]\ne0.}
\tag{14}
$$

Indeed its only possible kernel is the preimage of the finite-evaluation line $\mathbb Ce_p$, and that preimage belongs to the source hyperplane exactly when (14) vanishes. This is the existing actual rectangle admissibility gap, now identified with a whole constant block. It is not resolved here.

At degree $p+1$ the bounded rectangle already misses one dimension of the full test space $\ker\mathcal D_p$, so continuing with $\Psi_p$ alone would omit a genuine finite correction. Formula (7) retains that correction and every higher one.

The completed results are the full signed adjunction (9), its remainder-determinant realization (7), and the nondegenerate entire block family (11)--(13). No all-grade rank theorem or full determinant nonvanishing is claimed.
