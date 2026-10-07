# Independent review of matching-channel compatibility

Date: 2026-10-08. Reviewer: Lacia (`/root/kernel_wall_whole_review`). Verdict: **PASS for the complete source and its stated scope.** No mathematical correction is required.

## Source binding and independence

The reviewed source is [Compatibility of matching channels](matching-channel-compatibility.md), SHA-256 `eed0bb694fb908dafece037504a317239471a26e15f2bdd67e4b4448f5099022`. The source was first read after its freeze notice. Its hash was verified before reading and again before this review was written; it was not modified.

The reviewer did not participate in this derivation. The unit entry, input guide, fixed RC definition, and the accepted preceding theorem were already read. The [preceding matching-Laplacian source](matching-laplacian-coefficient-vanishing.md), hash `f80c887dfcba96e0f3460c19c69e25a1452a4a280b392ae179a0951c115d48e3`, and its [whole review](matching-laplacian-whole-review.md), hash `c40474218f0d4018c02d2ef606c47afddc73774265479f2568fb86e6a8904b54`, are accepted inputs. No rank certificate, parameter scan, or plethysm computation was replayed.

Every section of the new source was independently checked. A separate read-only subaudit by `/root/kernel_wall_whole_review/dependency_quantifier_check`, with a further localization check, examined the cycle family and localization identity and agreed. Its conclusions were not substituted for the complete review here.

The generator normalization was checked directly in [Molev, *Gelfand–Tsetlin bases for classical Lie algebras*, Theorem 2.3, equations (2.5)–(2.7), and Proposition 2.4](https://www.maths.usyd.edu.au/u/pubs/publist/preprints/2002/molev-18.pdf), printed pp. 9–10. The cited formulas use \(l_{ki}=\lambda_{ki}-i+1\), declare impermissible patterns zero, and give orthogonality for the contravariant inner product. In the polynomial representation this agrees, up to normalization, with the compact-unitary inner product. The specialized coefficients below were checked from those formulas rather than inferred from a component review.

## Actual two-block model

The reduction to \(f_\rho(A,B)=v([A,B,\rho])\) preserves the actual orientation: exchanging \(A,B\) changes its sign. Its row at fixed \(B\) is exactly the local coefficient vector for the face \([B,\rho]\), up to one overall orientation sign. Every global local face is obtained this way when \(d\ge2\). This is where that hypothesis is required.

The three-color word model has weight \((q,s,q)\) and the stated Schur–Weyl decomposition. Color exchange \(W=(1\,3)\) is the actual occupied-block interchange, so antisymmetry is exactly \(Wf=-f\).

In the Gelfand–Tsetlin pattern, the middle row is \((m-j,j)\), \(m=s+q\), and the bottom entry is \(q\). Interlacing gives
\[
\max(\mu_3,m-\mu_1)\le j\le\min(q,\mu_2,m-\mu_2).
\]
A nonzero weight \((q,s,q)\) requires \(\mu_1\ge s\); hence \(\mu_2\le2q\), and \(m-\mu_2\ge s-q\ge q+1\). The last upper bound is therefore redundant, giving precisely the interval in (5). The local channel is the same \(j\), as witnessed by its two-row type \((m-j,j)\).

The product order in (6) is correct. On words, \(E_{12}\) first changes one of the \(s\) free vertices to color \(1\), and \(E_{21}\) either reverses this move or exchanges it with an occupied vertex. Thus
\[
E_{21}E_{12}=J_{A,\mathrm{free}}+sI.
\]
The identical argument applies to \(E_{23}E_{32}\). It follows that
\[
t_j=x_j+s=(s-j)(q-j+1),\qquad Z=WXW,
\]
including the nonzero endpoint \(t_q=s-q\). Antisymmetry consequently implies \(p(Z)f=Wp(X)Wf=0\). The proof does not assume that the color interchange preserves individual Gelfand–Tsetlin coordinates.

## Tridiagonal coefficient

Write \(z=m-j\). Direct substitution into the lowering formula gives the two \(E_{32}\) coefficients
\[
\frac{z-q}{z-j+1},\qquad \frac{q-j+1}{z-j+1}
\]
for lowering \(z\) and \(j\), respectively. Following the first path by raising \(j\) gives
\[
U_j=
\frac{(s-j)(\mu_1-j+1)(\mu_2-j)(j-\mu_3+1)}
{(m-2j+1)(m-2j)},
\]
exactly as in (9).

Every factor is positive when both adjacent indices are allowed. The reverse entry is nonzero by self-adjointness. The orthogonal basis can therefore be positively normalized to make \(Z\) real symmetric with positive adjacent entries. This establishes irreducibility on every nonsingleton interval; it is not a genericity assumption about the matrix.

Lowering and restoring the same entry gives precisely the two terms in \(D_j\) from (10). In particular the first denominator is \((z-j+1)(z-j)\), and the second is \((z-j+1)(z-j+2)\). All are nonzero because \(z-j=m-2j\ge s-q>0\). The numerator zeros correctly remove forbidden intermediate patterns.

## Complete compatibility argument

If only channel \(2\) is available, an antisymmetric candidate \(f_2e_2\) is a common \(X,Z\)-eigenvector. Tridiagonal irreducibility excludes it unless the interval is \(\{2\}\). The interval formula then forces
\[
\mu=(s+2q-4,2,2).
\]
Its realization \(\det^2\otimes\operatorname{Sym}^{s+2q-6}\mathbb C^3\) has a unique monomial of the required weight, with equal first and third exponents. Both that monomial and the determinant square are invariant under \(W\). Thus the singleton also contains no antisymmetric candidate.

If both channels are present, write \(b=\mu_3\) and \(a=m-\mu_1\). Since \(\mu_2=q+a-b\ge q\), one has \(0\le b\le a\le2\), giving exactly the six shapes in (11), with interval \(a,\ldots,q\).

For \(q\ge7\), coordinate \(4\) of \(p(Z)f\) receives from \(e_2\) the nonzero product \(Z_{4,3}Z_{3,2}f_2\). Its distance from \(q\) is at least three, so \(e_q\) cannot contribute to a quadratic polynomial in a tridiagonal matrix. Thus \(f_2=0\). The remaining \(e_q\) candidate is again excluded by the common-eigenvector argument on the nonsingleton interval.

All quintic cases are covered:

* For \(a=0\), coordinate \(0\) isolates \(Z_{0,1}Z_{1,2}f_2\).
* For \(a=1\), the two possible shapes give the stated nonzero coordinate-\(1\) coefficient. Direct simplification from (10) yields
    \[
    D_1+D_2-t_2-t_5
    =-\frac{2(s^2+s-36)}{s+1}
    \]
    for \((s+4,6,0)\), and
    \[
    D_1+D_2-t_2-t_5
    =-\frac{2(s^2+s-18)}{s+1}
    \]
    for \((s+4,5,1)\). Both are strictly negative for \(s\ge11\). For an independent intermediate check, the corresponding \(D_1\) values simplify to \((s^2-2s+25)/(s+3)\) and \((s-1)^2/(s+3)\), respectively. In each case \(f_2\), then \(f_5\), is excluded.
* For \(a=2\), all three shapes have interval \(2,3,4,5\). Since \(Z\) is conjugate to \(X\), \(t_2,t_5\) are its extreme eigenvalues, and \(\ker p(Z)\) is the span of their eigenvectors. The largest-eigenvalue vector has one strict sign; the smallest has strictly alternating signs. This follows from Perron–Frobenius after a diagonal shift, and from alternating-sign conjugation of \(-Z\). No nonzero complex linear combination can vanish at two adjacent coordinates, since the required coefficient ratios there are distinct and have opposite signs. The candidate vanishes at coordinates \(3,4\), so it is zero.

The last argument uses neither a guessed eigenbasis nor a finite numerical check. It covers every \(a=2\) quintic shape independently of its diagonal entries.

Thus every sector with a channel-\(2\) component is excluded. The local constant channel is absent from the hypothesis, so the chain is automatically a cycle. The compatibility theorem follows for every \(d\ge2\), with no width restriction.

The optional description of the surviving \(d=2\) space also checks. A pure-channel-\(q\) antisymmetric vector must have singleton interval \(\{q\}\), forcing \(\mu=(s,2q-r,r)\). The occupied intermediate partition is uniquely \((2q-r,r)\). On its weight \((q,q)\), block interchange has sign \((-1)^r\), as follows from the realization \(\det^r\otimes\operatorname{Sym}^{2q-2r}\mathbb C^2\). Hence precisely the odd \(r\) occur, once each, and their Laplacian eigenvalue is \(c_s+2\).

## Actual cycle family

The rectangular Specht occurrence is established inside the actual oriented matching representation. Ordered row tabloids map equivariantly to oriented row matchings. In the image of the rectangular polytabloid, a column permutation returns the original unordered row matching only if all \(q\) column permutations are the same row permutation \(\pi\). There are \(d!\) choices, and each contributes
\[
\operatorname{sgn}(\pi)^q\operatorname{sgn}(\pi)=1
\]
because \(q\) is odd. The nonzero image proves that \([q^d]\) occurs. This argument applies for every \(d\ge1\) and does not depend on a plethysm calculation.

For \(\mu^{(0)}=(s,q^d)\), the displayed new top-row and bottom-row boxes form a horizontal \(s\)-strip over \((q^d)\). The same holds for
\[
\mu^{(1)}=(s+1,q^{d-1},q-1),
\]
including \(d=1\). Pieri therefore supplies nonzero simultaneous \((\mu,\alpha)\)-summands, where \(\alpha=(q^d)\), with the asserted occupied Casimir eigenvalue.

The map \(i_\tau^*\) intertwines the symmetric group fixing the vertices of \(\tau\). Under restriction, every resulting partition is contained in the global partition \(\mu\). Thus its local two-row type has first row at most \(\mu_1\). Width \(s\) forces \(j=q\); width \(s+1\) forces \(j\in\{q-1,q\}\). These restrictions hold for every local vector of every vector in the selected summand.

The missing constant channel makes both families cycles. Their strip content differences are
\[
\binom s2-qd,\qquad
\binom{s+1}{2}-(q-1)(d+1),
\]
respectively. The accepted occupied-support identity therefore gives the stated Johnson eigenvalues.

On the first family, \(J=-qI\) and \(K=-I\) locally, so
\[
J_{\rm glob}=-qd,\qquad K_{\rm glob}=-d,\qquad\Delta=c_s+d.
\]
On the second family, \(K=J+(q-1)I\) on both allowed channels, giving
\[
J_{\rm glob}=s-q+1-(q-1)d,\quad
K_{\rm glob}=s-q+1,\quad
\Delta=c_s-(s-q+1).
\]
The last eigenvalue is positive: \(\binom sq>s-q+1\) in the stated range.

For a unit vector, the total channel masses sum to \(d\). Their \(K\)-weighted sum is \(s-q+1\), so solving the two equations gives exactly (15); both masses are nonnegative for \(d\ge1\). In particular the positive even-channel mass can grow linearly with \(d\) at a fixed width.

The families are boundaries, because they are cycles with positive Laplacian eigenvalue and hence satisfy \(v=\lambda^{-1}\partial\partial^*v\). They supply actual cycle examples, not homology classes.

## Scope of the affine obstruction

Fix \(q,s\) and a width cutoff admitting \(s+1\). The second family exists at every positive degree, has constant \(K_{\rm glob}\)-eigenvalue \(s-q+1\), and has Johnson eigenvalue tending to \(-\infty\) linearly in \(d\). For every fixed \(a>0\) and finite \(B\), it eventually violates
\[
K_{\rm glob}\le aJ_{\rm glob}+BI
\]
as a quadratic-form estimate on all cycles. This includes the target cutoff \(w=s+q\).

The width-\(s+1\) condition matters: the source's construction is what makes the obstruction apply to the stated bounded-width cycle space. It does not establish the same claim at every smaller cutoff. More importantly, the examples are not harmonic, so the obstruction cannot be transferred to estimates that assume harmonicity.

## Full localization identity

All face sums use the inherited orthonormal oriented-simplex convention: each underlying face is counted once with one chosen orientation. Reversing an orientation changes \(L_\rho\) and its adjoint by the same sign and leaves their product unchanged. The empty face is counted once. Augmented chains are used throughout, including when \(k=1\).

For \(1\le k\le d\), every \(d\)-matching contains \(\binom dk\) faces with \(d-k\) blocks, so
\[
\sum_\rho L_\rho^*L_\rho=\binom dk I.
\]
For the full Laplacian identity, the diagonal receives \(\binom dk\) contributions, each \(k+c_s\). A surviving one-block replacement has \(d-1\) common blocks, from which the fixed face can be chosen in
\[
\binom{d-1}{d-k}=\binom{d-1}{k-1}
\]
ways. The local free set is the same \(s\)-vertex free set as globally. The concatenation signs agree with the global replacement sign: the fixed face has the same slots before and after the replacement.

There are no other matrix coefficients. The identity
\[
\binom dk(k+c_s)
=\binom{d-1}{k-1}(d+c_s)+\binom{d-1}{k}c_s
\]
therefore proves
\[
\sum_\rho L_\rho^*\Delta_kL_\rho
=\binom{d-1}{k-1}\Delta_d+\binom{d-1}{k}c_sI
\]
on the entire chain space.

In particular, the lower-Laplacian diagonal \(k\) has not been omitted. At \(k=1\), the identity is \(\sum L_\rho^*\Delta_1L_\rho=\Delta_d+(d-1)c_sI\); at \(k=d\), it reduces to the identity map and \(\Delta_d\) itself. Both endpoint normalizations check.

For a cycle \(v\), the local boundary coefficient at a \((k-1)\)-block matching \(\eta\) is exactly the global boundary coefficient at \([\eta,\rho]\). Thus every localization is a cycle. Equivariance under the pointwise stabilizer of the vertices of \(\rho\), followed by ordinary Specht branching, proves preservation of the first-row upper bound. No coclosedness is implied.

## Harmonic implication and remaining scope

For a nonzero harmonic vector, dividing the localization energy identity by the norm identity gives
\[
\frac{\sum_\rho\langle L_\rho v,\Delta_kL_\rho v\rangle}
{\sum_\rho\|L_\rho v\|^2}
=\frac{\binom{d-1}{k}}{\binom dk}c_s
=\left(1-\frac kd\right)c_s.
\]
The denominator is positive. Hence some nonzero localization exists, so the local cycle Rayleigh problem is nonempty whenever this implication is used.

It follows that \(\lambda_k(w)\le(1-k/d)c_s\) for a global harmonic vector of width at most \(w\). When \(\lambda_k(w)<c_s\), rearranging gives exactly
\[
d\ge\frac{kc_s}{c_s-\lambda_k(w)}.
\]
Applying the second explicit family at degree \(k\) proves
\[
\lambda_k(w)\le c_s-(s-q+1)<c_s\qquad(w\ge s+1).
\]
Thus the minimum over the entire fixed-link cycle space cannot reach the threshold needed for an all-degree exclusion by this comparison alone. The source correctly leaves open growing link sizes, compatibility among the collection of localizations, and additional harmonic equations.

The accepted conclusions are exact-equality channel rigidity for \(d\ge2\), the two actual cycle families, the positive-slope obstruction on all bounded-width cycles, and the full localization identity with its harmonic consequence. They establish neither a quantitative all-degree harmonic gap nor a retained homology constituent. The explicit families are boundaries, and a harmonic cycle would require \(K_{\rm glob}v=c_sv\), which they do not satisfy. No new RC case or full RC conclusion follows.
