# Conditional covariance decay under quartic noise

Status: an exact-eigenstate conditional estimate for the actual iid quartic ensemble. At every fixed coefficient OU time greater than \(\log 2\), the conditional mean of every ordered eigenstate covariance is exponentially small, simultaneously in the eigenstate index. Consequently every label POVM selected using the original disorder has nearly thermal conditional mean overlap when transplanted to the new ordered eigenstates. The effects cannot be reoptimized after the new disorder is observed. No same-Hamiltonian strong ETH conclusion is obtained. The derivation awaits independent review.

The entry was reread in full before this continuation. The input is the proved complementary-support chaos selection rule in [hyperpfaffian-dephasing.md](hyperpfaffian-dephasing.md), not an inverse-gap estimate. This note concerns a different statistic from the general adaptive-operator comparison in [finite-noise-dephasing.md](finite-noise-dephasing.md).

## Uniform conditional mean

Let \(D=2^{N/2-1}\), order the positive-parity eigenstates by increasing energy, and write

$$
\Gamma_j(J)_{ab}=\langle\psi_j(J),i\gamma_a\gamma_b\psi_j(J)\rangle
\quad(a\ne b),\qquad \Gamma_j(J)_{aa}=0.
$$

The selected-sector spectrum is simple almost surely. These matrices are real antisymmetric contractions and satisfy \(\|\Gamma_j\|_F^2\le N\). No central-band restriction is imposed in this notation.

For independent standard Gaussian quartic coefficients \(G\), put

$$
J_t=e^{-t}J+\sqrt{1-e^{-2t}}G,
\qquad
\overline\Gamma_{j,t}(J)=\mathbb E_G[\Gamma_j(J_t)\mid J].
\tag{1}
$$

Here \(t\) is coefficient OU time. For every deterministic ordered index \(j\) and every \(a\ne b\), the scalar entry \(\Gamma_j(J)_{ab}\) has no Gaussian chaos below degree

$$
p_N=(N-2)/4.
$$

The reason is the complementary-support character already established in the cited note: changing the sign of all quartic coefficients incident to Majorana label \(r\) is implemented by a sector-preserving antiunitary, leaves the ordered spectrum unchanged, and changes this entry's sign exactly when \(r\notin\{a,b\}\). A contributing Hermite monomial must cover all \(N-2\) complementary labels, requiring at least \((N-2)/4\) quartic factors.

The OU semigroup multiplies chaos degree \(k\) by \(e^{-kt}\). Summing the resulting squared \(L^2\) contraction over matrix entries and all ordered eigenstates gives

$$
\boxed{
\mathbb E_J\sum_{j=1}^D
\|\overline\Gamma_{j,t}(J)\|_F^2
\le DN e^{-2p_Nt}.
}
\tag{2}
$$

Thus, for every \(t\ge0\) and \(u>0\),

$$
\boxed{
\Pr_J\left[
\max_{j\le D}\|\overline\Gamma_{j,t}(J)\|_{\mathrm{op}}>u
\right]
\le\frac{DN e^{-(N-2)t/2}}{u^2}.
}
\tag{3}
$$

This is a bound on the maximum of the conditional means. The maximum is not moved inside the conditional expectation.

For an explicit exponential form, fix \(t>\log 2\), write \(d=t-\log 2>0\), and take \(u_N=e^{-dN/8}\). Then

$$
\boxed{
\Pr_J\left[
\max_{j\le D}\|\overline\Gamma_{j,t}(J)\|_{\mathrm{op}}
>e^{-dN/8}
\right]
\le\frac{Ne^t}{2}e^{-dN/4}.
}
\tag{4}
$$

The fixed threshold \(\log 2\) is the cost of combining the available chaos order with the full exponential eigenstate count by this second-moment argument. No claim of optimality is made.

## Every original-disorder label selector

Allow arbitrary positive effects \(X_{j,s}(J)\) on \(\mathbb C^N\), measurable in the original coefficients, satisfying

$$
X_{j,s}(J)\succeq0,
\qquad
\sum_{j=1}^D\sum_{s=\pm1}X_{j,s}(J)=I_N.
\tag{5}
$$

There is no rank, orbit-invariance, spectral-only, or low-complexity restriction on these original-disorder effects. They may in particular be an optimal common-envelope selector for \(H(J)\). Define the transplanted signed payoff

$$
Z_t(J,G)=\frac1N
\sum_{j,s}s\operatorname{Tr}\bigl(X_{j,s}(J)i\Gamma_j(J_t)\bigr).
\tag{6}
$$

Conditioning on \(J\), positivity and the trace budget \(\sum_{j,s}\operatorname{Tr}X_{j,s}=N\) imply the deterministic inequality

$$
\boxed{
\left|\mathbb E_G[Z_t(J,G)\mid J]\right|
\le\max_{j\le D}
\|\overline\Gamma_{j,t}(J)\|_{\mathrm{op}}.
}
\tag{7}
$$

The event in (4) therefore controls the conditional signed payoff of every selector (5) simultaneously, without a union bound over selectors. This is the gain from taking the conditional covariance estimate in operator norm before optimizing the label effects.

The lift in [selector-majorana-lift.md](selector-majorana-lift.md) makes (7) an exact stationary-state statement. Let \(P_{j,+}(J_t)\) be the fresh positive-parity projector and \(P_{j,-}(J_t)\) its particle-hole partner. Set

$$
\rho_t(J,G)=\frac1N\sum_{j,s}
X_{j,s}(J)\otimes P_{j,s}(J_t),
\qquad
V(e_a\otimes\psi)=\gamma_a\psi.
$$

For each realization, this state has label marginal \(I_N/N\) and commutes exactly with \(I_N\otimes H(J_t)\) and \(I_N\otimes P\). Moreover

$$
\operatorname{Tr}(\rho_t V^\dagger V)=1-Z_t(J,G).
$$

Consequently, on the event in (4), every original-disorder selector obeys

$$
\boxed{
\left|
\mathbb E_G[\operatorname{Tr}(\rho_t V^\dagger V)\mid J]-1
\right|\le e^{-dN/8}.
}
\tag{8}
$$

The transplanted state is not asserted to remain supported in the fresh central band: ordered indices selected from the old band need not remain there under a finite noise step. The estimate is instead valid for the entire fresh spectrum. Restricting or reassigning effects after observing \(J_t\) would require an additional argument.

## What is interaction-specific, and what remains

Unlike spin-orientation concentration alone, the proof uses the quartic complementary-support character for each fixed ordered eigenstate. For quadratic SYK, the corresponding antiunitary transformation changes the ordered-energy relation, so this fixed-index high-chaos input cannot simply be imported from the free control. This distinction does not by itself establish an amplitude estimate.

The new result is conditional mean isotropization of the whole exact covariance family, at a fixed noise time, and its uniform consequence for frozen original-disorder label effects. It is not a bound on \(\mathbb E_G\max_j\|\Gamma_j(J_t)\|\), on the magnitude of the realized payoff, or on a selector optimized after the fresh coefficients are known.

In particular, the iid law makes \(J_t\) marginally identical to \(J\), but that does not identify \(X_{j,s}(J)\) with a fresh optimizer \(X_{j,s}(J_t)\). The missing same-Hamiltonian step is a justified comparison with that reoptimization, or another estimate suppressing its possible gain. The original strong-ETH supremum and the exactly stationary common-envelope optimum remain unresolved.
