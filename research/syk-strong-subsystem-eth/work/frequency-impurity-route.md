# Frequency-resolved impurity stability

Status: the scalar impurity transfer function is uniformly bounded on compact frequency intervals down to an explicit shrinking Laplace damping scale. An exact operator-resolvent identity retains the correlation structure lost by absolute Duhamel envelopes. It improves one factor in the frequency-domain gain, but does not yet close a longer-time two-root estimate. New deductions await independent review.

The [global regularity extension](dyson-global-regularity.md) now makes the scalar frequency bound global at this same damping scale. The [causal theorem](causal-dyson-stability.md) further proves exponential limiting response and explains why finite-bath zero atoms still obstruct uniform convergence at every damping parameter. The correlated full Liouvillian factor retained here remains uncontrolled.

The full entry and the current impurity proof were read before this continuation. The exact diagonal strong-ETH target and the coherent time-average obstruction remain distinct from the scalar stability statements below.

## Scalar input and notation

Use the exact impurity decomposition from [two-root factorization](two-root-factorization.md),

$$
K_N=a_NK_{N-1}+2i\gamma_1Q,
\qquad a_N^2=\frac{N-4}{N-1}.
$$

Set

$$
\phi_N(t)=c_{N-1}(a_Nt)^3,
\qquad
\Phi_N(z)=\int_0^\infty e^{-zt}\phi_N(t)\,dt,
\qquad
G_N(z)=\frac1{z+16\Phi_N(z)},
\quad\operatorname{Re}z>0.
$$

Thus $G_N$ is the Laplace transform of the exact finite-bath scalar Green function $g_N$. The limiting transforms are denoted $\Phi$ and $G$, with $\phi=c^3$.

The new [Dyson spectral regularity argument](dyson-spectral-regularity.md) proves

$$
\int_{\mathbb R}|c(t)|^4\,dt\le\frac12,
$$

and shows that the limiting bath measure $\nu=\mu^{*3}$ has a density bounded below on each compact frequency interval by a positive continuous function. With $z=\eta-i\omega$, it follows that, for every fixed $R<\infty$,

$$
\operatorname{Re}\Phi(\eta-i\omega)\ge d_R>0,
\qquad |\omega|\le R,\quad0<\eta\le1.
\tag{1}
$$

The proof of time integrability does not integrate a constant over all frequencies: it uses $b_\eta d_\eta\le\tfrac14\sqrt{b_\eta d_\eta}$, $\int b_\eta=\int d_\eta=\pi$, and Plancherel. The separate note retains all details.

## A finite-bath compact-frequency bound

Choose $\alpha>0$ small enough that the existing covariance comparison gives

$$
\sup_{0\le t\le T_N}|\phi_N(t)-\phi(t)|\le C N^{-1/4},
\qquad T_N=\alpha\log N.
$$

The harmless rescaling $a_N-1=O(N^{-1})$ is included using $|c'|\le4$. The precise power $1/4$ is not important.

For every $\eta>0$ and every real $\omega$, split the Laplace integral at $T_N$. Since both covariances have modulus at most one,

$$
|\Phi_N(\eta-i\omega)-\Phi(\eta-i\omega)|
\le C T_NN^{-1/4}+\frac{2e^{-\eta T_N}}\eta.
\tag{2}
$$

Take a fixed $A$ with $A\alpha>2$ and set

$$
\eta_N=A\frac{\log\log N}{\log N}.
$$

The right side of (2) tends to zero uniformly for $\eta_N\le\eta\le1$ and all real $\omega$. Combining with (1) proves the deterministic finite-bath estimate

$$
\boxed{
\operatorname{Re}\Phi_N(\eta-i\omega)\ge\frac{d_R}{2},
\qquad
|G_N(\eta-i\omega)|\le\frac1{8d_R},
\quad |\omega|\le R,\quad\eta_N\le\eta\le1,
}
\tag{3}
$$

for all sufficiently large $N$. The measures and transforms here already average over the bath disorder, so (3) is not a high-probability replacement of a realized bath resolvent.

## An integrated scalar gain

The positive-real identity for the transfer function is exact:

$$
\operatorname{Re}G_N(z)
=\bigl(\eta+16\operatorname{Re}\Phi_N(z)\bigr)|G_N(z)|^2,
\qquad z=\eta-i\omega.
\tag{4}
$$

For a causal Hilbert-space-valued forcing $F$ with $e^{-\eta t}F(t)\in L^2$, the linear response $x=g_N*F$ satisfies $\widehat x(z)=G_N(z)\widehat F(z)$. Equation (3) gives

$$
\int_{-R}^R\|\widehat x(\eta-i\omega)\|^2\,d\omega
\le\frac1{64d_R^2}
\int_{-R}^R\|\widehat F(\eta-i\omega)\|^2\,d\omega.
\tag{5}
$$

This retains scalar frequency cancellation and avoids the crude $1/\eta$ bound for $G_N$ on this band. It does not control forcing outside the band, nor does it assert a global $L^1$ norm for $g_N$. The established $c\in L^4$ and local spectral density bounds do not yet imply $c\in L^2$ or $c^3\in L^1$ globally.

## Exact connected operator-resolvent identity

The full impurity error has an additional unitary resolvent that must not be discarded. Write $K_b=a_NK_{N-1}$ and

$$
Q_b(v)=e^{ivK_b}Qe^{-ivK_b},
\qquad
R_b(v)=\frac{\{Q_b(v),Q\}}2-\phi_N(v)I,
\qquad \mathcal B(v)=\gamma_1R_b(v).
$$

Let $\mathcal L_N=\operatorname{ad}_{K_N}$ and $\mathcal L_b=\operatorname{ad}_{K_b}$. The exact Duhamel error in the impurity equation can be rewritten as

$$
\mathcal E(t)=-16\int_0^t e^{is\mathcal L_N}\mathcal B(t-s)\,ds.
\tag{6}
$$

Indeed, the bath anticommutator at times $s,t$ is the bath conjugate of its lag-$t-s$ value. Multiplying the bath conjugation by the interaction-picture unitary produces the full-system conjugation in (6). This is a realization-wise identity, so correlations between the error and the full evolution are retained.

Let $\Delta(t)=\gamma(t)-Y(t)$ be the difference from the scalar-memory comparison solution in the impurity proof. Then $\Delta=g_N*\mathcal E$. For $\operatorname{Re}z>0$, its Laplace transform is exactly

$$
\boxed{
\widehat\Delta(z)
=-16G_N(z)(z-i\mathcal L_N)^{-1}\gamma_1
\left[
\frac12\{(z-i\mathcal L_b)^{-1}Q,Q\}
-\Phi_N(z)I
\right].
}
\tag{7}
$$

All factors are in their displayed order. In particular, the bracket and the full Liouvillian resolvent depend on common bath and cubic disorder; (7) makes no independence assertion.

The actual centered same-flavor CAR error is obtained from $\Delta$ by anticommutation with $\gamma_1$ and subtraction of its annealed scalar trace. Both are contractions in the joint disorder/Hilbert–Schmidt space. Thus a bound on the right side of (7) would control the desired matrix error without reverting to pointwise absolute time envelopes.

## What is gained, and what still resonates

Since $\mathcal L_N$ is self-adjoint on operator Hilbert space,

$$
\|(z-i\mathcal L_N)^{-1}\|_{2\to2}\le\eta^{-1}.
$$

Combining this with (3), the compact-frequency squared gain from the bracket in (7) to $\widehat\Delta$ is at most $C_R\eta^{-2}$. Using only $|g_N(t)|\le1$ would instead give $256\eta^{-4}$. The improvement removes one scalar-resolvent singular factor.

The remaining full resolvent has the exact Ward identity

$$
\|(z-i\mathcal L_N)^{-1}B\|_2^2
=\frac1\eta\operatorname{Re}\langle B,(z-i\mathcal L_N)^{-1}B\rangle_2.
\tag{8}
$$

A better bound would require control of this positive spectral overlap for the specific correlated bracket in (7), or of the connected bath bracket itself at small $\eta$. Neither follows from scalar damping. In particular, integrating a resolvent kernel as if that bracket were independent of its spectral parameter or of $\mathcal L_N$ would be invalid.

The [late-time CAR floor](late-time-car-floor.md) supplies a concrete limitation. At fixed $N$, the Cesàro mean of the same-flavor intrinsic error tends to $1/2+O(N^{-1})$, and a positive part of that floor remains after a fixed compact transition-frequency cutoff. Thus scalar compact-frequency damping cannot make the full matrix error uniformly small as $\eta\downarrow0$. The time scale of this breakdown is still not located.

## Direct trace improvement

The spectral regularity input has one immediate quantitative payoff that does not require controlling (7). For every fixed degree $s\ge4$, $\mu^{*s}$ has density at most $1/(4\pi)$, so its limiting positive time-average moment is at most $1/(2T)$. Combining this with the already proved logarithmic-time covariance comparison gives

$$
\mathbb E\tau_+(A_{T_N}^2)=O_s((\log N)^{-1}),
\qquad T_N=a\sqrt N\log N,
\qquad s\ge4,
$$

for sufficiently small fixed $a>0$. The leading bilinear observable still has only the earlier $O((\log N)^{-1/2})$ bound. Neither normalized trace rate addresses the exponential eigenstate supremum.

## Next controlled question

The frequency identity identifies a narrower target than a formal kinetic closure: estimate the joint full/bath Liouvillian overlap in (7), with its scalar memory part subtracted, for $\eta$ below the current $\log\log N/\log N$ scale. Such an estimate must retain finite-size resonances and cannot be a uniform all-time small-CAR theorem because of the proved floor. No polynomially longer-time two-root bound or collision gap is established in this record.

