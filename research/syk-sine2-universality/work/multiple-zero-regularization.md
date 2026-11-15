# Local regularization of a double zero

Date: 2026-11-15. The entry was reread in full. Status: this note proves a local bounded-density criterion at an isolated double eigenvalue of the actual quartic pencil. The coefficient neighborhood is fully ambient; perturbations need not preserve a stabilizer state or a block decomposition. Higher multiplicities and double zeros failing the stated transition-rank condition remain outside the theorem.

## Criterion

Write the actual quartic Hamiltonian as \(H(J)\), with its stated normalization or any fixed nonzero rescaling. Suppose \(H(J^0)\) has exactly two zero eigenvectors, spanning

\[
\mathcal K=\operatorname{span}_{\mathbb C}\{\psi,\phi\},
\qquad \langle\psi,\phi\rangle=0,
\]

and all other eigenvalues are separated from zero. Assume \(\psi\) is quartic-flat:

\[
\langle\psi,A\psi\rangle=0
\quad\text{for every }A\in\mathcal V_4.
\tag{1}
\]

The sufficient transition condition is

\[
\boxed{
\operatorname{rank}_{\mathbb R}
\left[A\in\mathcal V_4\longmapsto
\langle\psi,A\phi\rangle\in\mathbb C\right]=2.
}
\tag{2}
\]

Equivalently, two actual quartic directions \(A,B\) satisfy

\[
\operatorname{Im}\left(
\langle\psi,A\phi\rangle
\overline{\langle\psi,B\phi\rangle}
\right)\neq0.
\]

Then there is a neighborhood \(\mathcal U\) of \(J^0\), an energy interval \((-E_*,E_*)\), and a finite constant \(C\) such that for every nonnegative bounded coefficient density supported in a compact subset of \(\mathcal U\),

\[
\int_{\mathcal U}
\#\{\lambda_j(H(J))\in[E-t,E+t]\}\,f(J)\,dJ
\leq C t
\tag{3}
\]

for all sufficiently small \(t>0\) and all \(|E|<E_*\). The constant may depend on the local density bound, the neighborhood, \(N\), and the spectral gap to the other eigenvalues.

In particular, the contribution of this coefficient neighborhood to the Gaussian mean spectral measure has a bounded density near zero. A regular diagonal direction is not needed. The result also applies if both kernel vectors are quartic-flat.

## Exact analytic cluster block

Let \(P(J)\) be the spectral projection onto the two eigenvalues near zero, defined by a fixed contour enclosing no other eigenvalue. The resolvent formula makes \(P(J)\) real analytic near \(J^0\).

Let \(U_0:\mathbb C^2\to\mathcal K\) have columns \(\psi,\phi\). The matrix

\[
G(J)=U_0^*P(J)U_0
\]

is positive and close to the identity. Hence

\[
U(J)=P(J)U_0G(J)^{-1/2}
\]

is an analytic isometry onto the cluster space. Its exact Hermitian cluster matrix is

\[
F(J)=U(J)^*H(J)U(J).
\]

The two eigenvalues of \(F(J)\) are exactly the two eigenvalues of the original Hamiltonian near zero, including multiplicity. Since \(H(J^0)U_0=0\), differentiating at \(J^0\) gives

\[
dF(J^0)[\dot J]=U_0^*\,dH(J^0)[\dot J]\,U_0.
\tag{4}
\]

Condition (2) and the real inverse function theorem therefore allow local coefficient coordinates \((z_1,z_2,w)\), where

\[
z=z_1+iz_2=F_{12}(J),
\qquad
F=
\begin{pmatrix}
a(z,w)&z\\
\overline z&b(z,w)
\end{pmatrix}.
\tag{5}
\]

The remaining coordinates \(w\) are ordinary real parameters. The coordinate Jacobian and its inverse are bounded after restricting to a sufficiently small compact neighborhood.

At the base point, \(a=b=0\). Equations (1) and (4) imply

\[
da(0,0)=0.
\tag{6}
\]

No condition on \(db(0,0)\) is imposed.

## Two-dimensional band estimate

For a nearby energy \(E\), put

\[
h_E(z,w)=|z|^2-(a(z,w)-E)(b(z,w)-E)
=-\det(F(z,w)-EI_2).
\tag{7}
\]

At \((z,w,E)=(0,0,0)\), equations (5)–(6) give

\[
\nabla_z^2(ab)=0,
\qquad
\nabla_z^2h_0=2I_2.
\]

By continuity, the coefficient neighborhood and \(E_*\) can be chosen so that

\[
\nabla_z^2 h_E(z,w)\geq I_2
\tag{8}
\]

uniformly on a fixed small \(z\)-ball and all retained \(w,E\). This remains true for nonzero \(E\), because

\[
\nabla_z^2[(a-E)(b-E)]
=\nabla_z^2(ab)-E\nabla_z^2(a+b)
\]

tends to zero at the base point.

The following elementary bound is the key. For a \(C^2\) real function \(h\) on a disk with Hessian at least \(I_2\), whose unique critical point \(z_0\) lies inside that disk, one has

\[
\left|\{z:|h(z)|\leq\epsilon\}\right|
\leq4\pi\epsilon.
\tag{9}
\]

To prove it, use polar coordinates about \(z_0\). Along a ray,

\[
\frac{d}{dr}h(z_0+r\omega)
=\int_0^r\omega^T(\nabla^2h)(z_0+s\omega)\omega\,ds
\geq r.
\]

The band \(|h|\leq\epsilon\) has \(h\)-width at most \(2\epsilon\), so its integral of \(r\,dr\) on the ray is at most \(2\epsilon\). Integrating the angle gives (9). Restriction to a smaller convex disk only shortens the radial interval.

For the family \(h_E(\cdot,w)\), the critical point can be kept uniformly inside a slightly larger disk: its gradient at \(z=0\) tends to zero as \(w,E\to0\), and (8) forces the gradient to point outward on the chosen boundary. Thus (9), with the same constant, applies throughout the parameter box.

The cluster matrices have bounded norm on this box. If one cluster eigenvalue lies in \([E-t,E+t]\), the other factor in their determinant is bounded in absolute value by a fixed constant \(B\). Therefore

\[
|\det(F-EI_2)|\leq Bt.
\tag{10}
\]

The number of cluster eigenvalues in that interval is at most twice the indicator of (10). Equations (7)–(10) bound the \(z\)-area of this event by a constant times \(t\), uniformly in \(w,E\). Integrating the bounded transformed coefficient density over the remaining compact \(w\)-box proves (3). The other eigenvalues remain outside the energy interval by their original gap.

The proof uses actual coordinates of the full two-eigenvalue spectral block. It does not condition on an arbitrary deterministic remainder or assume a uniform estimate for an arbitrary matrix perturbation.

## The regular diagonal variant

An easily checked stronger condition is surjectivity of

\[
A\longmapsto
\left(
\operatorname{Re}\langle\psi,A\phi\rangle,\,
\operatorname{Im}\langle\psi,A\phi\rangle,\,
\langle\phi,A\phi\rangle
\right)\in\mathbb R^3.
\]

This includes (2). In particular, if a direction \(K\in\mathcal A_\psi\) has \(\langle\phi,K\phi\rangle\neq0\), it supplies a regular diagonal shift without changing either off-diagonal coordinate. Such a direction is useful in block-sum collisions, although the theorem itself does not require it.

## Application to a block-sum collision

Consider two certified simple-zero block Hamiltonians \(h_1,h_2\), each on a doubly-even Golay or Reed–Muller block of length divisible by eight, followed by the parity-fixed final Majorana pair. Let the real stabilizer vectors be \(\psi_1,\psi_2\), and set

\[
\psi=\psi_1\otimes\psi_2\otimes|+\rangle.
\]

The real Clifford representations on these blocks make the Majoranas real symmetric and quartic Hamiltonians real symmetric. Eigenvectors of \(h_b\) may therefore be chosen real within each block-parity sector.

Suppose an additional zero product eigenvector at a block-weight resonance is

\[
\phi=\phi_1\otimes\phi_2\otimes|+\rangle,
\]

where both \(\phi_b\) have odd block parity and nonzero block energies \(e_b\). Assume that \(\psi,\phi\) are the only zero vectors at that resonance. If, for each \(b\), both a grade-one and a raw grade-three transition are nonzero,

\[
\langle\psi_b,\gamma_i\phi_b\rangle\neq0,
\qquad
\langle\psi_b,\gamma_j\gamma_k\gamma_\ell\phi_b\rangle\neq0
\]

for suitable indices, then (2) holds in the full quartic model.

Indeed, a quartic with three indices in block one and one in block two has a nonzero real transition between \(\psi\) and \(\phi\). A quartic with one index in each block and both indices in the final parity pair has a nonzero purely imaginary transition. The latter phase follows from the product of the last two Majoranas, which is \(i\) times their parity operator; the ordinary fermionic parity factors between blocks are real. These are independent actual coefficient directions, giving real transition rank two.

The direction \(h_1\) itself belongs to the full quartic annihilator of \(\psi\), has zero off-diagonal transition, and has diagonal expectation \(e_1\neq0\) in \(\phi\). Thus this collision also meets the stronger regular-diagonal variant.

### Compatibility of the odd transitions

The required single-block transitions are compatible with every certified globally simple-zero block Hamiltonian. Let

\[
V_1=\operatorname{span}_{\mathbb R}\{\gamma_i\psi_b\},
\qquad
V_3=\operatorname{span}_{\mathbb R}\{\gamma_i\gamma_j\gamma_k\psi_b\}.
\]

Since \(h_b\psi_b=0\), the Clifford commutator identity gives

\[
h_bV_1\subset V_3.
\tag{11}
\]

The odd block is invertible because the sole zero is the even state \(\psi_b\). Some nonzero-energy real odd eigenvector \(\phi_b\) must have nonzero overlap with \(V_1\), by spectral decomposition of any nonzero vector in \(V_1\). If it had zero overlap with \(V_3\), equation (11) and the eigenvector equation would force its overlap with \(V_1\) to vanish. Therefore such an eigenvector has both required transition types.

This observation does not prove that every chosen two-block resonance is isolated and exactly double. Other product-energy cancellations must be excluded before applying the theorem. If the zero cluster is larger, the two-dimensional reduction above is insufficient.

### An uncovered collision type

The transition condition is not automatic at all block-sum resonances. For a product excitation that changes two blocks but has even parity in each, quartic transitions from the product state arise through the grade-\(2+2\) channel and have one real phase in the same real representation. Terms using the final parity pair cannot change both blocks in that case. The off-diagonal transition map can consequently have real rank one. Such collisions are not covered by this criterion; virtual transitions through other states may still regularize them, but a separate proof is required.

## Remaining scope

The theorem establishes a bounded local spectral-density contribution, uniformly in nearby energy, around every isolated double zero satisfying (1)–(2). Its neighborhood contains arbitrary small perturbations in the full quartic coefficient space, including those with non-stabilizer eigenvectors.

It does not control all coefficient neighborhoods, higher-dimensional zero clusters without an additional invariant decomposition, or real-rank-one transition cases. Those strata remain necessary for a global finite-\(c_N\) theorem.
