# Generic injection on the adjacent primitive body channel

Date: 2026-10-28. Status: the complete adjacent-channel determinant mechanism below is proved for every $h\ge2$. Independent review pending. Together with the previously proved bare-channel open, it places the whole remaining raw source in the ideal generated jointly by $B_+,B_0,B_-$ for $h\ge3$. It does not eliminate that source.

The unit [entry](../ENTRY.md) was reread in this exploration pass. The input is the actual standard-channel normalization from [the primitive normal quotient](pfaffian-normal-primitive-quotient.md) and the full Sp(E)-Sp4 body decomposition. No finite parameter instance is used.

## The actual symmetric-standard body module

Put $q=2h+1$, $r=h+1$, and $U=\operatorname{Sym}^{2h}\mathbb C^2$. The adjacent primitive source has Sp(E) type

$$
\mathcal V_{\rm adj}=V_{\operatorname{Sp}(E)}(2^{h-1},1^2).
$$

Its complete multiplicity module is $V_{(2,0)}^{\operatorname{Sp}_4}=\operatorname{Sym}^2(\mathbb C^4)$. Its bottom and top are both $\operatorname{Sym}^2H$, in physical body degrees $2h$ and $2h+4$.

Write the abstract standard Sp4 module as $H_-\oplus H_+$, with the actual body forms mapping $H_-$ to $H_+$ and killing $H_+$. On its symmetric square they act by the usual sum on the two factors. This uses the actual multiplicity representation, not the product of two physically shifted standard-channel spaces.

Take the same axial relative spin matrix as in the bare-channel theorem. After the fixed H basis exchange from the standard-channel proof, its first-order map is

$$
L_t=
tJ_z\otimes\sigma_z+J_+\otimes\sigma_-+J_-\otimes\sigma_+:
U\otimes H_-\longrightarrow U\otimes H_+.
\tag{1}
$$

Here $J_z e_m=me_m$, $-h\le m\le h$, and
$J_+e_m=c_m e_{m+1}$ with

$$
c_m^2=h(h+1)-m(m+1).
$$

The parameter t is the actual relative coefficient multiplying the mixed body form, with the other two coefficients fixed.

Use the Cauchy decomposition

$$
\Lambda^2(U\otimes H)
=
\underbrace{\Lambda^2U\otimes\operatorname{Sym}^2H}_{\mathcal A}
\oplus
\underbrace{\operatorname{Sym}^2U\otimes\Lambda^2H}_{\mathcal B}.
\tag{2}
$$

Because two body raising maps on the same standard factor compose to zero, the ordinary compound on the adjacent module is

$$
\boxed{T_{\rm adj}(t)=2\,P_{\mathcal A}\Lambda^2L_t|_{\mathcal A},}
\tag{3}
$$

up to the common fixed nonzero normalization of the symmetric-square identification. Indeed the two surviving products act once on each standard factor; their sum is twice the Cauchy $\mathcal A$ block. Every entry is formed from the same actual three body maps.

## The complementary inverse block

If L is invertible, the kernel of the $\mathcal A\mathcal A$ block of $\Lambda^2L$ is isomorphic to the kernel of the $\mathcal B\mathcal B$ block of $\Lambda^2L^{-1}$. The explicit map sends $a\in\mathcal A$ with $P_{\mathcal A}\Lambda^2L(a)=0$ to $\Lambda^2L(a)\in\mathcal B$. Its inverse is $\Lambda^2L^{-1}$, whose $\mathcal B$ component is zero on precisely that kernel. This keeps the actual complementary block.

Set

$$
H=h(h+1),\qquad D_m=H+(t^2-1)m(m+1).
$$

On the pair $e_m\otimes\uparrow,e_{m+1}\otimes\downarrow$, $-h\le m<h$, equation (1) and its inverse are

$$
\begin{pmatrix}tm&c_m\\c_m&-t(m+1)\end{pmatrix},
\qquad
\frac1{D_m}
\begin{pmatrix}t(m+1)&c_m\\c_m&-tm\end{pmatrix}.
\tag{4}
$$

The two boundary lines have eigenvalue th. All $D_m$ in (4) are positive for real $t\ne0$, so $L_t$ is invertible there.

Write its inverse in H block form

$$
L_t^{-1}=\begin{pmatrix}U_t&B_t\\C_t&V_t\end{pmatrix},
\tag{5}
$$

where $U_t,V_t$ are diagonal with

$$
u_m=\frac{t(m+1)}{D_m},\qquad
v_m=-\frac{t(m-1)}{D_{m-1}},
\tag{6}
$$

and

$$
B_t e_{m+1}=b_m e_m,\qquad
C_t e_m=b_m e_{m+1},\qquad
b_m=\frac{c_m}{D_m}.
\tag{7}
$$

The endpoint formulas in (6) remain valid by setting $D_h=D_{-h-1}=Ht^2$; missing $b_m$ values are zero.

Twice the complementary Cauchy block is the actual operator

$$
\boxed{
S_t=
\left(U_t\otimes V_t+V_t\otimes U_t
-B_t\otimes C_t-C_t\otimes B_t\right)
\big|_{\operatorname{Sym}^2U}.}
\tag{8}
$$

Therefore it suffices to prove that $S_t$ has a nonzero determinant as a rational function of t.

## The complete weight decomposition

The total weight $M=m+n$ is preserved. Use the normalized symmetric basis $e_m\odot e_n$, $m\le n$, of each block. Equation (8) is tridiagonal. Its ordinary diagonal contribution is
$u_mv_n+v_mu_n$.
When $n=m+1$, the exchange term additionally subtracts $b_m^2$. Neighboring pairs $(m,n)$ and $(m+1,n-1)$ have coefficient $-b_mb_{n-1}$, with the usual factor $\sqrt2$ when the latter pair is diagonal.

The exact identities

$$
u_{-m}=v_m,\qquad b_{-m-1}=b_m
$$

identify the blocks of weights M and $-M$. It remains to consider every $M\ge0$.

All asymptotics below are for $t\to+\infty$ with h and the symbolic weight indices fixed. They prove nonzero leading coefficients uniformly; they are not finite rank tests.

## Weight at least three

First suppose $3\le M\le h$. After multiplying the block by $t^2$, every pair outside

$$
(-1,M+1),\qquad(0,M),\qquad(1,M-1)
\tag{9}
$$

has a nonzero diagonal limit and zero off-diagonal limit. The left pair is absent when $M=h$.

The three displayed diagonal limits are

$$
d_L=\frac1{M+1},\qquad
d_0=\frac2{M^2(M^2-1)},\qquad
d_R=-\frac1{M-1}.
\tag{10}
$$

The squared adjacent limits are

$$
a_L^2=\frac{H-M(M+1)}{HM^2(M+1)^2},
\qquad
a_R^2=\frac{H-M(M-1)}{HM^2(M-1)^2}.
\tag{11}
$$

Eliminating the two nonzero outer diagonal entries leaves

$$
\boxed{
d_0-\frac{a_L^2}{d_L}-\frac{a_R^2}{d_R}
=\frac4{M^2(M^2-1)}\ne0.}
\tag{12}
$$

At $M=h$, the absent left contribution has numerator $H-h(h+1)=0$, so the same formula applies. Thus every block in this range has a nonzero leading determinant.

For $M>h$, no zero-weight auxiliary factor occurs. All pairs have positive indices. Their diagonal limits are nonzero: they are $-2/(mn)$ except for a pair containing 1, whose limit is $-1/n$. Every off-diagonal limit is zero. Thus all these blocks are also nonsingular for generic t.

## Weight one and two

At $M=1$, only $(-1,2)$ and $(0,1)$ interact in the scaled limit. The latter's exchange term must be retained. Its exact diagonal is

$$
\frac{2t^2}{HD_1}-\frac1H
=\frac{2-H}{HD_1}.
$$

The two diagonal limits are $1/2$ and $-(H-2)/(2H)$, with squared off-diagonal limit $(H-2)/(4H)$. The resulting Schur scalar is

$$
\boxed{-\frac{H-2}{H}\ne0\qquad(h\ge2).}
\tag{13}
$$

Every other pair contributes a nonzero diagonal limit.

At $M=2$, the diagonal pair $(1,1)$ has zero diagonal identically. Its coupling to $(0,2)$ has squared scaled limit

$$
\boxed{\frac{H-2}{2H}>0.}
\tag{14}
$$

The optional pair $(-1,3)$ has a nonzero diagonal limit and may first be eliminated. The remaining two-by-two determinant is minus (14), independently of the adjusted $(0,2)$ diagonal. All other pairs again have nonzero diagonal limits. This treats the full weight-two block, including its boundary when the left pair is absent.

## Weight zero and the first exact cancellation

The pair $(0,0)$ has diagonal $2t^2/H^2$ and is coupled to $(-1,1)$ by $-\sqrt2/H$. Eliminate this nonzero entry exactly.

Before this elimination the $(-1,1)$ diagonal is $4t^2/D_1^2$. Its corrected value is

$$
\boxed{
\frac{4t^2}{D_1^2}-\frac1{t^2}
=
-\frac{(H-2)(4t^2+H-2)}{t^2D_1^2}
=-(H-2)t^{-4}+O(t^{-6}).}
\tag{15}
$$

The leading $t^{-2}$ terms cancel, so they cannot serve as a rank certificate. Equation (15) retains the next actual coefficient.

For every remaining pair $(-k,k)$ with $k\ge2$, the diagonal is
$u_k^2+v_k^2=2/(k^2t^2)+O(t^{-4})$.
All neighbor couplings are $O(t^{-4})$. Eliminating that nonsingular remaining block changes (15) only by $O(t^{-6})$. Since $H-2\ne0$ for $h\ge2$, the corrected weight-zero determinant is nonzero.

This completes every weight block, including all exceptional cancellations and all endpoint indices.

## The generic adjacent determinant

Equations (8)–(15) prove $\det S_t\not\equiv0$ for every $h\ge2$. The inverse-block equivalence and (3) therefore give

$$
\boxed{
\Lambda^2\Omega_t:
\Lambda^2U\otimes
\bigl(\mathcal V_{\rm adj}\otimes\operatorname{Sym}^2H\bigr)_{\rm bottom}
\longrightarrow
\Lambda^2U^*\otimes
\bigl(\mathcal V_{\rm adj}\otimes\operatorname{Sym}^2H\bigr)_{\rm top}
\text{ is injective for generic }t.}
\tag{16}
$$

The complete Sp(E) multiplicity is retained. Its determinant is a power of the nonzero multiplicity determinant proved above.

This is a genuine actual axial witness. Hence the same adjacent-channel determinant is nonzero on a nonempty open of the full framed-net parameter space. It can be intersected with the previously retained scalar, body, and eta opens. No conclusion is asserted for every axial parameter or every net.

## The full primitive quotient is absent

Put $\mathcal L=\operatorname{span}(B_+,B_0,B_-)$, the full three-dimensional body-form space. At physical body degree $2h=q-1$, the quotient by its generated ideal has precisely the two bottom types

$$
(2^h),\qquad(2^{h-1},1^2).
\tag{17}
$$

Indeed each full Sp4 body module is generated from its bottom, and solving
$2a+b=2h$ with $a+b\le h+1$ gives exactly these two labels.

The bare type in (17) is already proved injective on a nonempty axial/net open for $h\ge3$ in [the bare anisotropy theorem](spin-compound-anisotropy.md). Combining it with (16), on a common nonempty open, proves the actual whole-source inclusion

$$
\boxed{
\ker\!\left[
\Lambda^2\Omega:
\Lambda^2U\otimes\Lambda^{q-1}Z
\to\Lambda^2U^*\otimes\Lambda^{q+3}Z
\right]
\subseteq
\Lambda^2U\otimes
\mathcal L\,\Lambda^{q-3}Z,\qquad h\ge3.}
\tag{18}
$$

Explicitly, the right-hand body space is

$$
B_+\Lambda^{q-3}Z+B_0\Lambda^{q-3}Z+B_-\Lambda^{q-3}Z.
$$

It is not the image of one fixed scalar Lefschetz form. The inclusion is literal on the full raw kernel and uses the actual Sp(E) decomposition; it is not a chosen splitting of the conductor quotient. In particular it is compatible with the canonical source $P\wedge U$: the homogeneous Pfaffian coordinates satisfy the exact Euler identity

$$
P_i(B)=\frac1h\sum_{s\in\{+,0,-\}}B_s\,(\partial_sP_i)(B).
$$

No common linear factor of the Pfaffian coordinates is asserted. The ideal notation agrees with $\operatorname{Ann}(P_r)=(\mathcal L)$ in the all-dimension spin bridge.

Consequently the [raw standard-channel normal test](pfaffian-normal-primitive-quotient.md), whose blind source is exactly the summed image $\Lambda^2U\otimes(B_+\Lambda^{q-3}Z+B_0\Lambda^{q-3}Z+B_-\Lambda^{q-3}Z)$, is blind on the entire remaining raw second-compound kernel in that range. This limits that specific normal test. It does not make every off-ternary normal coefficient vanish and does not eliminate the retained ideal-multiple source.

The generic adjacent-channel theorem (16) also holds at $h=2$, but the bare-channel combination (18) is not claimed there.

No finite physical instance, numerical rank calculation, independent re-review, RESULT edit, or commit was used.
