# Averaging in the allowed Clifford grade

Date: 2026-11-15. Status: two exact structural results, pending independent review. Neither proves finite central density for the full quartic Gaussian ensemble.

This note uses the actual decomposition from [critical zero geometry](critical-zero-geometry.md):

\[
\mathcal V_4=
I_2\otimes(\mathcal C_1\oplus\mathcal C_4)
\oplus
\operatorname{span}_{\mathbb R}\{\sigma_1,\sigma_2,\sigma_3\}
\otimes(\mathcal C_2\oplus\mathcal C_3).
\tag{1}
\]

Here \(N=8s+2\), \(k=N-3=8s-1\), \(d=2^{(k-1)/2}\), and the retained Clifford directions act on \(\mathbb C^2\otimes\mathbb C^d\) as \(I_2\otimes\Gamma_i\).

## A conditional theorem on the quadratic sector

Let \(\Gamma_1,\ldots,\Gamma_k\) be an irreducible family of Hermitian Clifford generators on \(\mathbb C^d\). Fix any

\[
B_2\in\mathcal C_2
=\operatorname{span}_{\mathbb R}
\{i\Gamma_a\Gamma_b:a<b\},
\]

and let

\[
h(g)=B_2+\sigma\sum_{i=1}^{k}g_i\Gamma_i,
\qquad \sigma>0,\qquad g_i\overset{\mathrm{iid}}{\sim}N(0,1).
\]

Then the normalized mean spectral measure has the uniform bound

\[
\frac1d\mathbb E\operatorname{Tr}\mathbf1_I(h)
\le
\frac{k^{3/2}}{\sigma\sqrt{2\pi}}\,|I|
\tag{2}
\]

for every bounded interval \(I\). The bound is independent of \(B_2\) and of \(d\). It does not require a simple spectrum.

### Quadratic embedding

Introduce \(k+1\) Majoranas \(\chi_0,\ldots,\chi_k\) on a space of dimension \(2d\). On a fixed chiral block, the operators

\[
\pm i\chi_0\chi_i
\]

give a realization of the \(\Gamma_i\), and \(i\Gamma_a\Gamma_b\) gives, up to a fixed sign, \(i\chi_a\chi_b\). Thus \(\mathcal C_1\oplus\mathcal C_2\) is the restriction of the quadratic Majorana Hamiltonians on \(k+1\) modes.

Explicitly, on \(\mathbb C^2\otimes\mathbb C^d\), one may take

\[
\chi_0=X\otimes I,\qquad \chi_i=Y\otimes\Gamma_i.
\]

Their chirality is a sign times \(Z\otimes I\), and
\(i\chi_0\chi_i=-Z\otimes\Gamma_i\).

Every quadratic Majorana Hamiltonian has a complete occupation-number eigenbasis obtained by an orthogonal rotation of the Majoranas. Its vectors are pure Gaussian states, including a choice of basis when there are zero modes or spectral degeneracies. For such a state, the real antisymmetric covariance matrix

\[
C_{ab}=\langle i\chi_a\chi_b\rangle\quad(a\ne b),
\qquad C_{aa}=0,
\]

satisfies \(C^2=-I\). Therefore its zeroth row obeys

\[
\sum_{i=1}^k\langle\Gamma_i\rangle^2
=\sum_{i=1}^kC_{0i}^2=1.
\tag{3}
\]

### Eigenbranch gradient, including multiplicity

Order the eigenvalues of \(h(g)\). They are Lipschitz functions of \(g\), hence all are differentiable outside a common set of Lebesgue measure zero.

At a differentiability point where an eigenvalue is simple, Hellmann–Feynman and (3) give

\[
\sum_{i=1}^k|\partial_{g_i}\lambda_j|^2=\sigma^2.
\tag{4}
\]

The same conclusion holds at a differentiability point with a persistent eigenvalue cluster. To see this, let \(P\) project onto the cluster. The first-order slopes in a parameter direction \(a\) are the ordered eigenvalues of
\(P(\sigma\sum_i a_i\Gamma_i)P\).
If the ordered eigenvalues of the original pencil are all differentiable at the point, these slopes are linear in \(a\). Two ordered linear functions on all of \(\mathbb R^k\) must agree, because their difference cannot be nonnegative for both \(a\) and \(-a\) unless it is zero. Hence every compressed coefficient is scalar on the cluster:

\[
P(\sigma\Gamma_i)P=(\partial_{g_i}\lambda_j)P.
\]

Choose a Gaussian occupation eigenvector inside the cluster and apply (3). This proves (4) almost everywhere without assuming almost-sure simplicity.

### Coarea estimate

At almost every parameter point and for every eigenvalue branch, choose a coordinate with

\[
|\partial_{g_i}\lambda_j|\ge\frac{\sigma}{\sqrt{k}}.
\]

Partition the pairs \((g,j)\) according to one such coordinate. On a line in that coordinate, the one-dimensional area formula and the bound \(1/\sqrt{2\pi}\) on the Gaussian density apply.

For each fixed energy \(E\), all roots on that line, counted across the eigenvalue branches and with multiplicity, number at most \(d\), because

\[
\det\left(\sigma x\Gamma_i+B_2+
\sigma\sum_{\ell\ne i}g_\ell\Gamma_\ell-EI\right)
\]

is a degree-\(d\) polynomial with nonzero leading coefficient. Thus one coordinate contributes at most
\(d\sqrt{k}|I|/(\sigma\sqrt{2\pi})\).
Summing over \(k\) coordinates and dividing by \(d\) proves (2).

### Actual quartic interpretation

The allowed remainder

\[
B=\sigma_3\otimes B_2
\]

belongs to the actual quartic space (1). With only the retained \(\mathcal C_1\) coefficients random, the full conditional Hamiltonian splits as

\[
\left(\sigma\sum_i g_i\Gamma_i+B_2\right)
\oplus
\left(\sigma\sum_i g_i\Gamma_i-B_2\right).
\]

Each summand satisfies (2), so the same normalized bound holds on the full positive-parity block. A rotation of the multiplicity Pauli axis is harmless. For the normalization in the specified SYK problem, \(\sigma=M^{-1/2}\), so the bound is \(k^{3/2}\sqrt M/\sqrt{2\pi}\).

This identifies a mechanism available in an actual allowed conditional sector: the complete covariance row of a pure Gaussian occupation state has norm one. A remainder with general \(\mathcal C_3,\mathcal C_4\) components, or with noncollinear multiplicity directions in \(\sigma_a\otimes\mathcal C_2\), need not have Gaussian occupation eigenvectors. Equation (3) then ceases to be an available lower bound. No comparison or monotonicity step from this sector to the full ensemble is established.

## Rank constraint from homogeneous Clifford degree

Low matrix rank is another obstruction to importing an arbitrary remainder into (1). Let

\[
X=\sum_{|A|=q}x_A\gamma_A
\]

be a nonzero homogeneous degree-\(q\) Clifford operator on an \(L\)-dimensional full spinor space; fixed nonzero phases may be absorbed into the coefficients. For a homogeneous degree-\(r\) expression define

\[
\delta_i^{(r)}(Y)
=\frac12\left(\gamma_iY-(-1)^rY\gamma_i\right).
\tag{5}
\]

If \(i\) is absent from a monomial, (5) kills it. If \(i\) is present, (5) removes it, up to sign. Choose a support \(A=\{i_1,\ldots,i_q\}\) with \(x_A\ne0\). Applying the corresponding derivatives, with degrees \(q,q-1,\ldots,1\), isolates

\[
\delta_{i_q}^{(1)}\cdots\delta_{i_1}^{(q)}X
=\pm x_A I.
\tag{6}
\]

Each derivative has rank at most twice the rank of its argument, because left and right multiplication by a Majorana preserve rank. Thus

\[
\operatorname{rank}X\ge 2^{-q}L.
\tag{7}
\]

For a nonzero real-coefficient quartic Hamiltonian on the target \(N\equiv2\pmod8\) sequence, the two parity blocks are antiunitarily equivalent and therefore have the same rank. Equation (7) gives

\[
\operatorname{rank}H_+\ge D/16.
\tag{8}
\]

The same conclusion applies to any nonzero allowed real symmetric or purely imaginary part in the real form of (1). Indeed, ordinary complex conjugation preserves each summand of (1), up to signs of its Hermitian basis elements, so those parts remain real-coefficient quartic Hamiltonians.

Consequently a nonzero allowed real symmetric part cannot have rank one or two once \(D/16>2\). The rank-one correction used by the arbitrary-remainder Pfaffian construction, and its most direct rank-two trace repair, are excluded for this additional reason. This uses the actual homogeneous degree, not only total trace or the matrix partial trace.

The bound also says that a nonzero quartic coefficient configuration has zero-eigenvalue multiplicity at most \(15D/16\). This is only a multiplicity bound. It does not control the order at which the remaining eigenvalue branches vanish near that configuration.

## What remains

The conditional theorem (2) isolates the point where the proof uses the quadratic embedding. The rank bound (8) excludes low-rank repairs but does not control the inverse quadratic form in the eigenvalue Hessian. A high-rank indefinite form can still have a degenerate compression to the span of quartic error vectors.

Thus the next step must handle the \(\mathcal C_3,\mathcal C_4\) components and noncollinear multiplicity coupling using their actual Gaussian average or an actual-grade singularity theorem. Neither result above proves the required \(O_N(t)\) mean spectral mass for the full model.
