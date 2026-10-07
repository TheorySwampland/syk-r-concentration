# Independent review of the Laughlin next-boundary residue

Date: 2026-10-08. Reviewer: Lacia (`/root/kernel_wall_whole_review`). Verdict: **PASS for the complete source and its stated scope.** No mathematical correction is required.

## Source binding and independence

The complete reviewed source is [Laughlin next-boundary residue](laughlin-next-boundary-residue-contributor.md), frozen at SHA-256 `3c43a675890f61576304299c77401ee0fc28ea71d2810a8a77a155b0fa4bc01d`. The reviewer read the entire frozen file, checked all twenty-three equations and the surrounding claims, and verified its hash. The source was not edited.

The reviewer did not contribute to this five-point derivation. A separate read-only audit by `/root/kernel_wall_whole_review/dependency_quantifier_check` checked the pole-removal domain, the exact use of the odd common-kernel theorem, the inversion signs, and the unconditional \(m=9\) implication, and agreed. Contributor reads were not substituted for this independent review. No parameter scan, matrix experiment, or certificate replay was used.

The unit entry and input guide were read in full. The accepted dependencies were checked at the following hashes:

* [Higher-degree first-jet source](laughlin-higher-degree-first-jet-quotient.md): `f51bbeea89c179ef3f08c6daaa0fb61458117df2da8dec4e8727e769aae5df63`; [complete review](laughlin-higher-degree-first-jet-review.md): `fec5e48200db476df69da1e9c2e57b012343c1f443f4c53bb8f65ff08249abc7`.
* [Uniform first-boundary source](laughlin-uniform-first-boundary-exactness.md): `de3e1d1c3e469e8f11082cc9b3551f4881d5736cec7b3cb4a2ae71c059507cd2`; [complete review](laughlin-uniform-first-boundary-review.md): `805c58d3b3f7e02431dba2260973c1b92f89cf7a3b4a6c958ffcd1c412f76480`.
* [Simple-pole source](laughlin-next-boundary-simple-pole-contributor.md): `f2247e4fa3b3c31265369e79a18f8019aadb5ed7095f6bd31ce6def52fb544e1`; [complete two-source review](laughlin-next-boundary-simple-pole-review.md): `5e27ea0be660ffe0933361769a1b9b15b64bc5232aa96b1afb367d440b700932`.

The first dependency supplies injectivity of even matching operators on full rational fields. The second supplies the odd common-kernel theorem on symmetric diagonal localizations. The third supplies the distinguished-point simple-pole bound. The new proof respects all three domains.

## Angular injection

For odd \(m\), the coefficient of \(a^ib^{m-i}\) in \((b-a)^m\) is \((-1)^i\binom mi\), and the coefficient of the reversed monomial is its negative. Thus every pair of complementary monomial degrees occurs with nonzero coefficient. The support of \(\Omega_m\) has dimension \(m+1=2h\).

In a symplectic basis, the stated commutator is
\[
[\Lambda,L]|_{\Lambda^j}=(h-j)\operatorname{id}.
\]
If \(L\gamma=0\), its inner product with \(\gamma\) gives
\[
0=\|\Lambda\gamma\|^2+(h-j)\|\gamma\|^2.
\]
Hence \(L\) is injective for \(j<h\). Here \(h\ge5\), so all support degrees \(j\le3\) in a three-form satisfy the strict inequality. Decomposing by the number of spectator factors verifies injection even after adding polynomial directions outside the support.

This is an injection over \(\mathbb C\), and remains injective after extension to the rational coefficient field in \(W,s\). Equivalently, each finite angular subspace has the same full-column-rank matrix after that extension. Thus its use on the rationally weighted angular polynomial \(R_m\) is justified.

## Complete five-point occupancy

There are \(k=q-2\) ordinary pairs and five angular points. The requested ordinary exponents are one, or three at one pair. A doubled ordinary pair in \(C\) contributes \(\epsilon_i^m\), which cannot occur at either requested coefficient. This exclusion is made in the actual polynomial shuffle, before any gauge division.

If \(\ell\) ordinary pairs are omitted from \(C\), the remaining slot count forces \(2+\ell\) angular points into \(C\). For \(\ell=1\), the angular \(C\)-Vandermonde has degree \(3m\), already above \(2m\), and the two angular source points also force a difference factor. For \(\ell=2,3\), the corresponding \(C\)-degrees are \(6m,10m\). Values \(\ell>3\) exceed the five available angular slots. These cases exhaust all occupancies.

Therefore every ordinary pair splits, with exactly two angular points in \(C\) and three in \(\alpha\). Under the full triple-order hypothesis, the source contributes degree at least \(m\), while the two-point angular \(C\)-factor has degree exactly \(m\). At total degree \(2m\), only \(\beta_m\) and the constant angular terms of every cross factor can survive. Ordinary differentiation does not revive a vanished lower angular coefficient. This gives precisely the product in (13).

The ordinary shuffle sign can be checked directly from the selected positions. If the angular \(C\)-positions are \(a<b\), their internal two-plus-three shuffle has sign \((-1)^{a+b-3}\). Removing this sign from the full shuffle leaves
\[
(-1)^{k(k+3)/2}\prod_i s_i=-\sigma_q\prod_i s_i.
\]
Every requested ordinary exponent is odd, so summing over pair choices gives \(2^k\). The matching extraction has sign \((-1)^k=-1\), since \(k\) is odd. Thus the leading common factor in (14) is exactly \(2^k\sigma_qf^2\).

The cluster-center factors in the gauged product are
\[
\prod_i\left(1-\frac{\epsilon_i^2}{(s-w_i)^2}\right)^{2m}.
\]
They contribute no squarefree term. At the first transverse row their only additional contribution is
\[
-\frac{2m}{(s-w_i)^2}I_WR_m.
\]
The remaining transverse coefficient is exactly the accepted \(J_i\), with its stated parity convention. This verifies both (14) and (15), including their common sign and the factor \(2m\).

The output cycle condition, angular injection, and the first row now give
\[
I_WR_m=0,\qquad J_iR_m=0.
\]
No target Vandermonde is divided out, and no additional occupancy or lower angular source term is omitted under the explicit triple-order hypothesis.

## Pole removal and odd kernel domain

At \(w_i=s\), every matching coefficient is regular when the remaining coordinates are generic. If a rational coefficient of \(R_m\) had negative valuation \(r\), only matchings leaving \(i\) unmatched could lower it to \(r-1\). Their coefficient is exactly
\[
rI_{W\setminus i}(2m)h.
\]
The remaining variable set has even cardinality, including zero when \(q=3\). The even rational-field theorem over \(\mathbb C(s)\) forces \(h=0\), contradicting the chosen valuation. This proves the pole-removal lemma at every extra divisor.

The initial denominator is explicitly
\[
\Delta_W^m\prod_i(s-w_i)^{2m}.
\]
After the extra poles are removed, unique factorization puts each angular coefficient in
\[
\mathbb C[W,s,\Delta_W^{-1}].
\]
In particular, it is polynomial in \(s\), with a denominator depending only on \(W\). The quotient is symmetric in \(W\), because numerator and denominator have the same alternating sign there.

Finite coefficient extraction in \(s\) and the angular variables now produces inputs in the exact accepted domain
\[
\mathscr R_k=\mathbb C[W,\Delta_W^{-1}]^{S_k}.
\]
The \(W\)-operators commute with these extractions. The accepted identity
\[
6J_i=\left(\partial_i^2-3\sum_{j\ne i}w_{ij}\right)\circ I_k+2K_i
\]
converts \(I_k=J_i=0\) into the common-kernel hypotheses of the uniform theorem. Its exclusions hold because \(g=2m\), \(m\ge9\), and \(m\) is nontriangular. Hence each coefficient is constant in \(W\), proving (17).

This argument uses no extension of the odd theorem to arbitrary rational poles or to a new constant field. The separate explanation excluding a denominator depending only on \(s\) is also valid, since no nonconstant polynomial in \(s\) alone divides \(f(W,s)\).

## Residue normalization

Alternation makes the limit defining \(\lambda(s)\) a polynomial. Homogeneity gives
\[
\rho_m(s;0,\tau+\eta,\tau-\eta)
=\tau^m\rho_m(s;0,1+\eta/\tau,1-\eta/\tau).
\]
Taking the first normal jet therefore gives \(\tau^{m-1}\lambda(s)\). Terms of angular degree at least \(m+1\) give jet order at least \(m\), so they do not affect the residue.

Moving the uncontracted triple coordinate through \(W\) contributes a minus sign because \(k\) is odd. Also
\[
C(s,W,s+\tau)=-f(W,s)\tau^m+O(\tau^{m+1}).
\]
These are the two cancelling signs in (19), and the residue is exactly \(\lambda(s)\). Independence from \(W\) was already proved by the odd kernel argument. The normalized jet is symmetric in all its uncontracted variables, so this same function occurs at every \(t=u_i\).

As a normalization check, the incoming leading angular polynomial is
\[
\bigl((\eta_3-\eta_2)^m-(\eta_3-\eta_1)^m
+(\eta_2-\eta_1)^m\bigr)v(s).
\]
Substitution of \((0,1+\varepsilon,1-\varepsilon)\) into it and division by \(-2\varepsilon\) gives \(-mv(s)\). This agrees with both (3) and the exact incoming jet formula (22).

## Physical degree under inversion

The map \(z^dP(z^{-1})\) preserves \(\mathbb C[z]_{\le d}\), and its exterior powers preserve the physical rectangles. Direct transformation of the Vandermonde gives
\[
\iota C=\sigma_qC.
\]
Exterior naturality therefore preserves the cycle condition. At a generic nonzero triple center, inversion is an invertible local coordinate change with a nonzero polynomial prefactor, so it preserves the full triple-order hypothesis.

The inverted last pair has normal separation \(-\eta/t^2+O(\eta^3)\). Combined with its polynomial prefactor, this gives
\[
j_t(\iota\alpha)(U)
=-t^{2d-2}\prod_{u\in U}u^d\,j_{1/t}\alpha(U^{-1}).
\]
The \(q\)-variable Vandermonde transformation then yields the second identity of (20):
\[
F_{\iota\alpha}(U,t)
=-\sigma_qt^{d-2}F_\alpha(U^{-1},t^{-1}).
\]
Finally,
\[
t^{-1}-s^{-1}=-\frac{t-s}{st}
\]
supplies the further negative sign in taking a residue. The result is exactly
\[
\lambda_{\iota\alpha}(s)=\sigma_qs^d\lambda_\alpha(s^{-1}).
\]
Both sides are polynomial residue functions by the preceding argument. Thus no coefficient of \(\lambda_\alpha\) above degree \(d\) can occur. This proves the physical bound and makes \(v=-\lambda_\alpha/m\) an element of \(V\). Its uniqueness follows from equality of polynomial evaluations at a generic variable \(s\).

## Unconditional exponent nine

For an actual cycle at \(m=9\), the accepted simple-pole theorem makes its first jet divisible by \((t-z)^8\) at a selected triple. Expanding at a fixed triple center and taking homogeneous angular components commutes with the first normal jet. The jet of \(\beta_r\) has total angular degree \(r-1\).

Thus, when \(r<9\), that jet is both divisible by a homogeneous degree-eight factor and of degree less than eight, so it is identically zero. Alternation gives odd normal parity; vanishing of the first jet forces order at least three at that pair diagonal. Permuting the three angular variables gives the same conclusion at every pair, and unique factorization gives
\[
\Delta_3^3\mid\beta_r.
\]
The divisor has degree nine, so every such \(\beta_r\) vanishes. The full triple order is consequently at least nine, exactly the hypothesis needed for the conditional theorem.

For larger exponents, degree-nine angular terms divisible by \(\Delta_3^3\) can be invisible to the first jet. Their possible contribution with higher cross-factor Taylor terms prevents the same five-point extraction without the full triple-order hypothesis. The source correctly retains this condition for \(m\ge11\).

## Scope

The proved result is one common physical residue polynomial for every actual degree-\((q+1)\) cycle under full triple order at least \(m\), and unconditionally for \(m=9\). The accepted simple-pole bound makes these residues the complete distinguished-point principal parts. Subtracting the physical boundary \(C\wedge v\) therefore removes every pole along \(t=u_i\); it remains an actual cycle because \(C\wedge C=0\).

No removal of the residual jet's ordinary-coordinate poles, vanishing of that jet, full angular-image equality, next-boundary exactness, new generic RC parameter, or RC counterexample follows from this source. Its treatment of angular terms invisible to the first jet and of the remaining regular part preserves these limits.
