# A non-Spin family of simple critical states

Date: 2026-11-15. The entry was reread in full. Status: an explicit actual-quartic deformation produces non-Spin critical states beyond the protected product-code orbits. Except at a finite set of angles, every simple-zero Hamiltonian in their complete annihilator has Hessian rank at least \(4000\), including after adding arbitrarily many spectator blocks. No new rank certificate is used.

The construction reuses the exact [quotient-compression witness](quotient-compression-obstruction.md). Its role here is different: the two vectors annihilated by the certified base Hamiltonian allow a non-Spin flat-state deformation to remain the exact zero eigenvector of an actual quartic Hamiltonian.

## Deforming the completion inside the quartic space

At \(N=26\), let \(\psi\) be the Golay-plus-pair state, and retain the supports

\[
S:\ \mathtt{0x1f25},\qquad
A:\ \mathtt{0x125},\qquad
A':\ \mathtt{0x1e00},\qquad
C:\ \mathtt{0x27}.
\tag{1}
\]

The stabilizer sign convention gives

\[
S\psi=\psi,\qquad Q_AS=-Q_{A'},\qquad
K=Q_A(I-S)=Q_A+Q_{A'}.
\tag{2}
\]

Write \(\phi=Q_C\psi\). The previously certified quartic \(H_{\mathrm b}\) satisfies

\[
H_{\mathrm b}\psi=H_{\mathrm b}\phi=0,\qquad
[H_{\mathrm b},S]=0.
\tag{3}
\]

Its positive-\(S\) compression has a simple zero at \(\psi\). The completed Hamiltonian

\[
H_*=H_{\mathrm b}+tK,\qquad t=2035,
\tag{4}
\]

has a globally simple zero, by the saved complementary minor and the negative-sector gap bound \(2036\).

Let \(P\) be the signed Hermitian bilinear on the final pair chosen so that \(P\psi=\psi\). Define

\[
Y=Q_CP,\qquad U_\theta=e^{i\theta Y}.
\tag{5}
\]

The operator \(Y\) is a Hermitian involution of Clifford grade six. On the two-dimensional span of \(\psi,\phi\),

\[
Y\psi=\phi,\qquad Y\phi=\psi.
\]

Thus

\[
\psi_\theta=U_\theta\psi
=\cos\theta\,\psi+i\sin\theta\,\phi.
\tag{6}
\]

Here \(|A\cap C|=3\) and \(A'\cap C=\varnothing\). Hence \(Y\) anticommutes with \(Q_A\), commutes with \(Q_{A'}\), and

\[
U_\theta K U_\theta^*
=
\cos(2\theta)Q_A
+\sin(2\theta)B+Q_{A'},
\qquad
B=iYQ_A.
\tag{7}
\]

Crucially, \(B\) is an actual Hermitian quartic. The core product \(Q_CQ_A\) is a skew-Hermitian quadratic on \(A\triangle C=\{2,9\}\); multiplying by the final-pair bilinear and by \(i\) gives, up to a real sign,

\[
B= \pm Q_{\{2,9,25,26\}}.
\tag{8}
\]

Consequently

\[
\boxed{
H_\theta
=
H_{\mathrm b}
+t\bigl(
\cos(2\theta)Q_A+\sin(2\theta)B+Q_{A'}
\bigr)
\in\mathcal V_4.
}
\tag{9}
\]

The base Hamiltonian kills both vectors in (6), while the rotated completion kills \(U_\theta\psi\). Therefore

\[
H_\theta\psi_\theta=0
\quad\text{for every real }\theta.
\tag{10}
\]

The full Hamiltonian is not asserted to be a unitary conjugate of \(H_*\): only its completion was conjugated. That distinction permits the construction to stay in the actual quartic space.

## Exact quartic flatness

The [PSD-obstruction derivation](quotient-positivity-scope.md) establishes

\[
\mu(\psi)=\mu(i\phi)=0,\qquad
\operatorname{Re}\langle i\phi,Q_D\psi\rangle=0
\quad\text{for every quartic }D.
\tag{11}
\]

Taking the expectation of \(Q_D\) in (6), its two diagonal contributions and its mixed real contribution all vanish. Thus

\[
\langle\psi_\theta,Q_D\psi_\theta\rangle=0
\quad\text{for every }D,\theta.
\tag{12}
\]

Whenever the zero in (10) is simple, it is consequently critical for the entire quartic coefficient family.

## A grade-six invariant distinguishes the state

The family is not merely a Spin rotation of the earlier protected states. Since \(Q_C\) anticommutes with the stabilizing octad \(S\), the operator

\[
T_6=iQ_CS
\tag{13}
\]

is a Hermitian monomial of degree six, supported entirely inside the first twenty-four Majoranas. On the span of \(\psi,\phi\),

\[
T_6\psi=i\phi,\qquad T_6\phi=-i\psi.
\]

It follows directly from (6) that

\[
\boxed{\langle\psi_\theta,T_6\psi_\theta\rangle=\sin(2\theta).}
\tag{14}
\]

Every undeformed Golay/RM product state with a final pair has zero expectation of every degree-six monomial. Their codes have no word of weight six. Spin conjugation preserves Clifford grade and acts orthogonally on its coefficient tensor, so zero of the entire degree-six expectation tensor is a Spin-invariant property.

For every angle with \(\sin(2\theta)\ne0\), (14) therefore places \(\psi_\theta\) outside every such protected product-code Spin orbit. This is an explicit invariant separation, rather than only a tangent-space distinction.

## Simplicity fails at only finitely many angles

Conjugate (9) back by \(U_\theta\):

\[
\widehat H_\theta
=
U_\theta^*H_\theta U_\theta
=
U_\theta^*H_{\mathrm b}U_\theta+tK.
\tag{15}
\]

It annihilates the fixed state \(\psi\). On the fixed space \(\psi^\perp\), let

\[
f(\theta)=\det(\widehat H_\theta|_{\psi^\perp}).
\tag{16}
\]

Because \(Y^2=I\), every matrix entry in (15) is a trigonometric polynomial. Thus \(f\) is a trigonometric polynomial. At \(\theta=0\), (4) is a simple-zero Hamiltonian, so \(f(0)\ne0\). A nonzero trigonometric polynomial has only finitely many zeros in a compact period.

Therefore the actual quartic family (9) has a simple critical zero at \(\psi_\theta\) for every \(\theta\), except for a finite set modulo \(2\pi\). No new determinant computation or nonvanishing-minor conjecture is needed.

## The complete annihilator has a high-rank tangent frame

Let \(T_\theta:\mathcal V_4\to\mathcal H_+\) be the real map

\[
T_\theta(Q)=Q\psi_\theta.
\tag{17}
\]

At \(\theta=0\), its exact real rank is \(6095\), as established for the Golay-plus-pair state. Select \(6095\) quartic coefficient directions whose error vectors have a nonzero real Gram determinant there.

The entries of this selected Gram matrix are trigonometric polynomials in \(\theta\), since (6) is linear in \(\cos\theta,\sin\theta\). Its determinant is nonzero at zero. Hence there is a finite angle set \(F\), independent of any Hamiltonian chosen in the annihilator, such that

\[
\operatorname{rank}_{\mathbb R}T_\theta\ge6095
\qquad(\theta\notin F).
\tag{18}
\]

Now fix \(\theta\notin F\), and let \(H\) be any actual \(N=26\) quartic Hamiltonian with a simple zero at \(\psi_\theta\). The reduced inverse is a nondegenerate real symmetric form on the realification of \(\psi_\theta^\perp\), of dimension

\[
2(4096-1)=8190.
\]

Its restriction to the real image of \(T_\theta\) has rank at least \(2\operatorname{rank}T_\theta-8190\). The eigenvalue Hessian is the pullback of that restriction. Therefore

\[
\boxed{
\operatorname{rank}_{\mathbb R}\operatorname{Hess}\lambda(H)
\ge4000
\quad
(\theta\notin F).
}
\tag{19}
\]

This controls every simple-zero member of the complete annihilator of \(\psi_\theta\), not only the explicit pencil (9). These non-Spin critical states cannot produce a simple-branch central-density divergence.

## An exact spectator extension

The preceding coverage survives at arbitrarily large target sizes. The required annihilator splitting does not assume that the deformed core is a stabilizer state.

Let \(\chi\) be any positive-parity quartic-flat state on a fixed even core. Let \(\omega_1,\ldots,\omega_m\) be parity eigenstates on disjoint spectator blocks, each satisfying

\[
\langle\omega_j,\gamma_D\omega_j\rangle=0
\qquad(1\le |D|\le7).
\tag{20}
\]

The Golay and Reed–Muller block states have this property. Set

\[
\Psi=\chi\otimes\omega_1\otimes\cdots\otimes\omega_m
\tag{21}
\]

in the fermionic tensor factorization. It is quartic-flat: a mixed quartic uses a spectator in fewer than eight indices and has zero product expectation; a local quartic is flat in its own block.

Consider the real Gram matrix of all actual quartic error vectors at \(\Psi\). Distinct tetrads with odd intersection give an anti-Hermitian product and hence zero real Gram entry. Intersection two gives a quartic expectation, also zero. Thus only disjoint tetrads can have a nonzero off-diagonal real Gram entry.

For disjoint tetrads, the entry is an eight-point expectation. Condition (20) makes it vanish whenever a spectator is used in between one and seven indices. Therefore all eight indices must be contained in one spectator block, or entirely in the core. In particular, a quartic whose support meets more than one block is an orthonormal singleton in the real Gram matrix.

Consequently

\[
\mathcal G
=
\mathcal G_{\mathrm{core}}
\oplus\bigoplus_j\mathcal G_j
\oplus I_{\mathrm{mixed}},
\tag{22}
\]

and the complete real quartic annihilator is exactly

\[
\boxed{
\mathcal A_\Psi
=
\mathcal A_\chi
\oplus\bigoplus_j\mathcal A_{\omega_j}.
}
\tag{23}
\]

Every term in (23) is supported inside its indicated block. This is a classification of the complete annihilator obtained from the actual full coefficient Gram matrix; mixed coefficients cannot be hidden by a cancellation.

If \(H\in\mathcal A_\Psi\) has a simple zero at \(\Psi\), fix all spectator factors in their prescribed zero states and vary only the core within its selected parity. This gives a reducing subspace. On that subspace the global Hamiltonian equals its core term, and the reduced inverse equals the core reduced inverse. Therefore every within-core Hessian rank bound transfers unchanged to the full coefficient family.

## Non-Spin coverage at every sufficiently large target size

Apply (23) with \(\chi=\psi_\theta\) on the \(26\)-Majorana core, \(a\) Golay spectator blocks and \(b\) Reed–Muller spectator blocks. The total size is

\[
N=26+24a+32b=8(3+3a+4b)+2.
\tag{24}
\]

For each \(\theta\notin F\), every full quartic Hamiltonian with this product state as a simple zero eigenvector has Hessian rank at least \(4000\), by (19) and the reducing core slice. The finite set \(F\) is the same core Gram exception set for all spectator counts.

Existence also follows without a new certificate. At \(\theta=0\), combine \(H_*\) with the already certified spectator Hamiltonians, using fixed generic real block weights to avoid all nontrivial zero eigenvalue sums. Replace \(H_*\) by \(H_\theta\), keeping those weights fixed. The resulting actual quartic Hamiltonian always annihilates the product state in (21). After conjugating the core by \(U_\theta\), its complementary determinant is a trigonometric polynomial nonzero at zero. Thus it has a simple critical zero except at a finite angle set, which may depend on the spectator choice and weights.

Every integer \(k\ge9\) can be written \(k=3+3a+4b\). Hence (24) yields, at every such target size, actual non-Spin critical states with nonempty simple-zero annihilators, and a uniform rank-\(4000\) conclusion for every simple member at every nonexceptional angle.

Equation (14) remains a nonzero six-point expectation in the full product state. Therefore the added spectators do not return the state to the earlier protected product-code Spin orbits.

## Scope

This gives a larger actual critical-state family, with an exact finite-dimensional annihilator classification and a full-coefficient local integrability bound. It uses the previous certificate only once, to start the explicit deformation. The non-Spin distinction and the all-simple-member Hessian bound require no further finite-size search.

The local spectral-mass conclusion is \(O(\varepsilon)\) at each covered simple zero, by analytic Morse splitting with at least three nondegenerate quadratic directions. Constants may deteriorate near loss of simplicity or near an exceptional angle where the chosen Gram minor vanishes. No estimate is asserted at those exceptional angles beyond the previously known endpoint states, and the displayed family does not classify arbitrary quartic-flat states or multiple-zero strata. General finite central density remains open.
