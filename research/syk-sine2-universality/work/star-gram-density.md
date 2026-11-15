# Star Gram bound and finite density at eighteen Majoranas

Date: 2026-11-15. The entry was reread in full. Status: this note proves a new finite-size statement for the actual full quartic SYK ensemble: \(0<c_{18}<\infty\). It also excludes every simple critical eigenvalue at \(N=18\), including persistent product nodes. The all-sufficiently-large-\(N\) assertion remains unresolved.

## A pure-state quartic lower bound

Let \(N\geq10\) be even, let \(\mathcal H_+\) be the positive-parity space of complex dimension \(D=2^{N/2-1}\), and let \(\psi\in\mathcal H_+\) be a unit vector. Define

\[
q_A=\langle\psi,Q_A\psi\rangle\in\mathbb R,\qquad
S_4(\psi)=\sum_{|A|=4}q_A^2,\qquad
Q_A=-\prod_{a\in A}\gamma_a.
\]

Put

\[
L=\binom{N-1}{3},\qquad r=2D-1.
\]

Then

\[
\boxed{
S_4(\psi)\geq
\frac{NL(L-r)}{6r(N-5)(N-4)}
}
\tag{1}
\]

whenever the right side is positive. The estimate applies to every pure state, without an eigenvector or Hamiltonian assumption.

### The star Gram matrix

Fix one Majorana index \(i\), and consider all \(L\) quartic supports containing it. Define their real Gram matrix

\[
\mathcal G^{(i)}_{AB}
=\operatorname{Re}\langle Q_A\psi,Q_B\psi\rangle,
\qquad i\in A\cap B.
\]

It is positive semidefinite and has diagonal entries one. All vectors \(Q_A\psi\) are real-orthogonal to \(i\psi\), because

\[
\operatorname{Re}\langle i\psi,Q_A\psi\rangle
=\operatorname{Re}(-iq_A)=0.
\]

The real dimension available to them is therefore at most \(2D-1=r\). Consequently

\[
\operatorname{Tr}\mathcal G^{(i)}=L,\qquad
\|\mathcal G^{(i)}\|_{\mathrm F}^2\geq\frac{L^2}{r}.
\tag{2}
\]

The Clifford relations determine the Frobenius norm exactly in terms of quartic expectations. Two distinct supports in this star always intersect. For intersection size one or three their monomials anticommute, and the real Gram entry vanishes. For intersection size two,

\[
Q_AQ_B=\pm Q_{A\triangle B},
\]

so the squared Gram entry is \(q_{A\triangle B}^2\).

Fix a quartic support \(C\) not containing \(i\). An ordered pair \(A,B\) in the star with \(A\triangle B=C\) is specified by:

* A common second index \(j\notin C\cup\{i\}\), giving \(N-5\) choices.
* A two-element subset \(S\subset C\), giving six choices.

The pair is \(A=\{i,j\}\cup S\), \(B=\{i,j\}\cup(C\setminus S)\). Thus

\[
\|\mathcal G^{(i)}\|_{\mathrm F}^2
=L+6(N-5)\sum_{\substack{|C|=4\\i\notin C}}q_C^2.
\tag{3}
\]

Combining (2) and (3), then summing over \(i\), gives

\[
NL+6(N-5)(N-4)S_4(\psi)\geq\frac{NL^2}{r},
\]

because each quartic support omits exactly \(N-4\) indices. This proves (1).

The use of a star is essential to this calculation: it avoids disjoint pairs of quartics, whose Gram entries would involve uncontrolled grade-eight expectations.

## Application to the target size \(N=18\)

Here

\[
D=256,\qquad M=\binom{18}{4}=3060,\qquad
L=680,\qquad r=511.
\]

Equation (1) becomes

\[
\boxed{
\sum_{|A|=4}\langle\psi,Q_A\psi\rangle^2
\geq\frac{13260}{3577}>0
\quad\text{for every unit }\psi\in\mathcal H_+.
}
\tag{4}
\]

In particular, there is no quartic-flat pure state at \(N=18\). The elementary nonquantitative contradiction is already visible from the star: a quartic-flat state would produce \(680\) real-orthonormal vectors in the \(510\)-dimensional real space \(\psi^\perp\). Formula (4) provides the uniform quantitative estimate needed for spectral averaging.

For the normalized Gaussian SYK Hamiltonian

\[
H(J)=M^{-1/2}\sum_AJ_AQ_A,
\]

Hellmann–Feynman gives, at every simple eigenvalue,

\[
\|\nabla_J\lambda\|_2^2
=M^{-1}\sum_A\langle\psi,Q_A\psi\rangle^2
\geq\frac{13}{10731}.
\tag{5}
\]

Thus no simple eigenvalue, at zero or any other energy, is critical in the complete coefficient space. This excludes a persistent product branch \(\lambda=xy\), and every other simple critical-zero normal form, at this model size.

## A global mean-density bound

The [uniform eigenvalue-gradient lemma](density-geometry.md) applies with

\[
\kappa^2=\frac{13}{10731}.
\]

Its remaining hypotheses hold here: each coefficient matrix \(Q_A/\sqrt M\) is invertible, and almost-sure simplicity follows from the explicit commuting Cartan construction in [finite-N foundation](finite-n-foundation.md).

Therefore, for every bounded interval \(I\),

\[
\frac1D\mathbb E\operatorname{Tr}_+\mathbf1_I(H)
\leq
\frac{3060^{3/2}}{\sqrt{2\pi}}
\sqrt{\frac{10731}{13}}\,|I|.
\tag{6}
\]

The constant is deliberately crude; the theorem needed here is its finiteness. It bounds the mean density globally, including near multiple-zero configurations. The coarea proof discards only the Gaussian-null set of degenerate matrices and gives a bound uniform over all remaining coefficient vectors, so no separate neighborhood estimate at a multiple zero is needed for this finite size.

The extended central limit already exists by [density geometry](density-geometry.md), and the transverse crossing in [finite-N foundation](finite-n-foundation.md) makes it strictly positive. Equation (6) makes it finite. Hence

\[
\boxed{0<c_{18}<\infty.}
\tag{7}
\]

This extends the established finite-density list from \(N=10\) to the next target size \(N=18\). It supplies no assertion about Sine₂ convergence.

## A restriction on critical eigenstates at larger \(N\)

For any larger even \(N\), consider a fixed eighteen-Majorana subsystem. In the fermionic tensor factorization, suppose a global positive-parity pure state factorizes across that subsystem and its complement, with definite subsystem parity. The quartics supported wholly inside the subsystem act there as the eighteen-Majorana quartic family. The proof above applies in either subsystem parity sector, since it uses only the dimension, Hermiticity, and Clifford multiplication identities.

Consequently such a product state has a strictly positive sum of quartic expectations already from those internal supports. It cannot be a quartic-flat global state and cannot be a simple critical eigenvector of any full quartic Hamiltonian.

Spin conjugation transports this exclusion to every rotated eighteen-dimensional Majorana subspace. Thus any prospective simple critical-zero eigenvector at larger \(N\) must avoid these exact subsystem-product configurations. This is only a necessary structural condition; it is not a quantitative entanglement bound or a control of general critical strata.

## Limit of the argument

For \(N=26\), \(L=\binom{25}{3}=2300\) while \(r=8191\), so (1) has no positive lower bound. This is a real limitation: the explicitly constructed Golay state is quartic-flat at \(N=26\). A uniform pure-state quartic-gradient estimate cannot hold at that size.

Accordingly, the star argument does not exclude persistent product nodes at all sufficiently large target sizes. Its useful contribution is an actual full-ensemble finite-density theorem at \(N=18\), and a state-geometric exclusion that can be transported inside larger models. The asymptotic problem still requires integrability of nonproduct critical states and multiple-zero strata beyond the uniform-gradient regime.
