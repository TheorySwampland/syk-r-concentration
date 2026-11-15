# The general Pauli density bridge

Date: 2026-11-15. Status: exact reductions and an obstruction to a proposed proof, pending independent review. No proof or counterexample to the general finite-family Pauli density conjecture was obtained in this batch. Subsequent [product-integrability analysis](pauli-product-integrability.md) resolves the nine-Pauli example below: its full local eigenvalue branch has bounded density.

## Candidate statement

For a finite family of Hermitian involutions with scalar commutation relations

\[
A_iA_j=\epsilon_{ij}A_jA_i,\qquad \epsilon_{ij}\in\{-1,1\},
\]

and independent \(g_i\sim N(0,1)\), the candidate statement is

\[
\mathbb E\tau\mathbf1_{[-t,t]}
\left(\sum_i\sigma_i g_iA_i\right)=O_{\epsilon,\sigma}(t),
\qquad \sigma_i>0.
\tag{1}
\]

All coefficients are random; there is no fixed remainder. A proof of (1) for every finite commutation graph would settle the finite-density clause for full quartic SYK. The results in [Pauli averaging](pauli-averaging.md) prove (1) for a recursive graph class, but do not cover the full quartic graph.

The following reduction keeps the independent coefficients and the scalar commutation relations exactly.

## Universal real chiral representation

Let \(m\) be the number of coefficients, write \(\epsilon_{ij}=(-1)^{e_{ij}}\), and use the real vector space with basis \(\{|s\rangle:s\in\mathbb F_2^m\}\). Define

\[
\widetilde A_i|s\rangle
=(-1)^{\sum_{j<i}e_{ij}s_j}|s+e_i\rangle.
\tag{2}
\]

Each \(\widetilde A_i\) is a real symmetric signed permutation, squares to the identity, and has the required commutation signs. The parity operator
\(Z|s\rangle=(-1)^{|s|}|s\rangle\)
anticommutes with every \(\widetilde A_i\).

The Gaussian mean spectral law is unchanged by passing to this representation. Indeed, every surviving word in an averaged moment uses every coefficient an even number of times; scalar commutation reduces the word to a sign times the identity. The resulting moments depend only on \(\epsilon\) and \(\sigma\), and Gaussian tails give moment determinacy.

Decompose by the parity \(Z\). With \(n=2^{m-1}\),

\[
\widetilde A_i=
\begin{pmatrix}0&B_i\\B_i^T&0\end{pmatrix},
\qquad B_iB_i^T=B_i^TB_i=I_n.
\]

Consequently

\[
\widetilde H(g)=
\begin{pmatrix}0&B(g)\\B(g)^T&0\end{pmatrix},
\qquad B(g)=\sum_i\sigma_i g_iB_i.
\tag{3}
\]

Its eigenvalues are the signed singular values of \(B(g)\). Thus (1) is equivalent to

\[
\frac1n\mathbb E\,\#\{j:s_j(B(g))\le t\}=O_{\epsilon,\sigma}(t).
\tag{4}
\]

Right-multiply \(B(g)\) by the fixed orthogonal matrix \(B_1^T\), which preserves singular values, and set \(C_i=B_iB_1^T\). Then \(C_1=I\), while

\[
C_i^T=\epsilon_{i1}C_i,\qquad C_i^2=\epsilon_{i1}I,
\]

and

\[
C_iC_j=\epsilon_{ij}\epsilon_{i1}\epsilon_{j1}C_jC_i.
\tag{5}
\]

The exact remaining matrix in (4) is therefore

\[
\sigma_1g_1I+\sum_{i=2}^m\sigma_i g_iC_i,
\tag{6}
\]

with orthogonal coefficients that are either symmetric involutions or skew-symmetric complex structures, and that still commute or anticommute pairwise.

The Gaussian scalar identity in (6) is a scalar shift of a generally nonnormal matrix. It is not positive spectral averaging for a Hermitian pencil. Conditioning on the other coefficients would require control of nonnormal eigenvalue condition numbers and their singular strata; such control has not been proved here.

### A necessary distinction

Transpose stability and the scalar identity alone do not imply (4). Let \(J\) be the strictly upper shift on \(\mathbb R^3\), and take three independent real Gaussians \(g,x,y\) in

\[
B=gI_3+xJ+yJ^T.
\]

The coefficient space is transpose-stable and contains \(I\), but its nonidentity coefficients are not orthogonal matrices. One has

\[
\det B=g(g^2-2xy).
\]

Near \(g=y=0,\ x=1\), the matrix has rank two, so its two large singular values stay bounded above and below. The smallest singular value is therefore comparable to
\(|g(g^2-2xy)|\).
The smooth coordinate \(y'=y-g^2/(2x)\) converts this expression to a nonzero smooth multiple of \(|gy'|\). A positive smooth Gaussian density then gives local small-singular-value mass of order \(t\log(1/t)\).

This is a counterexample to a weaker nonnormal bridge, not to (1). The orthogonal signed-permutation structure in (2)–(6) must be retained.

## A simple Pauli critical zero with Hessian rank one

A possible proof of (1) would classify critical simple zeros and show that their eigenvalue Hessians always have rank at least three. That proposed implication is false even for nine independent Pauli coefficients on three qubits.

Use the convention

\[
P(x,z)=i^{|x\cap z|}X^xZ^z,
\qquad x,z\in\mathbb F_2^3,
\]

with the binary words written below as integers. Let the nine labels, in order, be

\[
(6,6),(6,0),(5,5),(5,0),(3,0),(3,4),(4,1),(4,0),(4,3),
\tag{7}
\]

and consider the fully independent Gaussian Pauli family with those labels. At the deterministic coefficient point

\[
a^0=(-2,-2,-3,-3,3,-3,1,3,-4),
\tag{8}
\]

the Hamiltonian \(H_0\) has rank seven and kernel spanned by \(|000\rangle\). Every selected Pauli has zero expectation in this state, so this is a critical simple zero for the complete nine-dimensional coefficient space.

Perturb the second, fourth, fifth, and eighth coefficients by \(x_0,x_1,x_2,x_3\), respectively. These four coordinates span all possible first-order vectors \(\delta H|000\rangle\). A complementary five-dimensional coefficient subspace annihilates that vector and hence lies in the Hessian radical.

The small eigenvalue has a Taylor expansion

\[
\lambda(x)=\lambda_2(x)+\lambda_3(x)+O(|x|^4),
\]

whose quadratic term is

\[
\lambda_2(x)=
\frac{(x_0+2x_1+6x_2+2x_3)^2}{144}.
\tag{9}
\]

On the quadratic nullspace
\(x_3=-x_0/2-x_1-3x_2\),
the cubic term is

\[
\lambda_3=-\frac14x_0x_1x_2.
\tag{10}
\]

These are exact rational identities, checked by [pauli-rank-one-jet.py](pauli-rank-one-jet.py). The following command was run successfully from the repository root:

```sh
uv run --with sympy python research/syk-sine2-universality/work/pauli-rank-one-jet.py
```

For completeness, the calculation uses only the Schur complement. Put \(R=(H_0|_{|000\rangle^\perp})^{-1}\), write \(V(x)\) for the perturbation, and set \(v(x)=V(x)|000\rangle\). Then

\[
\lambda_2=-v^TRv,\qquad
\lambda_3=v^TR\,V(x)|_{|000\rangle^\perp}\,Rv.
\]

The dependence of the inverse on the small eigenvalue first changes this expansion at degree four.

The rank-one property is not just a floating-point near-degeneracy. In this family the four bit-flip channels are \(\{3,4,5,6\}\). Once the row at \(|000\rangle\) vanishes, the Hamiltonian restricted to the three basis vectors with labels \(\{1,2,7\}\) is identically zero. The complementary inverse compression can consequently have rank one, as it does at (8).

This example does **not** establish divergent density. The later [full-parameter determinant factorization](pauli-product-integrability.md) retains all nine directions and gives an exact analytic eigenvalue normal form \(z^2+\alpha bc\). A convolution estimate proves bounded local density. The example still rules out replacing the general Pauli bridge by a universal Hessian-rank-three claim.

## Remaining issue

The general bridge is still unresolved. The universal chiral representation converts it to a precise singular-value problem with independent Gaussian coefficients, but discarding the orthogonal commutation structure gives a false statement. Conversely, the exact rank-one example shows that complete coefficient averaging does not automatically make every critical simple zero quadratic and nondegenerate.

A successful proof would need a higher-order statement, for example a bound on the resolved eigenbranch exponents that uses the independent signed-permutation directions. The exact product normal form resolves the displayed example, and [angular condition-number analysis](condition-number-angular.md) gives an integrable tensor family with arbitrarily long Jordan chains. No general squarefree-path or Newton-polyhedron theorem was established. No counterexample to the finite-family Pauli statement, and no upper bound for the full quartic ensemble, is claimed.
