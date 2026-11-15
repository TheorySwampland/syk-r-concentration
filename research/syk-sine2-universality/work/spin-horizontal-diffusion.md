# Removing Spin-orbit noise without changing spectral dynamics

Date: 2026-11-15. Status: exact orbit projection and generator identities, a quantitative orbit-Gram bound, and a centered drift estimate, pending independent review. The eigenvalue-path law is unchanged by the constructed removal. The microscopic unitary comparison remains unproved.

## Result

Let \(V=\Lambda^4\mathbb R^N\), \(M=\binom N4\), and
\[
m_{\rm o}=\frac{N(N-1)}2,\qquad
k=\binom{N-2}{3},\qquad c_4=4(N-4).
\]
Use the generators \(B_a=\rho(K_a)\) and tangent orbit fields \(\xi_a(J)=B_aJ\) from [orbit frame gap](orbit-frame-gap.md). Collect these columns in \(\mathsf B(J)\), and put
\[
\Omega(J)=\mathsf B(J)^\top\mathsf B(J).
\]
For all sufficiently large target \(N\), \(\Omega\) is invertible almost surely and
\[
\mathbb E\Omega=2kI_{m_{\rm o}},\qquad
\left\|\left\|\frac{\Omega}{2k}-I\right\|\right\|_{L^q}
\le C_qN^{-1/2},
\tag{1}
\]
for every fixed finite \(q\). Also
\[
\mathbb P\{\lambda_{\min}(\Omega)<k\}\le Ce^{-cN^3}.
\tag{2}
\]

On this principal locus let
\[
P_{\rm o}=\mathsf B\Omega^{-1}\mathsf B^\top.
\]
It is the orthogonal projection onto the coefficient tangent space of the Spin orbit. It is contained in the five-statistic residual tangent projector \(Q_4\).

There is a smooth invariant cutoff \(0\le\chi\le1\), equal to one except on an event of probability \(Ce^{-cN^3}\), such that
\[
\widetilde Q=Q_4-\chi P_{\rm o}
\tag{3}
\]
defines a global residual diffusion on almost every regular five-statistic fiber. It has exactly the same semigroup on every Spin-invariant scalar observable as the original \(Q_4\) diffusion. Consequently the entire eigenvalue-path law, from any initial point of such a fiber, is unchanged.

The resolvent frame was already perpendicular to the orbit:
\[
P_{\rm o}q(z)=P_{\rm o}q'(z)=0.
\tag{4}
\]
Thus the residual diagonal-noise contact is unchanged pointwise. On the good cutoff region, the coefficient tangent rank is reduced from \(M-5\) to \(M-5-m_{\rm o}\).

The physical drift of the removed cutoff covariance has the quantitative decomposition
\[
\boxed{\quad
\mathcal B_{\chi P_{\rm o}}
=\alpha_NH+\mathcal E_N,\qquad
\alpha_N=\frac{m_{\rm o}}M
=\frac{12}{(N-2)(N-3)},\qquad
\|\|\mathcal E_N\|\|_{L^q}=O_q(N^{-3/2}).
\quad}
\tag{5}
\]
The leading spectral-polynomial insertion is negligible in the normalized microscopic loops. After its real-background subtraction, the remaining orbit contribution is \(O((a_NN^{3/2})^{-1})\), with cutoff error \(a_N^{-1}e^{-cN^3+O_p(N)}\).

These statements remove a source of frame-orientation relaxation exactly. They do not improve the actual same-Hamiltonian contact, which (4) shows was horizontal already.

## Orbit-Gram concentration

Normalize the basis \(K_a\) of \(\mathfrak{so}(N)\) by
\(\langle S,T\rangle=\tfrac12\operatorname{Tr}(S^*T)\).
For any unit \(S\) in this metric,
\[
\|\rho(S)\|\le4\|S\|\le4\sqrt2.
\]
The exterior-power trace identity is
\[
\operatorname{Tr}_V(\rho(S)^*\rho(T))=2k\langle S,T\rangle.
\tag{6}
\]
For a basis generator it counts the \(2\binom{N-2}{3}\) four-sets containing exactly one of its two indices; orthogonal covariance gives the bilinear formula. Thus, for standard Gaussian \(J\),
\[
\|\rho(S)J\|^2=J^\top A_SJ,\qquad
A_S=\rho(S)^*\rho(S),\quad
\operatorname{Tr}A_S=2k,\quad \|A_S\|\le32.
\]

Diagonalizing \(A_S\) and using
\[
\mathbb E e^{t(J^\top A_SJ-\operatorname{Tr}A_S)}
=\prod_\nu e^{-t a_\nu}(1-2ta_\nu)^{-1/2}
\]
gives, for a numerical \(c>0\),
\[
\mathbb P\{|J^\top A_SJ-2k|>2k\varepsilon\}
\le2\exp[-ck\min(\varepsilon^2,\varepsilon)].
\tag{7}
\]
Indeed the logarithm of the product is bounded by
\(Ct^2\sum_\nu a_\nu^2\le C't^2k\)
for \(|t|\) below a fixed constant, and Chernoff optimization gives (7).

Apply (7) to a fixed \(1/4\)-net in the unit sphere of dimension \(m_{\rm o}\), with at most \(9^{m_{\rm o}}\) elements. The usual quadratic-form net inequality then yields
\[
\mathbb P\left\{
\left\|\frac{\Omega}{2k}-I\right\|>C\varepsilon
\right\}
\le2\exp[C_0N^2-c_0N^3\min(\varepsilon^2,\varepsilon)].
\tag{8}
\]
A sufficiently large multiple of \(N^{-1/2}\) absorbs the net entropy. Integrating the tail proves (1); taking a fixed fractional deviation proves (2). The determinant of \(\Omega\) is a polynomial and is positive with positive probability, so it is not identically zero. This also proves almost-sure full orbit rank.

## Exact divergence and orbit volume

The coefficient generators are skew and satisfy
\[
[B_a,B_b]=\sum_cf_{ab}^{c}B_c,
\]
with totally antisymmetric structure constants in this orthonormal basis. Equivariance of the Gram matrix gives
\[
\xi_c\Omega=[\operatorname{ad}_c,\Omega],
\qquad
\xi_c\Omega^{-1}=[\operatorname{ad}_c,\Omega^{-1}].
\]
The antisymmetry of the structure constants and symmetry of \(\Omega^{-1}\) imply
\[
\sum_a\xi_a(\Omega^{-1}_{ab})=0.
\tag{9}
\]
Differentiating \(P_{\rm o}\), using \(\operatorname{div}\xi_a=0\), therefore gives
\[
\boxed{\quad
\operatorname{div}P_{\rm o}
=\sum_{a,b}(\Omega^{-1})_{ab}B_bB_aJ
=-\nabla_J\left(\frac12\log\det\Omega\right).
\quad}
\tag{10}
\]
For the second equality, differentiate the Gram determinant and use \(B_a^*=-B_a\). The potential \(\tfrac12\log\det\Omega\) is invariant under Spin rotations. Hence the vector in (10) is normal to the orbit:
\[
P_{\rm o}\operatorname{div}P_{\rm o}=0.
\]
Also \(P_{\rm o}J=0\) and
\[
J\cdot\operatorname{div}P_{\rm o}=-m_{\rm o},
\]
either by homogeneity of the determinant or by differentiating \(P_{\rm o}J=0\).

The corresponding divergence-form generator is exactly
\[
\mathscr L_{\rm o}
=\frac12\operatorname{div}(P_{\rm o}\nabla)
=\frac12\sum_{a,b}(\Omega^{-1})_{ab}\xi_a\xi_b.
\tag{11}
\]
The Gaussian drift term vanishes because \(P_{\rm o}J=0\). Every invariant scalar \(f\) satisfies \(\xi_af=0\), and therefore
\[
\boxed{\qquad \mathscr L_{\rm o}f=0.\qquad}
\tag{12}
\]
This is a pointwise identity, not merely a zero stationary expectation.

## A smooth global orbit cutoff

Choose a smooth \(g\ge0\) on the real line, equal to one below \(1/2\) and zero above \(3/4\), and a smooth \(\theta\in[0,1]\) equal to one near zero and zero for arguments at least \(1/2\). Set
\[
\beta(J)=\theta\!\left(\operatorname{Tr}g(\Omega/(2k))\right),
\qquad \chi=2\beta-\beta^2.
\tag{13}
\]
The cutoff is invariant because the Gram matrix transforms by adjoint conjugation. It vanishes on a neighborhood of rank-deficient orbit points, is supported where \(\Omega>kI\), and is one whenever \(\Omega\ge(3/2)kI\). Thus
\[
\mathbb P\{\chi\ne1\}\le Ce^{-cN^3}.
\tag{14}
\]

Its gradient is uniformly bounded. To see this, use the exterior-power Casimir
\[
\sum_aB_a^*B_a=c_4I_V,
\qquad
\|D\mathsf B[\delta J]\|_{\mathrm{HS}}^2=c_4\|\delta J\|^2.
\]
The derivative of the trace in (13) is
\[
\frac1k\langle\mathsf B\,g'(\Omega/(2k)),D\mathsf B\rangle_{\mathrm{HS}}.
\]
Since \(g'\) is supported on a fixed fractional interval,
\[
\|\mathsf B\,g'(\Omega/(2k))\|_{\mathrm{HS}}^2
\le Ckm_{\rm o}.
\]
Consequently \(\|\nabla\chi\|\le C\sqrt{m_{\rm o}c_4/k}\le C'\), and this derivative is supported on the exceptional event in (14). Both \(\beta P_{\rm o}\) and \(\chi P_{\rm o}\) extend smoothly by zero across the excluded locus.

Since the cutoff is invariant, \(P_{\rm o}\nabla\chi=0\) exactly. In particular \(\operatorname{div}(\chi P_{\rm o})=\chi\operatorname{div}P_{\rm o}\); no cutoff-derivative drift survives in this direction.

## Horizontal diffusion and equality of invariant path laws

The invariant gradients removed by \(I-Q_4\) are orthogonal to every \(\xi_a\). Hence \(P_{\rm o}\le Q_4\), and
\[
(Q_4-\beta P_{\rm o})^2
=Q_4-\chi P_{\rm o}=\widetilde Q.
\tag{15}
\]
Thus \(Q_4-\beta P_{\rm o}\) is a smooth diffusion coefficient for covariance \(\widetilde Q\). On a compact regular five-statistic fiber, solve
\[
dJ_t=(Q_4-\beta P_{\rm o})(J_t)\,dB_t
+\frac12\operatorname{div}\widetilde Q(J_t)\,dt.
\tag{16}
\]
Every conserved statistic has zero quadratic variation and zero generator, since \(\widetilde Q\) kills its gradient. The same compact-fiber argument as in regular-fiber.md proves global existence. The generator is symmetric for the conditional Gaussian measure, and commutes with Spin rotations.

For an invariant scalar \(f\), \(P_{\rm o}\nabla f=0\). Therefore
\[
\mathscr L_{\chi P_{\rm o}}f
=\chi\mathscr L_{\rm o}f
+\frac12\langle\nabla\chi,P_{\rm o}\nabla f\rangle=0,
\]
and
\[
\widetilde{\mathscr L}f=\mathscr L_{Q_4}f.
\tag{17}
\]
The \(Q_4\) semigroup preserves invariant functions. On each compact regular fiber, Duhamel's formula applied to the two smooth generators now gives equality of their semigroups on invariant smooth functions. Bounded approximation extends this to invariant continuous functions. Repeated use of the Markov property gives equality of all finite-dimensional distributions of invariant observables.

Ordered eigenvalues are invariant continuous functions, and both matrix paths are continuous. Their entire eigenvalue-path laws therefore agree. This remains true for initial points whose orbit Gram is not full rank, because the cutoff construction in (13) is smooth there.

The carré du champ and its iterated form also agree on invariant scalars. Indeed, \(P_{\rm o}\nabla f=0\) gives equality of the two energies pointwise; that energy is itself invariant, so (17) applies to it. This transfers local scalar Bochner identities, but supplies no global spectral gap absent control of the exceptional geometry.

The stationary maximal inequality in fiber-geometry.md, applied to a slightly enlarged orbit cutoff, also gives
\[
\mathbb P_{\gamma_M}\{\exists\,t\le T:
\lambda_{\min}(\Omega(J_t))<k\}
\le C(1+T)e^{-cN^3}.
\]
The Euclidean cutoff energy is exponentially small because its gradient is bounded and supported on the event in (14). The same estimate holds for the horizontal process: the event is invariant, and its invariant path law is identical. Thus the rank reduction persists throughout every fixed \(D^A\) stationary time interval with probability tending to one. This does not assert avoidance of the singular orbit stratum for the uncut process at fixed \(N\).

## What happens to the eigenbasis covariance

Represent the Spin generator \(K_a\) on the selected Hilbert block by the skew-Hermitian quadratic operator \(X_a\), normalized so
\[
dH[\xi_a]=[X_a,H].
\]
For the coordinate generators, \(X_{ij}=\gamma_i\gamma_j/2\). In an eigenbasis of \(H\),
\[
[X_a,H]_{ij}=(\lambda_j-\lambda_i)(X_a)_{ij}.
\]
Consequently the orbit diagonal covariance is identically zero, while its transition covariance is
\[
K^{P_{\rm o}}_{ij}=0,\qquad
T^{P_{\rm o}}_{ij}
=(\lambda_i-\lambda_j)^2
\sum_{a,b}(\Omega^{-1})_{ab}
(X_a)_{ij}\overline{(X_b)_{ij}}.
\tag{18}
\]
These identities hold at simple spectra; the resolvent version does not need simplicity:
\[
\xi_a\cdot q(z)
=\sqrt M\,\tau([X_a,H](H-z)^{-1})=0.
\]
Differentiating in \(z\) proves (4). Hence
\[
q(z)^\top\widetilde Qq'(w)=q(z)^\top Q_4q'(w)
\tag{19}
\]
exactly, with or without the cutoff.

On \(\Omega\ge kI\), the quadratic generators have norm \(1/2\), so
\[
T^{P_{\rm o}}_{ij}
\le \frac{m_{\rm o}}{4k}(\lambda_i-\lambda_j)^2
\le \frac C N(\lambda_i-\lambda_j)^2.
\tag{20}
\]
In particular their direct transition noise between levels at spacing \(D^{-1}\) is at most \(C/(ND^2)\). The second-order eigenvalue drift from these transitions cancels their orbit curvature drift exactly, as already guaranteed by (12).

## Quantitative physical drift

For a real symmetric covariance field \(P\), retain
\[
\mathcal B_P=\frac1{\sqrt M}
\sum_A[(PJ)_A-(\operatorname{div}P)_A]Q_A.
\]
Let \(\Delta=\Omega/(2k)-I\). On the support of \(\chi\),
\[
\|\Omega^{-1}-(2k)^{-1}I\|
\le Ck^{-1}\|\Delta\|.
\tag{21}
\]
For any real symmetric matrix \(C=(C_{ab})\), the Casimir identity implies
\[
\left\|\sum_{a,b}C_{ab}B_aB_b\right\|
\le c_4\|C\|.
\tag{22}
\]
This follows by writing the negative of that operator as the compression of \(C\otimes I_V\) by the map \(x\mapsto(B_ax)_a\).

Insert (21)–(22) into (10). Since
\[
\frac{c_4}{2k}=\frac{m_{\rm o}}M=\alpha_N,
\]
the leading physical drift is \(\alpha_NH\). The deterministic quartic operator bound gives, for the remaining part,
\[
\|\mathcal E_N\|
\le
C\frac{Nc_4}{k}\frac{\|J\|}{\sqrt M}\|\Delta\|
+\text{cutoff terms}.
\]
Here \(Nc_4/k=O(N^{-1})\). Equation (1), Gaussian radius moments, and Hölder therefore give \(O_{L^q}(N^{-3/2})\). The term involving \(1-\chi\) is exponentially small in every fixed moment by (14). The cutoff-gradient term vanishes identically by invariance, as noted after (13). This proves (5).

## Microscopic loop consequence

In the projected-loop notation, the complete signed orbit contribution is
\[
\mathcal C^{\rm o}_{N,p}
=-\frac D{a_Nb_N}
\mathbb E[\operatorname{Tr}(\mathcal B_{\chi P_{\rm o}}R_{w_1})\Xi].
\]
For the leading part of (5), polynomial division gives
\[
\operatorname{Tr}(HR_w)=\frac{D+ws_N(w)}{b_N}.
\]
Its normalized contribution is therefore \(O((a_NN^2)^{-1})\), without a microscopic local law.

For the error part define the cutoff-based real counterterm
\[
\gamma_{{\rm o},N}
=-\frac D{a_Nb_N}
\operatorname{Re}\operatorname{Tr}(\mathcal E_NR_i).
\]
The one-source subtraction estimate from background-cancellation.md and (5) give
\[
\frac{|\mathcal C^{\rm o}_{N,p}-\mathbb E[\gamma_{{\rm o},N}\Xi]|}
{1+\mathbb E\mathcal R_N^{p+1}}
\le\frac{C_{p,K}}{a_NN^{3/2}}.
\tag{23}
\]
Removing \(\chi\) from the bounded covariance contraction costs at most
\[
\frac1{a_N}\exp[-cN^3+O_{p,K}(N)].
\tag{24}
\]
The real counterterm remains in the complementary drift; no uncut inverse-Gram drift moment is assumed.

## Remaining issue

The coefficient process can now be made horizontal to Spin orbits, with the same invariant semigroup and the same eigenvalue-path law. It removes the exact orientation mechanism responsible for the restricted frame gap in orbit-frame-gap.md. That gap does not transfer to the horizontal process, because its proof used the orbit directions that have been removed.

The actual contact frame and its same-Hamiltonian scalar contraction are unchanged by (19). Their mixed-half-plane long-time correlation, fixed-center unitary comparison, and canonical-density conditions still require new estimates. Orbit-Gram concentration and the small centered orbit drift make the quotient reduction usable; they do not supply those spectral estimates.
