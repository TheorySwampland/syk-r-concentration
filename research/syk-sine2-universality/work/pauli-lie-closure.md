# A density bound from Lie closure of Pauli coordinates

Research date: 2026-11-15. Status: a global density theorem for the stated Lie-closed class and a counterexample to dropping the commutation structure are derived, pending independent review. No theorem for every independent Pauli family, and no Pauli counterexample, is established.

## A checkable sufficient condition

Let \(P_1,\ldots,P_m\) be distinct Hermitian Pauli strings on \(\mathbb C^D\), with no duplicate up to sign. Normalize trace by \(\tau=D^{-1}\operatorname{Tr}\), so

\[
P_i^2=I,\qquad \tau(P_iP_j)=\delta_{ij}.
\]

Assume their real span

\[
\mathcal S=\operatorname{span}_{\mathbb R}\{P_1,\ldots,P_m\}
\]

is closed under the Hermitian Lie bracket:

\[
i[A,B]\in\mathcal S\qquad(A,B\in\mathcal S).
\tag{1}
\]

For Pauli coordinates this is a finite combinatorial test: whenever \(P_i,P_j\) anticommute, the Hermitian Pauli string \(iP_iP_j\), up to sign, must also occur in the selected span. Commuting pairs require nothing.

Let

\[
H(g)=\sum_{i=1}^m\sigma_i g_iP_i,\qquad
g_i\sim N(0,1)\text{ independently},\qquad
\sigma_i>0,
\quad \sigma_{\min}=\min_i\sigma_i.
\]

Then the normalized mean spectral measure has a globally bounded density, with

\[
\boxed{\qquad
\frac1D\mathbb E\operatorname{Tr}\mathbf1_I(H)
\le
\frac{m^{3/2}}{\sigma_{\min}\sqrt{2\pi}}\,|I|
\qquad}
\tag{2}
\]

for every bounded interval \(I\).

Consequently its central Poisson boundary value is finite. It can equal zero; for example a sum of three anticommuting Pauli matrices has vanishing central density. Strict positivity is not part of this general theorem.

The condition applies to arbitrarily large families and does not require the recursive graph decomposition used in the earlier cograph argument. It covers Pauli bases of compact matrix Lie algebras, including the full quadratic Majorana family and full matrix-algebra examples. Its relevance is a concrete additional structure under which independent Pauli coordinates cannot develop a critical spectral branch. The full quartic SYK span fails (1).

## Compact Cartan reduction

The real vector space \(i\mathcal S\) is a compact matrix Lie algebra. Conjugation by products of \(e^{iA}\), \(A\in\mathcal S\), preserves \(\mathcal S\) and the inner product \(\tau(AB)\). Choose a maximal commuting Hermitian subspace \(\mathfrak t\subset\mathcal S\).

The compact Cartan-conjugacy theorem puts every element of \(\mathcal S\) into \(\mathfrak t\) by such a unitary conjugation. One primary reference is [Etingof, *Lie Groups and Lie Algebras I & II*, §44, Lemma 44.1 and Theorem 44.3](https://ocw.mit.edu/courses/18-755-lie-groups-and-lie-algebras-ii-spring-2024/mit18_755_s24_lec18.pdf). Central directions are unchanged; the compact semisimple adjoint group supplies the conjugation on the derived algebra.

Simultaneously diagonalize \(\mathfrak t\):

\[
\mathbb C^D=\bigoplus_{\nu}V_\nu,\qquad
T|_{V_\nu}=\nu(T)I\quad(T\in\mathfrak t).
\tag{3}
\]

The finite set of distinct real linear functionals \(\nu\) is the weight set; weight spaces can have dimension greater than one.

For generic \(T\in\mathfrak t\), the centralizer of \(T\) in \(\mathcal S\) is exactly \(\mathfrak t\), and distinct weights give distinct numbers \(\nu(T)\). The exceptions lie on finitely many proper hyperplanes in \(\mathfrak t\), together with their lower-dimensional conjugacy strata, and have zero Gaussian measure in \(\mathcal S\).

At such a regular \(T\), the trace inner product gives the orthogonal decomposition

\[
\mathcal S
=\mathfrak t\oplus\{i[B,T]:B\in\mathcal S\}.
\tag{4}
\]

Indeed, the linear map \(B\mapsto i[B,T]\) is skew-adjoint on the real inner-product space \(\mathcal S\); its kernel is \(\mathfrak t\), so its range is \(\mathfrak t^\perp\).

If \(u\in V_\nu\), then

\[
\langle u,i[B,T]u\rangle=0.
\]

More strongly, compression of that commutator to \(V_\nu\) is zero. Therefore the differential of the eigenvalue branch \(\nu(T)\), including its persistent multiplicity \(\dim V_\nu\), is the weight functional on the Cartan component in (4). Its norm in the unweighted Pauli coefficient coordinates is exactly \(\|\nu\|\).

## Every weight has norm at least one

Fix any one selected Pauli generator \(P_i\). Cartan conjugacy gives a unitary \(U_i\) such that

\[
T_i=U_iP_iU_i^*\in\mathfrak t.
\]

Conjugation preserves normalized Hilbert–Schmidt norm, so \(\|T_i\|_{\tau}=1\). It also preserves \(P_i^2=I\), hence \(T_i^2=I\). On every weight space in (3),

\[
\nu(T_i)\in\{1,-1\}.
\]

It follows that every weight is nonzero and

\[
1=|\nu(T_i)|\le\|\nu\|\,\|T_i\|_\tau=\|\nu\|.
\tag{5}
\]

After conjugating a generic \(H\) into \(\mathfrak t\), the Euclidean norm of its eigenvalue gradient in the coefficients \(x_i\) of \(H=\sum_i x_iP_i\) is therefore at least one. For \(x_i=\sigma_i g_i\),

\[
\|\nabla_g\lambda\|_2^2
=\sum_i\sigma_i^2|\partial_{x_i}\lambda|^2
\ge\sigma_{\min}^2.
\tag{6}
\]

This is the mechanism that removes the singular coarea denominator. If an eigenvalue is simple at an exceptional nongeneric point, continuity of its analytic gradient extends (6) to that point as well. Persistent weight multiplicities are dealt with as repeated copies of the same smooth generic branch.

## Coarea with multiplicity

Ordered eigenvalues of a Hermitian linear pencil are Lipschitz. Away from the Gaussian-null exceptional strata, the preceding weight description gives their derivatives, including repeated branches. At every such branch point, some coordinate obeys

\[
|\partial_{g_i}\lambda_j|\ge
\delta:=\sigma_{\min}/\sqrt m.
\]

Partition branch points measurably according to the first coordinate with this property. Fix that coordinate and all other Gaussian variables. The one-dimensional area formula bounds the contribution of this piece using the Gaussian density bound \(1/\sqrt{2\pi}\) and the reciprocal derivative bound \(1/\delta\).

For every fixed energy \(E\), the total number of roots in that coordinate, counted over all eigenvalue branches with their multiplicities, is at most \(D\). Indeed,

\[
\det(g_i\sigma_iP_i+H_{\mathrm{rest}}-EI)
\]

has degree \(D\) in \(g_i\), with nonzero leading coefficient \(\sigma_i^D\det P_i\). At a repeated eigenvalue, its branch multiplicity is no greater than its algebraic root multiplicity. Thus the contribution of one coordinate is at most \(D|I|/(\delta\sqrt{2\pi})\).

Sum over the \(m\) coordinates and divide by \(D\). This proves (2) without assuming almost-sure simple spectrum.

The global density bound controls every Poisson average. Existence of the extended central limit for homogeneous Gaussian Hermitian pencils was proved in [density geometry](density-geometry.md); boundedness therefore makes that limit finite here.

## Why this does not apply to the full quartic span

Take the two quartic supports

\[
A=\{1,2,3,4\},\qquad B=\{1,2,3,5\}.
\]

Their Hermitian quartic monomials anticommute, and their Hermitian commutator is a nonzero multiple of the bilinear \(i\gamma_4\gamma_5\). For every target \(N\ge10\), this bilinear is Hilbert–Schmidt orthogonal to the quartic coefficient span in the selected parity block. Thus (1) fails for the actual SYK ensemble.

Adding the missing Lie directions gives a different Gaussian ensemble. The theorem does not compare its density with the density before those directions were added. In particular, bounded density for an enlarged Lie algebra does not imply bounded density on the quartic slice obtained by setting the additional coefficients to zero. No monotonicity under adding independent noncommuting Gaussian directions has been established.

## Involutive coefficients alone are insufficient

The Pauli commutation relations cannot simply be replaced by individual unitarity and involutivity.

Let \(\psi=e_0\in\mathbb R^3\), and use three unit vectors in its orthogonal complement:

\[
u_1=(1,0),\quad u_2=(0,1),\quad
u_3=2^{-1/2}(1,1).
\]

Define

\[
A_i=
\begin{pmatrix}
0&u_i^T\\
u_i&I_2-u_iu_i^T
\end{pmatrix},
\qquad
\widetilde A_i=A_i\oplus(-1).
\tag{7}
\]

Every \(\widetilde A_i\) is a real symmetric, traceless \(4\times4\) involution. The three are linearly independent. Consider their independent Gaussian sum

\[
\widetilde H(g)=\sum_{i=1}^3g_i\widetilde A_i.
\]

At

\[
g^0=(-2^{-1/2},-2^{-1/2},1),
\]

the vector \(\psi\oplus0\) is a zero eigenvector. Its expectations of all three coefficient matrices vanish.

On the two-dimensional complement of \(\psi\) within the first block, the Hamiltonian is

\[
B=
\begin{pmatrix}
\frac12-\frac1{\sqrt2}&-\frac12\\
-\frac12&\frac12-\frac1{\sqrt2}
\end{pmatrix},
\qquad
\det B=\frac{1-\sqrt2}{2}<0.
\]

The remaining one-dimensional block has eigenvalue \(\sqrt2-1\ne0\). The zero is therefore simple. The tangent map from coefficient perturbations to \(\psi^\perp\) has real rank two, and the reduced inverse form \(B^{-1}\) is indefinite. The eigenvalue Hessian has indefinite rank two.

The entire nearby ray \(g=z g^0\), \(z\ne0\), has the same critical zero eigenvector. There is only one residual parameter after Morse splitting, and that ray makes the residual identically zero. The local branch is therefore an exact persistent product normal crossing. A positive smooth Gaussian coefficient density gives local spectral mass of order \(t\log(1/t)\), and an infinite central mean density.

The matrices in (7) do not commute or anticommute pairwise. For example, their nontrivial Hilbert–Schmidt overlaps already rule out distinct Pauli coordinates. This is **not** a counterexample to independent Pauli density. It proves that tracelessness, invertible Hermitian involutions, and independent Gaussian coefficients alone are insufficient; the extra algebraic structure must enter the argument.

## Remaining question

Lie closure supplies a uniform eigenvalue-gradient mechanism for a large, checkable Pauli class. The actual quartic family has neither that closure nor a known comparison to its Lie enlargement.

The universal statement for arbitrary independent Pauli coordinates remains unresolved in this investigation. A complete proof still needs a mechanism outside the Lie-closed and previously controlled graph classes, or a direct bound on the scalar-shift regulator averages. No actual independent-Pauli counterexample was found.
