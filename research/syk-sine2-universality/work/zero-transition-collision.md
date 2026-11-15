# Density through a zero-transition block collision

Date: 2026-11-15. The entry was reread in full. Status: every isolated double resonance of the certified product-code family with globally simple local blocks has bounded full-neighborhood mean spectral density, including a vanishing first-order transition. A new algebraic band estimate removes the need for a lower bound on the internal spectral gap. A composition of two even–even double resonances also gives a covered fourfold collision with deficient first-order compression. All assertions below are research derivations pending any separately commissioned independent review.

## Actual double-collision result

Use the actual product-code setting of [block-collision regularization](block-collision-regularization.md):

\[
\psi=\bigotimes_j\psi_j\otimes\psi_{\mathrm{pair}},
\qquad
N=24a+32b+2,
\qquad
H_0=\sum_jh_j,
\]

where the local codes are Golay or \(\mathrm{RM}(2,5)\), every \(h_j\) annihilates its prescribed state, and every local zero is unique on its full block spinor space. Suppose

\[
\ker H_0=\operatorname{span}_{\mathbb C}\{\psi,\phi\}.
\tag{1}
\]

There is a full coefficient neighborhood \(\mathcal U\) of \(H_0\) and an energy interval \((-E_*,E_*)\) such that every bounded nonnegative coefficient density supported compactly inside a sufficiently small such neighborhood satisfies

\[
\int_{\mathcal U}\operatorname{Tr}\mathbf1_I(H(J))f(J)\,dJ
\le C|I|,
\qquad I\subset(-E_*,E_*).
\tag{2}
\]

No condition on the map \(A\mapsto\langle\psi,A\phi\rangle\) is required. In particular, (2) includes the case in which that map vanishes identically on the full quartic coefficient space.

The previous note already supplies the actual inputs, which are reused without recomputation:

* An actual direction \(A_s\) has kernel compression \(PA_sP=\operatorname{diag}(0,1)\) in the basis \((\psi,\phi)\). One can take \(h_j/e_j\), where the product vector \(\phi\) has a nonzero local energy \(e_j\).
* With \(Q=I-P\), the real virtual form

    \[
    G(B,C)=\operatorname{Re}\langle QB\psi,(QH_0Q)^{-1}QC\psi\rangle
    \tag{3}
    \]

    has rank at least \(R_0-2\) on actual directions with \(PBP=0\), where

    \[
    R_0=5495a+2263b.
    \tag{4}
    \]

This symmetric form therefore has a nondegenerate five-dimensional restriction. Choose five actual directions spanning such a subspace; its signs need not agree. The argument below shows why these directions remain useful through the closing two-level gap.

## A band estimate without a higher-derivative bound

Let \(H(J)\) be an affine Hermitian pencil of size \(D\) in \(n\) real coordinates, restricted to a bounded coefficient box. Assume its nonsimple-spectrum set has Lebesgue measure zero, as proved for the actual quartic pencil in [the finite-N foundation](finite-n-foundation.md). At a simple eigenvalue write

\[
g=\nabla_J\lambda,
\qquad K=\nabla_J^2\lambda.
\]

Consider any measurable collection of these eigenvalue points. Suppose fixed \(\gamma,c>0\) have the following property at every point of the collection: either

\[
|g|\ge\gamma,
\tag{5}
\]

or \(K\) has at least three singular values at least \(c\). Equivalently, three Hessian eigenvalues have absolute value at least \(c\); their signs may differ. Then

\[
\sum_{\lambda}\int
\mathbf1_{\{\lambda(J)\in I\}}
\mathbf1_{\{(J,\lambda(J))\text{ in the collection}\}}\,dJ
\le C|I|.
\tag{6}
\]

The constant can depend on the box, \(n,D,\gamma,c\). It does not depend on a lower bound for separation between eigenvalues. No uniform third-derivative bound is assumed.

### A curvature minor

Suppose \(g\neq0\) and \(K\) has three singular values at least \(c\). Let \(E\) be the span of three orthonormal Hessian eigenvectors whose eigenvalues have absolute value at least \(c\). The space \(E\cap g^\perp\) has dimension at least two. Choose orthonormal vectors \(a,b\) in that intersection, and put

\[
u=(K|_E)^{-1}a,
\qquad v=(K|_E)^{-1}b.
\]

Then \(|u\wedge v|\le c^{-2}\), while
\(|g\wedge Ku\wedge Kv|=|g\wedge a\wedge b|=|g|\).
Thus the exterior-power map
\(u\wedge v\mapsto g\wedge Ku\wedge Kv\)
has operator norm at least \(c^2|g|\). Its coordinate matrix has \(\binom n2\) columns and \(\binom n3\) rows, so some matrix entry gives indices \(i<j\) and a three-element coordinate set \(S\) such that

\[
\left|
\det\begin{pmatrix}
g_S\\ K_{i,S}\\ K_{j,S}
\end{pmatrix}
\right|
\ge\kappa |g|,
\qquad
\kappa=\frac{c^2}{\sqrt{\binom n2\binom n3}}.
\tag{7}
\]

Only the images \(a,b\) were required to lie in \(g^\perp\). The preimages \(u,v\) need not do so. This avoids any same-sign inertia assumption on \(K\).

### A uniform algebraic fiber count

Put

\[
p(J,e)=\det(H(J)-eI).
\]

This polynomial has total degree at most \(D\). On a simple branch,

\[
p_e\neq0,
\qquad g_i=-p_i/p_e.
\tag{8}
\]

For indices in (7), consider the map

\[
\mathcal F(J)=\bigl(\lambda(J),g_i(J),g_j(J),J_{S^c}\bigr).
\tag{9}
\]

Its Jacobian determinant is the minor in (7), up to sign. Fix an output \((e,z_i,z_j,w)\). Its preimages with nonzero Jacobian solve, in the three coefficient variables \(J_S\),

\[
p(J,e)=0,
\qquad p_i(J,e)+z_i p_e(J,e)=0,
\qquad p_j(J,e)+z_j p_e(J,e)=0,
\qquad J_{S^c}=w.
\tag{10}
\]

They are nonsingular isolated complex solutions of this polynomial system. To check nonsingularity, differentiate
\(p_i+g_i p_e=0\)
along the eigenvalue branch. If \(r\in S\), then

\[
p_{ir}+g_i p_{er}
=-p_eK_{ir}-(p_{ie}+g_i p_{ee})g_r.
\]

The first row of the polynomial-system Jacobian is \(-p_e g_S\). Row operations therefore identify its determinant with

\[
(-p_e)^3
\det\begin{pmatrix}g_S\\K_{i,S}\\K_{j,S}\end{pmatrix},
\]

which is nonzero at every preimage being counted.

The three polynomial degrees are at most \(D,D-1,D-1\). Thus every fiber in (9) has at most

\[
L_D=D(D-1)^2
\tag{11}
\]

such preimages, including all simple eigenvalue sheets. This is the elementary isolated-root Bézout bound; a primary author-hosted statement is [Sottile, Theorem 2.1](https://franksottile.github.io/research/pages/ERAG/S2/1.html). Positive-dimensional components of (10) cause no problem, since the nonzero Jacobian excludes their points from this count.

### Summing the small-gradient shell

On the shell

\[
\epsilon/2<|g|\le\epsilon,
\]

split the collection among the finitely many choices in (7). On each piece the Jacobian of (9) is at least \(\kappa\epsilon/2\). If \(\lambda\in I\), its image is contained in a box of volume at most

\[
C_{\mathrm{box}}|I|(2\epsilon)^2,
\]

because \(|g_i|,|g_j|\le\epsilon\), while \(J_{S^c}\) stays in a fixed bounded box. The area formula and (11) consequently give

\[
\sum_\lambda
\left|\{J:\lambda\in I,\ \epsilon/2<|g|\le\epsilon,
\text{ curvature condition}\}\right|
\le C|I|\epsilon.
\tag{12}
\]

Sum (12) over \(\epsilon=\gamma2^{-q}\), \(q\ge0\). The geometric sum is finite. Critical points \(g=0\) in the curvature region have coefficient measure zero: a nonzero Hessian minor makes at least one gradient component a submersion locally at each such point.

On the remaining region (5), choose a coordinate with
\(|g_i|\ge\gamma/\sqrt n\).
The map \(J\mapsto(\lambda(J),J_{i^c})\) has that Jacobian lower bound and fiber multiplicity at most \(D\), by the one-variable polynomial \(p(J,e)\). The area formula gives another \(C|I|\) contribution.

The maps are smooth on the simple-spectrum locus. If their derivatives become unbounded near a collision, first exhaust that locus by compact subsets separated from the discriminant. Apply the same area-formula bounds there and pass to the union by monotone convergence. Neither (7), (11), nor (12) uses that separation. This proves (6) and is the step that a compact Morse chart alone did not provide.

## Curvature survives the resonant partner

Return to the double zero (1). Use the five actual directions selected from (3), with orthonormal coefficient coordinates on their span \(U\). The symmetric matrix \(-2G|_U\) is invertible, so its least singular value is positive. Fix \(c>0\) small enough that this singular value is at least \(4c\).

Let \(P_c(J)\) be the spectral projection onto the two nearby eigenvalues, and put \(Q_c=I-P_c\). The gap from this cluster to all other eigenvalues remains uniformly positive. For a cluster energy \(\lambda\), the operator

\[
R_{\mathrm{far}}(J,\lambda)
=Q_c\,(\lambda-H(J))^{-1}|_{Q_c\mathcal H_+}\,Q_c
\tag{13}
\]

is smooth and uniformly bounded on a small coefficient and energy neighborhood. Its definition does not invert the other cluster eigenvalue.

At a simple cluster eigenvalue with unit eigenvector \(v\), the exact Hessian of the affine pencil is

\[
\begin{aligned}
\nabla^2\lambda[A,B]
={}&2\operatorname{Re}\langle Av,R_{\mathrm{far}}Bv\rangle\\
&+\frac{2}{\lambda-\mu}
\operatorname{Re}
\bigl(\langle Av,w\rangle\langle w,Bv\rangle\bigr),
\end{aligned}
\tag{14}
\]

where \(\mu,w\) denote the other cluster eigenpair. At \((J,v,\lambda)=(J^0,\psi,0)\), the first line equals \(-2G\).

By continuity, when \(J\) is sufficiently close to \(J^0\) and \(v\) is sufficiently close to the line \(\mathbb C\psi\), the restriction of the first line of (14) to \(U\) has least singular value at least \(2c\). The second line can be arbitrarily large as \(\lambda-\mu\to0\), but its real rank on coefficient space is at most two: it is the real Gram form of the complex scalar \(\langle w,Av\rangle\).

Write the compressed Hessian on \(U\) as \(A+B\), where \(s_{\min}(A)\ge2c\) and \(\operatorname{rank}B\le2\). On the at least three-dimensional subspace \(\ker B\),

\[
\|(A+B)x\|=\|Ax\|\ge2c\|x\|.
\]

The singular-value min–max principle gives \(s_3(A+B)\ge2c\). Compression cannot increase singular values, so the ambient coefficient Hessian also has three singular values at least \(2c\), uniformly in the internal gap. Mixed signs of the far form do not change this argument.

This argument uses the actual affine coefficient derivatives. It does not differentiate a singular Schur quotient or assume bounded higher derivatives of an individual eigenvalue.

## Eigenvectors away from the flat line are regular

Write a unit cluster eigenvector as

\[
v=\alpha\psi+\beta\phi+q,
\qquad q\perp\ker H_0.
\]

The continuity of the cluster projection makes \(\|q\|\) uniformly small. Since \(PA_sP=\operatorname{diag}(0,1)\),

\[
\partial_{A_s}\lambda
=\langle v,A_sv\rangle
=|\beta|^2+O(\|q\|).
\tag{15}
\]

Choose a small fixed \(\theta>0\). On \(|\beta|\ge\theta\), shrink the coefficient neighborhood until (15) is at least \(\theta^2/2\). This gives a fixed lower bound on the full coefficient-gradient norm.

On \(|\beta|<\theta\), the vector \(v\) is close to \(\mathbb C\psi\), after the same shrinking and a phase choice. The three-curvature conclusion from (14) applies. Thus every simple cluster eigenvalue point satisfies one of the alternatives in the band estimate. Equation (6), followed by domination of the bounded coefficient density, proves (2). Other eigenvalues stay outside the selected energy interval.

The proof has not used a first-order or second-order \(\psi\)-to-\(\phi\) transition. A large actual virtual diagonal form and a regular partner-diagonal direction suffice.

## A higher-cluster version with an actual diagonal direction

The same proof has a useful finite-multiplicity extension. Suppose an isolated zero cluster has dimension \(m\), with

\[
\mathcal K=\mathbb C\psi\oplus\mathcal K_1.
\]

Assume an actual coefficient direction satisfies

\[
PA_sP=0\oplus B,
\qquad B>0\text{ on }\mathcal K_1,
\tag{16}
\]

and the far inverse form at \(\psi\) has rank at least \(2m+1\). Then the full-neighborhood bound (2) still holds.

Indeed, choose a nondegenerate \((2m+1)\)-dimensional restriction of the far inverse form; its least singular value remains uniformly positive near \(\mathbb C\psi\). Eigenvectors away from that line have a positive derivative in direction \(A_s\), by (16). Near the line, the contributions of the other \(m-1\) cluster eigenvectors to the Hessian have total real rank at most \(2(m-1)\). The same singular-value rank-perturbation argument consequently leaves three Hessian singular values uniformly positive. The algebraic band estimate applies, including points arbitrarily close to collisions inside the cluster. No pairwise internal gap enters its constant.

For the actual product-code block sum with simple local blocks, the reducing single-block spaces still give the unrestricted virtual rank \(R_0\) in (4), at any global multiplicity. Thus

\[
R_0\ge2m+1
\tag{17}
\]

ensures the required nondegenerate restriction. Here there is no need to impose \(PAP=0\) on all virtual directions; only the far Hessian form is used.

There is also a concrete way to check (16). Joint product eigenvectors in the zero cluster have local energy vectors
\(e^\alpha=(e_1^\alpha,\ldots,e_{a+b}^\alpha)\)
with \(\sum_j e_j^\alpha=0\). The prescribed vector has \(e^0=0\), and all other energy vectors are nonzero because every local zero is unique. If real numbers \(c_j\) satisfy

\[
\sum_jc_j e_j^\alpha>0
\quad\text{for every other zero product vector},
\tag{18}
\]

then \(A_s=\sum_jc_jh_j\) is an actual quartic direction satisfying (16). This criterion is a finite strict-separation condition on the actual resonant energy vectors, not a surjectivity assumption on all kernel matrix entries.

## A deficient fourfold collision

Here is an actual composition to which the higher-cluster argument applies. Start with two disjoint groups of Golay/Reed–Muller blocks. Suppose their block-sum Hamiltonians \(H_A,H_B\) each have an isolated double zero,

\[
\ker H_A=\operatorname{span}\{\psi_A,\phi_A\},
\qquad
\ker H_B=\operatorname{span}\{\psi_B,\phi_B\},
\]

with every individual local block globally simple. Assume each additional zero is an even–even excitation of two blocks. Identify the parity-fixed auxiliary-pair formulation with the full tensor product of the block spinor spaces; the final pair for the combined system only records their total parity.

For

\[
H_0=H_A+tH_B,
\]

all but finitely many nonzero real \(t\) avoid a cancellation between a nonzero eigenvalue of \(H_A\) and one of \(tH_B\). For those \(t\),

\[
\ker H_0=\ker H_A\otimes\ker H_B
\]

has dimension four. Each constituent collision has an actual direction \(K_A\) or \(K_B\) with compression \(\operatorname{diag}(0,1)\) on its two-dimensional kernel. Therefore

\[
A_s=K_A+K_B
\]

has compression \(\operatorname{diag}(0,1,1,2)\) in the product zero basis. This verifies (16), and the available rank \(R_0\) is far above the threshold \(9\) in (17).

The first-order kernel-compression hypothesis from [higher-cluster regularization](higher-cluster-regularization.md) fails here. The transition from \(\psi_A\otimes\psi_B\) to \(\phi_A\otimes\phi_B\) changes four blocks without changing any of their parities. A nonzero Clifford matrix element needs at least two Majoranas in each changed even block, hence at least eight in total. Every actual quartic transition between those two vectors vanishes.

Nevertheless (2) holds on a full coefficient neighborhood of this fourfold collision. This supplies a higher-multiplicity application with genuinely deficient direct compression. The construction is conditional on the two stated constituent double collisions; it does not assert a new numerical certificate for their existence or isolation. The generic relative-weight step and all subsequent hypotheses are verified analytically once those constituents are given.

## Scope and provenance

The new conclusion removes the zero-transition gap for every isolated double product-block resonance with globally simple local blocks. The higher-cluster version covers the explicit positive-diagonal condition (18), including the fourfold composition above.

The argument does not control every larger block resonance. Resonant energy vectors may admit no strictly positive separating linear functional, and the virtual-rank requirement can fail at sufficiently large multiplicity. If local blocks themselves have multiple zeros, the single-block far inverse used in the input can also fail to exist. Arbitrary quartic-flat states outside this product-code family remain untreated.

No unweighted determinant-density estimate is used. The characteristic polynomial is used only to count the fibers of maps involving an individual eigenvalue and its gradient; spectral branches are still counted additively. The large-kernel determinant obstruction in [full density criterion](full-density-criterion.md) is therefore respected.

The virtual-rank input, actual diagonal direction, and product-code annihilator description are reused from the preceding notes. The new work is the curvature-minor band estimate, the low-rank resonant Hessian decomposition, and their actual double/fourfold applications. The only new source check was the isolated-root Bézout bound cited above. No code certificate was rerun and no numerical computation was needed. General finiteness of \(c_N\) and the Sine₂ proposition remain unresolved.
