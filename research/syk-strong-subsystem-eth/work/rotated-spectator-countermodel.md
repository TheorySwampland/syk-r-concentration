# A spin-invariant quartic countermodel with global excitation bounds

Status: proposed complete comparison construction, not independently reviewed. This quartic ensemble is spin-rotation invariant, has exactly the same centered coefficient covariance as variance-one iid SYK, and obeys the new uniform global eigenstate excitation bounds. Nevertheless its worst fixed-mode defect stays positive. The ensemble is not jointly Gaussian and has many exact quadratic conserved charges, so it is not a counterexample to the iid research target or to the proved iid quadratic coercivity.

This construction uses the exact Gaussian-postselection lemma in [projected-quartic-countermodel.md](projected-quartic-countermodel.md). It makes the missing covariance-family entropy condition concrete.

## Ensemble

Fix $0<\alpha<1$. For $N=8k+2=2n$, choose an odd number of spectator complex modes $s=s_N\equiv1\pmod4$ with $s/n\to\alpha$. The bath then has

$$
L=N-2s\equiv0\pmod8,
\qquad n_b=n-s\asymp n.
$$

Let $G_L$ be variance-one iid quartic SYK on the bath, and independently define the diagonal quartic spectator Hamiltonian

$$
S_s=\binom s2^{-1/2}\sum_{1\le a<b\le s}g_{ab}Z_aZ_b,
\qquad g_{ab}\sim\mathcal N(0,1).
$$

Each $Z_aZ_b$ is a quartic Majorana monomial. With $\delta_N=N^{-1}$, put

$$
\widetilde H_N=
\frac{\delta_NS_s\otimes I+I\otimes G_L}{\sqrt{1+\delta_N^2}}.
\tag{1}
$$

The full normalized trace satisfies $\mathbb E\tau(\widetilde H_N^2)=1$. Finally conjugate by an independent Haar spin rotation $U_R$, $R\in SO(N)$:

$$
H_N^{\rm aux}=U_R\widetilde H_NU_R^*.
\tag{2}
$$

Orthogonal Majorana rotations preserve quartic degree and parity. Thus (2) is a genuine quartic, parity-preserving, spin-invariant ensemble. Before the rotation its nonzero coefficients are jointly Gaussian; after averaging over the random rotation its coefficient law is a Gaussian mixture, not a jointly Gaussian law.

## Simple selected spectrum

Before rotation, the eigenstates in positive total parity have the form

$$
|z\rangle\otimes\phi_j,
\qquad z\in\{\pm1\}^s,
\qquad P_b\phi_j=\Big(\prod_{a=1}^s z_a\Big)\phi_j.
\tag{3}
$$

The full bath spectrum is simple almost surely when $L\equiv0\pmod8$; an elementary quartic discriminant witness is given in [the projected model](projected-quartic-countermodel.md).

Two spectator sign vectors have identical quadratic products $(z_az_b)_{a<b}$ exactly when they are equal or global negatives. Otherwise the difference of their spectator energies is a nondegenerate Gaussian linear form, and it almost surely avoids any independently fixed bath energy difference. Global negation preserves spectator energy but flips its parity because $s$ is odd. In the selected total-parity sector this forces different bath parities, whose full bath eigenvalues are distinct almost surely. A finite union therefore proves that the selected spectrum of (1), and hence of (2), is simple almost surely.

## Transfer of every global excitation bound

The Gaussian-postselection lemma states that projecting an optimized global excitation subspace onto any fixed Fock pattern on any number of physical modes maps it into a bath excitation subspace with the **same** cutoff $r$, in a suitable bath Bogoliubov frame. Therefore for every eigenstate in (3) and every global frame there exists a bath frame with

$$
\langle z\otimes\phi_j,P_{R,\le r}(z\otimes\phi_j)\rangle
\le\langle\phi_j,P_{R_b,\le r}\phi_j\rangle.
\tag{4}
$$

The iid bath's [positive-density theorem](positive-density-virial.md) holds uniformly over every bath eigenstate and frame, at all energies. Since $n_b/n\to1-\alpha>0$, (4) gives the same form of global bound for every selected eigenstate of (1):

$$
\langle\psi,P_{R,\le r}\psi\rangle
\le C\left(\frac{r+24}{\rho_0n_b+24}\right)^\beta
\quad(0\le r\le\rho_0n_b)
\tag{5}
$$

on an event of probability at least $1-Ce^{-cL}$. The constants may depend on the fixed spectator fraction. Taking all frames makes this statement invariant under the additional rotation (2).

The Gaussian fidelity of a Fock product with a bath vector equals the bath Gaussian fidelity, again by Gaussian postselection. The covariance is a direct sum of $s$ pure-mode blocks and the bath covariance. Consequently all selected eigenstates satisfy

$$
\min_R\langle\mathcal N_R\rangle\ge cn_b\asymp n,
\qquad
\sup_{\Omega\ {m Gaussian}}|\langle\Omega,\psi\rangle|^2\le Cn^{-\beta},
$$

and

$$
\sum_{a<b}|\Gamma_{ab}(\psi)|^2
\le s+(1-c)n_b
\le(1-c')n.
\tag{6}
$$

Every optimized sublinear excitation sector has vanishing eigenstate weight. Thus the full set of new global conclusions survives, not merely their covariance consequence.

## Central occupation choices survive the small splitting

For each fixed spectator configuration, its energy under $S_s$ is a standard real Gaussian. A union bound over $2^s$ configurations gives $\|S_s\|=O_{\Pr}(\sqrt s)$, so

$$
\delta_N\|S_s\|=O_{\Pr}(N^{-1/2}).
$$

The parity-sector Gaussian global law for the bath supplies a positive-parity bath eigenstate $\phi$ with energy in $[-1/2,1/2]$ with probability tending to one. Fix any such measurable choice. Every spectator configuration of positive parity then gives a positive-total-parity eigenstate $|z\rangle\otimes\phi$ in the prescribed central band, simultaneously, with probability tending to one. There are $2^{s-1}$ such exact eigenstates. The small nonzero splitting preserves their simplicity without restricting the available occupation choices.

## A positive fixed-mode ceiling after random rotation

Let $u,v$ be the first two rows of the Haar orthogonal matrix. Set

$$
w_a=u_{2a-1}v_{2a}-u_{2a}v_{2a-1},
\qquad 1\le a\le s.
$$

For the fixed bath state chosen above, the rotated first-mode covariance of $|z\rangle\otimes\phi$ is

$$
\sum_{a=1}^s z_aw_a+b,
$$

up to an immaterial overall sign convention, where $b$ is the same bath contribution for every spectator configuration. Under a prescribed occupation parity, one can obtain both signs of $\sum_a|w_a|$ up to an error at most $2\min_a|w_a|$ by changing the smallest term when necessary. Hence

$$
\max_{\prod z_a=1}
\left|\sum_a z_aw_a+b\right|
\ge\sum_a|w_a|-2\min_a|w_a|.
\tag{7}
$$

The last minimum is at most $1/s$, because $\sum_a|w_a|\le1$ by Cauchy–Schwarz.

To evaluate the sum, represent the Haar frame by independent standard Gaussian vectors $g,h\in\mathbb R^N$:

$$
u=g/\|g\|,
\qquad
v=\frac{h-(h\cdot u)u}{\|h-(h\cdot u)u\|}.
$$

The projection term cancels in each wedge coordinate, giving

$$
\sum_{a\le s}|w_a|
=\frac{\sum_{a\le s}|g_{2a-1}h_{2a}-g_{2a}h_{2a-1}|}
{\|g\|\,\|h-(h\cdot u)u\|}.
$$

The numerator consists of iid summands with mean one and finite variance. The mean follows by writing each planar Gaussian in polar coordinates: the two Rayleigh means and $\mathbb E|\sin\theta|$ multiply to one. The denominator divided by $N$ tends to one. Since $s/N\to\alpha/2$, the law of large numbers gives

$$
\sum_{a\le s}|w_a|\xrightarrow{\Pr}\alpha/2.
$$

Combining with (7) and the central-band inclusion proves

$$
\boxed{
\Pr\big[\Delta_{N,1}(H_N^{\rm aux})>\varepsilon\big]
\longrightarrow1
\quad\text{for every }0<\varepsilon<\alpha/2.
}
\tag{8}
$$

The common bath contribution need not be estimated: the two spectator sign choices in (7) remove any possible cancellation by it.

## Matching the iid coefficient covariance

Write the rotated normalized Hamiltonian as

$$
H_N^{\rm aux}=\sum_{|I|=4}h_I\Gamma_I.
$$

It has zero coefficient mean, since the underlying Gaussian Hamiltonian before rotation is centered. Its spin-invariant law forces all off-diagonal coefficient covariances to vanish. For $I\ne J$, choose one Majorana index in $I\mathbin\triangle J$ and one outside that symmetric difference, which is possible for $N\ge10$. Changing the signs of these two Majoranas is a determinant-one rotation and changes the sign of $h_Ih_J$. Thus $\mathbb E h_Ih_J=0$.

Determinant-one signed permutations act transitively on quartic supports, so all diagonal variances are equal. Quartic orthogonality and the normalization in (1) give

$$
\sum_I\mathbb E h_I^2=\mathbb E\tau(H_N^{{\rm aux}\,2})=1.
$$

Therefore

$$
\boxed{\mathbb E h_Ih_J=\frac{\delta_{IJ}}{\binom N4}.}
\tag{9}
$$

These are exactly the centered coefficient covariances of the variance-one iid SYK model. The rotated law is nevertheless not jointly Gaussian. Matching this covariance does not restore independence, nor does it make this comparison law a perturbation of the iid coefficient law in total variation.

## The missing condition is explicit

Before rotation the $s$ independent spectator bilinears $Z_a$ commute with the Hamiltonian. After rotation their conjugates remain quadratic conserved observables. Thus the ensemble fails the proved iid coercivity on quadratic observables and is not offered as matching all known iid constraints.

The covariance family also has extensive covering entropy. For the common central bath state, two different occupation patterns have covariance matrices at operator-norm distance exactly two, because their bath blocks agree and a spectator canonical block changes sign. Rotation preserves that distance. Any operator-norm net of radius less than one therefore needs at least $2^{s-1}$ centers. The subexponential-entropy hypothesis in [orientation-criterion.md](orientation-criterion.md) fails by a linear amount.

This comparison proves a precise limitation: quartic homogeneity, spin invariance, matching coefficient covariance, simple selected spectrum, and all the new global eigenstate excitation restrictions do not together imply strong fixed-mode ETH. A successful iid proof must use additional interacting information that suppresses or organizes the large-polarization directions. The exact quadratic charges expose one such missing condition; the full iid law remains essential.
