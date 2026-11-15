# Resonant Gram averages and the actual Schur law

Research date: 2026-11-15. Status: exact conditional averages, channel identities, and obstructions below are derived, pending independent review. They do not control the full Schur-selected vector near a zero of its Hermitian part.

## The scalar pivot survives the shared remainder

Use the actual split

\[
B_+=tI+B_{0,+},\qquad
B_-=-tI+B_{0,-},\qquad
t\sim N(0,\sigma^2),\quad \sigma^2=M^{-1},
\]

where \(t\) is independent of \(B_{0,+},B_{0,-}\) and \(V\). The two matrices \(B_{0,\pm}\) share the overlap-zero quartic coefficients but have independent overlap-two noises.

A bare eigenbasis of \(B_+\) can be selected independently of \(t\), since adding \(tI\) changes only the eigenvalues. This remains true when its eigenvectors depend on all shared quartic coefficients and on \(W_+\).

Let \(T_\psi\) be any selected off-diagonal error map for such a vector, with real adjoint understood, and write

\[
\mathcal G_\psi=T_\psi^*T_\psi.
\]

For example, its columns can be the \(4q\) overlap-three vectors in [self-energy damping](self-energy-damping.md). Condition on \(B_{0,+},B_{0,-}\) and on \(\psi\), leaving the scalar pivot random. With

\[
R_-(E,\eta)
=\bigl[(B_{0,-}-t-E)^2+\eta^2I\bigr]^{-1},
\]

functional calculus gives the exact weighted Gram identity

\[
\boxed{\quad
\eta\,\mathbb E_t[T_\psi^*R_-(E,\eta)T_\psi]
=
\pi T_\psi^*
(P_\eta*\phi_{\sigma^2})(B_{0,-}-E)
T_\psi,
\quad}
\tag{1}
\]

where \(P_\eta(x)=\eta/[\pi(x^2+\eta^2)]\) and \(\phi_{\sigma^2}\) is the centered Gaussian density of variance \(\sigma^2\).

Consequently

\[
\eta\,\mathbb E_t[T_\psi^*R_-T_\psi]
\le
\pi\sqrt{\frac{M}{2\pi}}\,\mathcal G_\psi.
\tag{2}
\]

On the event \(\|B_{0,-}-E\|\le L\), for \(0<\eta\le1\),

\[
\eta\,\mathbb E_t[T_\psi^*R_-T_\psi]
\ge
\frac{\pi}{2}\phi_{\sigma^2}(L+1)\,\mathcal G_\psi.
\tag{3}
\]

For (3), integrate the Lorentzian over \(|t-x|\le\eta\), where \(|x|\le L\); its integral is \(\pi/2\), while the Gaussian density is at least \(\phi_{\sigma^2}(L+1)\).

These are actual conditional matrix inequalities. They do not assume independence of the bare eigenvector from the shared diagonal coefficients.

## The bare on-shell identity has variance four

If

\[
B_{0,+}\psi_j=\varepsilon_j\psi_j,
\qquad
E_j(B_+)=\varepsilon_j+t,
\]

then

\[
B_--E_j(B_+)=B_{0,-}-\varepsilon_j-2t.
\]

Therefore the on-shell version of (1) is

\[
\eta\,\mathbb E_t
\left[
T_{\psi_j}^*
R_-(E_j(B_+),\eta)T_{\psi_j}
\right]
=
\pi T_{\psi_j}^*
(P_\eta*\phi_{4/M})(B_{0,-}-\varepsilon_j)
T_{\psi_j}.
\tag{4}
\]

In particular its upper bound is

\[
\pi\sqrt{\frac{M}{8\pi}}\,\mathcal G_{\psi_j}.
\]

An explicit lower bound analogous to (3) holds on
\(\|B_{0,-}-\varepsilon_j\|\le L\), with \(\phi_{4/M}(L+1)\).

The identity is valid for every member of a measurably chosen bare eigenbasis. It does not apply after replacing \(E_j(B_+),\psi_j\) by a full-Hamiltonian eigenpair, whose dependence on \(t\) is not a scalar translation.

## Exact resonant-projection mean

For an interval \(I\),

\[
\mathbb E_t\mathbf1_I(B_{0,-}-t)
=
\int_I\phi_{\sigma^2}(B_{0,-}-x)\,dx.
\]

Thus

\[
\mathbb E_t
[T_\psi^*\mathbf1_I(B_-)T_\psi]
\le |I|\sqrt{\frac{M}{2\pi}}\,\mathcal G_\psi.
\tag{5}
\]

For \(I=[E-\delta,E+\delta]\), \(0<\delta\le1\), and
\(\|B_{0,-}-E\|\le L\), the corresponding lower bound is

\[
2\delta\,\phi_{\sigma^2}(L+1)\,\mathcal G_\psi.
\tag{6}
\]

The on-shell formula uses the same variance-\(4/M\) replacement as (4). These estimates quantify the resonant mean even when the error map is selected from the opposite bare block and inherits its shared-disorder dependence.

## What conditional qubit symmetry does give

Condition on the overlap-zero outside quartic matrix \(D_{{\rm out},s}\) and on \(t\). The law of

\[
W_s=\sqrt{\frac2M}
\sum_{a=1}^3\sum_{u<v}g_{a,uv}^{(s)}
\,\sigma_a\otimes F_{uv}^{(s)}
\]

is invariant under independent qubit conjugation \(U\otimes I\), \(U\in SU(2)\). Therefore, for bounded Borel \(f\),

\[
\mathbb E_{W_s}f(B_s)
=
I_2\otimes K_{f,s}(D_{\rm out},t).
\tag{7}
\]

The operator \(K_{f,s}\) need not be scalar on the outside spin space. This is visible already from the first moment:

\[
\mathbb E_{W_s}B_s
=I_2\otimes(stI+D_{{\rm out},s}).
\]

Hence one cannot condition on the shared quartic matrix and then replace (7) by a normalized trace times the full identity.

After also averaging the outside quartic coefficients, Spin\((q)\) covariance and irreducibility of the chiral spin representation do make the full averaged operator scalar. This latter average cannot be factored past a bare eigenvector that depends on the same outside coefficients. Equations (1)–(6) avoid that problem by averaging the independent scalar pivot instead.

## Conditional transition formula after the qubit twirl

There is an exact remaining correlation after averaging both independent sector noises and the off-diagonal Gaussian coefficients.

Let \(n_{\rm out}=d/2\), let \(\tau_{\rm out}\) be normalized trace on the outside positive-parity spin space, and define the odd Clifford channels between opposite outside parities by

\[
\mathcal E_r(X)
=
\binom qr^{-1}
\sum_{\substack{A\subset S^c\\|A|=r}}
\Gamma_A X\Gamma_A^*,
\qquad r=1,3,
\tag{8}
\]

where \(\Gamma_A\) is an odd unitary Clifford monomial mapping the negative outside parity space to the positive one. Its phase is irrelevant.

Condition on the shared outside quartic coefficients and \(t\). For nonnegative bounded \(f,g\), independence and (7) give

\[
\begin{aligned}
\frac1d\mathbb E_{W_+,W_-,V}
\operatorname{Tr}\bigl[f(B_+)Vg(B_-)V^*\bigr]
=\frac4M\Big[
&q\,\tau_{\rm out}\bigl(K_{f,+}\mathcal E_1(K_{g,-})\bigr)\\
&+\binom q3\,
\tau_{\rm out}\bigl(K_{f,+}\mathcal E_3(K_{g,-})\bigr)
\Big].
\end{aligned}
\tag{9}
\]

The four inside odd Clifford maps contribute a factor four; their inside trace is two, which cancels the qubit factor in \(d=2n_{\rm out}\). Overlap-three quartics give the outside grade-one channel, and overlap-one quartics give the outside grade-three channel.

Formula (9) retains the shared-disorder correlation in \(K_{f,+},K_{g,-}\). It is not the product of their normalized traces.

The channel algebra is explicit. On an even outside Clifford monomial of grade \(p\), put \(x=q-2p\). The eigenvalues of the two channels, using the same labels on the two parity spaces, are

\[
\kappa_1(p)=\frac{x}{q},
\qquad
\kappa_3(p)=
\frac{x^3-(3q-2)x}{q(q-1)(q-2)}.
\]

Thus the normalized full off-diagonal channel

\[
\mathcal E_{\rm off}
=
\frac{q\mathcal E_1+\binom q3\mathcal E_3}
{q+\binom q3}
\]

has multiplier

\[
\kappa_{\rm off}(p)
=
\frac{x(x^2-3q+8)}
{q(q^2-3q+8)}.
\tag{10}
\]

This follows by averaging the sign \((-1)^{|A\cap B|}\) of Clifford conjugation. It is a Krawtchouk sum, with no assumption about eigenvector statistics.

For comparison, the normalized covariance channel of \(W_s\) has multiplier
\[
\kappa_2(p)=\frac{(q-2p)^2-q}{q(q-1)}
\]
on the qubit-identity component, and \(-\kappa_2(p)/3\) on a qubit-Pauli component. The total variance of \(W_s\) is \(6\binom q2/M\).

These channels do not give a deterministic one-step flatness estimate. For rank-one \(X\), the rank of \(\mathcal E_{\rm off}(X)\) is at most \(q+\binom q3\). This is smaller than \(n_{\rm out}\) for every target \(N\ge34\). One can therefore choose another rank-one positive operator orthogonal to its image. A positive lower bound for (9) in terms of the two traces alone cannot hold for arbitrary inputs. Whether the actual \(K_{f,\pm}\) avoid this obstruction remains a distributional question.

## Bare-sector density and rare-resonance domination

The bare sector itself has a simple density bound. Since \(B_-=-tI+B_{0,-}\),

\[
\rho_-(E)
=
\int \phi_{1/M}(E-x)\,\mu_{B_{0,-}}(dx).
\tag{11}
\]

It is smooth, strictly positive, and bounded by \(\sqrt{M/(2\pi)}\). This uses only its independent scalar pivot and is not a bound for the full coupled Hamiltonian.

For a deterministic unit vector \(\psi\), independent of \(B_-\) and \(V\), full \(SU(2)\times\operatorname{Spin}(q)\) invariance gives

\[
\mathbb E_{B_-}R_-(E,\eta)
=
\frac{\operatorname{Im}m_-(E+i\eta)}{\eta}I.
\]

There are \(m_{\rm off}=4q+4\binom q3\) independent off-diagonal unitary coefficients. Hence

\[
\mathbb E\langle\psi,\operatorname{Im}\Sigma_+\psi\rangle
=
\frac{m_{\rm off}}M
\operatorname{Im}m_-(E+i\eta)
\longrightarrow
\frac{\pi m_{\rm off}}M\,\rho_-(E)>0.
\tag{12}
\]

The selected overlap-three family alone gives the same formula with \(m_{\rm off}\) replaced by \(4q\).

At every fixed \(N,E\), however, \(B_--E\) is invertible almost surely, because of the scalar Gaussian shift. For almost every fixed realization,

\[
\operatorname{Im}\Sigma_+
=
\eta V[(B_--E)^2+\eta^2I]^{-1}V^*
=O(\eta)
\]

in operator norm. Thus the nonzero mean in (12) is carried by increasingly rare resonances. The damping forms are not uniformly integrable as \(\eta\downarrow0\). A positive resonant mean cannot be converted into a lower-tail or inverse-moment estimate by Jensen's inequality.

## Two exact obstructions to an absorption-only target

First, a narrow resonant projector is often zero. For fixed \(B_{0,-}\),

\[
\mathbb P_t\bigl(\mathbf1_{[E-\delta,E+\delta]}(B_-)\ne0\bigr)
\le
2d\delta\sqrt{\frac{M}{2\pi}}.
\tag{13}
\]

The relevant scalar shifts form a union of at most \(d\) intervals. Its complement has positive Gaussian probability for every finite interval, and the probability in (13) tends to zero as \(\delta\downarrow0\) at fixed \(N\). Therefore an unregularized negative moment of the smallest eigenvalue of the projected Gram is infinite. A theorem must condition on suitable occupancy or retain a nonresonant term; unconditional projected-Gram inverse moments cannot be the target.

Second, no regulator-independent negative moment of the actual total absorption can hold even for an adapted unit vector. Let

\[
Y_+=\eta I+\operatorname{Im}\Sigma_+.
\]

There is an event of fixed positive probability on which
\(\operatorname{dist}(\operatorname{spec}B_-,E)\ge\delta_0\)
and \(\|V\|\le L\). On that event,

\[
Y_+\le
\eta(1+L^2/\delta_0^2)I.
\]

Consequently, for every \(p>0\) and every measurably selected unit vector \(\psi_\eta\), including one depending on the full Schur complement,

\[
\mathbb E
\langle\psi_\eta,Y_+\psi_\eta\rangle^{-p}
\ge c_{N,E,p}\eta^{-p}.
\tag{14}
\]

This is an obstruction inside the actual Schur law, not an arbitrary-regulator example.

## Remaining analytic target

The pivot average supplies genuine resonant weighted-Gram means for independent bare vectors, including at their translated bare eigenenergies. Qubit symmetry supplies the exact conditional transition formula (9), while the shared outside disorder prevents a scalar factorization.

Equations (13)–(14) show that absorption alone cannot give the desired uniform spectral-density bound. A useful estimate must keep the event that the Hermitian Schur part is near zero together with its absorption, and must treat the vector selected on that event. The present identities do not control that joint adapted event. No full-SYK Wegner or microscopic counting theorem follows yet.
