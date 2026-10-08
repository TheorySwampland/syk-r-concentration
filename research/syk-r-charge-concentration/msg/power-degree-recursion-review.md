# Independent review of four-form power degree recursion

Date: 2026-10-06. Reviewer: `/root/symmetric_critical/symmetric_certificate_review`.

Verdict: **PASS for the complete source**, including its exact block formulas, stated family obstructions, literal coupling example, conditional Schur criterion, and limitations. No mathematical correction remains. This verdict does not establish a successful degree recursion, generic power nonvanishing, or a new RC range.

Reviewed source: [Four-form power degree recursion](power-degree-recursion-progress.md), read in full, including the final revised version.

SHA-256:

```text
9b0828543169c07d8938947e68401cd9319af1d22af8db9218b980c2d3dcfa4d
```

This is a fresh whole-source audit. The reviewer had not contributed to the new derivation. Earlier component reports were not treated as substitutes for checking the arguments. Two fresh delegated algebra checks covered the symplectic constants and the mixed-coefficient/Schur calculation; the reviewer independently checked all sections and their scope. No numerical rank trial, certificate replay, frozen-source edit, or accepted-result revision was performed. The only new artifact from this audit is this review.

## Block calculation

For the source convention placing old vectors before auxiliary vectors, the sign in (3) is

\[
(-1)^{a(d-b)}=(-1)^{ab},\qquad d=2k+2.
\]

The auxiliary-degree bound \(a+b\le6\) and the parity decomposition follow directly. The coefficients in (4) are the actual multinomial coefficients: the \(M\Psi\) contribution has coefficient \(k(k+1)\), and the \(M^3\) contribution has coefficient \(\binom{k+1}{3}\). The latter is correctly omitted at \(k=1\).

The odd-sector pattern (5) and the minus sign in (6) are correct. Both input degrees for \(B_R\) are \(2k-1\), while those for \(J_U\) are three, so both factors are alternating and their tensor product is symmetric. The source correctly avoids identifying the radical of this principal block with the radical of the entire matrix.

For the disjoint family, only auxiliary degrees zero and four remain. Hence an \(E_3\) input can pair only with \(E_1\), through the map \(\Lambda^3U\to U^*\) defined by \(\Psi\). Its kernel has dimension at least fourteen, proving (8). An \(E_4\) input pairs only with \(E_0\), through the scalar functional \(\Psi:\Lambda^4U\to\mathbb C\), whose kernel also has dimension at least fourteen. All of \(E_5\) and \(E_6\) is radical. These four subspaces have distinct auxiliary degrees, so their dimensions add exactly as used in (9). The bound is positive for every stated \(k\ge1\), regardless of the old seed.

## First-step tensor-rank obstruction

The normalization in the proof of (10) preserves the actual tensor \(M\). Explicitly, when \(c_1\ne0\), one can replace

\[
\sigma_2\longmapsto\sigma_2-\frac{c_2}{c_1}\sigma_1,
\qquad
\omega_1\longmapsto\omega_1+\frac{c_2}{c_1}\omega_2.
\]

The new second auxiliary coefficient wedges trivially with \(\Psi\). If the functional vanishes on the whole auxiliary span, then \(F_6=0\) and no normalization is needed. Tensor rank zero or one causes no exception because zero terms may be added.

Choose \(0\ne w\in\ker\omega_1\), which exists because \(N\) is odd. Contracting (11) by \(w\) removes \(\omega_1^2\sigma_1^2\), but it need not remove the mixed \(\omega_1\omega_2\sigma_1\sigma_2\) term. The source correctly retains the three auxiliary four-forms

\[
\Psi,\qquad\sigma_1\sigma_2,\qquad\sigma_2^2.
\]

Their three contraction maps have combined target dimension at most eighteen. Their common kernel \(K\subset\Lambda^3U\) therefore has dimension at least two. The normalized \(F_6\) vanishes when contracted by \(w\), while the common-kernel condition kills the \(F_4\) coupling. These are the only possible partners of \(w\otimes K\subset E_3\). Thus this is a radical of the full pairing, proving (10), rather than merely a radical of \(T_{33}\).

With one tensor term, contracting by any \(w\in\ker\omega\) removes the entire \(M^2\) contribution. This gives the actual inclusion in (12) and the stronger bound \(14\dim\ker\omega\ge14\). Neither argument uses nonsingularity of the old pairing or a symplectic hypothesis on the auxiliary coefficients. Both are correctly confined to \(k=1\).

## Symplectic decomposition and parity

The expansion (13) follows from (4) with \(M=\omega\sigma\) and \(\Psi=c\sigma^2\). For the explicitly fixed Darboux convention

\[
\sigma=\sum_{i=1}^3e_i^*\wedge f_i^*,
\qquad
\Pi=\sum_{i=1}^3e_i\wedge f_i,
\]

write \(\Lambda=\iota_\sigma\). Direct contraction gives

\[
\Lambda(\Pi u)=2u,
\qquad
\sigma^2(p\wedge u)=2\sigma(\Lambda p,u),
\qquad
\sigma^3(p\wedge\Pi u)=3\sigma^2(p\wedge u).
\]

Consequently \(P^3U=\ker\Lambda\) has dimension fourteen and is orthogonal to the \(U\) summands under the relevant auxiliary pairings. The full volume pairing on \(\Lambda^3U\) is nondegenerate alternating. Its restriction to \(\Pi U\) is \(12\sigma\), hence nondegenerate; its restriction to the orthogonal complement \(P^3U\) is therefore nondegenerate as well.

For \(s=a+b\le2\), the actual constants are

\[
\sigma^{s+1}(\Pi^a u\wedge\Pi^b v)
=c_s\sigma(u,v),
\qquad
c_s=(s+1)!\,s!\binom2s=(1,4,12)_s.
\]

One may obtain the constants by evaluating at \(u=e_1,v=f_1\): only the other two Darboux pairs can contribute. All relevant auxiliary degrees are odd, so (3) contributes a minus sign throughout. On the \(U\) multiplicity space, the block from its \(a\)-th to its \(b\)-th summand is consequently

\[
Q_{ab}(x,y)=-c_{a+b}H_{a+b+1}(x\wedge y),
\]

with zero when \(a+b>2\). The old input degrees \(2k+1-2a\) and \(2k+1-2b\) are both odd, so \(Q\) is alternating, including its off-diagonal blocks. This proof does not require treating the \(H_j\) as independent coefficients.

The two orthogonal odd-sector factors are therefore precisely \(-B_{H_3}\otimes J_3\) and \(Q\otimes\sigma\), with multiplicity dimensions \(d_3,d_1\) in (14). Odd multiplicity dimension forces at least one radical dimension. Multiplication by the auxiliary factor dimensions fourteen and six gives (15).

The arithmetic \(d_3=20349\), \(d_1=137959\) at \((N,k)=(21,3)\) is correct, so the corank-twenty conclusion follows. The congruence proof supplies infinitely many admissible odd \(N\) for each fixed \(k\). The example \((N,k)=(13,2)\), with dimensions \(286,1586\), is also correct and properly illustrates a parameter where this bound alone is inconclusive.

## Literal mixed coupling

The three old two-forms and three auxiliary two-forms in (16) are each linearly independent, so the displayed \(M\) has tensor rank exactly three. The two added auxiliary coefficients wedge trivially with \(\Psi=\sigma^2/2\), giving \(F_6=\eta\sigma^3\) exactly.

The vector \(V_v\) lies in \(\ker\eta\), and \(U_2U_3U_5\) has no complete Darboux pair, so it is primitive. However,

\[
2(va)(bc)(u_1u_3)(u_2u_5)
=-2vabc\otimes u_1u_2u_3u_5.
\]

No other term contributes to this auxiliary monomial. In particular \(\Psi\) has no such coefficient, so the assertion is independent of \(\Theta\). Applying (3), the two displayed vectors have pairing \(-2\), hence a nonzero \(T_{13}\) coupling. This invalidates the proposed primitive-sector decoupling for arbitrary \(M\); it supplies no claim of full nonsingularity or sufficiency of tensor rank three.

## Inherited block and Schur criterion

The eigenvalues preceding (17) use symplectic identification. More explicitly, let \(b\) be the nondegenerate symmetric pairing on \(\Lambda^2U\) induced by \(\sigma\), and put \(\ell(x)=\sigma(x)\). Then

\[
B_{\sigma^2}(x,y)=2\bigl(\ell(x)\ell(y)-b(x,y)\bigr),
\qquad b(\Pi,x)=\ell(x).
\]

Its associated endomorphism is \(2(\Pi\otimes\ell-I)\). Since \(\ell(\Pi)=3\), its eigenvalues are \(-2\) on the fourteen-dimensional primitive subspace and \(4\) on \(\mathbb C\Pi\). Thus \(B_\Psi\) is nonsingular. At the disjoint point only \(F_4\) can contribute to an \(E_2\) coupling, and it pairs \(E_2\) only with itself. Formula (17), including its positive sign and factor \(k+1\), follows.

The determinant identity (19) is valid wherever \(A_{22}(t)\) is invertible, hence near zero and over the rational function field in \(t\). The actual-power expansion (18) supplies its entries.

For any complement \(L\) to the radical of \(\mathcal B(0)\), the restriction \(G\) is nonsingular: a vector in its radical would be orthogonal to both \(L\) and the full radical, hence to the whole space. The \(K,L\) cross blocks start at order \(t\). Expanding the inverse of the \(L,L\) block as \(G^{-1}+O(t)\) yields exactly (20), with the negative term

\[
-\mathcal B_{1,KL}G^{-1}\mathcal B_{1,LK}.
\]

The genuine second-order term is the pairing supplied by \(\binom{k+1}{2}\Xi_0^{k-1}\Delta^2\). Retaining it is essential. Either stated sufficient condition on the leading effective coefficient gives a nonzero leading determinant term. Since the original determinant is a polynomial in \(t\), nonsingularity then holds for all but finitely many \(t\). A singular first coefficient requires additional analysis, as the source states.

Equation (21) accurately isolates the missing nonvanishing assertion. The old seed proves only the inherited block, and none of the family obstructions proves vanishing of the unrestricted determinant.

## Archive and review scope

The cited archive dependencies were checked for the claims imported into this source. Section 4 of [inverse-fourform-seeds.md](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/inverse-fourform-seeds.md) glues primitive cubic blocks at fixed middle degree two. The [four-form-power reduction](fourform-power-uniform-progress.md) and [two-variable companion](fourform-power-two-variable-extension.md) keep \(k\) fixed. Their scope differs from the operation reviewed here.

Section 6 of [strongodd-symplectic-schur.md](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/strongodd-symplectic-schur.md), its [review](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/strongodd-symplectic-schur-independent-review.md), the [six-variable joint-annihilator source](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/degree-raising-six-variable-joint-annihilator.md), and its [review](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/degree-raising-six-variable-joint-annihilator-independent-review.md) support the stated earlier common-kernel mechanism. They do not supply the present rank-two power assertion by an unchanged application. A bounded text search found no contrary archive attribution; this is not an exhaustive priority certification.

The directly inspected [Faulkner Valiente–Miller Eismeier Section 2](https://arxiv.org/html/2507.00844v1#S2) concerns symplectic wedge/contraction linear algebra and the Lefschetz filtration. The source uses it only for that background and does not import a four-form-power nonvanishing theorem from it.

Before final hash binding, the author corrected the Outcome reference from (21) to (17) and made the positive-integer range, Darboux convention, dual-vector notation, and meaning of nonzero residual determinant explicit. No algebraic change was required. The final source's provenance paragraph describes its earlier component checks; this separate document provides the whole-source review.
