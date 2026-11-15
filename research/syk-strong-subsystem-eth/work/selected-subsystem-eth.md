# Subsystem concentration for selected eigenstates

Status: an elementary conditional sphere argument gives exponential fixed-index subsystem tails and uniform convergence over any subexponential family of eigenvalue indices selected invariantly under Majorana rotations. It strengthens the previous second-moment weak theorem and improves the thermal-support quasimode threshold to $C_m\sqrt{\log N/N}$. The full central band contains exponentially many indices, so this does not decide the specified strong subsystem ETH proposition. The derivation awaits independent review.

The [entry](../ENTRY.md) was reread in full. The proof uses the exact spin invariance of the iid quartic ensemble, almost-sure simplicity in the selected sector, and the anticommuting-family inequality already used in [the weak subsystem theorem](literature-route.md). No dynamical or microscopic-gap estimate is needed.

## A conditional sphere tail for every even degree

Let $\psi$ be any normalized fixed-parity state on $N$ Majoranas, and let $s$ be even with $2\le s<N$. Draw an oriented orthonormal frame $(u_1,\ldots,u_N)$ from Haar measure on $SO(N)$ and define

$$
A_s=i^{s/2}\gamma(u_1)\cdots\gamma(u_s),
\qquad a_s=\langle\psi,A_s\psi\rangle.
$$

Condition on $u_1,\ldots,u_{s-1}$. The last vector $u_s$ is uniform on the unit sphere in their orthogonal complement, of dimension $d_s=N-s+1$. For any orthonormal basis $v_1,\ldots,v_{d_s}$ of that complement, the operators

$$
B_i=i^{s/2}\gamma(u_1)\cdots\gamma(u_{s-1})\gamma(v_i)
$$

are Hermitian involutions and anticommute pairwise. Hence, with $b_i=\langle\psi,B_i\psi\rangle$, one has $\sum_i b_i^2\le1$. Conditional on the first frame vectors, $a_s=b\cdot u_s$ is a sphere coordinate multiplied by a factor at most one.

The even moments of a coordinate $Y$ of the unit sphere in $\mathbb R^d$ are

$$
\mathbb E Y^{2p}
=\frac{(2p-1)!!}{d(d+2)\cdots(d+2p-2)}.
$$

They follow directly by expressing the coordinate as a standardized Gaussian divided by the independent Gaussian radius, or by a beta integral. Odd moments vanish. Expanding the exponential and bounding the denominator below by $d^p$ gives $\mathbb E e^{tY}\le e^{t^2/(2d)}$. Conditional Chernoff followed by averaging therefore proves, for every $x>0$,

$$
\boxed{
\mathbb E_R|a_s|^{2p}
\le\frac{(2p-1)!!}{d_s(d_s+2)\cdots(d_s+2p-2)},
\qquad
\Pr_R(|a_s|>x)\le2e^{-d_sx^2/2}.
}
\tag{1}
$$

The state was arbitrary and may be fixed after observing any original disorder draw, before applying the independent rotation. This extends the earlier bilinear sphere bound to every fixed even Clifford degree.

## Fixed subsystem and fixed index

Fix $m$ with $2m<N$, and put

$$
K_m=2^{2m-1}-1,\qquad d_{N,m}=N-2m+1.
$$

For a parity state, odd local coefficients vanish and the local Clifford expansion gives

$$
\delta_m(\psi)^2
:=\|\rho_{\psi,[m]}-2^{-m}I\|_1^2
\le\sum_{\substack{\varnothing\ne S\subset[2m]\\|S|\ {
m even}}}
|\langle\psi,\Gamma_S\psi\rangle|^2.
\tag{2}
$$

There are $K_m$ terms. If the left side exceeds $\varepsilon^2$, some term has absolute value greater than $\varepsilon/\sqrt{K_m}$. Applying (1) to each term yields, for every deterministic state,

$$
\Pr_R[\delta_m(U_R\psi)>\varepsilon]
\le2K_m\exp\left[-\frac{d_{N,m}\varepsilon^2}{2K_m}\right].
\tag{3}
$$

For the iid quartic ensemble, every spin rotation preserves the disorder law, parity sector, ordered eigenvalue index, and exact spectrum. Almost-sure simplicity makes the corresponding eigenprojector covariant under that rotation. Thus every deterministic ordered index $j$ satisfies

$$
\boxed{
\Pr_J[\delta_m(\psi_j)>\varepsilon]
\le2K_m\exp\left[-\frac{d_{N,m}\varepsilon^2}{2K_m}\right].
}
\tag{4}
$$

This includes every energy. It is stronger than the previous $O_m(N^{-1})$ second-moment bound but does not change the exponential number of eigenstates in the full target supremum.

## An invariant selected family

Let $\mathcal J_N(J)$ be a measurable set of ordered eigenvalue indices, with $|\mathcal J_N(J)|\le k_N$ almost surely, and assume

$$
\mathcal J_N(R\cdot J)=\mathcal J_N(J)
\quad\text{for every spin rotation, almost surely}.
\tag{5}
$$

Deterministic index sets and selections based only on ordered eigenvalues satisfy (5). The condition also allows other rotation-invariant data. It does not allow selecting the largest defect of the fixed first subsystem, which generally changes under rotation.

Condition on the original Hamiltonian, apply an independent spin rotation, and union-bound (3) over the unchanged selected set. Averaging and ensemble invariance give

$$
\boxed{
\Pr\!\left[\max_{j\in\mathcal J_N(J)}\delta_m(\psi_j)>\varepsilon\right]
\le2K_m k_N
\exp\left[-\frac{d_{N,m}\varepsilon^2}{2K_m}\right].
}
\tag{6}
$$

An empty maximum is zero. If $\log(1+k_N)=o(N)$, the selected maximum tends to zero in probability. More quantitatively, for every $t>0$, it is at most

$$
\sqrt{\frac{2K_m}{d_{N,m}}
\left[\log(2K_m\max(1,k_N))+t\right]}
\tag{7}
$$

except with probability at most $e^{-t}$. A high-probability size bound on an invariant selection can be used by adding its failure probability to (6).

## Exponentially sparse exceptional fraction

Let $B_N(\varepsilon)$ count all selected-sector eigenstates with $\delta_m>\varepsilon$, without an energy restriction. Summing (4) gives

$$
\mathbb E B_N(\varepsilon)
\le2K_mD_Ne^{-b_N(\varepsilon)},
\qquad
b_N(\varepsilon)=\frac{d_{N,m}\varepsilon^2}{2K_m}.
$$

For every $0<\theta<1$, Markov's inequality therefore gives

$$
\boxed{
\Pr\left[B_N(\varepsilon)>D_Ne^{-\theta b_N(\varepsilon)}\right]
\le2K_m e^{-(1-\theta)b_N(\varepsilon)}.
}
\tag{8}
$$

For fixed $\varepsilon>0$, the exceptional fraction is exponentially small with exponentially high probability. The central-band fraction obeys the same estimate up to its fixed positive mass and the failure of the supplied counting event. Its exceptional *number* can still grow exponentially.

## Improved thermal support of polarized quasimodes

The [thermal-support construction](thermal-support-quasimode.md) used a weak second moment to discard all eigenstates with defect above $N^{-a}$, $a<1/4$. Equation (4) improves that threshold.

Fix any $\gamma>1/2$ and set

$$
\varepsilon_N
=\sqrt{\frac{2K_m\gamma\log N}{d_{N,m}}}
=O_m\!\left(\sqrt{\frac{\log N}{N}}\right).
\tag{9}
$$

Then $\mathbb E B_N(\varepsilon_N)\le2K_mD_NN^{-\gamma}$. The existing projected quasimode space has dimension at least $r_N=D_NN^{-1/2-\zeta_N}$, with deterministic $\zeta_N\to0$. Taking $h_N=N^{-(\gamma-1/2)/2}$ gives

$$
\Pr[B_N(\varepsilon_N)>h_Nr_N]
\le2K_mN^{-(\gamma-1/2)/2+\zeta_N}\longrightarrow0.
\tag{10}
$$

Intersecting the quasimode space with the exact spectral span of the retained thermal eigenstates therefore loses only an $o(1)$ fraction of its dimension. Every residual, polarization, exact-window, energy-participation, and inverse-commutator conclusion of that construction remains valid with the threshold (9) replacing $N^{-a}$. The argument uses intersection and does not project a vector onto the retained thermal set after choosing it.

In particular, the large polarized space is supported entirely on exact eigenstates with defect $O_m(\sqrt{\log N/N})$, and every dephased state on this support has that same defect upper bound. The earlier inverse-commutator singular-value lower bound is unchanged because it needs only a vanishing diagonal bound.

## Remaining exponential count

The proof uses only spin invariance, simplicity, and the local Clifford algebra, so it also applies to the quadratic control ensemble. That model nevertheless has a nonvanishing worst central one-mode defect. This is consistent with (6): the full central band has $k_N$ of exponential order, and its entropy cannot be absorbed for every arbitrarily small fixed $\varepsilon$ by the displayed sphere tail.

The original probability-after-supremum assertion remains open. The new theorem controls much larger selected families and much smaller exceptional fractions, but does not establish that the exceptional number is zero. An interaction-specific estimate on amplitude, counting, or eigenstate-family geometry is still required.
