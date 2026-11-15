# Stationary corrector for a Majorana and a cubic probe

Status: the fixed-probe positive-corrector reduction extends from Majoranas to a prescribed Hermitian cubic Clifford probe. Its middle-grade current is a scalar multiple of the probe up to a globally small operator error. The remaining pure-second-Gaussian-chaos seven-form has nonvanishing normalized squared size. This gives the first two matrix-moment identities for the Majorana/cubic CAR pair needed for a quartic local observable, but does not prove that their adaptive exact-state moments converge to scalars. The derivation awaits independent review.

The [entry](../ENTRY.md) was reread in full. The inputs are the [sharp cubic coefficient bound](cubic-coefficient-norm.md), the supplied physical Jacobian estimate used in [uniform-breaking-strength.md](uniform-breaking-strength.md), and the [fixed-probe moment law](dynamical-limit.md). No computation or diagnostic is rerun.

## The middle Clifford component

Let $G=M^{-1/2}\sum_{|I|=4}g_I\Gamma_I$, $M=\binom N4$, and $\delta=\operatorname{ad}_G$. Fix a Hermitian unitary Clifford monomial $Q$ of degree three, with support $R$ independent of the disorder. The commutator of a quartic and an odd form uses one or three contractions. Consequently

$$
\delta^2Q=\mathsf P_3\delta^2Q+\mathsf P_7\delta^2Q.
\tag{1}
$$

The Gaussian mean is exactly

$$
\mathbb E\delta^2Q=\alpha_{3,N}Q,
\qquad
\alpha_{3,N}=\frac{4\left[3\binom{N-3}{3}+\binom{N-3}{1}\right]}{M}
=\frac{48(N^2-9N+22)}{N(N-1)(N-2)}.
\tag{2}
$$

Indeed $[\Gamma_I,[\Gamma_I,Q]]$ is $4Q$ precisely when $|I\cap R|$ is odd, and zero otherwise. There are the two possible odd intersection sizes one and three.

For every fixed finite $p$,

$$
\boxed{\qquad
\|\mathsf P_3\delta^2Q-\alpha_{3,N}Q\|_{L^p(\mathrm{op})}
=O_p(N^{-3/2}).
\qquad}
\tag{3}
$$

Here is a support proof, retaining repeated Gaussian indices. Every centered coefficient has size $O(M^{-1})$ and two quartet supports $I,J$. If the output support is $S$, with $|S|=3$, then

$$
I\triangle J=R\triangle S.
$$

Put $r=|R\setminus S|$, so $|R\triangle S|=2r$. Two quartets with this symmetric difference have union size $4+r$. Their union contains the $r$ fixed labels of $R\setminus S$. Thus at most four labels are free, and there are $O(N^4)$ support pairs. When $r=0$, $I=J$ and a nonzero nested commutator additionally requires $I$ to meet the fixed support $R$; this case has only $O(N^3)$ choices. Since $|R|$ is fixed, all choices of its participating subset cost constants.

Gaussian Wick orthogonality therefore gives

$$
\mathbb E\|\Pi_2\mathsf P_3\delta^2Q\|_{2,\tau}^2
\le C N^4M^{-2}=O(N^{-4}).
\tag{4}
$$

The deterministic cubic coefficient estimate has norm factor $C\sqrt N$. Fixed-degree Hilbert-space-valued Gaussian hypercontractivity upgrades (4) to every fixed $p$ and proves (3). There are only Gaussian degrees zero and two, so subtracting (2) is exactly the projection in (4).

## Seven-form correction and its scale

Define

$$
\kappa_{3,N}=\frac{N\alpha_{3,N}}{16}=3+O(N^{-1}),
\qquad
W_Q=-\frac N{16}\mathsf P_7\delta^2Q.
\tag{5}
$$

The operator $W_Q$ is Hermitian, has Clifford degree seven, and is pure second Gaussian chaos. Equation (3) gives the global operator identity

$$
\frac N{16}\delta^2Q=\kappa_{3,N}Q-W_Q+R_Q,
\qquad \|R_Q\|_{L^p}=O_p(N^{-1/2}).
\tag{6}
$$

The corrector has bounded operator moments:

$$
\|W_Q\|_{L^p(\mathrm{op})}=O_p(1).
\tag{7}
$$

To see this without an energy restriction, the retained physical Jacobian argument bounds each conjugated Majorana uniformly in a fixed complex-time strip for $K=\sqrt N G$. A fixed three-Majorana product is bounded by the product of those three bounds. Cauchy differentiation gives $\|\operatorname{ad}_K^2Q\|\le C$ on the common exponentially likely event. Bounded fixed-degree Clifford projection gives (7) there. Crude polynomial Gaussian moments on the exponentially small complement yield the asserted fixed disorder moments.

The corrector is not globally small. The fixed-degree-three limiting transfer law is the convolution $\mu^{*3}$, whose physical fourth moment is

$$
m_{3,4}=3\cdot1024+6\binom32\cdot16^2=7680.
$$

The finite-order error in the retained moment theorem gives

$$
\frac{N^2}{256}\mathbb E\tau((\delta^2Q)^2)=30+O(N^{-1}).
$$

Clifford orthogonality separates grades three and seven. The mean part of grade three contributes $\kappa_{3,N}^2=9+O(N^{-1})$, while (4) contributes only $O(N^{-2})$ after this scaling. Therefore

$$
\boxed{\mathbb E\tau(W_Q^2)=21+O(N^{-1}).}
\tag{8}
$$

This is compatible with a small expectation in each exact eigenstate; it prevents treating the operator itself as a globally vanishing error.

## Two-probe matrix identity

Choose $Q_1=\gamma_a$ and a Hermitian cubic $Q_2$ with disjoint support. They are odd Hermitian CAR probes. For an exact normalized eigenstate $G\psi=E\psi$, set

$$
\mathcal X_E=\frac{(K-\sqrt N E)^2}{16},
\qquad u_b=Q_b\psi,
\qquad T_r(\psi)_{ab}=\langle u_a,\mathcal X_E^r u_b\rangle.
$$

Their mass matrix is $T_0=I_2-i\Gamma_\psi$. For the Majorana use the [five-form corrector](fixed-probe-stationary-corrector.md)

$$
W_1=-\frac N{16}\mathsf P_5\delta^2Q_1,
\qquad \kappa_{1,N}=1.
$$

For the cubic use $W_2=W_{Q_2}$ and $\kappa_{2,N}=\kappa_{3,N}$ from (5). Put $\Lambda_N=\operatorname{diag}(1,\kappa_{3,N})$. Exact stationarity at the right boundary gives

$$
\mathcal X_E Q_b\psi=\frac N{16}\delta^2Q_b\psi
=\kappa_{b,N}u_b-W_b\psi+R_b\psi.
\tag{9}
$$

The Majorana error is $O_{L^p}(N^{-1})$ by the scalar contraction Gram, and the cubic error is $O_{L^p}(N^{-1/2})$ by (6). The errors are global operator bounds. Define the mixed matrix and the positive corrector Gram by

$$
C_{ab}(\psi)=\frac12\langle\psi,Q_aW_b+W_aQ_b\,\psi\rangle,
\qquad
\mathcal W_{ab}(\psi)=\langle W_a\psi,W_b\psi\rangle.
$$

Then, uniformly over every exact eigenspace and every normalized vector in it,

$$
\boxed{
T_1=\frac12\{\Lambda_N,T_0\}-C+O_{L^p}(N^{-1/2}),
}
\tag{10}
$$

and

$$
\boxed{
T_2-\Lambda_NT_1-T_1\Lambda_N+\Lambda_NT_0\Lambda_N
=\mathcal W+O_{L^p}(N^{-1/2}),\qquad \mathcal W\succeq0.
}
\tag{11}
$$

The finite matrix errors have one random norm bound independent of the chosen eigenstate and its energy. To justify (11), write $W_b\psi=\kappa_{b,N}u_b-\mathcal X_Eu_b+R_b\psi$ and expand its Gram. Equation (7) and the physical second-commutator bound control every error product. No unbounded $\mathcal X_E$ is applied to the remainder vector.

In the scalar target laws of [transfer-christoffel-criterion.md](transfer-christoffel-criterion.md), $T_1$ would tend to $\operatorname{diag}(1,3)$ and $T_2$ to $\operatorname{diag}(4,30)$. Equation (11) would then require

$$
\mathcal W
=\operatorname{diag}(3,21)-i\operatorname{diag}(1,3)\Gamma_\psi\operatorname{diag}(1,3)+o(1).
\tag{12}
$$

Thus even this positive noise Gram retains the unknown covariance in its imaginary entry; it cannot be replaced by its scalar trace mean.

For a local Hermitian quartic observable $A$, taking $Q_1=\gamma_a$ with $a$ in its support and $Q_2=i\gamma_aA$ gives precisely this disjoint Majorana/cubic pair, with $iQ_1Q_2=-A$. The reduction therefore applies to the first matrix-moment input for that observable in the Christoffel criterion. The unresolved task is an adaptive exact-state bound on the mixed matrix $C$ and positive Gram $\mathcal W$, including their imaginary entries. The independent-cavity concentration theorem does not supply that bound after the full eigenstate has been selected.
