# Full generic injection on the depth-zero label-six channel

Date: 2026-11-01. Status: the whole-channel generic injection theorem below has a complete symbolic derivation, pending independent review. It removes the complete $M_{0,6}$ body channel for every physical auxiliary spin $h\ge5$, with all source and target relations and all symplectic multiplicities retained. It is not a low-coefficient-rank statement and does not by itself prove eta injection or RC.

The [entry](../ENTRY.md) was reread in full. The [complete matched spectrum](depth-zero-six-spectrum.md) uses the actual fifteen-dimensional body and every auxiliary exterior summand. The [actual normal calculation](depth-zero-six-normal.md) supplies the literal kernel-to-cokernel variation. Both auxiliary degree and total spin remain symbolic; no finite physical-instance rank calculation is used.

## Exact body and actual compound

Let $q=2h+1$, $n=2h\ge10$, and $U=\operatorname{Sym}^{n}\mathbb C^2$. The full depth-zero label-six body is

$$
M_{0,6}=\operatorname{coker}
[S(-1)\otimes V_8\longrightarrow S\otimes V_6],
\qquad S=\mathbb C[x,y,z].
$$

Its complete critical source and target admit the homogeneous realization

$$
\begin{aligned}
B_-=(M_{0,6})_2
&=\operatorname{Sym}^{4}\langle e,f\rangle
\otimes\operatorname{Sym}^{2}\langle u,v\rangle,\\
B_+=(M_{0,6})_4
&=\operatorname{Sym}^{2}\langle e,f\rangle
\otimes\operatorname{Sym}^{4}\langle u,v\rangle.
\end{aligned}
\tag{1}
$$

Each has dimension fifteen. The complete body relations, including all target multiples, are encoded by (1). Its actual commuting multipliers are

$$
x=u\partial_f,\qquad
y=\tfrac12(v\partial_f-u\partial_e),\qquad
z=-v\partial_e.
\tag{2}
$$

The diagonal body representation is $B_-=R_3\oplus R_2\oplus R_1$. The full old/new target exchange followed by the source contravariant pairing is nondegenerate. The common normalization and every highest-basis vector are fixed in the spectrum note. In particular no body-spin output, Cartan relation, or auxiliary exterior summand is removed from the pairing.

The matched actual alternating net and its ordinary second compound are

$$
\Omega_*=xF-yH-zE,
\qquad
K_*=FFx^2-FHxy-FExz+HHy^2+HEyz+EEz^2.
\tag{3}
$$

All six quadratic coefficients in $K_*$ use the same three alternating matrices.

## Complete matched kernel

Write

$$
H_0=h(h+1),\qquad t=T(T+1),
$$

$$
L(H_0,t)=t-2H_0-6,\qquad
Q(H_0,t)=t^2-(4H_0+14)t+2H_0^2+44H_0+24.
\tag{4}
$$

The complete stable highest multiplicity matrix has size seven at odd $T$ and size eight at even $T$. Its determinant is an explicitly nonzero prefactor times $L$ in the odd range $3\le T\le n-3$, and times $Q$ in the even range $4\le T\le n-4$.

The spectrum note retains every representation boundary. The crossed-root necessity excludes all of them except $T=n-2$. The actual seven-dimensional boundary matrix, obtained by deleting the absent $J=n+1$ summand before substituting $T=n-2$, has exactly one physical resonance:

$$
n=32,\qquad h=16,\qquad T=30.
\tag{5}
$$

It has corank one there. Every stable resonant highest block also has corank one, since its determinant has a simple zero and all prefactors are nonzero. Thus the full matched kernel and cokernel consist of at most three multiplicity-one representations $R_T$: an odd linear-root representation and even quadratic-root representations, with (5) included at its actual boundary.

All candidate root spins exceed four. If $T_0,T_+,T_-$ are the nonnegative real spins corresponding to the three distinct real roots of $LQ$, then throughout $H_0\ge30$,

$$
T_+-T_0>2,\qquad T_0-T_->2.
\tag{6}
$$

This uniform separation is proved before imposing integral spin or actual antisymmetric lifting. Consequently a spin-two normal cannot connect two different matched kernel representations. It also excludes spin three, where the quadrupole repair would fail.

## Actual self-normal and common repair

Use the actual relative deformation

$$
\Omega_\epsilon=xF-(1+\epsilon)yH-zE.
$$

Its literal compound derivative is

$$
K'_{\mathrm{ax}}=-xyFH+2y^2HH+yzHE.
\tag{7}
$$

The normal calculation pairs (7) with the full fixed source and target highest spaces. For each stable parity and for (5), it computes

$$
V_T=\left.\frac{d}{d\epsilon}
\det(M_T+\epsilon A_T)\right|_{\epsilon=0}
=\operatorname{tr}(\operatorname{adj}(M_T)A_T).
\tag{8}
$$

At a corank-one highest block, $V_T\ne0$ is precisely nonvanishing of the actual self-normal from the kernel multiplicity line to its full cokernel line. It does not require the deformed operator to preserve highest vectors. The stable matrices are computed in [depth_zero_six_axial.py](depth_zero_six_axial.py), with [odd data](depth-zero-six-odd-axial.json) and [even data](depth-zero-six-even-axial.json); the complete boundary jet is saved separately in [depth-zero-six-boundary.json](depth-zero-six-boundary.json).

The normal note proves $V_T\ne0$ at every physical resonance. For clarity, its decisive stable reductions can be stated using $N=n(n+2)=4H_0$. After removing the explicitly nonzero prefactor, the odd normal core reduces on $L=0$ to

$$
-4T(T-5)(T-2)(T+1)(T+3)(T+6).
\tag{9}
$$

Every physical odd resonance has $t=2H_0+6\ge66$, hence $T>7$, so (9) is nonzero. The even normal core reduces modulo $Q$ to

$$
-2T(T-4)(T-3)(T+1)(T+4)(T+5)(5N-6t+12).
\tag{10}
$$

All its spin factors are nonzero because $T>4$. On the two roots $t_\pm=2H_0+7\pm\sqrt{2H_0^2-16H_0+25}$, the final factors are

$$
8H_0-30\mp6\sqrt{2H_0^2-16H_0+25},
$$

whose product is $-8H_0(H_0-12)<0$. Neither can vanish for $H_0\ge30$. The actual boundary normal at (5) is separately nonzero by its complete seven-dimensional calculation.

It follows that the actual reduced spin-two normal is nonzero on every matched kernel representation. Indeed the scalar part of a relative recombination merely rescales $K_*$, and its kernel-to-cokernel normal vanishes. Its antisymmetric part is an infinitesimal auxiliary rotation, whose commutator normal also vanishes. The remaining symmetric traceless part is spin two. Multiplicity one identifies its self-block with a nonzero scalar multiple of the standard spin-two operator family on $R_T$.

For every integer $T>4$, the [quadrupole repair theorem](quadrupole-repair.md) supplies a nonempty open of symmetric traceless coefficient directions whose operator on $R_T$ is invertible. There are at most three matched kernel representations. The intersection of these finitely many nonempty opens in the same relative-direction space is nonempty. By (6) there are no inter-root spin-two blocks, so one common actual direction makes the full kernel-to-cokernel normal invertible.

Choose complements to the matched kernel and cokernel. The complementary matched block is invertible, and its Schur complement on the complete kernel begins with $\epsilon$ times this invertible normal. Therefore the determinant of the full compound along that actual deformation line is a nonzero polynomial. If the matched kernel is empty, the matched net itself already provides the witness.

## Whole-channel theorem and full multiplicity

**Theorem.** For every integer $h\ge5$, there is a nonempty Zariski-open subset of the actual ternary alternating-net parameter space on which

$$
\boxed{
\Lambda^2\Omega:
\Lambda^2U\otimes(M_{0,6})_2
\xrightarrow{\ \sim\ }
\Lambda^2U^*\otimes(M_{0,6})_4.
}
\tag{11}
$$

The map is square because both complete body pieces have dimension fifteen. Nonemptiness follows from the actual deformation witness, and openness follows from the nonzero determinant.

In the physical body this is the full symplectic type

$$
(a,b,s)=(h-5,6,0).
$$

Its source and target physical exterior degrees are $q-1=2h$ and $q+3=2h+4$. The compound acts identically on the complete symplectic multiplicity factor, so (11) tensored with that factor is still an isomorphism. It removes this entire projection of any raw compound source without a coefficient-rank restriction. For $h=4$, this channel is physically absent because $a=-1$; no injection claim at that nonexistent channel is needed.

The result concerns the literal raw second-compound channel. Full eta, its primitive correction, incoming image, spectator contribution, and the original all-$q$, all-$N$ RC theorem require further arguments.
