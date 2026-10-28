# The actual Dunkl pair as an affine collision pencil

Date: 2026-10-28. Status: the coefficient formula, source and row transformation, and relative defect identities below are proved. They do not establish Dunkl closure or a new multiplication rank. Independent review pending.

This note identifies the full correlated pair in [Dunkl closure, equation (7)](gaudin-dunkl-closure.md) with an exact one-parameter extension of the augmented collision square. The separated-pair map is an affine pencil after the same singular source and target scaling used in the fused limit. Its additional odd-from-even block is retained explicitly.

## Centered pair and exact coefficient

Put $q=p-1$, $p\ge2$, and fix two sites x,y in $T_{3p-1}$. On the remaining $3p-3=3q$ sites write $T'$, $L$, and f. Center the pair parameters by

$$
m=\frac{a_x+a_y}{2},\qquad
\epsilon=\frac{a_x-a_y}{2},\qquad
b_\ell=a_\ell-m,\qquad
W=\sum_{\ell\ne x,y}b_\ell z_\ell.
\tag{1}
$$

Primitive projection makes the original coefficient invariant under translating all site weights by the same scalar. Thus its exact form is

$$
h_\epsilon=\pi_p^{T_{3p-1}}
\bigl(W+\epsilon(z_x-z_y)\bigr)^p.
$$

Set

$$
G=\pi_{p-1}^{T'}W^{p-1},\qquad
J=\pi_{p-2}^{T'}W^{p-2},\qquad
E=\ker(f^3:(T')_p\to(T')_{p-3}).
\tag{2}
$$

These G and J are projected powers at the same remaining weights b. Translation invariance also identifies G with the $h'_{xy}$ in the Dunkl pair note.

For $u\in E$ use the actual primitive embedding

$$
\iota(u)=u-\frac{z_x+z_y}{2}fu+\frac{z_xz_y}{2}f^2u.
\tag{3}
$$

Let $g_\epsilon=h_\epsilon|_{z_x=z_y=0}$. Then

$$
\boxed{
h_\epsilon=\iota(g_\epsilon)
+p\epsilon(z_x-z_y)G,\qquad
g_\epsilon=g_0-
\frac{p(p-1)}{(p+1)(p+2)}\epsilon^2L^2J.}
\tag{4}
$$

In particular, no coefficient of order higher than two in $\epsilon$ is omitted.

To prove the last assertion directly, use $(z_x-z_y)^2=-2z_xz_y$ and $(z_x-z_y)^3=0$:

$$
\bigl(W+\epsilon(z_x-z_y)\bigr)^p
=W^p+p\epsilon(z_x-z_y)W^{p-1}
-p(p-1)\epsilon^2z_xz_yW^{p-2}.
$$

The antisymmetric source is $(z_x-z_y)P_{p-1}(T')$, giving the middle term in (4). For the quadratic term, the full primitive projector is

$$
\pi_p^{T_{3p-1}}
=\sum_{r=0}^p
\frac{(-1)^rL_{\mathrm{full}}^rf_{\mathrm{full}}^r}
{r!(p+1)_r}.
$$

On restricting both pair variables to zero, exactly two deletions must hit $z_xz_y$. Therefore

$$
\begin{aligned}
\left.\pi_p^{T_{3p-1}}(z_xz_yW^{p-2})\right|_{z_x=z_y=0}
&=\frac{L^2}{(p+1)(p+2)}
\sum_{r=0}^{p-2}
\frac{(-1)^rL^rf^rW^{p-2}}{r!(p+3)_r}\\
&=\frac{L^2J}{(p+1)(p+2)}.
\end{aligned}
\tag{5}
$$

The denominator in the last projector is correct because $T'$ has $3p-3$ sites and the projected degree is $p-2$.

Similarly,

$$
g_0=\sum_{r=0}^p
\frac{(-1)^rL^rf^rW^p}{r!(p+1)_r}
=S_{2,p}(W^p).
\tag{6}
$$

This is the actual three-step coefficient in the frozen collision normalization, rather than the ordinary degree-p primitive projection on $T'$.

## Exact source and row transformation

Every primitive source has the unique pair decomposition

$$
k=\iota(u)+(z_x-z_y)v,\qquad
u\in E,\quad v\in P_{p-1}(T').
\tag{7}
$$

For a degree-p coefficient H define

$$
\mathcal K_H(u)=Hf^2u+(fH)fu+(f^2H)u.
\tag{8}
$$

In the ordered pair monomials $1,z_x+z_y,z_xz_y,z_x-z_y$, the exact product $h_\epsilon k$ has coefficients

$$
\left(
g_\epsilon u,\
-\frac{g_\epsilon fu+(fg_\epsilon)u}{2},\
\frac{\mathcal K_{g_\epsilon}(u)}2-2p\epsilon Gv,\
g_\epsilon v+p\epsilon Gu
\right).
\tag{9}
$$

These are exactly all four equations of the Dunkl pair reduction, with its fourth equation divided by two and its symmetric linear coefficient divided by minus two.

Use the fixed collision scalar and the rescaled pair parameter

$$
\sigma=-\frac{4p}{(p+1)^2},\qquad
\beta=\frac{p\epsilon}{\sigma}v,\qquad
\tau=\left(\frac{p\epsilon}{\sigma}\right)^2.
\tag{10}
$$

For $\epsilon\ne0$ the source change is invertible. Divide the first two target coefficients in (9) by $\sigma$, divide the third by $2\sigma$, and multiply the fourth by $p\epsilon/\sigma^2$. These are invertible target scalings for $\epsilon\ne0$.

Define

$$
H_0=\sigma^{-1}g_0,\qquad
C=\frac{4(p-1)}{(p+1)^3(p+2)}L^2J,\qquad
H_\tau=H_0+\tau C.
\tag{11}
$$

Equations (4) and (10) give $H_\tau=g_\epsilon/\sigma$. The resulting exact map is

$$
\boxed{
\mathcal A_\tau(u,\beta)=
\left(
H_\tau u,\
-\frac{H_\tau fu+(fH_\tau)u}{2},\
\frac{\mathcal K_{H_\tau}(u)}4-G\beta,\
H_\tau\beta+\tau Gu
\right).}
\tag{12}
$$

Thus

$$
\mathcal A_\tau=\mathcal A_0+\tau\mathcal A_1
\tag{13}
$$

is an actual affine pencil, with G,J and every coefficient tied to the same b. At $\tau=0$, (12) is exactly the frozen augmented collision square. For nonzero $\epsilon$, it is row and column equivalent to the full separated-pair multiplication map.

The term $\tau Gu$ is essential. It is the antisymmetric product equation $g_\epsilon v+p\epsilon Gu=0$ after the exact scaling, and it disappears only in the fused limit. No isolated injectivity assertion for $G:E\to(T')_{2p-1}$ is used or possible.

## The local Dunkl defect in this pencil

Let S act by $+1$ on E and $-1$ on the $\beta$ source. Let T act by $+1$ on the first three target rows and $-1$ on the last row. These are the source and target pair transpositions in the scaled coordinates. Let

$$
Q_G(u,\beta)=(0,0,0,Gu).
$$

The exact parity calculation gives

$$
\boxed{
(1-T)\mathcal A_\tau(1+S)=4\tau Q_G,\qquad
(1-T)\mathcal A_1(1+S)=4Q_G.}
\tag{14}
$$

Only the fourth row of (12), applied to the even source, contributes. In the original unscaled variables, the same calculation is

$$
(1-s_{xy})M_{h_\epsilon}(1+s_{xy})k
=4p\epsilon(z_x-z_y)Gu.
\tag{15}
$$

Multiplication by $c/(a_x-a_y)=1/(4p\epsilon)$ and then by the complement map gives exactly the pair summand

$$
\star\bigl((z_x-z_y)Gu\bigr)
\tag{16}
$$

of the actual Dunkl closure defect. Formula (14) therefore identifies the original local defect with the odd-from-even coefficient of the true pair pencil. The fused map alone has zero odd-from-even block, independently of whether Gu is zero.

This is a precise limitation on transferring a statement from the augmented limit: closure of its displayed leading source does not imply vanishing of (16). The missing term is the first coefficient in the independent pair-separation parameter, and its source corrections must be included.

## The first relative correction and its full recurrence

For an actual formal kernel section

$$
x(\tau)=(u(\tau),\beta(\tau))
=\sum_{n\ge0}\tau^n(u_n,\beta_n),
\qquad \mathcal A_\tau x(\tau)=0,
\tag{17}
$$

the first normal is the class of

$$
\mathcal A_1(u_0,\beta_0)
=\left(
Cu_0,\
-\frac{Cfu_0+(fC)u_0}{2},\
\frac{\mathcal K_C(u_0)}4,\
C\beta_0+Gu_0
\right)
\tag{18}
$$

modulo the full image of $\mathcal A_0$. The old-image correction is a simultaneous preimage for all four entries of (18); the fourth component cannot be tested independently.

The coefficient in (18) is explicit on the whole three-step source. If $c=4(p-1)/((p+1)^3(p+2))$, then $C=cL^2J$, $fC=2pcLJ$, and $f^2C=2p(p+1)cJ$. Hence

$$
\boxed{
\mathcal A_1(u,\beta)=
\left(
cL^2Ju,\
-\frac c2 LJ(Lf+2p)u,\
\frac c4 J\bigl(L^2f^2+2pLf+2p(p+1)\bigr)u,\
cL^2J\beta+Gu
\right).}
\tag{18a}
$$

Here J multiplies the following source expression; no product-derivation rule is used. On the primitive-string summands $P_p$, $LP_{p-1}$, and $L^2P_{p-2}$ of E, the source operator in parentheses in the third row has the nonzero eigenvalues $2p(p+1)$, $4p^2$, and $4p(2p+1)$, respectively. This specifies a useful triangular coefficient of the actual pencil; it does not discard the other three rows.

The exact odd-row recurrence is

$$
H_0\beta_0=0,\qquad
H_0\beta_{n+1}+C\beta_n+Gu_n=0
\quad(n\ge0).
\tag{19}
$$

In particular, every extendable local source satisfies the relative identity

$$
\boxed{
[Gu_n]=-[C\beta_n]
\quad\text{in}\quad
(T')_{2p-1}/H_0P_{p-1}(T').}
\tag{20}
$$

The right side contains the same lowest-string projected power J from (11). Formula (20) is an exact consequence of the correlated pair equations, not a claim that either side vanishes. It records the specific coefficient variation that a proposed elimination of the local defect must absorb. The first three recurrence rows remain part of the source constraint.

## Determinant relation and remaining scope

The saved [pair-rescaling determinant calculation](normal-recursion-termination.md#the-actual-augmented-determinant) applies to the invertible scalings above. Put

$$
\kappa_q=\frac1q\binom{3q}{q-1},\qquad q=p-1.
$$

For a fixed nonzero scalar $\gamma_p$, the actual Vandermonde identity gives

$$
\boxed{
\det\mathcal A_\tau(b)
=\gamma_p c_p\,\Delta(b)^{\kappa_q}
\prod_{\ell=1}^{3q}
\left(b_\ell^2-\frac{16\tau}{(p+1)^4}\right)^{\kappa_q}.}
\tag{21}
$$

Indeed the original Vandermonde is, up to a fixed sign, $2\epsilon\,\Delta(b)\prod_\ell(b_\ell^2-\epsilon^2)$; the source and target scaling contributes $\epsilon^{-\kappa_q}$; and $\epsilon^2=16\tau/(p+1)^4$. The constant $c_p$ is still the unknown critical determinant scalar. Thus the pencil is either identically singular or has the displayed determinant of degree $3q\kappa_q$. Formula (21) does not decide which alternative holds.

The scaling exponent can also be read directly from (10): the odd target has dimension $\binom{3q}{q-1}$ and the odd source has dimension $\mu_{3q}(q)$, so their difference is

$$
\binom{3q}{q-1}-\mu_{3q}(q)
=-\frac1{2q+1}\binom{3q}{q}
=-\kappa_q.
$$

The exact affine pencil, (14), and the simultaneous recurrence (18)–(20) are the local data supplied to the global Dunkl branch. They neither prove termwise vanishing of (16) nor the coupled sum over pairs. All pair sources must still be restrictions of the same global primitive kernel vector.

No finite model instance, numerical rank, independent coefficient replacement, RESULT edit, or commit was used.
