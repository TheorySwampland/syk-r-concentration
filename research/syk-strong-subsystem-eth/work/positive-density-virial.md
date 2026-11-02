# Positive-density exclusion for exact eigenstates

Status: proposed complete derivation, not independently reviewed. The exact three-annihilator square closure in [creation-derivative-bootstrap.md](creation-derivative-bootstrap.md), combined with the joint virial identity already established in [joint-virial-contraction.md](joint-virial-contraction.md), extends the excitation cutoff to a fixed positive fraction of the modes. Every exact eigenstate has extensive optimized quasiparticle number and an extensive deficit from maximal Gaussian covariance. The target strong subsystem ETH proposition remains unresolved.

The [entry](../ENTRY.md) was reread in full on resumption. This note records the new consequence of the square closure and the additional rotation-invariant flattening estimate needed at positive density. It does not repeat the unchanged local virial mass-propagation proof.

## Result

Let $N=2n$. For every orthogonal Majorana frame $R$, write $\mathcal N_R$ for its quasiparticle number, $P_{R,r}=\mathbf1_{\{\mathcal N_R\le r\}}$, and $\Omega_R$ for its Gaussian vacuum. There are absolute constants $\rho_0,c,C,\alpha>0$ such that, with probability at least $1-Ce^{-cn}$, simultaneously for every normalized exact eigenstate at every energy and every frame,

$$
\boxed{
\langle\psi,P_{R,r}\psi\rangle
\le C\left(\frac{r+24}{\rho_0n+24}\right)^\alpha,
\qquad0\le r\le\rho_0n.
}
\tag{1}
$$

Both components of the orthogonal frame space are included. In particular,

$$
\boxed{
\inf_R\langle\psi,\mathcal N_R\psi\rangle\ge cn,
\qquad
\sup_R|\langle\Omega_R,\psi\rangle|^2\le Cn^{-\alpha}.
}
\tag{2}
$$

For every deterministic sequence $r_n=o(n)$, (1) gives the genuinely uniform conclusion

$$
\sup_{\substack{H\psi=E\psi\\\|\psi\|=1}}\ \sup_R
\langle\psi,P_{R,r_n}\psi\rangle
\xrightarrow{\Pr}0.
\tag{3}
$$

Thus no exact eigenstate places nonvanishing weight in a sublinear excitation sector of any optimized frame. Arbitrary tails in higher sectors are retained, and the statement includes every vector in a degenerate eigenspace.

For the bilinear covariance $\Gamma_{ab}=\langle\psi,i\gamma_a\gamma_b\psi\rangle$, the corresponding consequence is

$$
\boxed{
\sum_{a<b}|\Gamma_{ab}|^2\le(1-c)n.
}
\tag{4}
$$

This is a fixed fractional deficit from the maximal value $n$. It is not a subextensive upper bound.

A quasimode corollary also extends to the positive-density range: for every normalized vector supported in $\mathcal N_R\le r\le\rho_0n$,

$$
\inf_{E\in\mathbb R}\|(H-E)\psi\|
\ge\frac c{\sqrt{r+4}}.
\tag{5}
$$

No constants in these statements are optimized.

## The new square closure

Let $C_R^\dagger$ be the pure four-creation part of the Hamiltonian in a frame, with coefficient four-form $c_R$. Let $c_{R,i}$ annihilate the three-form $\iota_i c_R$, and set

$$
\mathcal A_R\psi=(c_{R,i}\psi)_i,
\qquad W_R=\mathcal A_R^*\mathcal A_R.
$$

The [complete square-closure proof](creation-derivative-bootstrap.md) establishes, with failure $e^{-cn^2\log n}$, simultaneously for every frame and every $3\le r\le n/2$,

$$
\boxed{
\|W_R|_{\mathcal F_r(R)}\|
\le C\left[
\frac rn\log\frac{en}{r}
+\frac{r^{3/2}\log n}{n^2}
\right].
}
\tag{6}
$$

Since $\mathcal A_R$ lowers particle number by exactly three, the same estimate, with harmless constant shifts at small $r$, controls $\|\mathcal A_RP_{R,r}\|^2$ by taking the maximum over sectors.

The mechanism is an exact positive-map identity for the *same* random four-form. If $\mathcal A_c=\sum_Ic_IB_I$ and $\Phi_r(X)=\sum_IB_I^*XB_I$, then $\Phi_r(\mathcal A_c\mathcal A_c^*)$ closes in the five lifted reduced matrices of $c$. The negative one- and three-particle coefficients can be retained with their sign, and the four-particle term obeys

$$
C^\dagger C\le\frac{n-r+4}{16}W_R.
$$

After Gaussian decoupling, the conditional variance consequently satisfies

$$
V(c)\le\frac Cn\left[W_R+(r/n)^3Z(c)I\right],
\qquad
Z(c)=\|c\|^2+n^2\|c_{2|2}\|^2,
$$

with bounded Gaussian moments for $Z$. A self-consistent matrix-norm estimate gives the fixed-frame bound $\mathbb E\|W_R\|\le C(r/n)\log(en/r)$. Its small scalar Gaussian Lipschitz constant then absorbs the net of all optimized frames. The error contributed by that net is the second term in (6), which tends to zero even at fixed density.

Thus (6) is not a reapplication of the earlier direct rectangular Gaussian bound. The previous growing factor $r^4\log n/n^3$ has disappeared.

## A flattening bound with no frame-net loss

The prior joint virial estimate used $\|c_{2|2}\|\le C\sqrt{\log n}/n$. At a fixed density, that extra logarithm would be too large after lifting a degree-four remainder. A rotation-invariant estimate removes it.

View the full real normalized Majorana coefficient tensor as a four-form $T\in\Lambda^4\mathbb R^{2n}$. Its two-versus-two flattening $\mathcal T$ acts on $\Lambda^2\mathbb R^{2n}$; an entry is an oriented quartic coefficient when the two pairs are disjoint, and zero otherwise. Every independent Gaussian coefficient occurs in only a fixed number of entries. Therefore the vectorized Gaussian covariance of $\mathcal T$ is bounded by $C/\binom{2n}{4}$ times the identity.

The matrix dimension is $\binom{2n}{2}=O(n^2)$. A fixed-radius net in its two unit spheres gives $\mathbb E\|\mathcal T\|\le C/n$, while its Gaussian Lipschitz constant is $Cn^{-2}$. Hence

$$
\Pr[\|\mathcal T\|>C/n]\le Ce^{-cn^2}
\tag{7}
$$

after choosing a fixed sufficiently large constant.

Under an orthogonal Majorana rotation, the flattening transforms by conjugation with $\Lambda^2R$, so its operator norm is unchanged. The complex pure-creation flattening $c_{R,2|2}$ is a compression of the complexification of $\mathcal T$ to the isotropic creation coordinates, up to a fixed normalization factor. Consequently (7) implies

$$
\boxed{\sup_R\|c_{R,2|2}\|\le C/n.}
\tag{8}
$$

No union over frames is used in (8). The remaining coefficient estimates from the prior proof still apply uniformly: $\|c_R\|^2=1+o(1)$, $\|c_{R,1|3}\|+\|c_{R,3|1}\|\le Cn^{-1/2}$, bounded top normal-order coefficient norm, and the stated smaller quadratic normal-order terms.

## Positive virial through fixed density

Retain the established exact definitions

$$
Q_R=i(C_R-C_R^\dagger),
\qquad K_R=i[H,Q_R],
\qquad D_{R,i}=[H,a_{R,i}^\dagger].
$$

The joint factorization proved in [joint-virial-contraction.md](joint-virial-contraction.md) is

$$
K_R=2\|c_R\|^2I
-(\mathcal A_R^*D_R+D_R^*\mathcal A_R)
+E_{R,4}+E_{R,4}^*+E_{R,2}+E_{R,2}^*.
\tag{9}
$$

It includes all degree-six single-contraction terms from the shared quartic tensor. The exact full derivative current gives $\|D_R\|\le C$ simultaneously in all frames, with failure $Ce^{-cn}$.

Equation (8) improves the degree-four coefficient estimate in that factorization to

$$
\|E_{R,4}\|_{\mathrm{coeff}}\le C/n,
\qquad
\|E_{R,2}\|_{\mathrm{coeff}}\le Cn^{-1/2}.
$$

Lifting with the particle-number reduced-density-matrix bound now gives

$$
\boxed{
\|P_{R,r}(K_R-2\|c_R\|^2I)P_{R,r}\|
\le C\left[
\|\mathcal A_RP_{R,r}\|
+\frac{r+4}{n}
+\sqrt{\frac{r+4}{n}}
\right].
}
\tag{10}
$$

For $r\le\rho n$, (6) bounds its right-hand side by

$$
C\left[\sqrt{\rho\log(e/\rho)}+\rho+\sqrt\rho\right]+o(1),
\tag{11}
$$

uniformly over all frames. Choose a sufficiently small fixed $\rho_0>0$ so that (11) is below one, with room to cover $r\le2\rho_0n+12$. Since $\|c_R\|^2=1+o(1)$ uniformly, this proves

$$
\boxed{
P_{R,r}K_RP_{R,r}\ge P_{R,r},
\qquad0\le r\le2\rho_0n+12,
}
\tag{12}
$$

on an event of failure at most $Ce^{-cn}$. This is a physical operator inequality on excitation spaces of dimension $\exp(c'n)$ for a fixed positive $c'$; it is no longer confined to subexponential excitation spaces.

## Transfer and consequence

The prior current argument already gives the global bounds

$$
\|Q_RP_{R,r}\|+\|H_{\mathrm{chg},R}P_{R,r}\|
\le C\sqrt{r+4}
$$

at every particle number, so no boundary-norm restriction remains at positive density. Applying the unchanged localized virial identity to an exact eigenstate yields

$$
F(r)\le C(r+4)[F(r+4)-F(r-9)],
\qquad0\le r\le\rho_0n.
$$

Its dyadic mass-propagation argument gives (1), hence (2)–(3). The virial residual inequality gives (5).

For completeness, if $\lambda_1,\ldots,\lambda_n\in[0,1]$ are the canonical covariance singular values, then

$$
\min_R\langle\mathcal N_R\rangle
=\frac12\sum_i(1-\lambda_i),
\qquad
\sum_{a<b}|\Gamma_{ab}|^2=\sum_i\lambda_i^2.
$$

Since $1-\lambda_i^2\ge1-\lambda_i$, (2) implies (4). Equivalently, the Gaussian state with the same covariance has extensive entropy: its occupations $p_i=(1-\lambda_i)/2$ obey $\sum_i p_i\ge cn$, and $h(p_i)\ge2(\log2)p_i$ for $0\le p_i\le1/2$, so $\sum_i h(p_i)\ge cn$. This is the entropy of that covariance-matched Gaussian state; the exact eigenstate itself is pure.

## Remaining distinction

The square closure establishes a qualitatively stronger global restriction on iid quartic eigenstates: every optimized sublinear excitation sector captures vanishing weight, and the minimum mean excitation is a positive fraction of the mode count. It does not imply that each canonical covariance singular value vanishes. A fixed number of highly polarized modes, or even a smaller positive fraction of them, is compatible with the proved fractional deficit.

Accordingly (4) does not yield subextensive total covariance, and the [orientation obstruction](orientation-criterion.md) remains relevant to any attempted all-eigenstate union bound. The one-pure-mode quasimodes in [resonant-kernel-obstruction.md](resonant-kernel-obstruction.md) also remain compatible with the result: their bath can have extensive excitation complexity in every optimized global frame. No proof or counterexample for the original strong subsystem ETH proposition is claimed.
