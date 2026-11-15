# The weighted normal repair vanishes at every positive body label

Date: 2026-11-15. Status: the projected Ward identity, repair cancellation, and reduced full self-normal below have complete uniform derivations, pending independent review. They extend the cancellation mechanism beyond depth zero while retaining every actual source, target, and inter-summand projection. They do not establish generic injection on every positive-depth channel.

Subsequent one-site evaluation: [label two](label-two-extremal-vector.md) now has explicit finite signed formulas and closed extremal coefficients, including [the exact canonical zero](label-two-canonical-vector-zero.md). The separate [scalar-body calculation](scalar-one-site-vector.md) evaluates every nonzero-spin scalar coefficient positively and yields [a definite self-normal range](scalar-normal-positive-range.md). Higher positive labels, the remaining restricted multiplicity forms, and joint inter-spin repair are still open.

The [entry](../ENTRY.md) was reread in full. The exact [Schur restriction and projected complement coefficient](body-schur-branching.md) supplies the new body operator. The invariant highest-spin projection is the one proved in [the formal normal](depth-zero-formal-normal.md); its operator proof uses only vector covariance and commuting body multipliers and therefore applies to the full body module below. No finite physical-parameter enumeration or numerical rank certificate is used.

## Actual module and normalized projected operator

Fix $s\ge0$, $c\ge1$, and $m=s+c$. Let $M=M_{s,2c}$ be the full $\operatorname{Sp}_4$ body representation with highest weight $(s+2c,s)$, or Dynkin label $(2c,s)$. Its critical, middle, and quadratic target degrees are $m-1,m,m+1$.

Write $\mathbf J_{\rm b}$ for flavor angular momentum and $\mathbf S$ for the actual commuting nilradical vector. Define

$$
\boxed{B=2\mathbf J_{\rm b}\cdot\mathbf S.}
\tag{1}
$$

It has body degree one and is a scalar under the flavor angular momentum. At depth zero it is $(c+1)D$, but that equality with the unprojected $\operatorname{GL}_4$ scalar transfer is not assumed for $s>0$.

Embed the body in the top symplectic harmonic summand of

$$
\mathbb S_{(s+2c,s)}(E\oplus W),
\qquad\dim E=\dim W=2,
$$

and let $P_s$ be its exact $\operatorname{Sp}_4$-equivariant projector. On the whole Schur module put

$$
D=W\cdot\partial_E,\qquad
\mathbf K_{\rm b}=\mathbf J_E-\mathbf J_W.
$$

The complement theorem gives the diagonal identity

$$
\boxed{B=(m+1)P_sDP_s.}
\tag{2}
$$

Define the actual projected degree-zero vector

$$
\boxed{\widehat K_i=(m+1)P_sK_{{\rm b},i}P_s.}
\tag{3}
$$

The nilradical $S_j$ lies in $\mathfrak{sp}_4$ and preserves every summand of the Schur restriction. Projecting the full oscillator identity therefore gives exactly

$$
\begin{aligned}
[\widehat K_i,S_j]
&=(m+1)P_s[K_{{\rm b},i},S_j]P_s\\
&=-\tfrac12\delta_{ij}(m+1)P_sDP_s.
\end{aligned}
$$

Consequently

$$
\boxed{[\widehat K_i,S_j]=-\tfrac12\delta_{ij}B.}
\tag{4}
$$

There is no omitted off-diagonal complement term in (4): the equality uses that $S_j$ commutes with the projector. In contrast, it does not assert any unprojected commutator relation between two complement operators. Such a relation would generally involve the other Schur summands and cannot be inferred by multiplying their diagonal blocks.

The invariant tensor bilinear form on the Schur realization makes distinct symplectic summands orthogonal, so $P_s^t=P_s$. Passing to the physical graded Frobenius convention changes the transpose sign of a degree-one body operator but leaves degree-zero transposes unchanged. Thus $P_s^t=P_s$ and $\widehat K_i^t=\widehat K_i$ remain exact. We use that physical convention below: $S_i^t=S_i$ while $J_{{\rm b},i}^t=-J_{{\rm b},i}$ and $J_{A,i}^t=-J_{A,i}$. No positive Hermitian pairing is substituted.

## The intrinsic Ward identity

Let the auxiliary space be $U=R_h$, and use its two slots $A,B$. Set

$$
\Omega_A=2\mathbf J_A\cdot\mathbf S,
\qquad
\Omega_B=2\mathbf J_B\cdot\mathbf S,
\qquad
K=\Omega_A\Omega_B,
$$

$$
\mathbf J=\mathbf J_A+\mathbf J_B+\mathbf J_{\rm b},
\qquad
U_A=\mathbf J_A\cdot\mathbf J,
\qquad
U_B=\mathbf J_B\cdot\mathbf J,
\qquad
O=\widehat{\mathbf K}\cdot\mathbf J.
\tag{5}
$$

The actual matched maps $\Omega_A,\Omega_B$ commute and are total-spin invariant. Equation (4) therefore proves the complete adjacent-level identity

$$
\boxed{[O,\Omega_A]=-U_AB.}
\tag{6}
$$

The left and right placements of $O$ retain their literal middle and critical levels. The projected operator in (3), including its diagonal trace correction, is used on each of those levels.

On the middle body, $O$ is invariant, is unchanged by auxiliary exchange $\tau$, and is skew-transpose:

$$
\boxed{O^t=-O,\qquad[O,\tau]=0.}
\tag{7}
$$

Indeed $\widehat{\mathbf K}^t=\widehat{\mathbf K}$, $\mathbf J^t=-\mathbf J$, and $\sum_i[J_i,\widehat K_i]=0$. The last equality is the scalar contraction of the vector covariance relation.

Two further operator facts used below are exact. First,

$$
[B,S_j]=2\sum_i[J_{{\rm b},i},S_j]S_i=0,
$$

because the $S_i$ commute and the vector commutator is antisymmetric. Second $B$ is a flavor scalar. It follows that

$$
[B,\Omega_A]=[B,\Omega_B]=[B,U_A]=[B,U_B]=0.
\tag{8}
$$

In the physical Frobenius convention, the individual signs between the appropriate complementary degrees are

$$
\boxed{\Omega_A^t=-\Omega_A,\qquad
\Omega_B^t=-\Omega_B,\qquad
U_A^t=U_A,\qquad B^t=-B.}
\tag{8a}
$$

For example $B^t=-2\sum_iS_iJ_{{\rm b},i}=-B$, since the contracted commutator vanishes. The product of the two commuting skew-transpose factors $\Omega_B,B$ is self-transpose; neither factor individually is self-transpose in this convention.

## Cancellation on the entire actual compound kernel

Let

$$
\mathcal K=\ker\left(
K:\Lambda^2U\otimes M_{m-1}
\longrightarrow\Lambda^2U^*\otimes M_{m+1}
\right).
$$

For $X\in\mathcal K$, put $y_X=\Omega_BX$. Thus

$$
\Omega_Ay_X=0,
\qquad
\Omega_AX=-\tau y_X.
\tag{9}
$$

The second identity uses the actual auxiliary antisymmetry of $X$, not an imposed symmetry on its next-kernel parameter.

Define the complete repair bilinear form by

$$
\mathcal R(X,Z)=\langle y_X,U_ABZ\rangle_0,
\qquad X,Z\in\mathcal K.
\tag{10}
$$

The middle pairing is the fixed full Frobenius pairing. Moving the first factor to the other slot gives

$$
\mathcal R(X,Z)
=-\langle X,\Omega_BU_ABZ\rangle_{-,+}.
$$

The operators $\Omega_B,U_A,B$ commute pairwise, and (8a) makes their product self-transpose. The actual complementary-degree pairing is symmetric. The common minus sign therefore does not affect symmetry, and consequently

$$
\mathcal R(X,Z)=\mathcal R(Z,X).
\tag{11}
$$

On the other hand, apply (6) in (10). The term containing $\Omega_AOZ$ pairs to zero because $\Omega_Ay_X=0$. Using (9), the remaining term is

$$
\mathcal R(X,Z)
=-\langle y_X,O\Omega_AZ\rangle_0
=\langle y_X,O\tau y_Z\rangle_0.
$$

Equation (7) makes $O\tau$ skew-transpose, so

$$
\mathcal R(X,Z)=-\mathcal R(Z,X).
\tag{12}
$$

Combining (11) and (12) proves the full cancellation theorem

$$
\boxed{
\langle\Omega_BX,U_ABZ\rangle_0=0
\quad\text{for all }X,Z\in\mathcal K.
}
\tag{13}
$$

It includes every total spin and every multiplicity of the actual kernel. There is no multiplicity-free parameter assumption. The same proof applies to a fixed symmetric auxiliary exchange sector; only the antisymmetric sector is required here. It does not replace the actual kernel by all of the next first-factor kernel.

## The exact remaining normal form

Define

$$
V=2\mathbf S\cdot\mathbf J=\Omega_A+\Omega_B+B,
\qquad
W=U_A\Omega_B+U_B\Omega_A.
$$

For total spin $T\ge1$, the universal same-spin projection of the actual axial derivative is

$$
K'_{\rm ax,T}
=\frac{2K+\{V,W\}/(T+1)}{2T+3}.
\tag{14}
$$

The proof of the retained highest-spin formula uses only the commuting vectors $\mathbf J_A,\mathbf S$, their covariance, and the total spin. It therefore gives (14) without a depth-zero body specialization.

Use the actual crossed-normal cokernel row $\ell_X(Z)=\langle\tau X,Z\rangle_{-,+}$ from [the normal-lift theorem](depth-zero-crossed-normal.md). The transpose sign and (9) give $\ell_X\Omega_B=\langle y_X,-\rangle_0$ exactly. Equations (8) give $[V,W]=[K,U_A+U_B]$. Pairing (14) with this actual row removes the old-product terms and replaces the anticommutator by twice $VW$. Expanding $VW$ and retaining only terms that can pair nontrivially gives two auxiliary-exchanged copies of

$$
\langle y_X,U_Ay_Z\rangle_0
+\langle y_X,U_ABZ\rangle_0.
$$

The second term vanishes by (13), and the two first terms agree by the actual source antisymmetry. Hence the complete self-spin axial normal is

$$
\boxed{
\langle\tau X,K'_{\rm ax,T}Z\rangle_{-,+}
=\frac{4}{(T+1)(2T+3)}
\langle\Omega_BX,U_A\Omega_BZ\rangle_0
}
\tag{15}
$$

for $X,Z$ in the spin-$T$ kernel isotypic component. The bilinear identity includes the full kernel-to-cokernel test under the fixed nondegenerate source-target pairing. If the row is instead written with $X$ in place of $\tau X=-X$, the right side changes sign; no rank conclusion depends on that equivalent choice.

The scalar part of a relative deformation has zero normal, while the traceless direction $G_0=\operatorname{diag}(-1,-1,2)$ multiplies (15) by three. Thus (15) gives the entire reduced self-normal multiplicity matrix through a one-site vector compression, rather than through a critical inverse and a separate weighted repair.

For $s=0$, the one-site parameter is a single $R_h$ and the explicit vector contraction reduces (15) to the already completed [depth-zero coefficient](depth-zero-all-label-injection.md). For $s>0$, the whole next first-factor parameter and its embedding must still be retained; replacing that parameter by a single $R_h$ would change the right side of (15).

## The complete one-site parameter is multiplicity free

In the physical range $h\ge\max\{2,s+2c-1\}$ covered by the accepted full first-factor theorem, the critical map is injective in this positive-label symplectic type and the next map is surjective. Let $N$ denote the entire next first-factor kernel in one auxiliary slot.

The [complete body character](../../syk-r-charge-concentration-3/work/spin-body-decomposition.md) evaluates its character without constructing a new embedding. Use $\chi_n(z)=z^n+z^{n-2}+\cdots+z^{-n}$, and let $S_d$ be the degree-$d$ symmetric power of the flavor spin-one representation. Since

$$
\operatorname{ch}S_d-\operatorname{ch}S_{d-1}=\chi_d(z^2),
$$

the exact middle-minus-critical body character is

$$
\begin{aligned}
\operatorname{ch}M_m-\operatorname{ch}M_{m-1}
&=\chi_{s+c}(z^2)\chi_{2c}(z)
-\chi_{c-1}(z^2)\chi_{2s+2c+2}(z)\\
&=\chi_s(z^2).
\end{aligned}
\tag{16}
$$

The last identity is an exact Laurent-polynomial cancellation: substitute $\chi_n(z)=(z^{n+1}-z^{-n-1})/(z-z^{-1})$ on the first line; its numerator reduces to $(z-z^{-1})(z^{2s+2}-z^{-2s-2})$. No relation dependency is omitted, since the next relation-dependency degree is above the middle degree.

The middle-to-target map is surjective, and the target character equals the critical character by full body duality. Thus

$$
\operatorname{ch}N=\chi_{2h}(z)\chi_s(z^2)
=\sum_{a=0}^{s}\chi_{2h+2s-4a}(z),
$$

where the second identity is the elementary telescoping character identity valid for $h\ge s$. Consequently the complete actual next kernel has the uniform character

$$
\boxed{N\cong\bigoplus_{a=0}^{s}R_{j_a},
\qquad j_a=h+s-2a.}
\tag{17}
$$

It is independent of the positive body label $c$, and its dimension is $(2h+1)(s+1)$. Formula (17) identifies the complete representation, not an arbitrary embedding in the body. The actual inclusion is retained in the next calculation.

Choose any fixed invariant nondegenerate form on the parameter representation in (17), with its summands orthogonal, and let $Y:N\hookrightarrow R_h\otimes M_m$ be the actual full inclusion in chosen equivariant coordinates. Put $Q=Y^t$ using the retained middle Frobenius pairing. The one-site vector compression

$$
QJ_{A,i}Y
$$

is a rank-one tensor operator under parameter angular momentum. Different spins $j_a$ differ by at least two, so the rank-one selection rule removes every off-diagonal block. Each spin is positive because $j_a\ge h-s\ge2c-1\ge1$. Multiplicity one for the vector inside $\operatorname{End}(R_{j_a})$ therefore gives exact scalars $\gamma_a$ such that

$$
\boxed{QJ_{A,i}Y\big|_{R_{j_a}}=\gamma_aJ_i^{(j_a)}.}
\tag{18}
$$

The scalars use the actual embedded next kernel; neither their nonvanishing nor a common sign is asserted here. Their normalizations change with the chosen invariant parameter coordinates, while the resulting restricted normal form does not.

Now tensor with the external $R_h$ and fix total spin $T$. There is one parameter multiplicity line for each $a$ with $|h-j_a|\le T\le h+j_a$. On that line,

$$
\mathbf J_{\rm par}\cdot\mathbf J
=\frac{T(T+1)+j_a(j_a+1)-h(h+1)}2.
$$

Thus the right side of (15), before restriction to the actual source image, is the diagonal multiplicity form with entries

$$
\boxed{
g_a(T)=\frac{\gamma_a}{2}
\left[T(T+1)+j_a(j_a+1)-h(h+1)\right].
}
\tag{19}
$$

The actual compound kernel maps into this parameter space by $X\mapsto\Omega_BX$ and the full inverse of the inclusion $Y$ on its image. Equation (15) is the restriction, by congruence, of the diagonal form (19) to that actual parameter subspace. The subspace retains the crossed image condition and the unique antisymmetric critical lift; it is not a freely chosen coordinate subspace.

## Remaining obligation

The Schur extension supplies an intrinsic projected Ward operator on every positive body label. Its off-diagonal complement maps have not been assumed to vanish; only the exact diagonal projection of a commutator with a summand-preserving generator is used. No induction that silently identifies different body summands is required for (13).

The remaining object is the restriction of the actual bilinear form

$$
(X,Z)\longmapsto
\langle\Omega_BX,\mathbf J_A\cdot\mathbf J\,\Omega_BZ\rangle_0
$$

to the complete matched compound kernel. Equations (17)–(19) reduce its ambient multiplicity form to explicit spin factors times the one-site scalars $\gamma_a$. Its restriction can still be a matrix at fixed total spin. Its nondegeneracy is not implied by the depth-zero scalar, the existence of a projected complement, or positivity of a different compact metric. General spin-two couplings between distinct kernel spins also remain unless a suitable gap or a complete joint calculation removes them.

Accordingly (13)–(15) close the weighted-repair part of the general positive-label normal problem, but supply no new full positive-depth injection claim in this note. Evaluation of the one-site scalars in (18) and control of the actual antisymmetric image intersection in the diagonal form (19) are the next targets.
