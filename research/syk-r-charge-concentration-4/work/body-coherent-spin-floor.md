# A uniform linear spin floor from the actual body quadratic

Date: 2026-11-15. Status: the complete same-auxiliary estimate and matched-kernel spin floor below have a uniform derivation, pending independent review. For each fixed body channel they hold for every sufficiently large auxiliary spin, with constants defined from its actual finite multiplication maps. They do not separate neighboring kernel spins or prove an invertible joint normal.

The [entry](../ENTRY.md) was reread in full. The accepted inputs are the complete body module, its invariant-quadratic isomorphism, and its nonnull linear-form-square Lefschetz isomorphism. The latter is retained in [the actual body transfer](repaired-star-transfer.md). The argument uses the complete source and target and does not enumerate physical parameters or compute numerical ranks.

The subsequent [uniform spin-window theorem](body-uniform-spin-window.md) removes the invariant-quadratic inverse from this estimate and gives explicit polynomial constants in $s+c$. The present argument remains a valid fixed-body proof and the source of the coherent product estimate used by that refinement.

## Actual finite body and its invertible symbol

Fix $M=M_{s,2c}$ with $s,c\ge0$, $s+c\ge1$, and put

$$
m=s+c,\qquad d=m-1,\qquad
\mathcal B=M_d,\qquad \mathcal B_+=M_{d+2},\qquad
b=s+2c-1.
$$

Both spaces are the complete Cartan quotients, including all multiplicities and degree boundaries. Choose compact Cartesian coefficient coordinates $x_1,x_2,x_3$, with $Q=\sum_i x_i^2$. The accepted invariant-quadratic theorem identifies the actual target with the source by multiplication by $Q$. Define the resulting finite operators

$$
R_{ij}=m_Q^{-1}m_{x_ix_j}\in\operatorname{End}(\mathcal B),
\qquad R_{ij}=R_{ji},\qquad \sum_iR_{ii}=I.
\tag{1}
$$

Equip $\mathcal B$ with any fixed positive compact-invariant Hermitian norm. This norm is used only for operator estimates; it does not replace the actual possibly indefinite Frobenius pairing. All its body spins are at most $b$: its free presentation has generator spin $c$ and polynomial degree $d$, and passage to the actual quotient cannot increase the maximum spin.

For real $n\in\mathbb S^2$, set

$$
a(n)=\sum_{i,j}n_i n_j R_{ij}
=m_Q^{-1}m_{(n\cdot x)^2}.
\tag{2}
$$

Every $n\cdot x$ is nonnull. The actual linear-form-square Lefschetz theorem therefore makes (2) invertible. Equivalently, a compact rotation carries it to a nonzero scalar multiple of the retained $y^2$ map. This statement concerns the full body map, not its leading symbol on a free presentation.

Compact covariance gives $a(gn)=\rho(g)a(n)\rho(g)^{-1}$. Consequently $\det a(n)=\delta\ne0$ is constant on the unit sphere. If $r=\dim\mathcal B$, the matrix polynomial

$$
e(n)=\delta^{-1}\operatorname{adj}a(n)
\tag{3}
$$

has degree at most $2(r-1)$ and satisfies $a(n)e(n)=e(n)a(n)=I$ on the entire sphere. No choice of local inverse or infinite series is needed.

Write these particular polynomial representatives as $a(n)=\sum_\alpha A_\alpha n^\alpha$ and $e(n)=\sum_\alpha E_\alpha n^\alpha$. Define finite constants

$$
C_e=\sum_\alpha\|E_\alpha\|,\qquad
L_a=\sum_\alpha |\alpha|\,\|A_\alpha\|,\qquad
L_e=\sum_\alpha |\alpha|\,\|E_\alpha\|,\qquad
C_R=\sum_{i,j}\|R_{ij}\|.
\tag{4}
$$

They depend only on the fixed actual body and its chosen norm, not on auxiliary spin $h$ or total spin $T$. In particular $C_e,C_R>0$.

## An elementary coherent product estimate

Let $U_h$ be compact spin $h$, with Hermitian angular momenta $J_i$. Use normalized coherent vectors $|n\rangle$ and normalized sphere measure. Their resolution of identity defines the unital positive map

$$
\mathsf T_h(f)=(2h+1)\int_{\mathbb S^2}
|n\rangle\langle n|\otimes f(n)\,d\sigma(n)
\tag{5}
$$

for matrix-valued polynomial symbols. The integral retains the entire body coefficient space. It is a compression $V^*M_fV$, where $V$ is the coherent-state isometry and $P=VV^*$ is its orthogonal range projection.

The first coherent moment is

$$
\mathsf T_h(n_i)=\frac{J_i}{h+1}.
\tag{6}
$$

For example, covariance reduces the coefficient to the north-pole integral with density $(2h+1)((1+n_3)/2)^{2h}$, whose first moment is $h/(h+1)$. The coordinate variances are positive and sum to

$$
\sum_i\bigl[\mathsf T_h(n_i^2)-\mathsf T_h(n_i)^2\bigr]
=I-\frac{h(h+1)}{(h+1)^2}I
=\frac1{h+1}I.
\tag{7}
$$

Since an individual variance is $V^*M_{n_i}(I-P)M_{n_i}V$, (7) implies

$$
\|[P,M_{n_i}]\|\le(h+1)^{-1/2}.
$$

For any matrix polynomial $f=\sum F_\alpha n^\alpha$, expand the commutator of each monomial one factor at a time. Coordinate multiplication is a contraction, and its scalar factors commute with the matrix coefficients. Hence

$$
\|[P,M_f]\|\le
\frac{L_f}{\sqrt{h+1}},
\qquad L_f=\sum_\alpha|\alpha|\,\|F_\alpha\|.
\tag{8}
$$

The two off-diagonal blocks in the compression product then give the exact estimate

$$
\begin{aligned}
\|\mathsf T_h(fg)-\mathsf T_h(f)\mathsf T_h(g)\|
&=\|V^*M_f(I-P)M_gV\|\\
&\le\boxed{\frac{L_fL_g}{h+1}}.
\end{aligned}
\tag{9}
$$

This derivation does not assume that the symbols are Hermitian, commute, or preserve the coherent subspace.

Apply (9) to (2)–(3). If

$$
h+1\ge2L_aL_e,
\tag{10}
$$

then $\mathsf T_h(a)\mathsf T_h(e)$ differs from the identity by norm at most $1/2$. It is invertible, and the square operator $\mathsf T_h(a)$ therefore satisfies

$$
\boxed{\sigma_{\min}(\mathsf T_h(a))\ge\frac1{2C_e}.}
\tag{11}
$$

Here $\|\mathsf T_h(e)\|\le\sup_n\|e(n)\|\le C_e$. This proves the quantitative inverse statement directly, without assuming that pointwise inversion commutes with finite compression.

## The complete same-auxiliary square

The exact second coherent moment is

$$
\mathsf T_h(n_i n_j)
=\frac{J_iJ_j+J_jJ_i+(h+1)\delta_{ij}I}
{(h+1)(2h+3)}.
\tag{12}
$$

Covariance and the trace determine the two tensor coefficients from the north-pole second moment $(2h^2+h+1)/((h+1)(2h+3))$, obtained from the same integral as (6). Substituting (1) into (12) gives the exact operator identity

$$
\boxed{
S_h:=\sum_{i,j}J_iJ_j\otimes R_{ij}
=\frac{(h+1)(2h+3)}2\mathsf T_h(a)
-\frac{h+1}2I.
}
\tag{13}
$$

It is the actual same-auxiliary product, normalized by $Q$, up to the harmless common net normalization. It is not the ordinary second compound.

Combining (11) and (13), for

$$
\boxed{h+1\ge2L_aL_e,\qquad h\ge2C_e,}
\tag{14}
$$

one obtains

$$
\begin{aligned}
\sigma_{\min}(S_h)
&\ge\frac{(h+1)(2h+3)}{4C_e}-\frac{h+1}2\\
&\ge\boxed{\frac{h(h+1)}{4C_e}}.
\end{aligned}
\tag{15}
$$

The estimate holds on all of $U_h\otimes\mathcal B$. In particular it includes every body multiplicity and does not select a next-kernel parameter constituent.

## Linear lower bound on every actual kernel spin

On the complete two-auxiliary source, the matched product normalized by $Q$ is a nonzero common multiple of

$$
K_h=\sum_{i,j}J_{A,i}J_{B,j}\otimes R_{ij}.
\tag{16}
$$

Let $X\ne0$ belong to its actual spin-$T$ kernel, either in the full tensor product or in the ordinary antisymmetric source. Write $D_j$ for body angular momentum and $J_{{\rm tot},j}=J_{A,j}+J_{B,j}+D_j$. The literal identity $J_{B,j}=J_{{\rm tot},j}-J_{A,j}-D_j$ gives

$$
S_{h,A}X=\sum_{i,j}J_{A,i}R_{ij}
(J_{{\rm tot},j}-D_j)X.
\tag{17}
$$

No body multiplier is commuted through $D_j$ in (17). In the chosen compact norms, $\|J_{A,i}\|\le h$, $\|J_{{\rm tot},j}X\|\le T\|X\|$, and $\|D_j\|\le b$. Thus (15) yields

$$
\frac{h(h+1)}{4C_e}\|X\|
\le h C_R(T+b)\|X\|.
$$

Consequently, throughout (14),

$$
\boxed{
T\ge\kappa_{s,c}(h+1)-b,
\qquad \kappa_{s,c}=\frac1{4C_eC_R}>0.
}
\tag{18}
$$

This is a linear spin floor for every constituent of the complete matched kernel at a fixed body channel. Its constants are defined entirely by actual finite body maps. Tensoring the full physical symplectic multiplicity back in preserves the statement. The constants can grow with $s,c$; (18) is not a uniform positive lower slope when those labels grow with $h$.

There is also an upper exclusion near the aligned-auxiliary endpoint. Set $A_j=J_{A,j}-J_{B,j}$ and $H=h(h+1)$. On the complete spin-$T$ source, auxiliary-pair spin is at least $\tau=\max(0,T-b)$. The identity

$$
\sum_jA_j^2=4H-(\mathbf J_A+\mathbf J_B)^2
$$

therefore gives $\sum_j\|A_jX\|^2\le[4H-\tau(\tau+1)]\|X\|^2$. Replacing $J_{B,j}$ by $J_{A,j}-A_j$ in (16), a kernel vector satisfies

$$
\|S_{h,A}X\|
\le hC_R\sqrt{4H-\tau(\tau+1)}\,\|X\|.
$$

Using (15) once more yields

$$
\boxed{\tau(\tau+1)\le4h(h+1)-\kappa_{s,c}^2(h+1)^2.}
\tag{18a}
$$

The right side is positive: $1\le C_eC_R$ follows from $a(n)e(n)=I$, so $\kappa_{s,c}\le1/4$. At fixed body, (18) and (18a) confine every actual kernel spin to a region separated linearly from both zero and $2h$. In particular any accumulation point of $T(T+1)/h(h+1)$ lies in $[\kappa_{s,c}^2,4-\kappa_{s,c}^2]$. This permits interior asymptotic estimates without introducing a spurious endpoint branch; it does not resolve splitting within that interval.

## Consequence for the label-two self-normal

Fix $s\ge1$ and $c=1$. The [complete label-two sign theorem](label-two-vector-telescope.md) and [actual sign-range theorem](label-two-normal-sign-range.md) show that every nonprimitive self-spin reduced normal is negative definite when

$$
T(T+1)>s(2h-s+1).
\tag{19}
$$

Put $\ell_h=\kappa_{s,1}(h+1)-(s+1)$. In addition to (14), impose

$$
\boxed{h>s+1,\qquad \ell_h>3,\qquad
\ell_h(\ell_h+1)>s(2h-s+1).}
\tag{20}
$$

For every fixed $s$, these explicit inequalities hold for all sufficiently large $h$. Equations (18)–(20) put every actual label-two kernel constituent in the definite self-normal range and exclude the exceptional spin three. Thus every self block can be repaired by the retained quadrupole theorem in that range. The canonical primitive boundary is excluded by $h>s+1$.

The same floor applies to scalar and higher-label bodies. For scalars it strengthens the earlier sublinear [Gaussian spin floor](scalar-gaussian-normal.md) at fixed depth. At higher labels it supplies a concrete high-spin region for the unevaluated one-site contractions.

None of these statements makes different kernel spins separated by more than two. A single actual quadrupole direction still acts on their entire coupled kernel, and the [abstract joint-normal obstruction](joint-quadrupole-obstruction.md) rules out inferring its invertibility from definite self blocks alone. The remaining targets are actual inter-spin control or a gap theorem, higher-label contraction signs, the full raw-kernel budget, and all-dimension RC.
