# Critical zero geometry of the full quartic space

Research date: 2026-11-15. Status: structural reductions and obstruction proofs completed, pending independent review. Finiteness of the central density for all sufficiently large \(N\) remains unproved.

## Outcome

The full coefficient space supplies more information than Gaussianity, scalar variance, or irreducibility. At a quartic-flat spinor its tangent Gram matrix is supported on the disjoint-tetrad graph. Its conditional Clifford decomposition also imposes a matrix-valued partial-trace constraint on the remainder.

Neither fact has yet been converted into the required estimate

\[
\overline\mu_N([-t,t])=O_N(t).
\]

The following two routes have been made precise:

* [Critical stratum](critical-stratum.md) gives an eigenbranch resolution criterion covering simple and multiple zeros. It identifies the exact exponents that must be bounded.
* [Clifford averaging obstruction](clifford-averaging-obstruction.md) proves that averaging all \(N-3\) directions sharing a fixed triple still fails for an arbitrary traceless remainder. The bad remainder violates a further constraint satisfied by every full quartic SYK Hamiltonian.

## Local target

At a simple zero eigenvalue, write the normalized eigenvector as \(\psi\). Hellmann–Feynman makes the criticality condition

\[
\langle\psi,Q_A\psi\rangle=0
\qquad (|A|=4).
\]

For the real tangent map \(Ta=\sum_Aa_AQ_A\psi\), the eigenvalue Hessian is the pullback of the inverse Hamiltonian on \(\psi^\perp\):

\[
\operatorname{Hess}\lambda[a,b]
=-\frac2M\operatorname{Re}\langle Ta,H_\perp^{-1}Tb\rangle.
\]

The Gram restriction proved in the critical-stratum note is

\[
\operatorname{Re}\langle Q_A\psi,Q_B\psi\rangle=0
\quad\text{if }A\ne B,\ A\cap B\ne\varnothing.
\]

Thus \(\mathcal G-I\) is a weighted adjacency matrix of \(KG(N,4)\), and

\[
\operatorname{rank}_{\mathbb R}T\ge\binom{N-1}{3}.
\]

The annihilator coefficients of a critical eigenstate belong to \(\ker\mathcal G\). This is an exact relation between a quartic coefficient vector and its spinor eight-point correlations; the generic dimension bound on a restricted inverse form discards it.

Spin rotation does not provide additional Hessian coercivity. If \(B\) is quadratic and \(\delta H=i[B,H]\), then \(\delta H\) is again quartic, and at a critical zero

\[
\delta H\psi=-iHB\psi.
\]

Its Hessian pairing with any quartic direction is proportional to the expectation of \(i[B,Q_A]\), which vanishes. Hence all spin-orbit tangents lie in the Hessian radical. A successful rank argument must use directions transverse to this orbit.

Rank at least three would be sufficient for local bounded density by Morse splitting. Low rank is not itself evidence of divergence: a definite quadratic form in two variables also has bounded local density, whereas an indefinite rank-two form can produce a logarithm. Multiple zero eigenvalues require more than the simple-branch Hessian calculation.

## Resolve the eigenvalue rather than the determinant

The precise general criterion is stated and derived in [critical stratum](critical-stratum.md). After analytic root resolution and monomialization of the volume Jacobian, a branch chart has

\[
\lambda\circ\pi=u(y)\prod_i y_i^{a_i},
\qquad
\pi^*d\sigma=v(y)\prod_i|y_i|^{b_i}\,dy,
\]

with nonvanishing analytic units. Its sublevel mass has order

\[
t^\alpha\bigl(\log(1/t)\bigr)^{m-1},
\qquad
\alpha=\min_{a_i>0}\frac{b_i+1}{a_i},
\]

where \(m\) counts the minimizing divisors. Local \(O(t)\) mass holds exactly when \(\alpha>1\), or when \(\alpha=1\) and \(m=1\). The angular domain is compact, so a bound on every accessible branch chart would prove the finite-density clause.

The determinant combines the vanishing orders of all branches and loses the spectral coarea weight. Its singularity exponent is therefore not the required quantity. Likewise, smoothness of the quartic expectation map applied to an independent Gaussian spinor does not control the incidence constraint \(H(J)\psi=0\).

## Actual Clifford decomposition

Set \(N=8s+2\), \(k=N-3=8s-1\), and

\[
\Gamma_j=-\gamma_1\gamma_2\gamma_3\gamma_j,
\qquad j=4,\ldots,N.
\]

The three bilinears formed from \(\gamma_1,\gamma_2,\gamma_3\) commute with every \(\Gamma_j\) and generate a two-dimensional multiplicity algebra. On positive parity,

\[
\mathcal H_+\simeq\mathbb C^2\otimes\mathbb C^d,
\qquad d=2^{(k-1)/2},
\]

and the retained generators are \(I_2\otimes\Gamma_j^{\mathrm{irr}}\). Let \(\sigma_1,\sigma_2,\sigma_3\) denote a Pauli basis of the multiplicity algebra. Let \(\mathcal C_r\) be the real span of Hermitian phase choices of products of \(r\) distinct irreducible \(\Gamma\)'s.

Sorting a quartic Majorana support by its intersection with \(\{1,2,3\}\) gives the exact decomposition

\[
\mathcal V_4
=I_2\otimes(\mathcal C_1\oplus\mathcal C_4)
\ \oplus\
\operatorname{span}_{\mathbb R}\{\sigma_1,\sigma_2,\sigma_3\}
\otimes(\mathcal C_2\oplus\mathcal C_3).
\tag{1}
\]

The four cases have dimensions

\[
k,\qquad \binom k4,\qquad 3\binom k2,\qquad3\binom k3,
\]

whose sum is \(\binom{k+3}{4}=M\). Their independence also follows from orthogonality of the original quartic monomials. At \(k=7\), Clifford duality relates grades three and four inside one irreducible factor, but their different multiplicity labels keep the corresponding summands in (1) independent.

In the real form used in the Clifford obstruction note, the \(\Gamma_j^{\mathrm{irr}}\) are purely imaginary skew-symmetric Hermitian matrices. Grades one and Hermitian grade two are of this type; Hermitian grades three and four are real symmetric. Formula (1) is therefore a concrete conditional ensemble with specified matrix subspaces. It is more restrictive than a Clifford perturbation of an arbitrary Hermitian remainder.

## The missing partial-trace constraint

Every positive Clifford grade appearing in (1) has zero trace. Therefore every full quartic Hamiltonian satisfies

\[
\operatorname{Tr}_{\mathbb C^d}H=0
\quad\text{as a }2\times2\text{ matrix}.
\tag{2}
\]

Equivalently, the orthogonal conditional expectation of \(H\) onto the commutant of the retained Clifford family is zero. This also follows without the decomposition: a quartic is Hilbert–Schmidt orthogonal to the identity and to the three quadratic generators of that commutant.

The arbitrary-remainder counterexample in [Clifford averaging obstruction](clifford-averaging-obstruction.md) uses

\[
B=(iK_0+vv^T)\oplus(-d^{-1}I_d).
\]

Its two block traces are \(1\) and \(-1\), so its partial trace is nonzero despite its total trace being zero. Subtracting its projection onto the retained Clifford directions does not fix this, since those directions already have zero partial trace. Thus this particular bad remainder cannot belong to the full quartic coefficient space. This is a proven exclusion, rather than an unresolved membership check.

Condition (2) is only one necessary constraint; it does not replace the grade restrictions in (1). No conditional bounded-density theorem for the actual allowed remainder has been established.

## A sign that matters when repairing the remainder

One natural attempt to remove the trace defect is to replace the positive rank-one correction by \(vv^T-ww^T\), for orthonormal real \(v,w\). For even \(d\equiv0\pmod8\), choose coordinates with \(v,w\) the first two vectors. If \(p=\operatorname{Pf}K\) and \(q\) is the Pfaffian after deleting those two coordinates, then

\[
\det(iK+a\,vv^T+b\,ww^T)=p^2-ab\,q^2.
\tag{3}
\]

Indeed, the one-coordinate principal cofactors vanish because they have odd skew-symmetric size. The two-coordinate cofactor is
\(i^{d-2}q^2=-q^2\), while \(\det(iK)=p^2\).

Opposite signs \(a=1,b=-1\), which compensate the trace within that block, give \(p^2+q^2\). Near a simple zero, if the two Pfaffian gradients are independent, this produces a definite rank-two eigenvalue branch and locally \(O(t)\) spectral mass. Same signs give a difference of squares and may produce a logarithmic singularity, but leave a nonzero trace.

Consequently the original Pfaffian-square divergence cannot simply be retained after the most direct trace repair. This sign observation does not prove that all remainders obeying (2) have bounded density. It identifies a specific mechanism by which an actual quartic constraint can remove the conditional counterexample.

## Remaining research step

A finite-density proof now needs a statement using the full structure (1), or equivalently all quartic coefficients, that controls the resolved branch exponents. Possible forms include a classification of critical simple zeros with low Hessian rank, or an integrable estimate on the inverse gradient near the complete spectral singular locus.

The rank of the tangent Gram matrix, powered covariance flatness, and the independent-spinor moment map are individually insufficient. The available derivations have not bounded every real singular stratum. The strongest established conclusion remains an extended positive central limit for every target \(N\), with finite positive value proved at \(N=10\).
