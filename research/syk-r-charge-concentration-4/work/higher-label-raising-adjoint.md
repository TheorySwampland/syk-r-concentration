# The exact raising adjoint and its cutoff correction

Date: 2026-11-15. Status: the complete helicity raising matrix, its signed adjoint, and the single-band cutoff reconstruction below are proved uniformly. The unrestricted adjoint has a nonzero second off-diagonal, ruling out a scalar operator telescope on the whole helicity space. This does not rule out cancellation on the actual source or a scalar formula for its contraction. Independent review is pending.

The [entry](../ENTRY.md) was read in full on resumption. The actual source recurrence is [the spherical raising formula](higher-label-spherical-source.md); the complete inverse weights are [the spherical body spectrum](body-spherical-pairing.md). No finite physical-parameter enumeration or numerical rank calculation is used.

## Multiplication-covariant rank raising

Fix $s\ge0$ and consider the step from generator rank $c$ to $c+1$. Put

$$
m=s+c,\qquad \rho=m+2,\qquad H=h(h+1).
$$

Let $\mathbf L=-i\omega\times\nabla_S$ be componentwise orbital angular momentum and set $\mathbf T=\mathbf J_A+\mathbf L$. The matched Pfaffian vector obeys

$$
(\mathbf J_A+\mathbf L)P_h=0.
$$

For the full untruncated source $v_c=P_hZ_c$, where $Z_c$ is the Fischer-converted rank-$c$ source, the retained source recurrence therefore gives

$$
\boxed{
v_{c+1}=\mathcal R_c v_c,
\qquad
\mathcal R_c=\operatorname{STF}_{c+1}
\left[-2i\rho\,\omega\times\mathbf T
+\omega\otimes\bigl(H-\rho(\rho+1)-\mathbf T^2\bigr)\right].
}
\tag{1}
$$

Indeed $P_h\nabla_SZ_c=-i\omega\times\mathbf T(P_hZ_c)$ and $P_h\Delta_SZ_c=-\mathbf T^2(P_hZ_c)$. Every factor in (1) has the displayed order. In particular the Laplacian/Casimir acts before multiplication by $\omega$.

Let $\mathcal Q=\mathbf J_A\cdot\omega$ be pointwise auxiliary helicity. The operator $\mathbf T$ rotates the auxiliary vector and the sphere point together, so $[T_i,\mathcal Q]=0$. Hence

$$
\boxed{\mathcal Q\mathcal R_c=\mathcal R_c\mathcal Q.}
\tag{2}
$$

The full actual sources have helicity zero by the Pfaffian identity. Their finite orbital cutoffs need not have helicity zero, and this distinction remains below.

## Complete helicity matrix

Fix total spin $j$ for $\mathbf T+\mathbf J_c$ and auxiliary helicity $\alpha$, $-h\le\alpha\le h$. Use normalized tensor spherical harmonics whose generator helicity along $\omega$ is $\mu$. The allowed indices satisfy

$$
-c\le\mu\le c,\qquad |\alpha+\mu|\le j.
$$

Choose the standard real Clebsch–Gordan phases with the highest-coupling coefficients positive. The corresponding output indices run from $-c-1$ to $c+1$ with the same total-helicity admissibility. Write

$$
J=j(j+1),\qquad N_c=(c+1)(2c+1),
$$

$$
a_\mu=\sqrt{\frac{(c+1)^2-\mu^2}{N_c}},
\qquad
q_\mu=\sqrt{(j-\alpha-\mu)(j+\alpha+\mu+1)}.
$$

In this orthonormal multiplicity basis, (1) is the rectangular tridiagonal matrix with entries

$$
\boxed{
\begin{aligned}
D_\mu:=(\mathcal R_c)_{\mu,\mu}
={}&a_\mu\left[H-J-c(c+1)-\rho(\rho+2c+1)
+2\mu(\alpha+\mu)\right],\\
U_\mu:=(\mathcal R_c)_{\mu+1,\mu}
={}&\sqrt{\frac{(c+\mu+1)(c+\mu+2)}{N_c}}
(\rho+c-\mu)q_\mu,\\
L_\mu:=(\mathcal R_c)_{\mu-1,\mu}
={}&\sqrt{\frac{(c-\mu+1)(c-\mu+2)}{N_c}}
(\rho+c+\mu)q_{\mu-1}.
\end{aligned}}
\tag{3}
$$

An inadmissible input or output entry is zero. The formulas include the new output helicities:

$$
(\mathcal R_c)_{c+1,c}=\sqrt2\rho q_c,
\qquad
(\mathcal R_c)_{-c-1,-c}=\sqrt2\rho q_{-c-1}.
\tag{4}
$$

Thus they are not obtained by continuing only the old helicity interval.

Here is a derivation of all entries. At the north pole, total angular momentum on an equivariant spin-$j$ field acts by its parameter spin matrix, while generator angular momentum acts on the fiber. Therefore $\mathbf T=\mathbf J_{\rm tot}-\mathbf J_c$ has

$$
(\mathbf T^2)_{\mu,\mu}
=J+c(c+1)-2\mu(\alpha+\mu),
$$

$$
(\mathbf T^2)_{\mu+1,\mu}
=-\sqrt{(c-\mu)(c+\mu+1)}\,q_\mu.
\tag{5}
$$

The radial STF map has coefficient $a_\mu$. Its two tangential Clebsch–Gordan coefficients are

$$
\sqrt{\frac{(c+\mu+1)(c+\mu+2)}{2N_c}},
\qquad
\sqrt{\frac{(c-\mu+1)(c-\mu+2)}{2N_c}}.
$$

The term $-2i\rho\omega\times\mathbf T$ contributes diagonal $-2\rho c a_\mu$ and off-diagonal coefficients equal to $\sqrt2\rho$ times the displayed tangential Clebsch–Gordan coefficient, multiplied by $q_\mu$ or $q_{\mu-1}$. Combining them with the radial contribution from (5) gives (3). Equivalently, the upper contribution factors by

$$
a_{\mu+1}\sqrt{(c-\mu)(c+\mu+1)}
=(c-\mu)\sqrt{\frac{(c+\mu+1)(c+\mu+2)}{N_c}},
$$

and the lower one by the analogous identity with $c+\mu$. These retain the exact STF tensor norm, not an independently rescaled generator basis.

## The signed adjoint does not collapse on the full space

Let $\nu_{c,\mu}=\lambda_\mu(s,c)^{-1}$ and $\nu'_{\mu}=\nu_{c+1,\mu}$. Set

$$
K_c=(2m+4)(2m+3)(m+c+3)(m+c+2).
$$

Cancellation of the exact factorial weights gives

$$
\boxed{
\frac{\nu'_\mu}{\nu_{c,\mu}}
=\frac{\rho^2-\mu^2}{K_c},
\qquad
\frac{\nu'_{\mu+1}}{\nu_{c,\mu}}
=-\frac{(\rho+\mu)(\rho+\mu+1)}{K_c},
\qquad
\frac{\nu'_{\mu-1}}{\nu_{c,\mu}}
=-\frac{(\rho-\mu)(\rho-\mu+1)}{K_c}.
}
\tag{6}
$$

The last two formulas include the new endpoint weights whenever their old input index is admissible.

On the complete fixed-$(\alpha,j)$ helicity block, define the actual signed adjoint composition

$$
B_c=\mathcal R_c^{\dagger}
\operatorname{diag}(\nu'_{\mu})\mathcal R_c,
$$

where $\dagger$ is the ordinary compact adjoint of the normalized field coefficients. The signs remain in the displayed diagonal matrix. Its full bandwidth-two coefficients are

$$
\boxed{
\begin{aligned}
(B_c)_{\mu,\mu}
&=\nu'_{\mu-1}L_\mu^2+\nu'_\mu D_\mu^2
+\nu'_{\mu+1}U_\mu^2,\\
(B_c)_{\mu+1,\mu}
&=\nu'_\mu L_{\mu+1}D_\mu
+\nu'_{\mu+1}D_{\mu+1}U_\mu,\\
(B_c)_{\mu+2,\mu}
&=\nu'_{\mu+1}L_{\mu+2}U_\mu.
\end{aligned}}
\tag{7}
$$

The transpose entries agree. The second off-diagonal in (7) has one common intermediate helicity, so no other term can cancel it.

For example, throughout the symbolic range $\alpha=0$, $j\ge2c+1$, and $-c\le\mu\le c-2$, all factors of $L_{\mu+2}U_\mu$ are strictly positive and $\nu'_{\mu+1}\ne0$. Therefore

$$
\boxed{(B_c)_{\mu+2,\mu}\ne0.}
\tag{8}
$$

This is a uniform nonzero band, not a finite instance. It proves that $\mathcal R_c^\dagger W_{s,c+1}^{-1}\mathcal R_c$ is not a scalar multiple of $W_{s,c}^{-1}$ on the full helicity block, even at auxiliary helicity zero. The actual source occupies a particular vector in that multiplicity space, and its cutoff changes the form further. Thus (8) does not disprove a scalar recurrence for the actual contractions.

## The exact omitted-band recurrence

Let $\Pi_m$ denote componentwise orbital cutoff onto degrees $m,m-2,\ldots$, and let $\pi_{m+2}^{\rm orb}$ denote the single orbital band $m+2$. The operator (1) changes orbital degree by exactly $\pm1$: $\mathbf T$ preserves orbital degree, and multiplication by $\omega$ changes its parity by one. Consequently the actual truncated output satisfies

$$
\boxed{
u_{c+1}=\Pi_{m+1}\mathcal R_c u_c
+\Pi_{m+1}\mathcal R_c\pi_{m+2}^{\rm orb}v_c,
\qquad u_c=\Pi_mv_c.
}
\tag{9}
$$

Every more distant omitted orbital band is killed by the next cutoff. The second term in (9) is an actual source contribution and cannot be discarded merely because the lower source has already been projected.

It can, however, be reconstructed exactly from the retained top band for the actual source. Fix a spin $t$ for $\mathbf T=\mathbf J_A+\mathbf L$, with the rank-$c$ generator treated as a spectator. On orbital degrees $\ell=|h-t|,\ldots,h+t$, the helicity operator $\mathcal Q=\mathbf J_A\cdot\omega$ has zero diagonal and positive neighboring entries, after a fixed choice of orbital phases,

$$
\boxed{
b_\ell(h,t)^2
=\frac{[(\ell+1)^2-(h-t)^2]
[(h+t+1)^2-(\ell+1)^2]}
{4(2\ell+1)(2\ell+3)}.
}
\tag{10}
$$

This follows from an exact Clebsch–Gordan identification. At the north pole, the coupled auxiliary-orbital harmonic of spin $t$ has coefficient $\sqrt{2\ell+1}\langle h,\alpha;\ell,0\mid t,\alpha\rangle$. Clebsch–Gordan reciprocity identifies its normalized change of basis, up to fixed orbital phases, with $\langle h,\alpha;t,-\alpha\mid\ell,0\rangle$. Thus $\mathcal Q$ is precisely $J_{h,z}$ on the total-magnetic-zero space of $R_h\otimes R_t$. The vector transition coefficient gives (10). It may also be derived from the exact adjacent vector trace weight

$$
\frac{[(h+t+1)^2-(\ell+1)^2]
[(\ell+1)^2-(h-t)^2]}{4(\ell+1)}
$$

and the zero-component ladder factor $(\ell+1)/[(2\ell+1)(2\ell+3)]$. Every interior link in (10) is nonzero.

The source-support condition is essential. For the actual parameter $j=h+s-2a$, $0\le a\le s$, the untruncated source has exactly

$$
t=j+c-2k,\qquad0\le k\le c.
\tag{11}
$$

Under the physical inequalities for the raising step, $h\ge s+2c+1$, these obey

$$
|h-t|\le m,\qquad h+t\equiv m\pmod2.
\tag{12}
$$

Thus the first omitted orbital degree $m+2$, whenever present, is never the lowest orbital endpoint. Its incoming link $b_{m+1}(h,t)$ is strictly positive. An arbitrary helicity-zero field need not satisfy (12); such a field could begin at orbital degree $m+2$ and be invisible to the lower cutoff.

For the actual source, $\mathcal Qv_c=0$. Its orbital row $m+1$ therefore gives the complete relation

$$
b_m(h,t)(u_c)_{m,t}
+b_{m+1}(h,t)(v_c)_{m+2,t}=0.
$$

Hence

$$
\boxed{
(v_c)_{m+2,t}
=-\frac{b_m(h,t)}{b_{m+1}(h,t)}(u_c)_{m,t}.
}
\tag{13}
$$

If the band $m+2$ is absent, its contribution is zero. The same fixed orbital phase convention must be used when recoupling (13) with the raising operator; it changes neither the reconstruction nor any pairing.

Define $\mathcal Z_m$ on the actual supported subspace by (13), from its orbital $m$ component to orbital $m+2$, and zero elsewhere. Equations (9) and (13) give the closed finite rank-raising recurrence

$$
\boxed{
u_{c+1}=\widetilde{\mathcal R}_cu_c,
\qquad
\widetilde{\mathcal R}_c
=\Pi_{m+1}\mathcal R_c(1+\mathcal Z_m).
}
\tag{14}
$$

There is no unknown discarded-source coefficient in (14). It is a theorem on the actual source support, not an operator equality on every polynomial tensor field.

## The remaining projected adjoint

The true scalar step is consequently

$$
\boxed{
\Gamma_{c+1,a}
=\left\langle u_{c,a},
\widetilde{\mathcal R}_c^\dagger
W_{s,c+1}^{-1}\widetilde{\mathcal R}_c
u_{c,a}\right\rangle_{\mathbb S^2}.
}
\tag{15}
$$

The vector contraction has the corresponding inserted $J_A$ between the two raised vectors; it is not obtained by commuting $J_A$ through $\widetilde{\mathcal R}_c$ without proof. The initial parameter conversion scalar is unchanged along the retained source recurrence, so no additional scalar normalization is suppressed in (15).

Both orbital projections in the adjoint of (14), the reconstructed boundary band, and all new generator helicities remain in (15). Individual pieces of the sum in (9) need not satisfy the full Cartan annihilator, so the constrained-inverse theorem does not permit removing their projections separately.

The unrestricted obstruction (8) invalidates one tempting scalar operator identity. It does not evaluate (15), which is tested only on the actual source and includes its exact cutoff correction. A proof of cancellation in this projected expression remains a viable all-label target; no failure of that scalar recurrence or of the generic RC proposition is claimed here.

## One cutoff can be removed on the actual source

There is an additional exact simplification that does use the proved constrained inverse. For two actual full sources $v_R,v_S$ at the same label, set $u_R=\Pi_mv_R$, $u_S=\Pi_mv_S$. The [spherical inverse theorem](body-spherical-inverse.md) gives $W_{s,c}^{-1}u_S\in E_m$. Orthogonality of the orbital cutoff therefore proves

$$
\boxed{
\langle u_R,W_{s,c}^{-1}u_S\rangle
=\langle v_R,W_{s,c}^{-1}\Pi_mv_S\rangle.
}
\tag{16}
$$

Auxiliary angular momentum preserves the actual body-annihilator condition and commutes with $W$ and the orbital cutoff. Hence $W^{-1}J_{A,i}u_S=J_{A,i}W^{-1}u_S\in E_m$, and the same argument gives

$$
\boxed{
\langle u_R,W_{s,c}^{-1}J_{A,i}u_S\rangle
=\langle v_R,W_{s,c}^{-1}J_{A,i}\Pi_mv_S\rangle.
}
\tag{17}
$$

The full sources have auxiliary helicity zero pointwise, and $W^{-1}$ acts only on generator helicity. Consequently (16) uses only the auxiliary-helicity $0\to0$ block of the cutoff. Formula (17) uses only its $0\to\pm1$ blocks: relative to the local axis $\omega$, the longitudinal auxiliary generator annihilates the helicity-zero state, while each transverse generator connects it only to helicity $\pm1$, with its fixed spin-$h$ ladder coefficient.

Thus the scalar and vector contraction reduce respectively to one and two auxiliary-helicity observations of the cutoff, while every generator helicity and its signed weight remain. Only one cutoff has been removed; deleting the remaining $\Pi_m$ or using (16) on unconstrained inputs is not justified. This supplies a smaller exact target for a projected summation or integration-by-parts telescope, without claiming that its cancellation is already proved.
