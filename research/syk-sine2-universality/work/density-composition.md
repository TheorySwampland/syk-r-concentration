# Density composition and the quartic prime obstruction

Research date: 2026-11-15. Status: the composition criterion and envelope upgrade are derived, pending independent review. They cover arbitrarily large noncograph families, but the full quartic graph and its orthogonal pivot graph are prime and do not satisfy the proposed reduction.

The later [symmetry-density reduction](symmetry-density-reduction.md) bypasses the uniform-cross-sign hypothesis by averaging a complete covariance orbit together with its invariant Gaussian remainder. It applies to actual full-quartic coefficient blocks, although its resulting reduced ensembles still need a density estimate.

## New sufficient structural criterion

Let a graph encode scalar anticommutation signs of Hermitian involutions, and assign independent centered Gaussian coefficients of arbitrary fixed positive variances. The mean spectral measure has a global Gaussian density envelope if the graph can be built recursively from single vertices using:

* disjoint union;
* complete join;
* substitution into the vertices of a five-cycle \(C_5\).

More generally, any quotient graph whose Gaussian Pauli mean law has finite central density for every positive variance vector may replace \(C_5\). Modules substituted into different vertices must use independent coefficient groups.

The statement follows from three ingredients:

1. Finite central density for a homogeneous Gaussian Hermitian pencil implies a global Gaussian density envelope.
2. Genuine graph modules admit an exact substitution rule for their mean spectral laws.
3. Gaussian-envelope domination propagates through any quotient kernel with the same property.

This is a composition theorem for the mean spectral measure. It does not compose eigenbasis condition numbers sample by sample, and it does not assert independence of eigenvalue processes.

## From a central bound to a global envelope

Consider any finite homogeneous Gaussian Hermitian pencil

\[
H(g)=\sum_{a=1}^m g_aA_a,\qquad g\sim N(0,I_m),
\]

with normalized mean spectral measure \(\mu\). Assume

\[
\mu([-t,t])\le Kt,\qquad 0<t<t_0.
\tag{1}
\]

Then \(\mu\) has a density with a global Gaussian envelope

\[
0\le\rho(E)\le B e^{-aE^2}
\quad\text{for almost every }E,
\tag{2}
\]

for some finite positive constants depending on the pencil.

### Radial bound on the density

Write \(g=RU\), where \(R\sim\chi_m\) is independent of the uniform sphere direction \(U\). Assumption (1) excludes a zero atom. Every nonzero angular eigenvalue is multiplied by the positive radius, so radial integration gives absolute continuity. If \(\nu_j(U)\) are the angular eigenvalues, then for \(E>0\)

\[
\rho(E)=
\frac1D\mathbb E_U
\sum_{\nu_j(U)>0}
\frac1{\nu_j(U)}
f_m\!\left(\frac E{\nu_j(U)}\right),
\tag{3}
\]

where \(f_m(r)=c_mr^{m-1}e^{-r^2/2}\) is the chi density.

For \(0<s<r\),
\(f_m(s)\ge f_m(r)(s/r)^{m-1}\).
Integrating yields

\[
rf_m(r)\le m\,\mathbb P(R\le r).
\]

Substitution into (3) gives the useful inequality

\[
E\rho(E)\le m\,\mu((0,E]).
\tag{4}
\]

The mean law is symmetric, since \(H(-g)=-H(g)\). Therefore (1) bounds \(\rho\) near zero, and (4) bounds it away from zero by \(m/E\). There is a finite global essential bound \(B_0\) on the density. No continuity at zero is needed for this step.

### Recovering Gaussian tails

Choose \(L>0\) such that

\[
\|H(g)\|_{\rm op}\le L\|g\|_2;
\]

for example \(L^2=\sum_a\|A_a\|_{\rm op}^2\). Compare standard coefficient variance with variance two. At any eigenvalue \(E=\lambda_j(g)\),

\[
\phi_{I_m}(g)
\le 2^{m/2}e^{-E^2/(4L^2)}\phi_{2I_m}(g).
\]

Testing against arbitrary nonnegative functions of \(E\) gives the measure inequality

\[
\rho_1(E)\le
2^{m/2}e^{-E^2/(4L^2)}\rho_2(E)
\quad\text{a.e.}
\]

Homogeneity gives
\(\rho_2(E)=2^{-1/2}\rho_1(E/\sqrt2)\).
Hence

\[
\rho_1(E)\le
2^{(m-1)/2}B_0e^{-E^2/(4L^2)},
\tag{5}
\]

which proves (2).

For a Gaussian pencil, a finite central Poisson boundary value implies (1), because the Poisson average at scale \(t\) is at least \(\mu([-t,t])/(2\pi t)\). Thus the upgrade applies to every kernel whose finite central value has already been proved. It supplies a density envelope, not an independently established continuous representative at zero.

## Exact module substitution

Let \(F\) be a quotient graph, with a graph \(G_a\) substituted at each vertex \(a\). The cross edges between \(G_a\) and \(G_b\) are all present or all absent according to the edge \(ab\) of \(F\). This uniform cross-sign condition is essential.

Let \(H_a\) be the Gaussian Pauli sum over the \(a\)-th module. Then

\[
H_aH_b=\epsilon_{ab}H_bH_a.
\]

The averaged operator moments of each module are scalar:

\[
\mathbb EH_a^{2r}=m_{a,2r}I,\qquad
\mathbb EH_a^{2r+1}=0.
\]

These identities follow by Gaussian pairing and the scalar commutation relations. In every word in the \(H_a\), move the module labels together using the quotient signs, and then use independence of the coefficient groups. The resulting scalar moment is identical to the moment of

\[
\sum_a X_aT_a,
\tag{6}
\]

where the \(X_a\) are independent symmetric real variables whose laws are the module mean spectral measures, and the \(T_a\) are Hermitian involutions with quotient graph \(F\). Gaussian tails give moment determinacy, so equality holds for the entire mean spectral laws.

This proves the exact substitution identity, including when the modules act on overlapping physical tensor factors. The proof uses their uniform cross commutation and independent coefficient groups, not a presumed tensor decomposition. Full details are in [Pauli module composition](pauli-module-composition.md).

## Positive density comparison propagates the estimate

Suppose module \(a\) has

\[
\rho_a(x)\le B_a e^{-\alpha_ax^2}.
\]

Set \(s_a^2=(2\alpha_a)^{-1}\) and
\(L_a=B_a\sqrt{\pi/\alpha_a}\).
Then

\[
\rho_a(x)\le L_a\phi_{s_a^2}(x).
\]

Independence and positivity of spectral measures imply that the mean measure in (6) is bounded by \(\prod_aL_a\) times the quotient's Gaussian mean measure with variances \(s_a^2\). If that quotient density has envelope
\(B_F(s)e^{-\alpha_F(s)E^2}\),
the substituted graph has envelope

\[
\rho(E)\le
B_F(s)\left(\prod_aL_a\right)e^{-\alpha_F(s)E^2}.
\tag{7}
\]

No conditional deterministic-remainder estimate is used. This is why the earlier arbitrary-remainder counterexamples do not obstruct the composition theorem.

## Why the completed four-path theorem supplies a five-cycle kernel

The four-path result concerns an *orthogonal scalar-shift pencil*, so it should not be confused with a direct statement about four Hermitian Gaussian generators.

Take a Hermitian Pauli graph \(C_5\), labeled cyclically \(0,1,2,3,4\), and use vertex \(0\) as the scalar coefficient in the universal chiral reduction. The remaining orthogonal coefficient graph is obtained by deleting \(0\) and switching adjacency across its neighbor set \(\{1,4\}\):

\[
e'_{ij}=e_{ij}+e_{i0}+e_{j0}\pmod2.
\]

Its edges are \(13,23,24\), the path

\[
1-3-2-4.
\]

The [completed \(P_4\) angular theorem](orthogonal-exception.md) covers every symmetric/skew signature and every positive variance vector. The all-regulator scalar-shift bound therefore proves finite central density for the Gaussian Hermitian \(C_5\) kernel. The envelope upgrade above makes it a valid input to (7).

The same argument applies to any rooted five-vertex quotient whose switched deleted graph is \(P_4\). Disjoint union and complete join use the earlier Gaussian convolution and radial-sum kernels. Induction now proves the structural criterion at the beginning of this note.

The resulting graph class is arbitrarily large and contains noncographs. A finite central boundary value follows for the final Gaussian family from its envelope and the extended-limit theorem. It may be zero; strict positivity for SYK is a separate established fact.

## The actual quartic graph cannot be reduced this way

[Quartic module obstruction](quartic-module-obstruction.md) proves that, for every target \(N\ge10\), both of the following graphs are prime:

* the full quartic anticommutation graph on four-subsets, with adjacency given by odd intersection;
* its orthogonal scalar-shift graph after deleting a fixed quartic and performing the associated adjacency switch.

Here “prime” means that every module is a singleton or the whole vertex set. Thus neither graph admits a proper first step of the module substitution induction.

The proof uses the full four-subset geometry. If a module contains distinct supports \(A,B\), then every four-set in the appropriate parity slice of \(A\triangle B\) must lie in that module. Differences of that slice span the even-coordinate subspace in each of \(A\triangle B\) and its complement. The adjacency condition forces any outside vertex into at most one possible four-subset label. A proper module would then omit only one vertex, which would have to be universal or isolated. Neither graph has such a vertex.

This is a rigorous limitation of the new induction, not evidence against finite central SYK density. To reach the actual graph, one needs an additional rule that handles a genuinely coupled large prime quotient, or an estimate that does not rely on uniform cross signs. A four-path embedded inside a prime graph cannot be averaged as an independent module.

## Remaining requirement

The composition theorem closes a nontrivial infinite class with exact hypotheses. It does not establish the general independent-Pauli first-moment theorem, the regulator-displacement bound for the full quartic family, or a quantitative counting estimate.

A useful next extension would have to preserve integrability when cross commutation is nonuniform within a block. Ordinary Schur-complement conditioning discards precisely that coefficient averaging and is not justified by the module theorem.
