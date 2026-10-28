# Exact ordered homotopy for the rectangle row

Date: 2026-10-28. Status: the finite-width equivariant extension, ordered homotopy, flat connection, and global curvature formula below are proved. They retain arbitrary coefficient dependence and do not prove full rectangle injectivity. The unit entry was reread in full; no finite parameter enumeration or numerical rank calculation was used.

The [Dunkl interface](rectangle-theorem-bridge.md) identifies the actual moments and records the mixed-derivative correction to the Laplacian. This note gives an exact first-order replacement: a complete Weyl-algebra homotopy for each distinguished row. The remaining difficulty is the simultaneous symmetry among all source variables, rather than a missing correction term within one row.

## Full-width equivariant extension

Fix $n\ge2$, put $N=n+1$, and let

$$
\mu_r(Y)=\frac{e_r[Y\sqcup Y]}{\binom{2n}{r}},\qquad 0\le r\le2n,
$$

with $\mu_{2n+1}=0$. Define the same fixed moment map on the larger source

$$
\widehat\Psi_n:
\operatorname{Sym}^{N}(\operatorname{Sym}^{2n}\mathbb C^2)
\longrightarrow
\operatorname{Sym}^{n}(\operatorname{Sym}^{2n+2}\mathbb C^2),
$$

$$
\widehat\Psi_n P(Y)=\sum_{r=0}^{2n}\mu_r(Y)[x^r]P(Y,x).
\tag{1}
$$

The original rectangle map is its restriction to separate source degree at most $n$. The larger target bound follows because each $\mu_r$ has separate degree at most two.

**Theorem.** Equation (1) is an $\mathrm{SL}_2$-equivariant map with the indicated widths.

**Proof.** The normalized moments satisfy

$$
\sum_i\partial_{Y_i}\mu_r=r\mu_{r-1},
\qquad
\sum_iY_i^2\partial_{Y_i}\mu_r
=2p_1(Y)\mu_r-(2n-r)\mu_{r+1}.
\tag{2}
$$

These follow by differentiating $\prod_i(1+tY_i)^2$ and comparing coefficients, including the endpoint $r=2n$ in the second identity. Write $P=\sum c_r(Y)x^r$. The first identity gives

$$
\mathsf e_Y\widehat\Psi_nP
=\widehat\Psi_n\mathsf e_XP,
\qquad
\mathsf e_X=\sum_i\partial_{Y_i}+\partial_x.
$$

For the raising operator $\mathsf f_{X,s}=\sum_j(X_j^2\partial_{X_j}-sX_j)$, the coefficient of $x^{r+1}$ contributed by its distinguished-variable part is $(r-s)c_r$. Thus the second identity in (2) yields

$$
\mathsf f_{Y,s+2}\widehat\Psi_nP-
\widehat\Psi_n\mathsf f_{X,s}P
=-(2n-s)\sum_r\mu_{r+1}c_r.
\tag{3}
$$

At $s=2n$ the right side is zero. The raising operator preserves width $2n$ because its coefficient on the highest distinguished power is zero; hence no omitted $x^{2n+1}$ term is needed. The source and target total highest degrees are both $2n(n+1)$, so degree preservation also gives the Cartan intertwining relation. $\square$

This extension does not assert that its kernel is the equation module of a binary-power variety. Its target has dimension $\binom{3n+2}{n}$, while its source has dimension $\binom{3n+1}{n+1}$. Equality of a dimension deficit with that of another map does not identify the two kernels.

## Ordered moment operator

Let $D=\partial_x$ and form the polynomial exponential generating series

$$
M_Y(t)=\sum_{r=0}^{2n}\frac{\mu_r(Y)}{r!}t^r,
\qquad
K_Y(t)=\log M_Y(t)\in\mathbb C[Y][[t]].
\tag{4}
$$

All series in $D$ below act locally finitely on polynomials in $x$. Coefficients are always placed to the left of powers of $D$ and depend only on $Y$. The operator

$$
B=M_Y(D)=\exp K_Y(D)
\tag{5}
$$

is invertible on $\mathbb C[Y,x]$: $B-1$ lowers $x$ degree, so its inverse is a finite geometric series on every polynomial. For distinguished degree at most $2n$,

$$
\boxed{\widehat\Psi_n=\operatorname{ev}_{x=0}B.}
\tag{6}
$$

It is useful to retain the formal logarithm in all orders. Truncation of $K$ at degree $2n$ suffices for $B$ on width $2n$, but the conjugated creation operator on an input of that same width can involve the coefficient of $t^{2n+1}$ in $K$. Keeping the complete formal logarithm avoids silently losing this endpoint correction.

Define

$$
\boxed{
R=B^{-1}xB=x-K_Y'(D),
\qquad
\nabla_i=B^{-1}\partial_{Y_i}B
=\partial_{Y_i}+(\partial_{Y_i}K_Y)(D).}
\tag{7}
$$

The formulas follow from $[D,x]=1$ and the fact that all series in $D$ with coefficients in $\mathbb C[Y]$ commute. In particular,

$$
\boxed{
[D,R]=1,\qquad [\nabla_i,R]=0,\qquad
[\nabla_i,\nabla_j]=0,
\qquad
\partial_{Y_i}\widehat\Psi_n P=\widehat\Psi_n\nabla_iP.}
\tag{8}
$$

The last identity follows by differentiating (6). It includes derivatives of every coefficient function in $P$; it is not obtained by treating those coefficients as constants.

## Exact row homotopy

Regard $\widehat\Psi_nP$ as a polynomial constant in $x$. Define

$$
H(P)=\sum_{r\ge1}\frac{(-1)^{r+1}}{r!}R^{r-1}D^rP.
\tag{9}
$$

The sum terminates at $r=\deg_xP$. Conjugating the ordinary Taylor evaluation identity by $B$ gives

$$
\boxed{
P-\widehat\Psi_nP=R H(P).}
\tag{10}
$$

Indeed, ordinary evaluation at zero equals $\sum_{r\ge0}(-1)^rx^rD^r/r!$. Conjugation replaces $x$ by $R$, fixes $D$, and fixes polynomials constant in $x$, proving (10).

Since $\widehat\Psi_nRQ=0$, equations (9)–(10) give the complete row-kernel statement

$$
\boxed{
\ker\bigl(\widehat\Psi_n:\mathbb C[Y][x]_{\le m}\to\mathbb C[Y]\bigr)
=R\bigl(\mathbb C[Y][x]_{\le m-1}\bigr)
\qquad(0\le m\le2n).}
\tag{11}
$$

The map $R$ on the right is injective, since it increases $x$ degree by one with unchanged leading coefficient. All statements remain valid in the $S_n$-invariant coefficient subring. For the actual source one may take $m=n$.

Equation (11) is a full distinguished-row homotopy, not a result on a small source family. It does not assert that $H$ preserves the separate degree bounds in the retained variables, or that $R Q$ is symmetric under exchange of $x$ with a retained variable. Those are precisely the additional source conditions.

## Lift of the projective vector field

The moment identities (2) yield exact generating-series identities

$$
\sum_i\partial_{Y_i}M_Y
=tM_Y-\frac{\mu_{2n}}{(2n)!}t^{2n+1},
\tag{12}
$$

$$
\sum_iY_i^2\partial_{Y_i}M_Y
=2p_1M_Y-2nM_Y'+tM_Y''.
\tag{13}
$$

The last term in (12) is the exact finite endpoint term. Write $\tau=\mu_{2n}/(2n)!$. Dividing (12) by $M_Y$ gives

$$
\boxed{
\mathsf e_X=\sum_i\nabla_i+
\tau\frac{D^{2n+1}}{M_Y(D)}.}
\tag{14}
$$

Thus on distinguished degree at most $2n$, total source translation is the sum of the flat connection operators. The fraction denotes the locally finite inverse already defined in (5).

Homogeneity of the moments gives the exact Euler identity

$$
\boxed{
\mathsf E_X=\sum_iY_i\nabla_i+RD.}
\tag{15}
$$

There is also an exact raising identity. Put

$$
\mathsf f_{\nabla}
=\sum_iY_i^2\nabla_i-(2n+2)p_1(Y).
$$

Then

$$
\boxed{
\mathsf f_{X,2n}
=\mathsf f_{\nabla}
+R\bigl((x+K_Y'(D))D-2n\bigr).}
\tag{16}
$$

To verify (16), divide (13) by $M_Y$ to obtain

$$
\sum_iY_i^2\partial_{Y_i}K_Y
=2p_1-2nK_Y'+t\bigl(K_Y''+(K_Y')^2\bigr).
$$

Conjugating $\mathsf f_{X,2n}$ by $B$, and using

$$
BxB^{-1}=x+K_Y'(D),\qquad
(x+K_Y'(D))^2=x^2+2xK_Y'(D)+K_Y''(D)+(K_Y'(D))^2,
$$

reduces the result exactly to

$$
B\mathsf f_{X,2n}B^{-1}
=\mathsf f_{Y,2n+2}+x\bigl(xD-2n+2K_Y'(D)D\bigr).
$$

Conjugating back proves (16). On width $2n$, the expression multiplied by $R$ has distinguished degree at most $2n-1$, because the leading term of $xD-2n$ cancels. Thus this factorization stays within the finite-width domain of the row homotopy. Equations (14)–(16) supply all endpoint and coefficient corrections for the projective vector fields.

## Curvature between distinct rows

For the full set $X=(X_1,\ldots,X_N)$, form the analogous operator $R_i$ by making $X_i$ distinguished and omitting it from the moment alphabet. Let

$$
\ell_i=X_i-\frac1n\sum_{j\ne i}X_j,
$$

and denote the second cumulant of that row by

$$
\kappa_{2,i}
=-\frac{n\sum_{j\ne i}X_j^2-(\sum_{j\ne i}X_j)^2}{n^2(2n-1)}.
$$

The first terms of (7) are

$$
R_i=\ell_i-\kappa_{2,i}\partial_{X_i}
+\text{terms of differential order at least two}.
$$

Consequently, for $i\ne j$,

$$
R_i1=\ell_i,\qquad
R_i\ell_j=\ell_i\ell_j+\frac{\kappa_{2,i}}n,
$$

and therefore

$$
\boxed{
[R_i,R_j]1
=\frac{\kappa_{2,i}-\kappa_{2,j}}n
=\frac{\ell_i^2-\ell_j^2}{n(n+1)(2n-1)}\ne0.}
\tag{17}
$$

For the last equality, center all $X_i$ by their common mean and use $\ell_i=(n+1)(X_i-\overline X)/n$. The nonzero assertion is a polynomial identity for every $n\ge2$.

Thus the raw creation operators for all distinguished rows cannot simultaneously be conjugates of commuting multiplication operators under one common invertible transform. This does not exclude a common transform that modifies each $R_i$ by operators vanishing on its relevant quotient, or by exchange terms. In particular, a correction proportional to $1-s_{ij}$ can change (17) after the first creation step while vanishing on an initially symmetric source.

The explicit exchange correction

$$
\widetilde R_i
=R_i+\frac1{2n(n+1)(2n-1)}
\sum_{j\ne i}(\ell_i+\ell_j)(1-s_{ij})
\tag{18}
$$

cancels the displayed curvature on the constant polynomial: $[\widetilde R_i,\widetilde R_j]1=0$. This follows from $(1-s_{ij})\ell_j=\ell_j-\ell_i$. No commutativity on general polynomials is asserted; (18) only identifies the first forced correction for a possible global construction.

There is a further exact limit on repairs using only exchange terms. Write $z_i=X_i-\overline X$ and $S_a=\sum_i z_i^a$. Then

$$
\boxed{
\sum_{i=1}^{N}R_iS_2
=-\frac{(n+1)(3n-4)}{n^2(n-1)(2n-1)}S_3\ne0.}
\tag{18a}
$$

For a direct derivation, the second and third row cumulants are

$$
\kappa_{2,i}=-\frac{nS_2-(n+1)z_i^2}{n^2(2n-1)},
\qquad
\kappa_{3,i}
=\frac{S_3+3z_iS_2/n-(n+1)(n+2)z_i^3/n^2}{n(n-1)(2n-1)}.
$$

The third formula follows by centering the omitted alphabet at its own mean and using $\mu_3=\sum_jY_j^3/[n(n-1)(2n-1)]$ on a centered alphabet. Since $\partial_{X_i}S_2=2z_i$ and $\partial_{X_i}^2S_2=2n/(n+1)$, only these cumulants enter $R_iS_2$. Summing gives (18a).

Any correction $C_i=\sum_jH_{ij}(1-s_{ij})$, with the exchange factor on the right, vanishes on the symmetric polynomial $S_2$. Such corrections therefore cannot produce operators $R_i+C_i$ that are common conjugates of multiplication by $\ell_i$: the latter necessarily sum to zero, whereas (18a) persists. This rules out that specific common centered-coordinate conjugacy even if further exchange coefficients cancel (17). It does not exclude right normalizations of the row generators or other corrections preserving their images but changing their action on symmetric inputs.

## Remaining simultaneous condition

For every symmetric source $P$ of separate degree at most $n$, vanishing of the original map is equivalent to vanishing of every distinguished row. By (11), this is the exact condition

$$
P\in\bigcap_{i=1}^{N}\operatorname{im}R_i,
\qquad
P\in\mathbb C[X]^{S_N}_{\deg_{X_i}\le n},
\tag{19}
$$

with an explicit preimage of distinguished degree at most $n-1$ in each row. Each separate row has a complete flat homotopy, while (17) shows that their naive global combination is curved. A proof that (19) is zero requires a compatible global correction, or a width estimate on this full intersection. Neither has been established here.

The exact homotopy, extended equivariance, and curvature formula do not prove the full rectangle determinant or RC.
