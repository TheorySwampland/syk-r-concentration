# Uniform block determinant review

Date: 2026-10-06. Independent algebraic review of [the determinant note](uniform-block-determinant.md), with [the three-color residual calculation](symmetric-uniform-progress.md) checked for the coordinate partition. No accepted certificate was replayed and no case search was run.

## Verdict

The exact residual identification, first-order determinant coefficient, and cross-block primitive obstruction pass independent review. The conclusions have the scope stated in the note: a nondegenerate first-order residual map suffices, while a singular one does not exclude higher-order lifting or disprove RC.

The sole notation correction requested during review was \(\omega_{AB}^{,i}\to\omega_{AB}^{i}\) in equation (1); it does not affect the argument.

## Residual identification

Each large block contributes a contractible pair \(1\to v_X\) and the zero-differential space \(R_X\). The tensor differential is odd because \(q\) is odd, so the three-block cohomology is exactly \(R_A\otimes R_B\otimes R_D\otimes\Lambda T\).

Positive degree in every large block makes each displayed representative closed. A full block produced by multiplication is exact, since removing its volume gives a preimage on which the other two differential terms vanish. This proves the claimed module action on these representatives without asserting an invalid module property for projection on arbitrary cochains.

The residual supports are precisely the positive, non-full large-block supports of size \(q+1\). Complementation gives their dual basis in degree \(2q+1\). Therefore their principal coefficient matrix is exactly the top-pairing form \(B_F\), which is symmetric because \(q+1\) is even. The dimension formula follows from the stated generating function; a \(z^q\) block term cannot contribute at total degree \(q+1\) while the other two blocks are positive.

## Fixed-coordinate determinant

The incoming image \(C_0V\) has dimension \(N\). Its projection onto the isolated coordinates is diagonal up to nonzero signs: an \(A\)-basis vector has its distinguished \(B\)-volume component, while every other basis vector has its distinguished \(A\)-volume component. These coordinates are distinct.

Hence the coordinate complement \(J\) is genuinely a fixed complement to \(C_0V\), and its partition into removed coordinates \(P\) and residual coordinates \(H^p\) is the asserted direct sum. The full radical is \(C_0V\oplus H^p\). If a vector in \(P\) is orthogonal to \(P\), it is also orthogonal to both radical summands; it is therefore in the full radical and must vanish. Thus \(A_0\) is nondegenerate.

The Schur complement is

\[
tM_F-t^2Q^{\mathsf T}(A_0+tA_1)^{-1}Q.
\]

Its determinant has coefficient \(\det M_F\) at order \(t^{h_0}\), while the other block contributes \(\det A_0\) at order zero. This proves the coefficient in equation (8), including its exponent. If nonzero, the principal minor has size \(\binom Np-N\). Intersecting its nonvanishing locus with the open locus where \(C\wedge V\) is injective gives equality of incoming image and outgoing kernel, as claimed.

## Primitive dimension

The cross-block raising and contraction operators shift bidegree by \((1,1)\) and \((-1,-1)\), respectively, so the ambient symplectic strings may be chosen with primitive vectors of fixed bidegree. A primitive string beginning at \((a,b)\) ends at \((q-b,q-a)\). If both initial degrees are positive, the entire string lies in \(E\). If an initial degree is zero, precisely the two endpoints are removed, except when the whole string disappears. The retained strings remain centered at total degree \(q\).

This proves the stated direct sum \(E^q=LE^{q-2}\oplus K\), including the identification of \(K\) with the retained one-dimensional middle strings. Independent dimension subtraction gives

\[
\dim K
=\left(\binom{2q}{q}-2\right)
-\left(\binom{2q}{q-2}-2\binom q2\right)
=\delta_q.
\]

There is also a shorter verification of the dimension: ambient symplectic raising is surjective from degree \(q\) to \(q+2\), the two omitted degree-\(q\) pure volumes are annihilated by the cross-block form, and projecting the target preserves surjectivity. The target dimension is \(\binom{2q}{q-2}-2\binom q2\), agreeing with the string calculation.

## Kernel mechanism

On \(K\otimes D\), every positive power of the raising operator vanishes. Of the three possible spectator degrees of \(G_q\), only its degree-two spectator component survives: the other components either exceed or fill the \(D\) block. The remaining map is the identity on \(K\) tensored with multiplication by \(\eta\in\Lambda^{q-2}D\).

Its top pairing is alternating: swapping the two degree-one arguments in \(u\wedge\eta\wedge v\) introduces sign \(-1\). Since \(\dim D=q\) is odd in characteristic zero, the map has a nonzero kernel. Tensoring with \(K\) gives nullity at least \(\delta_q\), uniformly throughout the proposed family.

No uniform invertible perturbation or obstruction to arbitrary perturbations follows from these arguments.

## Static calibration review

The later [small calibration script](uniform-block-q3-calibration.py) was inspected statically, without execution or replay. Its shared-coefficient construction, exterior signs, and modular elimination are correct:

* It enumerates exactly the degree-four positive, non-full supports in three blocks of size three.
* Each degree-three support receives one coefficient, reused for every occurrence of that color.
* For disjoint degree-four supports in eleven coordinates, the complement has degree three. The two sign factors count precisely the inversions in \(e_I\wedge e_S\wedge e_J\).
* The finite-field matrix is symmetric, as the script checks, consistently with the even source degree.
* Elimination normalizes a nonzero pivot with its inverse modulo \(1009\), eliminates below it, and counts the resulting pivots. Entries are reduced modulo the prime throughout.

This verifies the script's mathematical implementation. It does not independently reproduce the reported rank \(135\). A successful run of that script with rank \(135\) proves nonvanishing of the \(q=3\) residual determinant over characteristic zero by lifting its finite-field coefficients to integers; it supplies no uniform assertion for larger \(q\).
