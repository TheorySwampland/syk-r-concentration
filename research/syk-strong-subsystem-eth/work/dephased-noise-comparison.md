# Quantitative comparison of diagonal and coherent noise

Status: the diagonal-value noise is proved to be an $O(N^{-1})$ fraction of the total quartic commutator noise, uniformly in the realized eigenbasis and without truncating gaps. This removes one independent positive term from the quadratic completed-square comparison. It does not control the mixed coherent term or suppress diagonal amplitudes by itself. The new derivation has not received independent review.

The [entry](../ENTRY.md) was read in full. The notation and exact Hessian formula from [dephased-convex-flow.md](dephased-convex-flow.md) are used without rederiving them.

The subsequent [regularized current calculation](regularized-coherent-current.md) proves an exact first-chaos regression and a positive averaged comparison at finite resolution for the actual iid law. Its higher-chaos energy dominates at the established logarithmic resolution; it does not close the unregularized coherent term below. [Buffered Gaussian cutoffs](buffered-gaussian-cutoff.md) separately quantify the boundary cost of a suitable typical-event restriction.

## Uniform comparison

Let $\mathcal D=\mathcal D_H$ be the dephasing of any simple Hermitian $H$ in the positive-parity sector, and let $K$ be any anti-Hermitian matrix with $\tau K=0$. For the actual quartic Gaussian directions

$$
V_I=\Gamma_I/\sqrt M,
\qquad M=\binom N4,
\qquad \Sigma_4(X)=\sum_IV_IXV_I,
$$

define

$$
\mathcal P(K)=\sum_I\|[V_I,K]\|_{2,\tau}^2,
\qquad
\mathcal G_H(K)=\sum_I\|\mathcal D[V_I,K]\|_{2,\tau}^2.
$$

**Proved.** For all sufficiently large $N$ there is an absolute constant $C$ such that

$$
\boxed{\quad
\mathcal G_H(K)\le\frac C N\,\mathcal P(K).
\quad}
\tag{1}
$$

This is deterministic in $H$ and $K$. In particular it applies to the exact reduced-resolvent matrix $K=\mathcal R_H(A)$, even if its norm is very large because of microscopic gaps.

### Proof

The supplied quartic transition-frame estimate gives an absolute $C_4$ such that, for unit $u$ and arbitrary $v$,

$$
\sum_I|\langle u,V_Iv\rangle|^2
\le\alpha_N\|v\|^2,
\qquad \alpha_N=\frac{C_4N^2}{M}=O(N^{-2}).
$$

For an energy eigenvector $\psi_j$, anti-Hermiticity of $K$ implies

$$
\langle\psi_j,[V_I,K]\psi_j\rangle
=2\operatorname{Re}\langle\psi_j,V_IK\psi_j\rangle.
$$

Therefore

$$
\sum_I|[V_I,K]_{jj}|^2
\le4\alpha_N\|K\psi_j\|^2.
$$

Summing over $j$ with normalized trace yields

$$
\mathcal G_H(K)\le4\alpha_N\|K\|_{2,\tau}^2.
\tag{2}
$$

On the other hand, the exact quartic-channel identity and its parity-sector spectral gap give

$$
\mathcal P(K)
=2\langle K,(I-\Sigma_4)K\rangle_{2,\tau}
\ge2\gamma_N\|K\|_{2,\tau}^2,
$$

where

$$
\gamma_N=\frac{16(N-4)}{N(N-1)}\asymp N^{-1}.
$$

The gap applies to the complex traceless Hilbert–Schmidt subspace, hence also to anti-Hermitian $K$. Combining these bounds proves (1), with the explicit ratio $2\alpha_N/\gamma_N=O(N^{-1})$.

Both sides retain the same exact inverse-gap matrix when $K=\mathcal R_H(A)$. Thus (1) does not hide a nearest-gap or level-spacing replacement.

## Consequence for the quadratic flow

Set $B=\mathcal D_H(A)$, $K=\mathcal R_H(A)$,

$$
M_I=-\mathcal R_H[V_I,B],
\qquad W_I=[V_I,K],
\qquad \mathcal O=I-\mathcal D_H.
$$

The exact local generator is

$$
\mathcal L\tau B^2
=2\mathcal G_H(K)
-2\sum_I\|M_I\|_{2,\tau}^2
-4\sum_I\langle M_I,\mathcal O W_I\rangle_{2,\tau}.
$$

Equation (1) gives the genuine quantitative bound

$$
\mathcal L\tau B^2
\le\frac{C}{N}\mathcal P(K)
-2\sum_I\|M_I\|_{2,\tau}^2
-4\sum_I\langle M_I,\mathcal O W_I\rangle_{2,\tau}.
\tag{3}
$$

The diagonal-value carré-du-champ is therefore a small fraction of the full commutator Dirichlet energy. Most of that noise remains off diagonal in the realized energy basis. This quantifies why a large total projector-noise rate need not give a comparable direct noise rate for a particular local diagonal.

It also isolates the comparison that is still needed. A useful lower bound on the pair dissipation is not sufficient unless the last, signed term in (3) is controlled at the same scale. The channel eigenoperator identity supplies an unweighted sign, but it does not supply a sign for this reduced-resolvent term.

## Higher convex weights

For $\phi(x)=x^{2p}$, the diagonal part of the positive weighted form obeys

$$
\sum_I\|\mathcal D_H W_I\|_{\phi,B}^2
\le4\alpha_N\,2p(2p-1)
\tau\bigl(|B|^{2p-2}K^\dagger K\bigr).
$$

This follows by retaining the diagonal weight $2p(2p-1)a_j^{2p-2}$ in the proof of (2). It is an exact weighted susceptibility bound, not a closed bound by $\tau B^{2p}$.

The unweighted channel gap cannot simply be applied inside this state-dependent diagonal weight. No uniform $O(N^{-1})$ ratio between the two weighted forms is claimed for $p>1$.

## Limit of the comparison

The common current $\mathcal P(K)$ can diverge near a small gap, and the coherent mixed term can be comparable to the pair term. Accordingly, (3) is not yet amplitude or exceptional-count suppression. The companion [comparison obstruction](dephased-comparison-obstruction.md) tests proposed pointwise damping bounds inside the permitted quartic class, with the small gap kept explicit. It does not assert that those exceptional realizations have nonvanishing probability under the iid ensemble as $N\to\infty$.
