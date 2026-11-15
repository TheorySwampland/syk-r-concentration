# Polarization in a prescribed frame family

Status: positive exact-eigenstate bounds, with complete reductions to a stated Haar concentration theorem. In any prescribed fermionic frame, every exact eigenstate has bounded total squared polarization across its modes, with exponentially high probability. Diffuse prescribed label effects also give a vanishing common-envelope selector objective, even when the eigenstate choices are adaptive. These statements use spin invariance and covariance positivity; they also hold for the quadratic ensemble and do not prove the original fixed-mode supremum. Independent review has not been performed.

The entry was read in full. The route was developed from particle-number transport before consulting the existing positive-density virial theorem. Its signed shell-current equation did not yield a stronger optimized-frame occupation bound. The result below instead controls many prescribed mode probes jointly.

## Source and notation

Write \(N=2n\), \(D=2^{n-1}\), and let \(\Gamma_j\) be the real antisymmetric covariance matrix of the \(j\)-th positive-parity eigenstate. The spectrum in that sector is almost surely simple, and every covariance satisfies \(\|\Gamma_j\|\le1\) and \(\|\Gamma_j\|_F^2\le N\). The statements below cover the entire sector spectrum, hence also its central band.

The one external input is [Elizabeth Meckes, *The Random Matrix Theory of the Classical Compact Groups*, Theorem 5.17, page 159](https://case.edu/artsci/math/esmeckes/Haar_book.pdf#page=159). For Haar \(R\in SO(N)\) and a real function with Lipschitz constant \(L\) in the Hilbert–Schmidt metric, it gives

$$
\Pr_R[F(R)\ge\mathbb E_RF+t]
\le\exp\left(-\frac{(N-2)t^2}{24L^2}\right).
\tag{1}
$$

No concentration estimate for the eigenprojectors as functions of the coefficients is assumed. Condition on the entire Hamiltonian first and add an independent Haar spin rotation. The rotated Hamiltonian has the original iid law, while its complete covariance family becomes \(\{R\Gamma_jR^{\mathsf T}\}_j\).

## The vector of mode polarizations

For one covariance contraction \(\Gamma\), define

$$
a_b(R;\Gamma)=(R\Gamma R^{\mathsf T})_{2b-1,2b},
\qquad
F_\Gamma(R)=\left(\sum_{b=1}^n a_b(R;\Gamma)^2\right)^{1/2}.
$$

Projection of an antisymmetric matrix onto these \(n\) upper-triangular entries has Euclidean norm at most its Frobenius norm divided by \(\sqrt2\). Also

$$
\|R\Gamma R^{\mathsf T}-S\Gamma S^{\mathsf T}\|_F
\le2\|R-S\|_F.
$$

Thus \(F_\Gamma\) is \(\sqrt2\)-Lipschitz. The exact second moment of a rotated covariance entry gives

$$
\mathbb E_RF_\Gamma^2
=\frac{n\|\Gamma\|_F^2}{N(N-1)}
\le\frac{N}{2(N-1)}.
\tag{2}
$$

Put \(m_N=\sqrt{N/[2(N-1)]}\). Equations (1)–(2) imply, uniformly in the conditioned covariance,

$$
\Pr_R[F_\Gamma>m_N+t]
\le\exp\left(-\frac{(N-2)t^2}{48}\right).
\tag{3}
$$

Let \(\mathcal F_N\) be a deterministic finite collection of \(K_N\) orthogonal frames. Either orientation is allowed. A fixed left multiplication of the Haar rotation leaves the same concentration estimate, also on the other connected component. Union over the \(D\) exact eigenstates and \(K_N\) frames, then remove the conditioning. For every \(x>0\), with failure at most \(e^{-x}\),

$$
\boxed{
\max_{R_0\in\mathcal F_N}\max_{j\le D}
\left(\sum_{b=1}^n
|(R_0\Gamma_jR_0^{\mathsf T})_{2b-1,2b}|^2\right)^{1/2}
\le m_N+
\sqrt{\frac{48[\log K_N+\log D+x]}{N-2}}.
}
\tag{4}
$$

In particular, a single prescribed frame, or any family with \(\log K_N=O(N)\), has an absolute constant \(C\) such that

$$
\boxed{
\sup_j\sum_{b=1}^n |a_b(\psi_j)|^2\le C
}
\tag{5}
$$

with failure \(e^{-cN}\); the constant may depend on the fixed bound for \(\log K_N/N\). No eigenstate index is fixed before taking this maximum.

For every such eigenstate, at most \(C/\varepsilon^2\) modes in the prescribed frame have polarization exceeding \(\varepsilon\). Moreover every set \(S\) of \(r\) modes satisfies

$$
\frac1r\sum_{b\in S}|a_b(\psi_j)|
\le\frac{\sqrt C}{\sqrt r}.
\tag{6}
$$

The set \(S\) may be chosen after observing both the disorder and the eigenstate: (6) is a deterministic consequence of (5). For a parity eigenstate \(|a_b|\) is exactly its one-mode trace-norm defect. Thus averages over any growing set of modes become thermal uniformly over every exact eigenstate, although one exceptional tested mode remains possible.

The same bound controls the frame's total number expectation:

$$
\left|\frac{\langle\mathcal N_{R_0}\rangle_{\psi_j}}n-\frac12\right|
\le\frac{1}{2\sqrt n}
\left(\sum_b|a_b(\psi_j)|^2\right)^{1/2}.
\tag{7}
$$

For one prescribed frame this is \(O(N^{-1/2})\), uniformly over all eigenstates. More generally, (4) shows that the left side vanishes uniformly over every prescribed frame collection satisfying \(\log K_N=o(N^2)\). This does not cover a continuum of frames chosen freely from the covariance matrices after the disorder. A fixed-accuracy covering of the relevant orthogonal-frame space already has order-\(N^2\) logarithmic size.

## A weighted quadratic probe

Let \(X\) be a deterministic Hermitian \(N\times N\) matrix, and write \(Y=\operatorname{Im}X\), which is real antisymmetric. For a covariance contraction,

$$
f_{X,\Gamma}(R)=\operatorname{Tr}(X iR\Gamma R^{\mathsf T})
=-\operatorname{Tr}(Y R\Gamma R^{\mathsf T}).
$$

The function is real, has Haar mean zero, and is \(2\|Y\|_F\)-Lipschitz. Equation (1), applied to both signs, therefore gives

$$
\Pr_R[|f_{X,\Gamma}|>t\|Y\|_F]
\le2\exp\left(-\frac{(N-2)t^2}{96}\right).
\tag{8}
$$

If \(Y=0\), the quantity vanishes exactly. For a prescribed collection \(X_1,\ldots,X_L\), union over its members and all exact eigenstates gives, with failure at most \(e^{-x}\),

$$
\boxed{
|\operatorname{Tr}(X_\ell i\Gamma_j)|
\le C_{N,L,x}\|\operatorname{Im}X_\ell\|_F
\quad(\ell\le L,\ j\le D),
\qquad
C_{N,L,x}=\sqrt{\frac{96[\log(2LD)+x]}{N-2}}.
}
\tag{9}
$$

For polynomial \(L\) and \(x=N\), this factor is bounded by an absolute constant. The usual normalized sum of \(r\) prescribed mode charges has coefficient Frobenius norm of order \(r^{-1/2}\); (9) recovers its uniform vanishing polarization when \(r\to\infty\).

## A positive balanced-selector estimate

Now let \(\{X_\ell\}_{\ell=1}^L\) be a prescribed positive operator-valued partition of the label identity:

$$
X_\ell\succeq0,
\qquad \sum_{\ell=1}^L X_\ell=I_N.
$$

The eigenstate index \(j_\ell\) and sign \(s_\ell\in\{-1,1\}\) may be selected arbitrarily after observing the full Hamiltonian. Equation (9) nevertheless gives

$$
\boxed{
\sup_{(j_\ell,s_\ell)}
\left|\frac1N\sum_\ell
s_\ell\operatorname{Tr}(X_\ell i\Gamma_{j_\ell})\right|
\le\frac{C_{N,L,x}}N
\sum_\ell\|\operatorname{Im}X_\ell\|_F.
}
\tag{10}
$$

For every nonzero effect put

$$
r_{\mathrm{eff}}(X_\ell)
=\frac{(\operatorname{Tr}X_\ell)^2}{\|X_\ell\|_F^2}.
$$

If all nonzero effects have effective rank at least \(r_N\), then \(\sum_\ell\operatorname{Tr}X_\ell=N\) yields

$$
\boxed{
\sup_{(j_\ell,s_\ell)}
\left|\frac1N\sum_\ell
s_\ell\operatorname{Tr}(X_\ell i\Gamma_{j_\ell})\right|
\le\frac{C_{N,L,x}}{\sqrt{r_N}}.
}
\tag{11}
$$

This is a positive overlap bound for the exact stationary selectors in [selector-majorana-lift.md](selector-majorana-lift.md). On the nonempty central-band event, set

$$
\rho=\frac1N\sum_\ell X_\ell\otimes P_{j_\ell,s_\ell},
$$

using positive-parity states and their negative-parity partners. It has the exact label marginal, parity constraint and energy stationarity. Since

$$
\operatorname{Tr}(\rho V^*V)
=1-\frac1N\sum_\ell
s_\ell\operatorname{Tr}(X_\ell i\Gamma_{j_\ell}),
$$

equation (11) proves

$$
\boxed{
\sup_{(j_\ell,s_\ell)}
|\operatorname{Tr}(\rho V^*V)-1|
\le C_{N,L,x}/\sqrt{r_N}.
}
\tag{12}
$$

For polynomially many prescribed diffuse effects with \(r_N\to\infty\), the overlap therefore converges to one, with exponentially high probability, uniformly over all adaptive central eigenstate assignments. No coefficient-independence of those assignments is asserted or needed.

There is a precise allowed spectral dependence. The effects may be measurable functions of the ordered eigenvalues, or of other rotation-invariant data, provided the resulting label matrices are unchanged when the Hamiltonian is spin-conjugated. In the conditional proof the entire Hamiltonian is fixed before adding the independent Haar rotation, so such effects stay fixed on that orbit. The same argument proves (9)–(12). They may also be chosen independently of the disorder. An adaptive effect that rotates with the covariance family does not meet this condition.

A finite prescribed dictionary of partitions can also be included by replacing \(L\) in (9) by the total number of effects in the dictionary. In particular the bound tends to zero if that total count is \(M_N\), its minimum effective rank is \(r_N\to\infty\), and \(\log M_N=o(Nr_N)\).

## Exact remaining distinction

The full common-envelope dual permits both eigenstate assignments and label effects to adapt to the same realization. Its rank bound permits rank-one effects. Neither (11) nor (12) covers that optimizer: diffuse effects and control of their orientation complexity are genuine hypotheses, not consequences of exact stationarity.

The new positive result therefore isolates a specific missing task. To control the full selector through this mechanism, one would need to show that near-optimal adaptive effects can be replaced, at small objective cost, by diffuse effects in a sufficiently small prescribed or rotation-invariant dictionary. No such replacement is proved. The fixed-frame polarization theorem likewise does not imply subextensive covariance nuclear norm in an optimized frame. These limits are necessary because the entire argument also applies to the quadratic ensemble, for which the original fixed-mode strong ETH statement fails.
