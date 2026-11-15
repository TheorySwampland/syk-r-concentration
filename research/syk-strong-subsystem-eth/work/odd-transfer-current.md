# Odd transfer current and its positive square

Status: the odd-third-transfer current has a vanishing normalized trace square at the scale relevant to the cubic sixth moment, but its uniform central-eigenstate square is not controlled. The exact linear Gaussian regression and a support count prove the trace estimate below. They explain why the positive correction in the [sixth-transfer reduction](cubic-sixth-transfer-reduction.md) does not change the scalar averaged limit, while it cannot be dropped from a worst-eigenstate statement. The derivation awaits independent review.

The [entry](../ENTRY.md) was read in full. Use
$d_i=\tfrac12[\gamma_i,G]$,
$x_i=[G,d_i]$,
$S=\sum_i d_i^2=-Q_1$,
$J=\sum_i x_i^2$,
and define

$$
K_3=\sum_i d_ix_i.
$$

The subscript denotes the odd transfer order; $K_3$ is not the physically rescaled Hamiltonian $\sqrt L G$.

## Exact regression

Let $j_LI=\mathbb EJ$, where $j_L=256/L+O(L^{-2})$. Then

$$
\boxed{\qquad
\Pi_1K_3=\frac{j_L}{2}G.
\qquad}
\tag{1}
$$

Indeed, $K_3$ is a homogeneous cubic Gaussian polynomial. In each one-pair contraction, the remaining quartet is also the Clifford output support, because the two appearances of the derivative root cancel. Signed permutation covariance makes its coefficient a common scalar times $G$. Thus $\Pi_1K_3=b_LG$.

Ordinary trace cyclicity gives the deterministic identity

$$
\tau(GK_3)=\frac12\tau J.
\tag{2}
$$

For example, expand $x_i=Gd_i-d_iG$ in $\tau x_i^2$; the two outer terms coincide under the trace and the two inner terms coincide. Gaussian orthogonality and $\mathbb E\tau G^2=1$ now give $b_L=j_L/2$, proving (1).

This regression has size $O(L^{-1})$ on a fixed central source band. It does not control the third Gaussian chaos.

## Trace square and operator square

There is a constant $C$ such that

$$
\boxed{\quad
\mathbb E\,\tau(K_3^\dagger K_3)\le CL^{-2},
\qquad
\mathbb E\,[L\,\tau(K_3^\dagger K_3)]\le C/L.
\quad}
\tag{3}
$$

For the third Gaussian chaos, fix the three quartet supports in a word contributing to $K_3$. Its coefficient is bounded by a constant times $M^{-3/2}$, $M=\binom L4$, and the derivative root has at most twelve possible labels once those supports are fixed. The Clifford output is the symmetric difference of the three quartets. Since $d_i$ has degree three and $x_i$ has degrees one and five, this output has degree at most eight. The union of the three quartets therefore contains at most $(12+8)/2=10$ labels.

Gaussian Wick orthogonality and Clifford orthogonality give

$$
\mathbb E\,\tau[(\Pi_3K_3)^\dagger(\Pi_3K_3)]
\le C L^{10}M^{-3}=O(L^{-2}).
$$

The linear component in (1) has squared Hilbert–Schmidt expectation $j_L^2/4=O(L^{-2})$. The two chaoses are orthogonal before spectral compression, proving (3).

The established current-column estimates only give

$$
\|K_3\|_{L^p(\mathrm{op})}
\le\|d_{\rm row}\|_{L^{2p}}\|x_{\rm col}\|_{L^{2p}}
=O_p(L^{-1/2})
\tag{4}
$$

for each fixed $p$. Thus $L\|K_3^\dagger K_3\|$ is bounded in fixed moments, not known to vanish. The trace estimate (3) cannot replace this missing operator or eigenstate estimate.

## Isolation of the degree-eight current

Let $V_8=\mathsf P_8K_3$. The only potentially leading central column is this Hermitian pure third-chaos operator:

$$
\boxed{\quad
\left\|K_3-\frac{j_L}{2}G-V_8\right\|_{L^p(\mathrm{op})}
=O_p(L^{-1}),\qquad
V_8=-2\mathsf P_8(d_{\rm row}H d_{\rm col}).
\quad}
\tag{4a}
$$

To prove the first estimate, decompose $K_3$ into its Hermitian and anti-Hermitian parts. Its anti-Hermitian part is $[G,S]/2=-[G,R_4]$, whose full norm is $O_{L^p}(L^{-1})$ by the new commutator estimate in [sixth-second-degree-remainder.md](sixth-second-degree-remainder.md). The Hermitian part has real Clifford degrees four and eight; its scalar component vanishes because $\tau K_3=0$ exactly. Remove its linear regression (1). The remaining degree-four component has three-quartet union at most eight, giving Hilbert–Schmidt $L^2$ norm $O(L^{-2})$; the degree-four coefficient bound and fixed-chaos hypercontractivity give operator $L^p$ norm $O(L^{-1})$. The displayed expression for $V_8$ is the established Hessian identity, and shows $\|V_8\|_{L^p}=O(L^{-1/2})$.

On every exact eigenspace with bounded $E$, the regression $GP_E=EP_E$ is also $O(L^{-1})$. Hence

$$
\sup_{|E|\le R}\|\sqrt L(K_3-V_8)P_E\|
=O_{L^p}(L^{-1/2}),
\qquad
\sup_{|E|\le R}L\|P_E(K_3^\dagger K_3-V_8^2)P_E\|
=O_{L^2}(L^{-1/2}).
\tag{4b}
$$

The second estimate follows by factoring the difference of the two Gram operators and using (4). This isolates the remaining column problem without replacing a Clifford projection by an energy substitution.

## Odd transfer identity

The exact third power identity is

$$
\mathcal N((G-E)^3)
=12(G-E)^2G
+2\sum_i\bigl[(G-E)d_i^2+d_i(G-E)d_i+d_i^2(G-E)\bigr].
$$

Compressing to any exact eigenspace $P_E$ and using $\Sigma_1=I-2\mathcal N/L$ on the even algebra gives

$$
\boxed{\quad
P_E\Sigma_1((G-E)^3)P_E
=-\frac4L P_EK_3P_E.
\quad}
\tag{5}
$$

The compression $P_EK_3P_E$ is Hermitian. Indeed,

$$
K_3^\dagger=-\sum_i x_id_i,\qquad
K_3-K_3^\dagger=[G,S],
$$

whose compression by $P_E$ is zero.

After physical energy rescaling, the right side of (5) is $-4\sqrt L\,P_EK_3P_E$. The positive square appearing in the sixth-transfer reduction is instead $P_EK_3^\dagger K_3P_E$. It includes transitions out of the exact eigenspace and is generally larger than $(P_EK_3P_E)^2$. Controlling only the scalar odd diagonal moment would therefore not suffice.

## Weak control of the positive correction

For any orthonormal energy eigenbasis, any fixed $\epsilon>0$, and any realization,

$$
\frac1D\#\{j:L\langle\psi_j,K_3^\dagger K_3\psi_j\rangle>\epsilon\}
\le\frac{L\,\tau(K_3^\dagger K_3)}{\epsilon}.
$$

Taking expectation and using (3) bounds this fraction by $C/(\epsilon L)$. The inequality holds for every choice of basis inside degeneracies. Restricting to a central band with a positive limiting fraction of levels gives the same vanishing-fraction conclusion there.

This leaves open an exponentially large number of exceptional eigenvectors. In particular, it does not establish

$$
\sup_{E\in\operatorname{spec}(G)\cap[-R,R]}
L\|P_EK_3^\dagger K_3P_E\|\longrightarrow0.
\tag{6}
$$

Condition (6), equivalently $\sup_{|E|\le R}\|\sqrt L K_3P_E\|\to0$, is the additional positive-current estimate isolated by the full cubic sixth-transfer algebra.

The equivalent remaining target is $\sup_{|E|\le R}\|\sqrt L V_8P_E\|\to0$, by (4b). Its known operator bound is only $O(1)$ after multiplication by $\sqrt L$. The identity
$V_8=6\mathsf P_8(R_4G)-2\mathsf P_8G^3$
contains Clifford projections; it does not permit replacing the internal $G$ factors by the scalar energy before those projections act. No such replacement is used here.

The subsequent [two-path square reduction](odd-tree-square-reduction.md) now proves $\|V_8^2-\Pi_6\mathsf P_{16}(V_8^2)\|_{L^p(\mathrm{op})}=O_p(L^{-2})$ for every fixed finite $p$. All lower Gaussian chaoses and lower Clifford grades are therefore removed from the leading column problem. The remaining estimate is the exact-eigenspace compression of the single degree-sixteen, sixth-chaos disconnected tree tensor. The [central-lift boundary](odd-current-central-lift-obstruction.md) rules out eliminating that tensor by the simplest fixed-degree commutator or globally small anticommutator lift; it does not disprove its central suppression.

The complementary [exact trace calculation](odd-current-trace.md) gives $\mathbb EV_8^2=(L)_8(L^2-5L+30)/(9\binom L4^3)\,I$ and scalar trace fluctuations $O_{L^p}(L^{-4})$. Its new exact-state diagnostic retains both diagonal and full-column values and confirms that these quantities differ substantially at the tested sizes. Neither the scalar concentration nor the diagnostic supplies the remaining maximum estimate.
